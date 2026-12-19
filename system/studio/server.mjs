// TAL STUDIO - the local in-house editor. Tal, 2026-11-27: "an in-house editor ... I can change the captions or
// change the title ... drop in footage ... see what's rendering ... tap moves to Frame.io ... tap schedule to trials,
// all in one place."
// v2, 2026-12-09 (Tal: "as simple as TAB: drag and drop raw footage, attach a reference, instructions in text or a
// voice note, pick a style or let the AI decide, see progress, preview and download, revision notes conversationally,
// use it from my iPhone. Economy / Professional / Premium / Auto. Track model usage and cost, budgets, ask before
// exceeding. Keep keys out of GitHub. Resume interrupted jobs."):
//   - persistent jobs, one file each in system/studio/jobs/ (jobstore.mjs); "running" at restart -> "interrupted" + Resume
//   - a New-video page (brief.json), a project thread (thread.jsonl) and the director worker (worker.mjs: headless
//     `claude -p`, routing.json, budgets, policy-hook.mjs)
//   - Costs and Settings pages; optional access token so it can later sit behind Tailscale Serve (phone only)
//   Backups of the v1 files: server.mjs.bak-2026-12-09, public/index.html.bak-2026-12-09.
//   2026-12-09i (Tal: "submit footage directly, paste iCloud or Google Drive links, or simply tell you which Frame.io
//   folder to use"): footage from any source - intake.mjs + frameio-intake.mjs; /api/intake/check, /api/intake/folders,
//   brief.json "source". Backups: *.bak-2026-12-09i.
//
//   node system/studio/server.mjs        -> http://localhost:4400   (or double-click "OPEN TAL STUDIO.cmd")
//
// It drives the SAME pipeline Claude uses (no second engine):
//   edit.json / edit-<version>.json  ->  scripts/build-edit.mjs --reuse   (cut, push-ins, title, sound)
//                                    ->  scripts/phrase-captions.py        (captions)
//                                    ->  scripts/stamp-logo.py             (logo + 1 s ending)
//   final  ->  scripts/frameio-deliver.mjs  (upload + verify), then the local final is deleted (nothing kept local)
// Metricool has no API key on this machine (it is reached only through Claude's connector), so "schedule to trials",
// "corrections" and "cut this footage" are REQUESTS: they land in system/studio/queue.json and Claude does them.
// One render at a time, below-normal priority. No dependencies beyond Node 24. Listens on 127.0.0.1 only.
import http from "node:http";
import { spawn, spawnSync } from "node:child_process";
import { appendFileSync, createReadStream, createWriteStream, existsSync, mkdirSync, readFileSync, readdirSync, statSync, statfsSync,
  writeFileSync, copyFileSync, rmSync, renameSync } from "node:fs";
import { join, basename, dirname } from "node:path";
import { pathToFileURL } from "node:url";
import { createHash, randomBytes, timingSafeEqual } from "node:crypto";
import os from "node:os";
import { createStore, isTerminal } from "./jobstore.mjs";
import { initWorker } from "./worker.mjs";
import { classify as classifySource, frameioFolders, describe as describeSource } from "./intake.mjs";

const SYS = "C:/Users/taldo/Downloads/videos to edit/system";
const ROOT = dirname(SYS);
const PROJ = join(SYS, "projects");
const HERE = join(SYS, "studio");
const PORT = Number(process.env.STUDIO_PORT || 4400);
const HOST = "127.0.0.1";                                   // never 0.0.0.0: the phone reaches it through Tailscale Serve
// STUDIO_DATA: where state / jobs / settings / costs / queue live (default: this folder). A test server on another
// port points it at a scratch folder so it never shares (and clobbers) the real Studio's state.json or jobs/.
const DATA = process.env.STUDIO_DATA || HERE;
mkdirSync(DATA, { recursive: true });
const STATE_F = join(DATA, "state.json"), QUEUE_F = join(DATA, "queue.json"), THUMBS = join(HERE, "thumbs");
const SETTINGS_F = join(DATA, "settings.json"), COSTS_F = join(DATA, "costs.jsonl");
const BEAT_THUMBS = join(THUMBS, "beats");
const FORMATS_DIR = join(ROOT, "skills/tal-video-editor/formats");
mkdirSync(BEAT_THUMBS, { recursive: true });
const readJ = (f, d) => { try { return JSON.parse(readFileSync(f, "utf8")); } catch { return d; } };
// The video list parses ~525 edit specs on every request: 4-26 s while other sessions were rendering, and the page sat
// empty that long (Tal 2026-11-28: "the studio doesn't open"). Specs re-parse only when their file changes. Read-only use.
const SPEC_CACHE = new Map();
const specJ = (f) => { try { const m = statSync(f).mtimeMs, c = SPEC_CACHE.get(f); if (c && c.m === m) return c.j;
  const j = JSON.parse(readFileSync(f, "utf8")); SPEC_CACHE.set(f, { m, j }); return j; } catch { return {}; } };
const writeJ = (f, v) => { writeFileSync(f + ".tmp", JSON.stringify(v, null, 1)); renameSync(f + ".tmp", f); };
let state = readJ(STATE_F, { versions: {}, newProjects: {} });
state.versions ||= {}; state.newProjects ||= {};
const saveState = () => writeJ(STATE_F, state);
const queue = () => readJ(QUEUE_F, []);

const FRAMEIO_FOLDERS = ["SHOT IN ISRAEL/FINAL VIDEOS/FOR MONTANA TO REVIEW", "SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS",
  "SHOT IN ISRAEL/FINAL VIDEOS/TO REVIEW"];
// Review rounds (Tal 2026-12-09: "a button: uploaded to Frame.io for review, or for Montana to review"). Each round is a
// NEW file "<Title> - <VERSION> - R<n>.mp4"; an earlier round is never deleted from here. Notes come back via the
// watcher in worker.mjs.
const REVIEW_TARGETS = { review: "SHOT IN ISRAEL/FINAL VIDEOS/TO REVIEW", montana: "SHOT IN ISRAEL/FINAL VIDEOS/FOR MONTANA TO REVIEW" };
const REVIEW_FOLDERS = new Set(Object.values(REVIEW_TARGETS));
// settings the studio may change (anything else in edit.json is Claude's cut and is never touched from here)
const TITLE_KEYS = ["title", "titleSize", "titleY", "titleHold", "titleFont", "titleMode", "titleStyle"];
const CAPTION_KEYS = ["captionStyle", "capFont", "capSize", "capY", "capColor", "karaokeWords", "karaokeCase",
  "karaokeItalic", "karaokeOutline", "captionFix"];
const EDITABLE = new Set([...TITLE_KEYS, ...CAPTION_KEYS]);
const CAPTION_ONLY = new Set([...CAPTION_KEYS, "pops", "holdCaptions", "phraseChars"]);

// ---------------------------------------------------------------- settings (gitignored: system/studio/.gitignore)
const DEFAULT_SETTINGS = {
  budgets: { perVideoUsd: 10, perMonthUsd: 150, extraMonth: {} },
  defaultMode: "auto",
  frameioDefaultFolder: "SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS",
  autoReuploadReview: false,       // after Frame.io notes are applied: upload the next round by itself (off = a button)
  accessToken: "",
  trustLocalhost: true,
  providers: {
    anthropic: { enabled: true, via: "Claude Code CLI (subscription login or a token in system/.env)" },
    gemini: { enabled: false, envKey: "GEMINI_API_KEY", use: "scene descriptions on 360p proxies (not built yet)" },
    openai: { enabled: false, envKey: "OPENAI_API_KEY", use: "second-opinion transcription (not built yet)" },
  },
};
function settings(next) {
  if (next) { writeJ(SETTINGS_F, next); return next; }
  const s = readJ(SETTINGS_F, null);
  if (!s) { writeJ(SETTINGS_F, DEFAULT_SETTINGS); return structuredClone(DEFAULT_SETTINGS); }
  return { ...structuredClone(DEFAULT_SETTINGS), ...s, budgets: { ...DEFAULT_SETTINGS.budgets, ...(s.budgets || {}) },
    providers: { ...structuredClone(DEFAULT_SETTINGS.providers), ...(s.providers || {}) } };
}
const envKeyPresent = (name) => { try { return new RegExp(`^\\s*${name}\\s*=\\s*\\S+`, "m").test(readFileSync(join(SYS, ".env"), "utf8")); } catch { return false; } };

// ---------------------------------------------------------------- costs (costs.jsonl, gitignored)
function recordCost(row) {
  const at = new Date().toISOString();
  try { appendFileSync(COSTS_F, JSON.stringify({ at, month: at.slice(0, 7), ...row }) + "\n"); } catch {}
}
const costRows = () => existsSync(COSTS_F) ? readFileSync(COSTS_F, "utf8").split(/\r?\n/).filter(Boolean).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean) : [];

// ---------------------------------------------------------------- projects
function versionsOf(slug) {
  const dir = join(PROJ, slug);
  const specs = readdirSync(dir).filter((f) => /^edit-[\w-]+\.json$/.test(f));
  const list = specs.length ? specs.map((f) => ({ v: f.slice(5, -5), spec: f })) : existsSync(join(dir, "edit.json")) ? [{ v: "main", spec: "edit.json" }] : [];
  const out = list.map(({ v, spec }) => {
    const cfg = specJ(join(dir, spec));
    const base = String(cfg.out || `${slug.toUpperCase()}_RAW.mp4`).replace(/_RAW\.mp4$/i, "");
    // newest of <base>_REVIEW.mp4 / <base>_REVIEW-<stamp>.mp4 (a video playing in the page is locked by Windows, so a
    // new render is written under a stamped name instead of replacing it)
    const f = (kind) => {
      const re = new RegExp(`^${base.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}_${kind}(-\\d+)?\\.mp4$`, "i");
      const hits = readdirSync(dir).filter((x) => re.test(x)).map((x) => ({ file: x, mtime: statSync(join(dir, x)).mtimeMs, mb: +(statSync(join(dir, x)).size / 1e6).toFixed(1) }));
      return hits.sort((a, b) => b.mtime - a.mtime)[0] || null;
    };
    return { v, spec, base, label: v === "hook" ? "With hook" : v === "approach" ? "Just approach" : v === "main" ? "Main" : v,
      review: f("REVIEW"), final: f("FINAL"), raw: f("RAW"), title: Array.isArray(cfg.title) ? cfg.title.join("\n") : String(cfg.title || ""), state: state.versions[`${slug}:${v}`] || {} };
  });
  // Review renders that no edit-*.json describes (made by another chat with its own spec names): show them to watch and
  // take notes on, view-only - re-rendering them from here would use the wrong spec (2026-11-27, Arno / Mubin / Black Christian).
  const seen = new Set(out.map((x) => x.review?.file).filter(Boolean));
  const firstTitle = out[0]?.title || "";
  const extra = readdirSync(dir).filter((x) => /_review(-\d+)?\.mp4$/i.test(x) && !seen.has(x))
    .map((x) => x.replace(/_review(-\d+)?\.mp4$/i, "")).filter((b, i, a) => a.indexOf(b) === i);
  for (const base of extra) {
    const hits = readdirSync(dir).filter((x) => new RegExp(`^${base}_review(-\\d+)?\\.mp4$`, "i").test(x))
      .map((x) => ({ file: x, mtime: statSync(join(dir, x)).mtimeMs, mb: +(statSync(join(dir, x)).size / 1e6).toFixed(1) })).sort((a, b) => b.mtime - a.mtime);
    const v = base.replace(/^POV_[A-Z]+_?/, "").toLowerCase() || "main";
    out.push({ v: out.some((o) => o.v === v) ? base.toLowerCase() : v, spec: null, base, viewOnly: true,
      label: `${v} (view + notes)`, review: hits[0] || null, final: null, raw: null, title: firstTitle, state: {} });
  }
  return out;
}
function listProjects(all) {
  const out = [];
  for (const slug of readdirSync(PROJ)) {
    const dir = join(PROJ, slug);
    let isDir = false;
    try { isDir = statSync(dir).isDirectory(); } catch { continue; }   // a junction to an offline drive (A:) throws ENOENT; skip it, never fail the whole list
    if (slug.startsWith("_") || !isDir) continue;
    const isNew = state.newProjects[slug], hasBrief = existsSync(join(dir, "brief.json"));
    if (!existsSync(join(dir, "edit.json")) && !isNew && !hasBrief) continue;
    let vs = [];
    try { vs = versionsOf(slug); } catch { continue; }
    const reviewed = vs.filter((x) => x.review);
    if (!all && !reviewed.length && !isNew && !hasBrief) continue;
    const mtime = Math.max(statSync(dir).mtimeMs, ...vs.map((x) => x.review?.mtime || 0));
    const brief = hasBrief ? readJ(join(dir, "brief.json"), {}) : null;
    out.push({ slug, versions: vs, mtime, isNew: (!!isNew || hasBrief) && !vs.length, hasBrief,
      title: String(vs[0]?.title || brief?.title || slug).split("\n")[0] });
  }
  return out.sort((a, b) => b.mtime - a.mtime).slice(0, all ? 400 : 80);
}
function cuesOf(slug, v) {
  const dir = join(PROJ, slug);
  const f = [join(dir, `cues-${v}.json`), join(dir, "cues.json")].find(existsSync);
  if (!f) return { lines: [], from: null };
  const cues = readJ(f, { cues: [] }).cues || [];
  const lines = [];
  for (const c of cues) {                       // karaoke writes one cue per word of the same line: keep the line once
    const key = `${c.beat}|${(c.wst || [c.at])[0]}|${c.text}`;
    if (lines.length && lines[lines.length - 1].key === key) { lines[lines.length - 1].to = c.to; continue; }
    lines.push({ key, at: c.at, to: c.to, text: c.text, beat: c.beat });
  }
  return { lines: lines.map(({ key, ...l }) => l), from: basename(f) };
}
// ---------------------------------------------------------------- the cut (beats) - Tal 2026-12-09: "I should be able to edit manually"
// A spec's beats are tuples [clipId, ss, to, xc, why, beatRot, push] (build-edit.mjs reads them). The Studio may
// reorder them, change ss/to, and drop them - nothing else in the tuple, and no other key of the spec.
const beatsHash = (b) => createHash("sha1").update(JSON.stringify(b || [])).digest("hex").slice(0, 12);
const beatOutDur = (t) => { const d = Math.max(0, (+t[2] || 0) - (+t[1] || 0)); const sp = t[6]?.speed; return +(sp > 0 && sp < 1 ? d / Math.max(0.25, sp) : d).toFixed(3); };
function beatsOf(slug, ver) {
  if (!ver?.spec) return null;
  const cfg = readJ(join(PROJ, slug, ver.spec), {});
  const b = Array.isArray(cfg.beats) ? cfg.beats : [];
  const fb = state.versions[`${slug}:${ver.v}`]?.filmBeats, film = fb && fb.hash === beatsHash(b) ? fb.durs : null;   // what the last render really used
  return { hash: beatsHash(b), list: b.map((t, i) => ({ i, id: String(t[0]), ss: +t[1], to: +t[2], dur: beatOutDur(t), filmDur: film ? film[i] : null,
    text: String(t[4] ?? "").replace(/\s+/g, " ").trim().slice(0, 140), opts: Object.keys(t[6] && typeof t[6] === "object" ? t[6] : {}), card: t[0] === "CARD" })) };
}
const round3 = (x) => Math.round(x * 1000) / 1000;
function writeBeats(slug, ver, list, base) {
  const p = join(PROJ, slug, ver.spec), raw = readFileSync(p, "utf8"), cfg = JSON.parse(raw), orig = cfg.beats;
  if (!Array.isArray(orig) || !orig.length) return { code: 400, error: "this version has no beats to edit" };
  if (base && base !== beatsHash(orig)) return { code: 409, error: "the cut changed since this page loaded (the editor or another save) - reload the page and try again" };
  if (!Array.isArray(list) || !list.length) return { code: 400, error: "a cut needs at least one beat" };
  if (list.length > 1000) return { code: 400, error: "too many beats" };
  const seen = new Set(), out = [];
  for (const [k, x] of list.entries()) {
    const i = x?.i, ss = +x?.ss, to = +x?.to;
    if (!Number.isInteger(i) || i < 0 || i >= orig.length) return { code: 400, error: `row ${k + 1}: beat index ${i} is not in this cut` };
    if (seen.has(i)) return { code: 400, error: `row ${k + 1}: beat ${i + 1} appears twice` };
    seen.add(i);
    if (!Number.isFinite(ss) || !Number.isFinite(to)) return { code: 400, error: `beat ${i + 1}: in/out must be numbers` };
    if (ss < 0) return { code: 400, error: `beat ${i + 1}: In cannot be below 0` };
    if (!(ss < to)) return { code: 400, error: `beat ${i + 1}: In must be before Out` };
    if (to - ss < 0.3) return { code: 400, error: `beat ${i + 1}: shorter than 0.3 s` };
    if (ss < +orig[i][1] - 30) return { code: 400, error: `beat ${i + 1}: In moved more than 30 s earlier than it was` };
    if (to > +orig[i][2] + 30) return { code: 400, error: `beat ${i + 1}: Out moved more than 30 s later than it was` };
    const t = orig[i].slice(); t[1] = round3(ss); t[2] = round3(to); out.push(t);
  }
  // back up the spec first (projects/<slug>/.studio-bak/<spec>-<stamp>.json, the newest 20 per spec are kept)
  const bakDir = join(PROJ, slug, ".studio-bak"); mkdirSync(bakDir, { recursive: true });
  const stem = ver.spec.replace(/\.json$/i, ""), stamp = new Date().toISOString().replace(/[:.]/g, "-");
  const bak = join(bakDir, `${stem}-${stamp}.json`);
  copyFileSync(p, bak);
  const mine = readdirSync(bakDir).filter((f) => f.startsWith(stem + "-20") && f.endsWith(".json")).sort();
  for (const f of mine.slice(0, Math.max(0, mine.length - 20))) rmSync(join(bakDir, f), { force: true });
  cfg.beats = out;                                         // only this key changes; key order is kept by JSON.parse
  const ind = (raw.match(/\n([ \t]+)"/) || [])[1] || 1;
  writeFileSync(p + ".tmp", JSON.stringify(cfg, null, ind) + (raw.endsWith("\n") ? "\n" : "")); renameSync(p + ".tmp", p);
  const order = list.map((x) => x.i), moved = order.some((i, k) => k > 0 && i < order[k - 1]);
  const trimmed = list.filter((x) => round3(+x.ss) !== +orig[x.i][1] || round3(+x.to) !== +orig[x.i][2]).length;
  const what = [moved && "reordered", trimmed && `${trimmed} trimmed`, orig.length > out.length && `${orig.length - out.length} removed`].filter(Boolean).join(", ") || "no change";
  return { code: 200, backup: basename(bak), changed: { from: orig.length, to: out.length, what } };
}
// clip id -> a file + seek time, resolved the way build-edit.mjs does it: a local original (local-sources.json) >
// an HQ span (cache/hq, with its own clock) > the 360p proxy.
const FIO = join(PROJ, "_frameio/cache");
const fileJ = (() => { const c = new Map(); return (f) => { try { const m = statSync(f).mtimeMs, x = c.get(f); if (x && x.m === m) return x.j; const j = JSON.parse(readFileSync(f, "utf8")); c.set(f, { m, j }); return j; } catch { return null; } }; })();
function sourceAt(id, ss) {
  const loc = (fileJ(join(FIO, "local-sources.json")) || {})[id];
  if (loc?.path && existsSync(loc.path)) return { file: loc.path, at: ss };
  const hqDir = join(FIO, "hq");
  if (existsSync(join(hqDir, `${id}.mp4`))) {
    for (const f of readdirSync(hqDir).filter((x) => x.endsWith(".json"))) {
      const r = (fileJ(join(hqDir, f)) || {})[id];
      if (Number.isFinite(r?.offset) && ss >= r.offset - 0.01 && ss <= r.offset + (r.length ?? Infinity)) return { file: join(hqDir, `${id}.mp4`), at: Math.max(0, ss - r.offset) };
    }
  }
  const px = join(FIO, "proxies", `${id}.mp4`);
  return existsSync(px) ? { file: px, at: ss } : null;
}
let thumbBusy = 0; const thumbWait = [];
async function beatThumb(id, ss) {
  const out = join(BEAT_THUMBS, createHash("sha1").update(`${id}|${(+ss).toFixed(2)}`).digest("hex").slice(0, 16) + ".jpg");
  if (existsSync(out)) return out;
  const src = sourceAt(id, +ss); if (!src) return null;
  if (thumbBusy >= 2) await new Promise((r) => thumbWait.push(r));         // at most two ffmpeg thumbnails at a time
  thumbBusy++;
  try {
    await new Promise((r) => { const p = spawn("ffmpeg", ["-v", "error", "-y", "-ss", String(src.at.toFixed(3)), "-i", src.file, "-frames:v", "1", "-vf", "scale=160:-2", "-q:v", "5", out + ".tmp.jpg"], { windowsHide: true });
      const t = setTimeout(() => killTree(p.pid), 30000); p.on("close", () => { clearTimeout(t); r(); }); p.on("error", () => { clearTimeout(t); r(); }); });
    if (existsSync(out + ".tmp.jpg")) renameSync(out + ".tmp.jpg", out);
  } finally { thumbBusy--; const n = thumbWait.shift(); if (n) n(); }
  return existsSync(out) ? out : null;
}
function formatsList() {
  const out = [];
  try {
    for (const f of readdirSync(FORMATS_DIR).filter((x) => /\.md$/i.test(x) && !/^IMPLEMENTATION-AUDIT|^ig-refs-/i.test(x)).sort()) {
      const h = (readFileSync(join(FORMATS_DIR, f), "utf8").match(/^#\s+(.+)$/m) || [])[1] || f;
      const name = h.replace(/^FORMAT\s*[—:-]\s*/i, "").replace(/\s+/g, " ").trim();
      out.push({ value: f, name: name.length > 90 ? name.slice(0, 88) + "…" : name });
    }
  } catch {}
  return out;
}

// ---------------------------------------------------------------- jobs (persistent, one render at a time)
const store = createStore(join(DATA, "jobs"));
function killTree(pid) { if (pid) try { spawnSync("taskkill", ["/PID", String(pid), "/T", "/F"], { windowsHide: true }); } catch {} }

// ---------------------------------------------------------------- render progress (Tal: "I should see percentage of the render")
// Real progress only, never a timer: each stage measures its own work and the stages are weighted into one 0-100 bar.
//   cut      build-edit prints one line per beat ("  07  local-4f  ...") -> k of n beats; its final stitch prints
//            nothing, so it is measured as the bytes of the growing _RAW.mp4 against the beat files it joins
//            (measured on pov-hummus: 15 beats = 120.5 MB, the stitched RAW = 121.8 MB)
//   captions phrase-captions prints nothing while it encodes -> bytes of the growing _preview/_CAP.mp4 against the
//            RAW x the ratio measured on the last render of that quality (state.progressModel, learned every run)
//   logo     the same, for stamp-logo's .tmp.mp4 against the captioned file
//   qa       qa-gate prints only at the end: the bar holds at the stage start until it answers
//   upload   frameio-deliver prints "upload part i/n"
// ETA = elapsed x (100 - p) / p, from the measured progress. Stored on the job as progress / eta / stage.
const PROG = new WeakMap();
const fsize = (f, after = 0) => { try { const s = statSync(f); return s.mtimeMs >= after - 1000 ? s.size : 0; } catch { return 0; } };
const mtimeOf = (f) => { try { return statSync(f).mtimeMs; } catch { return 0; } };
// defaults measured 2026-12-09 on a full 14-beat 4K re-cut (pov-hummus copy, 92 s film, 30 min): 8.3 s of work per
// second of newly cut beat, 5.6 s per film second for the stitch, 1.0 MB per beat second, preview = 0.148 x RAW bytes,
// stamped review = 2.6 x preview bytes. Each render moves them halfway to what it measured.
const MODEL0 = { cap: { preview: 0.15, final: 0.9 }, logo: { preview: 2.55, final: 1.15 } };
const model = () => { const m = (state.progressModel ||= {}); return { cap: { ...MODEL0.cap, ...(m.cap || {}) }, logo: { ...MODEL0.logo, ...(m.logo || {}) } }; };
function learn(kind, quality, ratio) {
  if (!(ratio > 0.01 && ratio < 20)) return;
  const m = (state.progressModel ||= {}); m[kind] ||= {};
  const old = m[kind][quality] ?? MODEL0[kind][quality];
  m[kind][quality] = +(old * 0.5 + ratio * 0.5).toFixed(4); saveState();
}
const director = (job) => job.lane === "director";              // the director's own steps carry the overall %
function progStart(job, stages) {
  const old = PROG.get(job); if (old) return old;                // an outer job (approve, review) already tracks
  const tot = stages.reduce((a, [, w]) => a + w, 0);
  const p = { stages: stages.map(([name, w]) => ({ name, w: w / tot })), idx: -1, t0: Date.now(), frac: 0, fn: null, onData: null, st0: 0, own: true };
  PROG.set(job, p); p.timer = setInterval(() => progTick(job), 1000);
  const k = director(job) ? "sub" : ""; job[k ? "subProgress" : "progress"] = 0; job[k ? "subEta" : "eta"] = null;
  return p;
}
function progSkip(job, ...names) {
  const p = PROG.get(job); if (!p) return;
  const cur = p.stages[p.idx]?.name;
  p.stages = p.stages.filter((s, i) => i < p.idx || !names.includes(s.name) || s.name === cur);
  const tot = p.stages.reduce((a, s) => a + s.w, 0); for (const s of p.stages) s.w /= tot;
  p.idx = p.stages.findIndex((s) => s.name === cur);
}
function progStage(job, name, fn, onData) {
  const p = PROG.get(job); if (!p) return;
  const i = p.stages.findIndex((s) => s.name === name); if (i < 0) return;
  p.idx = i; p.frac = 0; p.fn = fn || null; p.onData = onData || null; p.st0 = Date.now(); job.stage = name; progTick(job);
}
function progTick(job) {
  const p = PROG.get(job); if (!p || p.idx < 0) return;
  if (p.fn) { try { const x = p.fn(p); if (Number.isFinite(x)) p.frac = Math.max(p.frac, Math.min(0.98, x)); } catch {} }
  const done = p.stages.slice(0, p.idx).reduce((a, s) => a + s.w, 0);
  const pct = Math.min(99, (done + p.stages[p.idx].w * p.frac) * 100);
  const el = (Date.now() - p.t0) / 1000;
  const eta = pct >= 2 && el > 4 ? Math.round((el * (100 - pct)) / pct) : null;
  if (director(job)) { job.subProgress = Math.round(pct); job.subEta = eta; } else { job.progress = Math.round(pct); job.eta = eta; }
  store.save(job);
}
function progEnd(job, ok) {
  const p = PROG.get(job); if (!p) return; clearInterval(p.timer); PROG.delete(job);
  if (director(job)) { job.subProgress = null; job.subEta = null; } else { if (ok) job.progress = 100; job.eta = null; }
  job.stage = null; store.save(job);
}
// a director job's overall % = its finished steps (weights below) + the live render inside its render step
const DIR_WEIGHTS = { brief: { footage: 4, reference: 2, index: 8, classify: 1, plan: 20, build: 25, render: 25, qa: 15 },
  revise: { triage: 3, revise: 40, render: 37, qa: 20 } };
function jobView(j) {
  const o = store.public(j);
  const W = DIR_WEIGHTS[j.kind];
  if (!W) return o;
  const key = (n) => (/^(re-)?render/.test(n) ? "render" : /^(\w+-)?qa/.test(n) ? "qa" : n);
  let got = 0; const tot = Object.values(W).reduce((a, b) => a + b, 0); const seen = new Set();
  for (const s of j.steps || []) {
    const k = key(s.name); if (!W[k] || seen.has(k)) continue;
    if (s.status === "done") { got += W[k]; seen.add(k); }
    else if (s.status === "running" && ["render", "footage", "index"].includes(k) && j.subProgress != null) { got += W[k] * j.subProgress / 100; seen.add(k); }
  }
  o.progress = j.status === "done" ? 100 : Math.min(99, Math.round((got / tot) * 100));
  o.eta = j.status === "running" && j.subEta != null ? j.subEta : null;     // only a render has a measured ETA
  return o;
}
function run(job, cmd, args, opts = {}) {
  return new Promise((resolve) => {
    store.log(job, `$ ${basename(cmd)} ${args.map((a) => (/\s/.test(a) ? `"${a}"` : a)).join(" ")}`);
    const p = spawn(cmd, args, { cwd: SYS, windowsHide: true, ...opts });
    try { os.setPriority(p.pid, os.constants.priority.PRIORITY_BELOW_NORMAL); } catch {}
    job.pid = p.pid; job._child = p; job._kill = () => killTree(p.pid);
    const take = (d) => { store.log(job, d.toString()); const pg = PROG.get(job); if (pg?.onData) try { pg.onData(d.toString()); } catch {} };
    p.stdout.on("data", take); p.stderr.on("data", take);
    p.on("close", (code) => { job.pid = null; job._child = null; job._kill = null; resolve(job._cancel ? 1 : code); });
    p.on("error", (e) => { store.log(job, String(e)); resolve(1); });
  });
}
const must = async (job, cmd, args) => { const c = await run(job, cmd, args); if (job._cancel) throw new Error("cancelled"); if (c !== 0) throw new Error(`${basename(args[0] || cmd)} exited ${c}`); };
const setStep = (job, s) => { job.step = s; store.save(job); };

// render one version: preview (540 review copy) or final (full size). Rebuilds the cut only when something other
// than captions changed (title, beats); a caption-only change re-captions the kept _RAW in a minute or two.
function buildHash(cfg) {
  const o = {}; for (const k of Object.keys(cfg).sort()) if (!CAPTION_ONLY.has(k) && k !== "_studio") o[k] = cfg[k];
  return createHash("sha1").update(JSON.stringify(o)).digest("hex").slice(0, 12);
}
// The body of a render. Callers hold the heavy mutex (render lane jobs hold it for their whole run; the director takes it).
async function renderOne(job, slug, v, quality) {
  const dir = join(PROJ, slug);
  const ver = versionsOf(slug).find((x) => x.v === v);
  if (!ver) throw new Error(`no version "${v}"`);
  if (!ver.spec) throw new Error("made in the other POV chat - leave a Correction and Claude will change it");
  const free = statfsSync("C:/"); const gb = (free.bavail * free.bsize) / 1e9;
  if (gb < 8) throw new Error(`only ${gb.toFixed(1)} GB free - clear space first`);
  const spec = join(dir, ver.spec), cfg = readJ(spec, {});
  if (ver.spec !== "edit.json") copyFileSync(spec, join(dir, "edit.json"));
  const key = `${slug}:${v}`, st = (state.versions[key] ||= {});
  const h = buildHash(cfg);
  const t0 = Date.now();
  const q = quality === "final" ? "final" : "preview";
  const rawF = join(dir, String(cfg.out || `${slug.toUpperCase()}_RAW.mp4`));
  const mid = join(dir, ver.base + (quality === "final" ? "_CAP.mp4" : "_preview.mp4"));
  const out = join(dir, ver.base + (quality === "final" ? "_FINAL.mp4" : "_REVIEW.mp4"));
  const tmp = out.replace(/\.mp4$/, ".tmp.mp4");
  const own = !PROG.get(job);
  progStart(job, [["cut", 70], ["captions", 22], ["logo", 8]]);
  let ok = false;
  try {
    if (!ver.raw || st.buildHash !== h) {
      setStep(job, "cutting (build-edit)");
      // beats: max(k of n beat lines, bytes in this run's beats_ folder / (film seconds x learned bytes per second));
      // stitch: bytes of the growing RAW / the beat files it joins. The two are weighted by learned seconds of work per
      // film second (cB for a newly cut beat, cS for the stitch); beats --reuse will copy count as no work.
      const beats = cfg.beats || [], n = Math.max(1, beats.length);
      const prevLog = readJ(join(dir, "BUILD-LOG.json"), null);
      const prevSet = new Set((prevLog?.beats || []).map((b) => JSON.stringify(b)));      // what --reuse can copy (it may still refuse: then this under-counts the work)
      const totDur = beats.reduce((a, t) => a + beatOutDur(t), 0) || 1;
      const newDur = beats.filter((t) => !prevSet.has(JSON.stringify(t))).reduce((a, t) => a + beatOutDur(t), 0);
      const M = (state.progressModel ||= {}); const cB = M.cutBeatSecPerSec ?? 8.3, cS = M.stitchSecPerSec ?? 5.6, bps = M.beatBytesPerSec ?? 1.0e6;
      let k = 0, beatsDir = null, beatBytes = 0, beatsDoneAt = 0; const filmDurs = [];
      const dirBytes = (d) => { try { return readdirSync(d).filter((f) => /^\d+\.mp4$/.test(f)).reduce((a, f) => a + fsize(join(d, f)), 0); } catch { return 0; } };
      progStage(job, "cut", (p) => {
        beatsDir ||= readdirSync(dir).filter((d) => /^beats_\d+$/.test(d)).map((d) => join(dir, d)).filter((d) => mtimeOf(d) >= p.st0 - 2000).sort((a, b) => mtimeOf(b) - mtimeOf(a))[0] || null;
        const bytes = beatsDir ? dirBytes(beatsDir) : 0;
        const stitching = fsize(rawF, p.st0) > 0;
        if ((k >= n || stitching) && !beatsDoneAt) { beatsDoneAt = Date.now(); beatBytes = bytes; }
        const bf = beatsDoneAt ? 1 : Math.max(k / n, Math.min(0.99, bytes / (totDur * bps)));
        const sf = beatsDoneAt && beatBytes ? Math.min(1, fsize(rawF, p.st0) / beatBytes) : 0;
        const wB = cB * newDur, wS = cS * totDur;
        return (wB * bf + wS * sf) / (wB + wS || 1);
      }, (txt) => { for (const l of txt.split(/\r?\n/)) if (/^\s{2}\d{2,3}\s{2}\S/.test(l)) { k++;
        // the length each beat really got in the film (build-edit snaps and trims overlaps): the cut editor's playhead
        const m = l.match(/^\s{2}(\d{2,3})\s{2}\S+\s.*?\((?:[\d.]+s at x[\d.]+ = )?([\d.]+)s/); if (m) filmDurs[+m[1] - 1] = +m[2]; } });
      const cut0 = Date.now();
      await must(job, "node", ["scripts/build-edit.mjs", slug, "--reuse"]);
      st.buildHash = h;
      st.filmBeats = { hash: beatsHash(beats), durs: beats.map((_, i) => filmDurs[i] ?? 0) };
      // learn from this run (halfway to the new measurement each time)
      const end = Date.now(), bEnd = beatsDoneAt || end;
      const lerp = (o, x) => +(o * 0.5 + x * 0.5).toFixed(4);
      if (newDur > 5 && bEnd > cut0) M.cutBeatSecPerSec = lerp(cB, (bEnd - cut0) / 1000 / newDur);
      if (beatsDoneAt && end > beatsDoneAt) M.stitchSecPerSec = lerp(cS, (end - beatsDoneAt) / 1000 / totDur);
      if (beatBytes && newDur > 5 && newDur >= totDur * 0.9) M.beatBytesPerSec = lerp(bps, beatBytes / totDur);
      store.log(job, `progress model: ${(+(M.cutBeatSecPerSec ?? cB)).toFixed(2)} s per beat-second, stitch ${(+(M.stitchSecPerSec ?? cS)).toFixed(2)} s per film-second (new beats ${newDur.toFixed(1)} s of ${totDur.toFixed(1)} s)`);
      saveState();
    } else { store.log(job, "cut unchanged - captions only"); progSkip(job, "cut"); }
    setStep(job, "captions");
    const rawBytes = fsize(rawF);
    progStage(job, "captions", (p) => rawBytes ? fsize(mid, p.st0) / (rawBytes * model().cap[q]) : 0);
    await must(job, "python", ["scripts/phrase-captions.py", slug, ...(quality === "final" ? [] : ["preview"])]);
    if (rawBytes && fsize(mid)) learn("cap", q, fsize(mid) / rawBytes);
    if (existsSync(join(dir, "cues.json"))) copyFileSync(join(dir, "cues.json"), join(dir, `cues-${v}.json`));
    setStep(job, "logo + ending");
    const midBytes = fsize(mid);
    progStage(job, "logo", (p) => midBytes ? fsize(tmp, p.st0) / (midBytes * model().logo[q]) : 0);
    await must(job, "python", ["scripts/stamp-logo.py", mid, tmp, "--width", "170", "--y", "190"]);
    if (midBytes && fsize(tmp)) learn("logo", q, fsize(tmp) / midBytes);
    let final = out;
    try { renameSync(tmp, out); } catch { final = out.replace(/\.mp4$/, `-${Date.now().toString().slice(-7)}.mp4`); renameSync(tmp, final); }
    rmSync(mid, { force: true });
    ok = true;
    const kind = quality === "final" ? "_FINAL" : "_REVIEW";              // drop older copies (one review per video)
    for (const x of readdirSync(dir)) if (x.startsWith(ver.base + kind) && x.endsWith(".mp4") && x !== basename(final) && !x.includes(".tmp."))
      try { rmSync(join(dir, x)); } catch {}
    st.lastRender = { quality, at: Date.now() }; saveState();
    job.result = basename(final);
    return final;
  } finally {
    if (own) progEnd(job, ok);
    const appr = join(dir, "edit-approach.json");          // the project convention: edit.json = the approach cut
    if (ver.spec !== "edit.json" && existsSync(appr)) copyFileSync(appr, join(dir, "edit.json"));
    const sec = Math.round((Date.now() - t0) / 1000);
    job.costs ||= {}; job.costs.renderSec = (job.costs.renderSec || 0) + sec;
    if (job.lane === "render") recordCost({ slug, jobId: job.id, step: quality === "final" ? "final render" : "render", provider: "local", kind: "render", usd: 0, sec, v });
  }
}
async function frameioOne(job, slug, v, folder, name) {
  const ver = versionsOf(slug).find((x) => x.v === v);
  if (!ver?.final) throw new Error("no final render yet");
  if (!FRAMEIO_FOLDERS.includes(folder)) throw new Error("folder not allowed");
  const file = join(PROJ, slug, ver.final.file);
  let url = null, fileId = null, parts = 0;
  progStage(job, "upload", () => null, (txt) => {
    for (const l of txt.split(/\r?\n/)) {
      const m = l.match(/upload part (\d+)\/(\d+)/); if (m) { const p = PROG.get(job); if (p) p.frac = Math.max(p.frac, (+m[1] - 1) / +m[2]); }
      if (/…\s*verify/.test(l)) { const p = PROG.get(job); if (p) p.frac = Math.max(p.frac, 0.95); }
      const u = l.match(/https:\/\/next\.frame\.io\/\S+view\/[0-9a-f-]+/); if (u) url = u[0];
      const f = l.match(/^\s*file_id\s*:\s*([0-9a-f-]{8,})/i); if (f) fileId = f[1];
      if (/upload part/.test(l)) parts++;
    }
  });
  const durationSec = await new Promise((r) => { const p = spawn("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file], { windowsHide: true }); let o = ""; p.stdout.on("data", (d) => (o += d)); p.on("close", () => r(+o.trim() || null)); p.on("error", () => r(null)); });
  if (process.env.STUDIO_DRY_DELIVER === "1") {
    // TEST ONLY: everything up to the upload is real (the gate record is checked exactly as deliver() checks it); the
    // upload itself is not made. Nothing reaches Frame.io.
    const { qaState } = await import(pathToFileURL(join(SYS, "scripts/lib/qa-gate-check.mjs")).href);
    const qs = await qaState(file);
    store.log(job, `DRY RUN (STUDIO_DRY_DELIVER=1): would run frameio-deliver.mjs "${basename(file)}" --name "${name}" --folder "${folder}"; QA record: ${qs.state}`);
    if (!qs.ok) throw new Error(`QA GATE (dry run): deliver() would refuse ${basename(file)} - ${qs.why}`);
    fileId = "dry-" + randomBytes(6).toString("hex"); url = `https://next.frame.io/dry-run/view/${fileId}`;
  } else {
    const code = await run(job, "node", ["scripts/frameio-deliver.mjs", file, "--name", name, "--folder", folder, "--allow-any-folder"]);
    if (code !== 0 || !url) throw new Error("upload did not verify - final kept locally");
  }
  const st = (state.versions[`${slug}:${v}`] ||= {});
  st.frameio = { url, folder, name, fileId, durationSec, at: Date.now(), ...(process.env.STUDIO_DRY_DELIVER === "1" ? { dryRun: true } : {}) }; saveState();
  rmSync(file, { force: true });                         // nothing kept local once Frame.io has it (verified above)
  for (const x of [file + ".qa.json", file + ".qa.jpg"]) rmSync(x, { force: true });
  store.log(job, process.env.STUDIO_DRY_DELIVER === "1" ? "DRY RUN: nothing was uploaded; the local final was deleted as after a real upload" : "verified on Frame.io; local final deleted"); job.result = url;
  return { url, fileId, durationSec };
}
// The QA gate before an upload. qa-gate.mjs is being built by another session; until it exists, selfreview.mjs is
// the gate CLAUDE.md names ("non-zero = DO NOT SEND").
async function gateOne(job, slug, v) {
  const ver = versionsOf(slug).find((x) => x.v === v);
  if (!ver?.final) throw new Error("no final render to check");
  const file = join(PROJ, slug, ver.final.file), spec = join(PROJ, slug, ver.spec);
  const gate = existsSync(join(SYS, "scripts/qa-gate.mjs"));
  setStep(job, gate ? "QA gate (qa-gate.mjs)" : "QA gate (selfreview.mjs)");
  progStage(job, "qa");
  const code = await run(job, "node", gate ? ["scripts/qa-gate.mjs", file, "--edit", spec] : ["scripts/selfreview.mjs", spec, file]);
  if (code !== 0) throw new Error(`the QA gate said no (${gate ? "qa-gate" : "selfreview"} exit ${code}) - nothing uploaded; the final stays in the project folder`);
  return gate ? "qa-gate" : "selfreview";
}
async function prepareOne(job, slug) {
  const src = join(PROJ, slug, "src");
  if (!existsSync(src)) { job.result = "no footage"; return; }
  let minutes = 0;
  for (const f of readdirSync(src)) {
    const p = join(src, f);
    if (!f.startsWith("in_")) continue;                    // only what was just dropped in (in_<name>)
    // iPhone HDR / .mov -> SDR H.264 mp4 (the same conversion Claude uses: hable tone-map, BT.709 tv range)
    const trc = await new Promise((res) => { const q = spawn("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "csv=p=0", p]); let o = ""; q.stdout.on("data", (d) => (o += d)); q.on("close", () => res(o.trim())); });
    const tone = ["arib-std-b67", "smpte2084"].includes(trc) ? "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,lut3d=file='C\\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.cube':interp=tetrahedral," : "";   // + the fit that matches Apple's own SDR colours (tools/fit-hdr-lut.py, 2026-11-27)
    const out = join(src, f.replace(/^in_/, "").replace(/\.\w+$/, ".mp4"));
    setStep(job, `converting ${f}`);
    // 2026-12-19: iPhone HDR (Dolby Vision / HLG / PQ) goes through iphone-sdr.py - libplacebo, the clip's own DV
    // metadata, measured closest to Drive's preview. The hable + LUT line below is now only for SDR re-encodes.
    if (["arib-std-b67", "smpte2084"].includes(trc)) {
      await must(job, "python", [join(SYS, "scripts/iphone-sdr.py"), p, out]);
      rmSync(p, { force: true });
      continue;
    }
    await must(job, "ffmpeg", ["-v", "error", "-y", "-i", p, "-vf", tone + "scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)':flags=lanczos,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
      "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + ".tmp.mp4"]);
    renameSync(out + ".tmp.mp4", out); rmSync(p, { force: true });
  }
  setStep(job, "transcribing (Groq)");
  const t0 = Date.now(); let billed = 0, usd = 0;
  for (let tries = 1; ; tries++) {                        // transcribe-local exits 0 even when a clip failed (Groq timeout)
    const mark = job.log.length;
    await must(job, "node", ["scripts/transcribe-local.mjs", `projects/${slug}/src`, "--slug", slug]);
    const text = job.log.slice(Math.max(0, mark - 1)).join("\n");
    const b = text.match(/billed ~([\d.]+) min -> ~\$([\d.]+)/); if (b) { billed += +b[1]; usd += +b[2]; }
    const failed = +((text.match(/failed (\d+)/) || [])[1] || 0);
    if (!failed) break;
    if (tries >= 3) throw new Error(`${failed} clip(s) would not transcribe after 3 tries`);
    store.log(job, `${failed} clip(s) failed - retrying in 20 s`); await new Promise((r) => setTimeout(r, 20000));
  }
  minutes = billed;
  recordCost({ slug, jobId: job.id, step: "transcribe", provider: "groq", kind: "transcribe", usd: +usd.toFixed(4), minutes: +minutes.toFixed(2), sec: Math.round((Date.now() - t0) / 1000) });
  job.costs.transcribeMin = +minutes.toFixed(2); job.costs.transcribeSec = Math.round((Date.now() - t0) / 1000);
  const S = readJ(join(PROJ, "_frameio/cache/local-sources.json"), {});
  const ids = Object.entries(S).filter(([, x]) => x && x.slug === slug).map(([k]) => k);
  setStep(job, "aligning words (WhisperX)");
  const t1 = Date.now();
  if (ids.length) await must(job, "python", ["tools/align-cache.py", ...ids]);
  recordCost({ slug, jobId: job.id, step: "align", provider: "local", kind: "align", usd: 0, sec: Math.round((Date.now() - t1) / 1000) });
  // v1 flow: ask a Claude session to cut it. v2 flow: the director worker cuts it from brief.json - no request needed.
  if (!existsSync(join(PROJ, slug, "brief.json")) && !state.newProjects[slug]?.v2)
    addRequest({ kind: "cut", slug, note: state.newProjects[slug]?.note || "New footage dropped in the studio - cut it (hook + approach versions)." });
  job.result = `${ids.length} clips ready`;
}
store.register("render", "render", (job) => renderOne(job, job.slug, job.v, "preview"));
store.register("final render", "render", (job) => renderOne(job, job.slug, job.v, "final"));
store.register("Frame.io upload", "render", async (job) => { progStart(job, [["upload", 1]]); try { await frameioOne(job, job.slug, job.v, job.params.folder, job.params.name); progEnd(job, true); } catch (e) { progEnd(job, false); throw e; } });
store.register("prepare footage", "render", (job) => prepareOne(job, job.slug));
// a final render this job may reuse: newer than its spec (a spec saved after it = a different cut)
const freshFinal = (slug, v) => { const ver = versionsOf(slug).find((x) => x.v === v); return ver?.final && ver.spec && ver.final.mtime > mtimeOf(join(PROJ, slug, ver.spec)) ? ver.final : null; };
const FULL_STAGES = [["cut", 55], ["captions", 20], ["logo", 5], ["qa", 12], ["upload", 8]];
store.register("approve", "render", async (job) => {          // Tal pressed Approve: full quality -> QA gate -> Frame.io
  const { slug, v } = job, { folder, name } = job.params;
  const posted = (text) => worker.postThread(slug, { role: "studio", text, jobId: job.id });
  progStart(job, FULL_STAGES);
  try {
    if (!job.params.rendered || !versionsOf(slug).find((x) => x.v === v)?.final) { await renderOne(job, slug, v, "final"); job.params.rendered = true; store.saveNow(job); }
    else progSkip(job, "cut", "captions", "logo");
    job.params.gate = await gateOne(job, slug, v); store.saveNow(job);
    setStep(job, "uploading to Frame.io");
    const { url } = await frameioOne(job, slug, v, folder, name);
    const st = (state.versions[`${slug}:${v}`] ||= {}); st.approvedAt = Date.now(); saveState();
    progEnd(job, true);
    posted(`Approved and on Frame.io (${folder.split("/").pop()}): ${url}. The local full-quality file was deleted after the upload verified.`);
  } catch (e) { progEnd(job, false); posted(`Approve stopped: ${e.message}`); throw e; }
});
// Send for review (Tal 2026-12-09): the same path as Approve - full quality -> QA gate -> Frame.io - into TO REVIEW or
// FOR MONTANA TO REVIEW, as a NEW file per round: "<Title> - <VERSION> - R<n>.mp4". Earlier rounds stay on Frame.io.
store.register("review upload", "render", async (job) => {
  const { slug, v } = job, { folder } = job.params;
  const posted = (text, extra = {}) => worker.postThread(slug, { role: "studio", text, jobId: job.id, v, ...extra });
  progStart(job, FULL_STAGES);
  try {
    if (!REVIEW_FOLDERS.has(folder)) throw new Error("not a review folder");
    if (!freshFinal(slug, v)) { await renderOne(job, slug, v, "final"); store.saveNow(job); }
    else { store.log(job, "a full-quality render of this exact cut is already here - reusing it"); progSkip(job, "cut", "captions", "logo"); }
    job.params.gate = await gateOne(job, slug, v); store.saveNow(job);
    const ver = versionsOf(slug).find((x) => x.v === v);
    const st = (state.versions[`${slug}:${v}`] ||= {});
    const round = (st.reviewRound || 0) + 1;
    const title = String(job.params.title || ver.title || slug).split("\n")[0].replace(/[^\w\s'&-]+/g, " ").replace(/\s+/g, " ").trim() || slug;   // the same clean-up as Approve's file name
    const name = `${title} - ${String(ver.label || v).toUpperCase()} - R${round}.mp4`;
    job.params.name = name; job.params.round = round;
    setStep(job, `uploading round ${round} to Frame.io`);
    const r = await frameioOne(job, slug, v, folder, name);
    st.reviewRound = round; st.roundReady = null;
    st.frameio = { ...st.frameio, round };
    st.reviews = [...(st.reviews || []), { round, url: r.url, fileId: r.fileId, folder, name, durationSec: r.durationSec, at: Date.now(), ...(st.frameio.dryRun ? { dryRun: true } : {}) }].slice(-12);
    saveState();
    progEnd(job, true);
    posted(`Round ${round} is on Frame.io for review (${folder.split("/").pop()}): ${r.url}. Notes left there come back here by themselves (checked every 10 minutes, or press "Check notes now").`, { kind: "review-upload", round });
  } catch (e) { progEnd(job, false); posted(`Send for review stopped: ${e.message}`); throw e; }
});
// one waiting render per project+version: a newer save joins the waiting job (it reads the spec when it starts, so it
// renders the newest save) instead of stacking a second one
function renderJob(slug, v, quality) {
  const kind = quality === "final" ? "final render" : "render";
  const live = store.list().find((j) => j.slug === slug && j.v === v && j.kind === kind && j.status === "waiting");
  if (live) { live.params.saves = (live.params.saves || 1) + 1; store.log(live, `-- a newer save joined this waiting render (${live.params.saves} saves); it renders the newest`); store.saveNow(live); return live; }
  return store.add({ kind, slug, v, params: { saves: 1 } });
}
const frameioJob = (slug, v, folder, name) => store.add({ kind: "Frame.io upload", slug, v, params: { folder, name } });
const prepareJob = (slug) => store.add({ kind: "prepare footage", slug, v: "-" });
function addRequest(r) {
  const q = queue();
  q.push({ id: Date.now().toString(36) + Math.random().toString(36).slice(2, 5), at: new Date().toISOString(), status: "waiting", ...r });
  writeJ(QUEUE_F, q);
}
// after a revise finished: a version that has been out for review gets its next round - uploaded by itself only when
// settings.autoReuploadReview is on, otherwise a "Send round N for review" button. A thread message either way.
function onReviseDone(job, versions, qa) {
  for (const v of versions) {
    const st = state.versions[`${job.slug}:${v}`]; if (!st?.reviewRound) continue;
    const last = (st.reviews || []).slice(-1)[0]; const folder = last?.folder;
    if (!folder || !REVIEW_FOLDERS.has(folder)) continue;
    const next = st.reviewRound + 1, where = folder.split("/").pop();
    const ver = versionsOf(job.slug).find((x) => x.v === v); const label = ver?.label || v;
    if (qa?.pass === false) {
      st.roundReady = { round: next, folder, at: Date.now(), qaPass: false };
      worker.postThread(job.slug, { role: "studio", v, jobId: job.id, text: `Round ${next} of ${label} has your notes applied, but the editor's QA still flags something, so it was not sent. Watch it above; "Send round ${next} for review" still runs the QA gate before anything uploads.` });
    } else if (settings().autoReuploadReview) {
      const live = store.list().find((j) => j.slug === job.slug && j.v === v && j.kind === "review upload" && ["waiting", "running"].includes(j.status));
      if (!live) store.add({ kind: "review upload", slug: job.slug, v, params: { folder, auto: true } });
      worker.postThread(job.slug, { role: "studio", v, jobId: job.id, text: `Round ${next} of ${label} has the notes applied and is going up to ${where} by itself (auto re-upload is on in Settings): full quality, QA gate, then Frame.io.` });
    } else {
      st.roundReady = { round: next, folder, at: Date.now(), qaPass: qa?.pass !== false };
      worker.postThread(job.slug, { role: "studio", v, jobId: job.id, text: `Round ${next} of ${label} is ready with the notes applied. Watch it above, then press "Send round ${next} for review" to put it in ${where} on Frame.io.` });
    }
  }
  saveState();
}
const worker = initWorker({ store, ROOT, SYS, PROJ, HERE, DATA, renderOne, versionsOf, readJ, recordCost,
  settings: (next) => (next ? settings(next) : settings()),
  getState: () => state, saveState, reviewFolders: REVIEW_FOLDERS, onReviseDone });

// ---------------------------------------------------------------- costs page data
function costsSummary() {
  const rows = costRows(), s = settings(), m = new Date().toISOString().slice(0, 7);
  const months = {}, projects = {};
  for (const r of rows) {
    const mo = r.month || String(r.at).slice(0, 7), prov = r.provider || "local";
    const M = (months[mo] ||= { total: 0, byProvider: {} }); M.total += +r.usd || 0; M.byProvider[prov] = +((M.byProvider[prov] || 0) + (+r.usd || 0)).toFixed(4);
    if (!r.slug) continue;
    const p = (projects[r.slug] ||= { slug: r.slug, claudeUsd: 0, estUsd: 0, otherUsd: 0, models: {}, transcribeMin: 0, transcribeSec: 0, renderSec: 0, voiceSec: 0, claudeSec: 0, steps: 0, last: r.at });
    if (r.kind === "claude") { p.claudeUsd += +r.usd || 0; p.estUsd += +r.estUsd || 0; p.claudeSec += +r.sec || 0; p.steps++;
      for (const [k, u] of Object.entries(r.models || { [r.model || "?"]: { usd: r.usd } })) { const x = (p.models[k] ||= { usd: 0, in: 0, out: 0 }); x.usd += +u.usd || 0; x.in += +u.in || 0; x.out += +u.out || 0; } }
    else if (r.kind === "transcribe") { p.transcribeMin += +r.minutes || 0; p.transcribeSec += +r.sec || 0; p.otherUsd += +r.usd || 0; }
    else if (r.kind === "render") p.renderSec += +r.sec || 0;
    else if (r.kind === "voice") p.voiceSec += +r.sec || 0;
    else p.otherUsd += +r.usd || 0;
    if (r.at > p.last) p.last = r.at;
  }
  for (const p of Object.values(projects)) for (const k of ["claudeUsd", "estUsd", "otherUsd", "transcribeMin"]) p[k] = +p[k].toFixed(4);
  return { month: m, months, projects: Object.values(projects).sort((a, b) => String(b.last).localeCompare(String(a.last))),
    budgets: { perVideoUsd: s.budgets.perVideoUsd, perMonthUsd: s.budgets.perMonthUsd, extraThisMonth: s.budgets.extraMonth?.[m] || 0 },
    monthSpent: +(months[m]?.total || 0).toFixed(4),
    note: "Claude cost = total_cost_usd reported by Claude Code for each run (its own estimate; with a subscription token it is not what you are billed). Groq = what transcribe-local.mjs reports. Local work costs only time." };
}

// ---------------------------------------------------------------- http helpers
const send = (res, code, body, type = "application/json", extra = {}) => {
  res.writeHead(code, { "Content-Type": type, "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff", ...extra });
  res.end(typeof body === "string" || Buffer.isBuffer(body) ? body : JSON.stringify(body));
};
const body = (req) => new Promise((r) => { let b = ""; req.on("data", (d) => { b += d; if (b.length > 2e6) req.destroy(); }); req.on("end", () => { try { r(JSON.parse(b || "{}")); } catch { r({}); } }); });
const okSlug = (s) => /^[\w.-]+$/.test(s || "") && !/^\.+$/.test(s) && existsSync(join(PROJ, s));
const cleanSlug = (s) => String(s || "").toLowerCase().replace(/[^a-z0-9-]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60);
const newSlugOk = (s) => /^[a-z0-9][a-z0-9-]{1,59}$/.test(s) && !s.startsWith("_");
function serveFile(req, res, p, type, extra = {}) {
  if (!existsSync(p)) return send(res, 404, "not found", "text/plain");
  const size = statSync(p).size, range = req.headers.range;
  if (range) {
    const [a, b] = range.replace("bytes=", "").split("-");
    const start = +a || 0, end = Math.min(b ? +b : Math.min(start + 4e6, size - 1), size - 1);
    res.writeHead(206, { "Content-Type": type, "Accept-Ranges": "bytes", "Content-Range": `bytes ${start}-${end}/${size}`, "Content-Length": end - start + 1, ...extra });
    return createReadStream(p, { start, end }).pipe(res);
  }
  res.writeHead(200, { "Content-Type": type, "Content-Length": size, "Accept-Ranges": "bytes", ...extra });
  createReadStream(p).pipe(res);
}
const saveUpload = (req, dst) => new Promise((r, j) => { const w = createWriteStream(dst); req.pipe(w); w.on("finish", r); w.on("error", j); req.on("error", j); });
const cookies = (req) => Object.fromEntries(String(req.headers.cookie || "").split(/;\s*/).filter(Boolean).map((c) => { const i = c.indexOf("="); return [c.slice(0, i), decodeURIComponent(c.slice(i + 1))]; }));
const safeEq = (a, b) => { const x = Buffer.from(String(a || "")), y = Buffer.from(String(b || "")); return x.length === y.length && x.length > 0 && timingSafeEqual(x, y); };
// A request typed on this laptop (not through a proxy): Host is localhost and no forwarding headers. Tailscale Serve
// adds X-Forwarded-For / Tailscale-User-* headers, so phone traffic never matches this.
const isLocalDirect = (req) => /^(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$/i.test(String(req.headers.host || "")) &&
  !req.headers["x-forwarded-for"] && !req.headers["x-forwarded-host"] && !req.headers["forwarded"] && !req.headers["tailscale-user-login"];
const LOCKED_PAGE = `<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tal Studio - locked</title><body style="font:16px system-ui;background:#0e0f12;color:#e9eaee;padding:24px"><h2>Tal Studio is locked</h2><p>Open the link with your access token (Settings → Phone access on the laptop shows it), e.g. <code>/?t=…</code></p></body>`;
function tailscaleStatus() {
  const w = spawnSync("where", ["tailscale"], { encoding: "utf8", windowsHide: true });
  const p = (w.stdout || "").split(/\r?\n/)[0]?.trim() || (existsSync("C:/Program Files/Tailscale/tailscale.exe") ? "C:/Program Files/Tailscale/tailscale.exe" : null);
  return { installed: !!p, path: p || null };
}
let tsCache = null;

// ---------------------------------------------------------------- http
http.createServer(async (req, res) => {
  try {
    const u = new URL(req.url, "http://x"), parts = u.pathname.split("/").filter(Boolean).map(decodeURIComponent);
    // ---- optional access token (settings.accessToken). Without one the Studio is only reachable from this laptop.
    const S = settings();
    if (S.accessToken && !(S.trustLocalhost && isLocalDirect(req))) {
      const given = u.searchParams.get("t") || cookies(req).studio_t || req.headers["x-studio-token"];
      if (!safeEq(given, S.accessToken)) return send(res, 401, parts[0] === "api" ? { error: "locked" } : LOCKED_PAGE, parts[0] === "api" ? "application/json" : "text/html; charset=utf-8");
      if (u.searchParams.get("t") && req.method === "GET" && !parts.length) {
        return send(res, 302, "", "text/plain", { Location: "/", "Set-Cookie": `studio_t=${encodeURIComponent(S.accessToken)}; Path=/; HttpOnly; SameSite=Strict; Max-Age=31536000` });
      }
    }
    // ---- a web page in the same browser cannot POST here: every POST must carry X-Studio (a custom header forces a
    // CORS preflight, which this server never answers)
    if (req.method === "POST" && req.headers["x-studio"] !== "1") return send(res, 403, { error: "missing X-Studio header" });

    if (req.method === "GET" && (u.pathname === "/" || u.pathname === "/index.html"))
      return send(res, 200, readFileSync(join(HERE, "public/index.html")), "text/html; charset=utf-8");
    if (parts[0] === "media" && okSlug(parts[1]) && /^[\w.-]+\.mp4$/.test(parts[2] || ""))
      return serveFile(req, res, join(PROJ, parts[1], parts[2]), "video/mp4");
    if (parts[0] === "download" && okSlug(parts[1]) && /^[\w.-]+\.mp4$/.test(parts[2] || ""))
      return serveFile(req, res, join(PROJ, parts[1], parts[2]), "video/mp4", { "Content-Disposition": `attachment; filename="${parts[2]}"` });
    if (parts[0] === "thumb" && okSlug(parts[1])) {
      const t = join(THUMBS, parts[1] + ".jpg");
      if (!existsSync(t)) {
        const v = versionsOf(parts[1]).find((x) => x.review);
        if (v) await new Promise((r) => spawn("ffmpeg", ["-v", "error", "-y", "-ss", "4", "-i", join(PROJ, parts[1], v.review.file), "-frames:v", "1", "-vf", "scale=200:-2", t], { windowsHide: true }).on("close", r));
      }
      return existsSync(t) ? serveFile(req, res, t, "image/jpeg") : send(res, 404, "", "text/plain");
    }
    if (parts[0] === "beatthumb" && okSlug(parts[1]) && /^[\w-]+$/.test(parts[2] || "")) {   // /beatthumb/<slug>/<v>/<i>
      const ver = versionsOf(parts[1]).find((x) => x.v === parts[2]);
      const t = ver?.spec && readJ(join(PROJ, parts[1], ver.spec), {}).beats?.[+parts[3]];
      if (!t || t[0] === "CARD") return send(res, 404, "", "text/plain");
      const f = await beatThumb(String(t[0]), +t[1]);
      return f ? serveFile(req, res, f, "image/jpeg", { "Cache-Control": "max-age=86400" }) : send(res, 404, "", "text/plain");
    }
    if (parts[0] === "look" && okSlug(parts[1])) return serveFile(req, res, join(THUMBS, `look_${parts[1]}_${parts[2]}.jpg`), "image/jpeg");
    if (parts[0] !== "api") return send(res, 404, "not found", "text/plain");

    // ---------------- GET
    if (req.method === "GET" && parts[1] === "projects") return send(res, 200, listProjects(u.searchParams.get("all") === "1"));
    if (req.method === "GET" && parts[1] === "status") {
      const f = statfsSync("C:/");
      const r = store.running.render, d = store.running.director;
      const jobs = store.list();
      const rv = r && jobView(r), dv = d && jobView(d);
      return send(res, 200, { freeGB: +((f.bavail * f.bsize) / 1e9).toFixed(1), running: r && { id: r.id, slug: r.slug, v: r.v, kind: r.kind, step: r.step, stage: r.stage || null, progress: rv.progress ?? null, eta: rv.eta ?? null },
        director: d && { id: d.id, slug: d.slug, kind: d.kind, step: d.step, progress: dv.progress ?? null, eta: dv.eta ?? null },
        waiting: jobs.filter((j) => j.status === "waiting").length, attention: jobs.filter((j) => ["interrupted", "needs approval", "needs login"].includes(j.status)).length,
        requests: queue().filter((r) => r.status === "waiting").length, folders: FRAMEIO_FOLDERS,
        worker: { ok: worker.auth.ok, message: worker.auth.message } });
    }
    if (req.method === "GET" && parts[1] === "jobs") {
      const slug = u.searchParams.get("slug");
      return send(res, 200, store.list().filter((j) => !slug || j.slug === slug).slice(0, 60).map(jobView));
    }
    if (req.method === "GET" && parts[1] === "queue") return send(res, 200, queue().slice().reverse());
    if (req.method === "GET" && parts[1] === "formats") return send(res, 200, formatsList());
    // footage from anywhere (intake.mjs, 2026-12-09i): what is this pasted text? (no network) / the cached Frame.io tree
    if (req.method === "GET" && parts[1] === "intake" && parts[2] === "check") {
      const c = classifySource(u.searchParams.get("q") || "");
      const view = { kind: c.kind, label: c.label || null, message: c.message || null, input: c.kind === "icloud-album" ? "https://www.icloud.com/sharedalbum/#" + c.token.slice(0, 5) + "…" : c.input || null,
        driveKind: c.driveKind || null, hint: c.hint || null, segments: c.segments || null };
      if (c.kind === "frameio-path") view.match = describeSource(c);
      return send(res, 200, view);
    }
    if (req.method === "GET" && parts[1] === "intake" && parts[2] === "folders") {
      const f = frameioFolders();
      return send(res, 200, { at: f.at, folders: f.folders.map((x) => ({ p: x.p, n: x.total, t: x.t, c: x.cached ? x.cached.have : 0, of: x.cached ? x.cached.of : 0 })),
        recent: f.recent.map((x) => ({ p: x.p, n: x.total, t: x.t, c: x.cached ? x.cached.have : 0, of: x.cached ? x.cached.of : 0 })) });
    }
    if (req.method === "GET" && parts[1] === "costs") return send(res, 200, costsSummary());
    if (req.method === "GET" && parts[1] === "worker") return send(res, 200, worker.status());
    if (req.method === "GET" && parts[1] === "settings") {
      const s = settings(); tsCache ||= tailscaleStatus();
      const providers = Object.fromEntries(Object.entries(s.providers).map(([k, p]) => [k, { ...p, keyPresent: p.envKey ? envKeyPresent(p.envKey) : null }]));
      return send(res, 200, { budgets: s.budgets, defaultMode: s.defaultMode, frameioDefaultFolder: s.frameioDefaultFolder, folders: FRAMEIO_FOLDERS, autoReuploadReview: !!s.autoReuploadReview,
        providers, phone: { hasToken: !!s.accessToken, trustLocalhost: s.trustLocalhost, bind: `${HOST}:${PORT}`, tailscale: tsCache,
          howTo: `On the laptop: tailscale serve --bg ${PORT}   (Tailscale must be installed and signed in on the laptop and the iPhone). Then open the https://<laptop>.ts.net/?t=<token> link once on the iPhone.` } });
    }
    if (req.method === "GET" && parts[1] === "thread" && okSlug(parts[2])) return send(res, 200, worker.readThread(parts[2]));
    if (req.method === "GET" && parts[1] === "project" && okSlug(parts[2])) {
      const slug = parts[2], vs = versionsOf(slug);
      const specs = Object.fromEntries(vs.map((x) => { const c = x.spec ? readJ(join(PROJ, slug, x.spec), {}) : {}; return [x.v, Object.fromEntries([...EDITABLE].map((k) => [k, c[k]]))]; }));
      return send(res, 200, { slug, versions: vs, specs, cues: Object.fromEntries(vs.map((x) => [x.v, cuesOf(slug, x.v)])),
        notes: existsSync(join(PROJ, slug, "STUDIO-NOTES.md")) ? readFileSync(join(PROJ, slug, "STUDIO-NOTES.md"), "utf8") : "",
        requests: queue().filter((r) => r.slug === slug).reverse(), folders: FRAMEIO_FOLDERS, defaultFolder: settings().frameioDefaultFolder,
        brief: readJ(join(PROJ, slug, "brief.json"), null), thread: worker.readThread(slug), budget: worker.budgetState(slug),
        mode: readJ(join(PROJ, slug, "director", "mode.json"), null),
        beats: Object.fromEntries(vs.filter((x) => x.spec).map((x) => [x.v, beatsOf(slug, x)])),
        prefs: { autoApplyNotes: worker.prefs(slug).autoApplyNotes }, reviewTargets: REVIEW_TARGETS,
        jobs: store.list().filter((j) => j.slug === slug).slice(0, 15).map(jobView) });
    }

    // ---------------- POST
    if (req.method === "POST" && parts[1] === "drop") {             // raw file body; ?slug=&name=
      const slug = cleanSlug(u.searchParams.get("slug"));
      const name = basename(u.searchParams.get("name") || "").replace(/[^\w.-]+/g, "_");
      if (!slug || !name || !/\.(mov|mp4|m4v|mkv|avi)$/i.test(name)) return send(res, 400, { error: "need a project name and a video file" });
      const dir = join(PROJ, slug, "src"); mkdirSync(dir, { recursive: true });
      const dst = join(dir, "in_" + name);
      await saveUpload(req, dst);
      state.newProjects[slug] ||= { at: Date.now(), note: u.searchParams.get("note") || "" };
      if (u.searchParams.get("v2") === "1") state.newProjects[slug].v2 = true;
      saveState();
      return send(res, 200, { ok: true, slug, file: name, mb: +(statSync(dst).size / 1e6).toFixed(1) });
    }
    if (req.method === "POST" && parts[1] === "prepare" && okSlug(parts[2])) {
      const live = store.list().find((j) => j.slug === parts[2] && j.kind === "prepare footage" && j.status === "waiting");
      return send(res, 200, store.public(live || prepareJob(parts[2])));
    }
    if (req.method === "POST" && parts[1] === "voice") {           // raw audio body; ?type=webm|mp4|m4a|ogg|wav
      const slug = cleanSlug(parts[2]); if (!newSlugOk(slug)) return send(res, 400, { error: "project name?" });
      const ext = (String(u.searchParams.get("type") || "webm").match(/^(webm|mp4|m4a|ogg|wav|mp3|aac)$/) || ["webm"])[0];
      const dir = join(PROJ, slug, "brief"); mkdirSync(dir, { recursive: true });
      const f = join(dir, `voice-${new Date().toISOString().replace(/[:.]/g, "-")}.${ext}`);
      await saveUpload(req, f);
      if (statSync(f).size < 500) return send(res, 400, { error: "the recording is empty" });
      const t0 = Date.now();
      const r = await new Promise((resolve) => {
        // normal priority on purpose: Tal is waiting for this text, and it is a few seconds of audio (below-normal took
        // 165 s instead of 49 s while other jobs were busy, 2026-12-09)
        const p = spawn("python", [join(HERE, "voice-transcribe.py"), f], { cwd: SYS, windowsHide: true, env: { ...process.env, PYTHONUTF8: "1", PYTHONIOENCODING: "utf-8" } });
        let o = "", e = ""; p.stdout.on("data", (d) => (o += d)); p.stderr.on("data", (d) => (e += d));
        const t = setTimeout(() => killTree(p.pid), 5 * 60000);
        p.on("close", () => { clearTimeout(t); try { resolve(JSON.parse(o.trim().split(/\r?\n/).pop())); } catch { resolve({ error: (e || o || "no output").slice(-300) }); } });
      });
      recordCost({ slug, step: "voice note", provider: "local", kind: "voice", usd: 0, sec: Math.round((Date.now() - t0) / 1000), minutes: +((r.duration || 0) / 60).toFixed(2) });
      state.newProjects[slug] ||= { at: Date.now(), note: "", v2: true }; saveState();
      return send(res, r.error ? 500 : 200, { ...r, file: basename(f) });
    }
    if (req.method === "POST" && parts[1] === "reference") {       // a dropped reference video; raw body; ?name=
      const slug = cleanSlug(parts[2]); if (!newSlugOk(slug)) return send(res, 400, { error: "project name?" });
      const name = basename(u.searchParams.get("name") || "").replace(/[^\w.-]+/g, "_");
      const ext = (name.match(/\.(mp4|mov|m4v|webm|mkv)$/i) || [])[1];
      if (!ext) return send(res, 400, { error: "a video file, please" });
      const dir = join(PROJ, slug, "brief"); mkdirSync(dir, { recursive: true });
      for (const x of readdirSync(dir).filter((x) => /^reference\./.test(x))) rmSync(join(dir, x), { force: true });   // one reference per brief
      await saveUpload(req, join(dir, `reference.${ext.toLowerCase()}`));
      return send(res, 200, { ok: true, file: `reference.${ext.toLowerCase()}`, original: name });
    }
    if (req.method === "POST" && parts[1] === "brief") {
      const slug = cleanSlug(parts[2]); if (!newSlugOk(slug)) return send(res, 400, { error: "give the video a project name (letters, numbers, dashes)" });
      const b = await body(req), dir = join(PROJ, slug); mkdirSync(join(dir, "brief"), { recursive: true });
      const instructions = String(b.instructions || "").trim().slice(0, 8000);
      const fm = formatsList(); const style = fm.some((f) => f.value === b.style) ? b.style : "auto";
      const mode = ["auto", "economy", "professional", "premium"].includes(b.mode) ? b.mode : settings().defaultMode;
      const url = String(b.referenceUrl || "").trim();
      if (url && !/^https:\/\/(www\.)?(instagram\.com|youtube\.com|youtu\.be|m\.youtube\.com|tiktok\.com|vm\.tiktok\.com)\//i.test(url)) return send(res, 400, { error: "the reference link must be Instagram, YouTube or TikTok" });
      // footage source (intake.mjs): a Frame.io link or folder path, a Google Drive link, an iCloud link - or nothing
      // (dropped files). Only the parsed, allow-listed form is stored; a private iCloud link is stored too, so the
      // worker can tell Tal in the thread what to do instead of hanging.
      const sc = classifySource(b.source);
      if (sc.kind === "bad") return send(res, 400, { error: sc.message });
      if (sc.kind === "frameio-path") { const m = describeSource(sc); if (m?.segs?.length && m.path !== sc.input) { sc.typed = sc.input; sc.segments = m.segs; sc.input = m.path; } }
      const source = sc.kind === "none" ? null : { kind: sc.kind, input: sc.input, label: sc.label, ...(sc.id ? { id: sc.id } : {}), ...(sc.token ? { token: sc.token } : {}),
        ...(sc.driveKind ? { driveKind: sc.driveKind } : {}), ...(sc.hint ? { hint: sc.hint } : {}), ...(sc.segments ? { segments: sc.segments } : {}), at: new Date().toISOString() };
      const hasDrop = existsSync(join(dir, "src")) && readdirSync(join(dir, "src")).some((x) => /\.(mp4|mov|m4v|mkv|avi)$/i.test(x));
      if (!instructions && !url && !hasDrop && !source) return send(res, 400, { error: "add footage, a reference or instructions" });
      const prev = readJ(join(dir, "brief.json"), null);
      const refFile = readdirSync(join(dir, "brief")).find((x) => /^reference\./.test(x)) || null;
      const brief = { slug, title: String(b.title || "").slice(0, 120) || null, instructions, style, styleName: fm.find((f) => f.value === style)?.name || "Let the editor decide",
        mode, budgetUsd: Math.max(0.5, Math.min(500, +b.budgetUsd || settings().budgets.perVideoUsd)),
        reference: { url: url || null, file: refFile ? `brief/${refFile}` : null },
        voiceNotes: readdirSync(join(dir, "brief")).filter((x) => /^voice-/.test(x)), voiceText: String(b.voiceText || "").slice(0, 8000) || null,
        clips: existsSync(join(dir, "src")) ? readdirSync(join(dir, "src")).filter((x) => /\.(mp4|mov|m4v|mkv|avi)$/i.test(x)) : [],
        source: source || (hasDrop ? { kind: "upload", label: "dropped files", at: new Date().toISOString() } : null),
        createdAt: prev?.createdAt || new Date().toISOString(), updatedAt: new Date().toISOString(),
        history: prev ? [...(prev.history || []), { at: prev.updatedAt, instructions: prev.instructions, style: prev.style, mode: prev.mode }].slice(-10) : [] };
      writeJ(join(dir, "brief.json"), brief);
      state.newProjects[slug] ||= { at: Date.now(), note: instructions.slice(0, 300) }; state.newProjects[slug].v2 = true; saveState();
      worker.postThread(slug, { role: "tal", kind: "brief", text: instructions || "(no written instructions)", style: brief.styleName, mode, reference: url || refFile || null,
        footage: source ? `${source.label}: ${source.kind === "icloud-album" ? "icloud.com/sharedalbum/#" + source.token.slice(0, 5) + "…" : source.input}` : hasDrop ? "dropped files" : null });
      const live = store.list().find((j) => j.slug === slug && j.kind === "brief" && ["waiting", "running"].includes(j.status));
      const job = live || store.add({ kind: "brief", slug, v: "-", params: { mode } });
      return send(res, 200, { ok: true, slug, brief, job: store.public(job) });
    }
    if (req.method === "POST" && parts[1] === "thread" && okSlug(parts[2])) {
      const slug = parts[2], b = await body(req), text = String(b.text || "").trim().slice(0, 4000);
      if (!text) return send(res, 400, { error: "empty note" });
      worker.postThread(slug, { role: "tal", text, v: b.v || null });
      const job = store.add({ kind: "revise", slug, v: b.v || "-", params: { note: text, v: b.v || null, at: new Date().toISOString() } });
      return send(res, 200, { ok: true, job: store.public(job) });
    }
    // TEST ONLY (STUDIO_TEST_HOOKS=1, never set by OPEN TAL STUDIO.cmd): pretend a revise finished, to test what follows
    if (process.env.STUDIO_TEST_HOOKS === "1" && req.method === "POST" && parts[1] === "test" && parts[2] === "revise-done") {
      const b = await body(req); if (!okSlug(b.slug)) return send(res, 400, { error: "slug?" });
      onReviseDone({ id: "test-" + Date.now().toString(36), slug: b.slug }, b.versions || [], { pass: b.pass !== false });
      return send(res, 200, { ok: true, state: Object.fromEntries((b.versions || []).map((v) => [v, state.versions[`${b.slug}:${v}`]])) });
    }
    if (req.method === "POST" && parts[1] === "worker" && parts[2] === "check") { await worker.checkAuth(); return send(res, 200, worker.status()); }
    if (req.method === "POST" && parts[1] === "settings") {
      const b = await body(req), s = settings();
      if (b.budgets) { for (const k of ["perVideoUsd", "perMonthUsd"]) if (b.budgets[k] !== undefined) s.budgets[k] = Math.max(0, Math.min(5000, +b.budgets[k] || 0)); }
      if (b.defaultMode && ["auto", "economy", "professional", "premium"].includes(b.defaultMode)) s.defaultMode = b.defaultMode;
      if (b.frameioDefaultFolder && FRAMEIO_FOLDERS.includes(b.frameioDefaultFolder)) s.frameioDefaultFolder = b.frameioDefaultFolder;
      if (typeof b.autoReuploadReview === "boolean") s.autoReuploadReview = b.autoReuploadReview;
      if (typeof b.trustLocalhost === "boolean") s.trustLocalhost = b.trustLocalhost;
      for (const [k, on] of Object.entries(b.providers || {})) {
        const p = s.providers[k]; if (!p || k === "anthropic") continue;
        if (on && !p.enabled) {
          if (!b.confirm) return send(res, 400, { error: `turning on ${k} is a new paid service: confirm first` });
          if (!envKeyPresent(p.envKey)) return send(res, 400, { error: `${k} needs ${p.envKey}=... in system/.env first (never in the Studio folder)` });
        }
        p.enabled = !!on;
      }
      if (b.token === "generate") s.accessToken = randomBytes(24).toString("base64url");
      if (b.token === "clear") s.accessToken = "";
      settings(s);
      const extra = b.token === "generate" ? { "Set-Cookie": `studio_t=${encodeURIComponent(s.accessToken)}; Path=/; HttpOnly; SameSite=Strict; Max-Age=31536000` } : {};
      return send(res, 200, { ok: true, ...(b.token === "generate" ? { token: s.accessToken } : {}) }, "application/json", extra);
    }
    if (req.method === "POST" && parts[1] === "project" && okSlug(parts[2])) {
      const slug = parts[2], b = await body(req), vs = versionsOf(slug);
      const ver = vs.find((x) => x.v === b.v);
      if (parts[3] === "settings") {
        const targets = (b.all ? vs : [ver].filter(Boolean)).filter((t) => t.spec);
        for (const t of targets) {
          const p = join(PROJ, slug, t.spec), cfg = readJ(p, {});
          for (const [k, val] of Object.entries(b.patch || {})) if (EDITABLE.has(k)) { if (val === null || val === "") delete cfg[k]; else cfg[k] = val; }
          writeFileSync(p, JSON.stringify(cfg, null, 1));
        }
        return send(res, 200, { ok: true, saved: targets.map((t) => t.v) });
      }
      if (parts[3] === "look") {
        if (!ver) return send(res, 400, { error: "version?" });
        const tmp = join(THUMBS, `spec_${slug}_${ver.v}.json`);
        const cfg = { ...(ver.spec ? readJ(join(PROJ, slug, ver.spec), {}) : {}), ...(b.patch || {}) };
        writeFileSync(tmp, JSON.stringify(cfg));
        const out = join(THUMBS, `look_${slug}_${ver.v}.jpg`);
        const code = await new Promise((r) => spawn("python", [join(HERE, "look.py"), tmp, out, b.sample || "this is how your captions look"], { cwd: SYS, windowsHide: true }).on("close", r));
        rmSync(tmp, { force: true });
        return send(res, code === 0 ? 200 : 500, { ok: code === 0, url: `/look/${slug}/${ver.v}?t=${Date.now()}` });
      }
      if (parts[3] === "render") {
        if (!ver?.spec) return send(res, 400, { error: "which version?" });
        const had = store.list().some((j) => j.slug === slug && j.v === b.v && j.kind === (b.quality === "final" ? "final render" : "render") && j.status === "waiting");
        return send(res, 200, { ...jobView(renderJob(slug, b.v, b.quality === "final" ? "final" : "preview")), joined: had });
      }
      if (parts[3] === "beats") {                              // the cut editor: order + in/out + removals
        if (!ver?.spec) return send(res, 400, { error: "which version? (view-only renders have no cut to edit)" });
        const r = writeBeats(slug, ver, b.list, b.base);
        if (r.code !== 200) return send(res, r.code, { error: r.error });
        // one thread line per editing session, not one per auto-save
        const lastMsg = worker.readThread(slug).slice(-1)[0];
        if (!(lastMsg?.kind === "cut" && lastMsg.v === ver.v && Date.now() - Date.parse(lastMsg.at) < 15 * 60000))
          worker.postThread(slug, { role: "tal", kind: "cut", v: ver.v, text: `Edited the cut of ${ver.label} by hand (${r.changed.what}; ${r.changed.to} beats)${b.render ? " - re-rendering" : ""}.` });
        const job = b.render ? renderJob(slug, ver.v, "preview") : null;
        return send(res, 200, { ok: true, backup: r.backup, beats: beatsOf(slug, ver), job: job && jobView(job) });
      }
      if (parts[3] === "review") {                             // Send to Frame.io for review / Send to Montana to review
        if (!ver?.spec) return send(res, 400, { error: "which version? (view-only renders cannot be sent from here)" });
        const folder = REVIEW_TARGETS[b.target]; if (!folder) return send(res, 400, { error: "review where?" });
        const live = store.list().find((j) => j.slug === slug && j.v === ver.v && j.kind === "review upload" && ["waiting", "running"].includes(j.status));
        if (live) return send(res, 200, { ...jobView(live), already: true });
        const st = state.versions[`${slug}:${ver.v}`] || {};
        worker.postThread(slug, { role: "tal", kind: "review", v: ver.v, text: `Send ${ver.label} round ${(st.reviewRound || 0) + 1} -> ${folder.split("/").pop()}` });
        return send(res, 200, jobView(store.add({ kind: "review upload", slug, v: ver.v, params: { folder, target: b.target } })));
      }
      if (parts[3] === "notes-check") { const r = await worker.checkNotes(slug); return send(res, r.error ? 502 : 200, r); }
      if (parts[3] === "apply-notes") { const r = worker.applyPending(slug, b.v); return send(res, r.error ? 400 : 200, r); }
      if (parts[3] === "prefs") { if (typeof b.autoApplyNotes === "boolean") worker.setPrefs(slug, { autoApplyNotes: b.autoApplyNotes }); return send(res, 200, { ok: true, prefs: worker.prefs(slug) }); }
      if (parts[3] === "frameio") {
        if (!ver) return send(res, 400, { error: "version?" });
        if (!FRAMEIO_FOLDERS.includes(b.folder)) return send(res, 400, { error: "folder?" });
        const name = String(b.name || `${slug} ${ver.v}`).replace(/[\\/:*?"<>|]+/g, " ").trim().replace(/(\.mp4)?$/i, ".mp4");
        if (!ver.final) renderJob(slug, b.v, "final");          // make the full-quality file first, then upload it
        return send(res, 200, store.public(frameioJob(slug, b.v, b.folder, name)));
      }
      if (parts[3] === "approve") {                            // Approve = full quality -> QA gate -> Frame.io
        if (!ver || !ver.spec) return send(res, 400, { error: "which version? (view-only renders cannot be approved here)" });
        const folder = FRAMEIO_FOLDERS.includes(b.folder) ? b.folder : settings().frameioDefaultFolder;
        const name = String(b.name || `${(ver.title || slug).split("\n")[0]} - ${ver.label}`).replace(/[\\/:*?"<>|]+/g, " ").trim().replace(/(\.mp4)?$/i, ".mp4");
        const live = store.list().find((j) => j.slug === slug && j.v === ver.v && j.kind === "approve" && ["waiting", "running"].includes(j.status));
        if (!live) worker.postThread(slug, { role: "tal", kind: "approve", text: `Approved ${ver.label} -> ${folder.split("/").pop()}`, v: ver.v });
        return send(res, 200, store.public(live || store.add({ kind: "approve", slug, v: ver.v, params: { folder, name } })));
      }
      if (parts[3] === "request") {
        const kinds = ["trial-socialaccords", "trial-talthetraveler", "correction", "cut", "other"];
        if (!kinds.includes(b.kind)) return send(res, 400, { error: "kind?" });
        addRequest({ kind: b.kind, slug, v: b.v || null, note: String(b.note || "").slice(0, 4000) });
        return send(res, 200, { ok: true });
      }
      if (parts[3] === "notes") { writeFileSync(join(PROJ, slug, "STUDIO-NOTES.md"), String(b.text || "")); return send(res, 200, { ok: true }); }
    }
    if (req.method === "POST" && parts[1] === "jobs" && parts[2]) {
      const j = store.get(parts[2]); if (!j) return send(res, 404, { error: "no such job" });
      if (parts[3] === "cancel") return send(res, 200, { ok: store.cancel(j.id) });
      if (parts[3] === "resume") return send(res, 200, { ok: store.resume(j.id) });
      if (parts[3] === "approve-spend") {
        if (j.status !== "needs approval") return send(res, 400, { error: "this job is not waiting for a spend approval" });
        const b = await body(req); return send(res, 200, { ok: worker.approveSpend(j, b.extraUsd) });
      }
    }
    send(res, 404, { error: "unknown route" });
  } catch (e) { send(res, 500, { error: String(e.message || e) }); }
}).listen(PORT, HOST, () => {
  console.log(`TAL STUDIO  ->  http://localhost:${PORT}`);
  setTimeout(() => { try { listProjects(false); } catch {} store.pump(); }, 100);
});
