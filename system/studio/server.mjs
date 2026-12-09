// TAL STUDIO - the local in-house editor. Tal, 2026-11-27: "an in-house editor ... I can change the captions or
// change the title ... drop in footage ... see what's rendering ... tap moves to Frame.io ... tap schedule to trials,
// all in one place."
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
// One render at a time, below-normal priority. No dependencies beyond Node 24.
import http from "node:http";
import { spawn } from "node:child_process";
import { createReadStream, createWriteStream, existsSync, mkdirSync, readFileSync, readdirSync, statSync, statfsSync,
  writeFileSync, copyFileSync, rmSync, renameSync } from "node:fs";
import { join, basename, extname } from "node:path";
import { createHash } from "node:crypto";
import os from "node:os";

const SYS = "C:/Users/taldo/Downloads/videos to edit/system";
const PROJ = join(SYS, "projects");
const HERE = join(SYS, "studio");
const PORT = Number(process.env.STUDIO_PORT || 4400);
const STATE_F = join(HERE, "state.json"), QUEUE_F = join(HERE, "queue.json"), THUMBS = join(HERE, "thumbs");
mkdirSync(THUMBS, { recursive: true });
const readJ = (f, d) => { try { return JSON.parse(readFileSync(f, "utf8")); } catch { return d; } };
// The video list parses ~525 edit specs on every request: 4-26 s while other sessions were rendering, and the page sat
// empty that long (Tal 2026-11-28: "the studio doesn't open"). Specs re-parse only when their file changes. Read-only use.
const SPEC_CACHE = new Map();
const specJ = (f) => { try { const m = statSync(f).mtimeMs, c = SPEC_CACHE.get(f); if (c && c.m === m) return c.j;
  const j = JSON.parse(readFileSync(f, "utf8")); SPEC_CACHE.set(f, { m, j }); return j; } catch { return {}; } };
const writeJ = (f, v) => { writeFileSync(f + ".tmp", JSON.stringify(v, null, 1)); renameSync(f + ".tmp", f); };
let state = readJ(STATE_F, { versions: {}, newProjects: {} });
const saveState = () => writeJ(STATE_F, state);
const queue = () => readJ(QUEUE_F, []);

const FRAMEIO_FOLDERS = ["SHOT IN ISRAEL/FINAL VIDEOS/FOR MONTANA TO REVIEW", "SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS",
  "SHOT IN ISRAEL/FINAL VIDEOS/TO REVIEW"];
// settings the studio may change (anything else in edit.json is Claude's cut and is never touched from here)
const TITLE_KEYS = ["title", "titleSize", "titleY", "titleHold", "titleFont", "titleMode", "titleStyle"];
const CAPTION_KEYS = ["captionStyle", "capFont", "capSize", "capY", "capColor", "karaokeWords", "karaokeCase",
  "karaokeItalic", "karaokeOutline", "captionFix"];
const EDITABLE = new Set([...TITLE_KEYS, ...CAPTION_KEYS]);
const CAPTION_ONLY = new Set([...CAPTION_KEYS, "pops", "holdCaptions", "phraseChars"]);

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
    if (slug.startsWith("_") || !statSync(dir).isDirectory()) continue;
    const isNew = state.newProjects[slug];
    if (!existsSync(join(dir, "edit.json")) && !isNew) continue;
    let vs = [];
    try { vs = versionsOf(slug); } catch { continue; }
    const reviewed = vs.filter((x) => x.review);
    if (!all && !reviewed.length && !isNew) continue;
    const mtime = Math.max(statSync(dir).mtimeMs, ...vs.map((x) => x.review?.mtime || 0));
    out.push({ slug, versions: vs, mtime, isNew: !!isNew && !vs.length, title: String(vs[0]?.title || slug).split("\n")[0] });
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

// ---------------------------------------------------------------- jobs (one at a time)
const jobs = [];
let running = null;
const jobId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
function addJob(job) {
  job.id = jobId(); job.status = "waiting"; job.log = []; job.added = Date.now();
  jobs.push(job); pump(); return job;
}
function run(job, cmd, args, opts = {}) {
  return new Promise((resolve) => {
    job.log.push(`$ ${basename(cmd)} ${args.map((a) => (/\s/.test(a) ? `"${a}"` : a)).join(" ")}`);
    const p = spawn(cmd, args, { cwd: SYS, windowsHide: true, ...opts });
    try { os.setPriority(p.pid, os.constants.priority.PRIORITY_BELOW_NORMAL); } catch {}
    job.pid = p.pid;
    const take = (d) => { for (const l of d.toString().split(/\r?\n/)) if (l.trim()) { job.log.push(l.slice(0, 300)); if (job.log.length > 400) job.log.splice(1, 50); } };
    p.stdout.on("data", take); p.stderr.on("data", take);
    p.on("close", (code) => { job.pid = null; resolve(code); });
    p.on("error", (e) => { job.log.push(String(e)); resolve(1); });
  });
}
async function pump() {
  if (running) return;
  const job = jobs.find((j) => j.status === "waiting");
  if (!job) return;
  running = job; job.status = "running"; job.started = Date.now();
  try { await job.fn(job); job.status = job.status === "running" ? "done" : job.status; }
  catch (e) { job.status = "failed"; job.log.push("FAILED: " + (e.message || e)); }
  job.ended = Date.now(); running = null;
  while (jobs.length > 60) jobs.shift();
  setTimeout(pump, 50);
}
const must = async (job, cmd, args) => { const c = await run(job, cmd, args); if (c !== 0) throw new Error(`${basename(args[0] || cmd)} exited ${c}`); };

// render one version: preview (540 review copy) or final (full size). Rebuilds the cut only when something other
// than captions changed (title, beats); a caption-only change re-captions the kept _RAW in a minute or two.
function buildHash(cfg) {
  const o = {}; for (const k of Object.keys(cfg).sort()) if (!CAPTION_ONLY.has(k) && k !== "_studio") o[k] = cfg[k];
  return createHash("sha1").update(JSON.stringify(o)).digest("hex").slice(0, 12);
}
function renderJob(slug, v, quality) {
  return addJob({ kind: quality === "final" ? "final render" : "render", slug, v, fn: async (job) => {
    const dir = join(PROJ, slug);
    const ver = versionsOf(slug).find((x) => x.v === v);
    if (!ver) throw new Error("no such version");
    if (!ver.spec) throw new Error("made in the other POV chat - leave a Correction and Claude will change it");
    const free = statfsSync("C:/"); const gb = (free.bavail * free.bsize) / 1e9;
    if (gb < 8) throw new Error(`only ${gb.toFixed(1)} GB free - clear space first`);
    const spec = join(dir, ver.spec), cfg = readJ(spec, {});
    if (ver.spec !== "edit.json") copyFileSync(spec, join(dir, "edit.json"));
    const key = `${slug}:${v}`, st = (state.versions[key] ||= {});
    const h = buildHash(cfg);
    try {
      if (!ver.raw || st.buildHash !== h) {
        job.step = "cutting (build-edit)";
        await must(job, "node", ["scripts/build-edit.mjs", slug, "--reuse"]);
        st.buildHash = h; saveState();
      } else job.log.push("cut unchanged - captions only");
      job.step = "captions";
      await must(job, "python", ["scripts/phrase-captions.py", slug, ...(quality === "final" ? [] : ["preview"])]);
      if (existsSync(join(dir, "cues.json"))) copyFileSync(join(dir, "cues.json"), join(dir, `cues-${v}.json`));
      const mid = join(dir, ver.base + (quality === "final" ? "_CAP.mp4" : "_preview.mp4"));
      const out = join(dir, ver.base + (quality === "final" ? "_FINAL.mp4" : "_REVIEW.mp4"));
      job.step = "logo + ending";
      const tmp = out.replace(/\.mp4$/, ".tmp.mp4");
      await must(job, "python", ["scripts/stamp-logo.py", mid, tmp, "--width", "170", "--y", "190"]);
      let final = out;
      try { renameSync(tmp, out); } catch { final = out.replace(/\.mp4$/, `-${Date.now().toString().slice(-7)}.mp4`); renameSync(tmp, final); }
      rmSync(mid, { force: true });
      const kind = quality === "final" ? "_FINAL" : "_REVIEW";              // drop older copies (one review per video)
      for (const x of readdirSync(dir)) if (x.startsWith(ver.base + kind) && x.endsWith(".mp4") && x !== basename(final) && !x.includes(".tmp."))
        try { rmSync(join(dir, x)); } catch {}
      const out2 = final;
      st.lastRender = { quality, at: Date.now() }; saveState();
      job.result = basename(out2);
    } finally {
      const appr = join(dir, "edit-approach.json");          // the project convention: edit.json = the approach cut
      if (ver.spec !== "edit.json" && existsSync(appr)) copyFileSync(appr, join(dir, "edit.json"));
    }
  } });
}
function frameioJob(slug, v, folder, name) {
  return addJob({ kind: "Frame.io upload", slug, v, fn: async (job) => {
    const ver = versionsOf(slug).find((x) => x.v === v);
    if (!ver?.final) throw new Error("no final render yet");
    if (!FRAMEIO_FOLDERS.includes(folder)) throw new Error("folder not allowed");
    const file = join(PROJ, slug, ver.final.file);
    let url = null;
    const code = await run(job, "node", ["scripts/frameio-deliver.mjs", file, "--name", name, "--folder", folder, "--allow-any-folder"]);
    for (const l of job.log) { const m = l.match(/https:\/\/next\.frame\.io\/\S+view\/[0-9a-f-]+/); if (m) url = m[0]; }
    if (code !== 0 || !url) throw new Error("upload did not verify - final kept locally");
    const st = (state.versions[`${slug}:${v}`] ||= {});
    st.frameio = { url, folder, name, at: Date.now() }; saveState();
    rmSync(file, { force: true });                         // nothing kept local once Frame.io has it (verified above)
    job.log.push("verified on Frame.io; local final deleted"); job.result = url;
  } });
}
function prepareJob(slug) {
  return addJob({ kind: "prepare footage", slug, v: "-", fn: async (job) => {
    const src = join(PROJ, slug, "src");
    for (const f of readdirSync(src)) {
      const p = join(src, f);
      if (!f.startsWith("in_")) continue;                    // only what was just dropped in (in_<name>)
      // iPhone HDR / .mov -> SDR H.264 mp4 (the same conversion Claude uses: hable tone-map, BT.709 tv range)
      const trc = await new Promise((res) => { const q = spawn("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "csv=p=0", p]); let o = ""; q.stdout.on("data", (d) => (o += d)); q.on("close", () => res(o.trim())); });
      const tone = ["arib-std-b67", "smpte2084"].includes(trc) ? "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,lut3d=file='C\\:/Users/taldo/Downloads/videos to edit/system/assets-luts/iphone-hlg-hable-to-apple.cube':interp=tetrahedral," : "";   // + the fit that matches Apple's own SDR colours (tools/fit-hdr-lut.py, 2026-11-27)
      const out = join(src, f.replace(/^in_/, "").replace(/\.\w+$/, ".mp4"));
      job.step = `converting ${f}`;
      await must(job, "ffmpeg", ["-v", "error", "-y", "-i", p, "-vf", tone + "scale='if(gt(iw,ih),-2,1080)':'if(gt(iw,ih),1080,-2)':flags=lanczos,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + ".tmp.mp4"]);
      renameSync(out + ".tmp.mp4", out); rmSync(p, { force: true });
    }
    job.step = "transcribing (Groq)";
    for (let tries = 1; ; tries++) {                        // transcribe-local exits 0 even when a clip failed (Groq timeout)
      const mark = job.log.length;
      await must(job, "node", ["scripts/transcribe-local.mjs", `projects/${slug}/src`, "--slug", slug]);
      const failed = +((job.log.slice(mark).join("\n").match(/failed (\d+)/) || [])[1] || 0);
      if (!failed) break;
      if (tries >= 3) throw new Error(`${failed} clip(s) would not transcribe after 3 tries`);
      job.log.push(`${failed} clip(s) failed - retrying in 20 s`); await new Promise((r) => setTimeout(r, 20000));
    }
    const S = readJ(join(PROJ, "_frameio/cache/local-sources.json"), {});
    const ids = Object.entries(S).filter(([, x]) => x && x.slug === slug).map(([k]) => k);
    job.step = "aligning words (WhisperX)";
    if (ids.length) await must(job, "python", ["tools/align-cache.py", ...ids]);
    addRequest({ kind: "cut", slug, note: state.newProjects[slug]?.note || "New footage dropped in the studio - cut it (hook + approach versions)." });
    job.result = `${ids.length} clips ready for Claude to cut`;
  } });
}
function addRequest(r) {
  const q = queue();
  q.push({ id: jobId(), at: new Date().toISOString(), status: "waiting", ...r });
  writeJ(QUEUE_F, q);
}

// ---------------------------------------------------------------- http
const send = (res, code, body, type = "application/json") => {
  res.writeHead(code, { "Content-Type": type, "Cache-Control": "no-store" });
  res.end(typeof body === "string" || Buffer.isBuffer(body) ? body : JSON.stringify(body));
};
const body = (req) => new Promise((r) => { let b = ""; req.on("data", (d) => (b += d)); req.on("end", () => { try { r(JSON.parse(b || "{}")); } catch { r({}); } }); });
const okSlug = (s) => /^[\w.-]+$/.test(s || "") && existsSync(join(PROJ, s));
function serveFile(req, res, p, type) {
  if (!existsSync(p)) return send(res, 404, "not found", "text/plain");
  const size = statSync(p).size, range = req.headers.range;
  if (range) {
    const [a, b] = range.replace("bytes=", "").split("-");
    const start = +a, end = b ? +b : Math.min(start + 4e6, size - 1);
    res.writeHead(206, { "Content-Type": type, "Accept-Ranges": "bytes", "Content-Range": `bytes ${start}-${end}/${size}`, "Content-Length": end - start + 1 });
    return createReadStream(p, { start, end }).pipe(res);
  }
  res.writeHead(200, { "Content-Type": type, "Content-Length": size, "Accept-Ranges": "bytes" });
  createReadStream(p).pipe(res);
}

http.createServer(async (req, res) => {
  try {
    const u = new URL(req.url, "http://x"), parts = u.pathname.split("/").filter(Boolean).map(decodeURIComponent);
    if (req.method === "GET" && (u.pathname === "/" || u.pathname === "/index.html"))
      return send(res, 200, readFileSync(join(HERE, "public/index.html")), "text/html; charset=utf-8");
    if (parts[0] === "media" && okSlug(parts[1]) && /^[\w.-]+\.mp4$/.test(parts[2] || ""))
      return serveFile(req, res, join(PROJ, parts[1], parts[2]), "video/mp4");
    if (parts[0] === "thumb" && okSlug(parts[1])) {
      const t = join(THUMBS, parts[1] + ".jpg");
      if (!existsSync(t)) {
        const v = versionsOf(parts[1]).find((x) => x.review);
        if (v) await new Promise((r) => spawn("ffmpeg", ["-v", "error", "-y", "-ss", "4", "-i", join(PROJ, parts[1], v.review.file), "-frames:v", "1", "-vf", "scale=200:-2", t]).on("close", r));
      }
      return existsSync(t) ? serveFile(req, res, t, "image/jpeg") : send(res, 404, "", "text/plain");
    }
    if (parts[0] === "look" && okSlug(parts[1])) return serveFile(req, res, join(THUMBS, `look_${parts[1]}_${parts[2]}.jpg`), "image/jpeg");
    if (parts[0] !== "api") return send(res, 404, "not found", "text/plain");

    // GET
    if (req.method === "GET" && parts[1] === "projects") return send(res, 200, listProjects(u.searchParams.get("all") === "1"));
    if (req.method === "GET" && parts[1] === "status") {
      const f = statfsSync("C:/");
      return send(res, 200, { freeGB: +((f.bavail * f.bsize) / 1e9).toFixed(1), running: running && { id: running.id, slug: running.slug, v: running.v, kind: running.kind, step: running.step },
        waiting: jobs.filter((j) => j.status === "waiting").length, requests: queue().filter((r) => r.status === "waiting").length, folders: FRAMEIO_FOLDERS });
    }
    if (req.method === "GET" && parts[1] === "jobs") return send(res, 200, jobs.slice().reverse().map(({ fn, ...j }) => ({ ...j, log: j.log.slice(-40) })));
    if (req.method === "GET" && parts[1] === "queue") return send(res, 200, queue().slice().reverse());
    if (req.method === "GET" && parts[1] === "project" && okSlug(parts[2])) {
      const slug = parts[2], vs = versionsOf(slug);
      const specs = Object.fromEntries(vs.map((x) => { const c = x.spec ? readJ(join(PROJ, slug, x.spec), {}) : {}; return [x.v, Object.fromEntries([...EDITABLE].map((k) => [k, c[k]]))]; }));
      return send(res, 200, { slug, versions: vs, specs, cues: Object.fromEntries(vs.map((x) => [x.v, cuesOf(slug, x.v)])),
        notes: existsSync(join(PROJ, slug, "STUDIO-NOTES.md")) ? readFileSync(join(PROJ, slug, "STUDIO-NOTES.md"), "utf8") : "",
        requests: queue().filter((r) => r.slug === slug).reverse(), folders: FRAMEIO_FOLDERS });
    }

    // POST
    if (req.method === "POST" && parts[1] === "drop") {             // raw file body; ?slug=&name=
      const slug = (u.searchParams.get("slug") || "").toLowerCase().replace(/[^a-z0-9-]+/g, "-").replace(/^-|-$/g, "");
      const name = basename(u.searchParams.get("name") || "").replace(/[^\w.-]+/g, "_");
      if (!slug || !name || !/\.(mov|mp4|m4v|mkv|avi)$/i.test(name)) return send(res, 400, { error: "need a project name and a video file" });
      const dir = join(PROJ, slug, "src"); mkdirSync(dir, { recursive: true });
      const dst = join(dir, "in_" + name);
      await new Promise((r, j) => { const w = createWriteStream(dst); req.pipe(w); w.on("finish", r); w.on("error", j); });
      state.newProjects[slug] ||= { at: Date.now(), note: u.searchParams.get("note") || "" }; saveState();
      return send(res, 200, { ok: true, slug, file: name, mb: +(statSync(dst).size / 1e6).toFixed(1) });
    }
    if (req.method === "POST" && parts[1] === "prepare" && okSlug(parts[2])) return send(res, 200, prepareJob(parts[2]));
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
        const code = await new Promise((r) => spawn("python", [join(HERE, "look.py"), tmp, out, b.sample || "this is how your captions look"], { cwd: SYS }).on("close", r));
        rmSync(tmp, { force: true });
        return send(res, code === 0 ? 200 : 500, { ok: code === 0, url: `/look/${slug}/${ver.v}?t=${Date.now()}` });
      }
      if (parts[3] === "render") return send(res, 200, renderJob(slug, b.v, b.quality === "final" ? "final" : "preview"));
      if (parts[3] === "frameio") {
        if (!ver) return send(res, 400, { error: "version?" });
        const name = String(b.name || `${slug} ${ver.v}`).replace(/[\\/:*?"<>|]+/g, " ").trim().replace(/(\.mp4)?$/i, ".mp4");
        if (!ver.final) renderJob(slug, b.v, "final");          // make the full-quality file first, then upload it
        return send(res, 200, frameioJob(slug, b.v, b.folder, name));
      }
      if (parts[3] === "request") {
        const kinds = ["trial-socialaccords", "trial-talthetraveler", "correction", "cut", "other"];
        if (!kinds.includes(b.kind)) return send(res, 400, { error: "kind?" });
        addRequest({ kind: b.kind, slug, v: b.v || null, note: String(b.note || "").slice(0, 4000) });
        return send(res, 200, { ok: true });
      }
      if (parts[3] === "notes") { writeFileSync(join(PROJ, slug, "STUDIO-NOTES.md"), String(b.text || "")); return send(res, 200, { ok: true }); }
    }
    if (req.method === "POST" && parts[1] === "jobs" && parts[3] === "cancel") {
      const j = jobs.find((x) => x.id === parts[2]);
      if (j && j.status === "waiting") j.status = "cancelled";
      return send(res, 200, { ok: !!j });
    }
    send(res, 404, { error: "unknown route" });
  } catch (e) { send(res, 500, { error: String(e.message || e) }); }
}).listen(PORT, "127.0.0.1", () => { console.log(`TAL STUDIO  ->  http://localhost:${PORT}`); setTimeout(() => { try { listProjects(false); } catch {} }, 100); });
