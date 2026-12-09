// intake.mjs - FOOTAGE FROM ANY SOURCE for Tal Studio's New-video page (2026-12-09i).
// Tal, 9 Dec: "Make sure I can submit footage directly, paste iCloud or Google Drive links, or simply tell you which
// Frame.io folder to use."
//
// One "Footage" box takes any of:
//   1. dropped files / folders                 -> /api/drop (server.mjs, unchanged) -> projects/<slug>/src/in_<name>
//   2. a Frame.io link or a typed folder path   -> proxies referenced IN PLACE (projects/_frameio/cache/proxies/<id>.mp4):
//      studio/frameio-intake.mjs list (cursor-paged, a few seconds) -> if every proxy is already cached, nothing else
//      runs; otherwise scripts/frameio-discover.mjs "<path>" --fetch (180p/360p proxies only), then frameio-intake fetch
//      for anything discover missed. Originals come later with scripts/fetch-hq.mjs, only for the spans an edit uses.
//   3. a Google Drive file or folder link       -> rclone (Tal's own login, system/bin/rclone) pulls the VIDEO files only,
//      ONE AT A TIME, into projects/<slug>/src/in_<name>; resumable per file (intake/state.json); Drive's "quota
//      exceeded" is reported in the thread in plain words (memory: drive-download-quota).
//   4. an iCloud link                           -> a PUBLIC shared album (icloud.com/sharedalbum/#TOKEN) is read through
//      Apple's public sharedstreams JSON (webstream + webasseturls) and its videos pulled the same way. UNTESTED against a
//      real album (none in the notes): written to the documented JSON shape. A private iCloud Photos / iCloud Drive link
//      needs Tal's Apple login, so the job stops at once with a clear thread message - it never hangs.
//   5. "Use what's on Frame.io"                 -> a picker over the cached Frame.io tree (recent NEEDS TO BE EDITED folders).
// Every source then ends the same way: prepare footage (downloads only) -> tools/footage-index.py -> the worker goes on.
// The source is recorded in brief.json (server.mjs) and the result in projects/<slug>/footage.json + intake/state.json.
//
// Security: only https links on frame.io, drive.google.com / docs.google.com and icloud.com / share.icloud.com are
// accepted; downloads land only in this project's folder (or the shared Frame.io proxy cache), named by us (never by the
// remote), video extensions only; nothing downloaded is executed (ffprobe/ffmpeg read it). No token, cookie or signed URL
// is ever written to a log or the thread: rclone keeps Tal's Drive token in its own config, Frame.io's lives in the SPA
// login file, and iCloud asset URLs are used and dropped.
import { spawn } from "node:child_process";
import { realpathSync, createWriteStream, existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmSync, statSync, writeFileSync } from "node:fs";
import { basename, extname, join } from "node:path";
import { pipeline } from "node:stream/promises";
import { Readable, Transform } from "node:stream";
import os from "node:os";

const SYS = "C:/Users/taldo/Downloads/videos to edit/system";
const PROJ = join(SYS, "projects");
const FIO = join(PROJ, "_frameio/cache"), PROXIES = join(FIO, "proxies");
const RCLONE = join(SYS, "bin/rclone/rclone.exe"), RCLONE_CONF = join(SYS, "bin/rclone/rclone.conf");
const VIDEO_EXT = /\.(mov|mp4|m4v|mkv|avi|mts)$/i;
const UUID = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/gi;
const readJ = (f, d) => { try { return JSON.parse(readFileSync(f, "utf8")); } catch { return d; } };
const writeJ = (f, v) => { writeFileSync(f + ".tmp", JSON.stringify(v, null, 1)); renameSync(f + ".tmp", f); };
const mask = (s) => (s && s.length > 8 ? s.slice(0, 5) + "…" : s);           // tokens / ids shown in the UI, never whole
const segJoin = (segs) => segs.map((s) => String(s).trim().replace(/\//g, "\\/")).join("/");
const splitPath = (s) => String(s).split(/\s*(?<!\\)\/\s*|\s+›\s+|\s+>\s+/).map((x) => x.replace(/\\\//g, "/").trim()).filter(Boolean);
const norm = (x) => String(x).replace(/\s+/g, " ").trim().toLowerCase();

// ------------------------------------------------------------------ 1. what did Tal paste?
export const ICLOUD_PRIVATE_MSG = "That iCloud link is private: it opens your own iCloud Photos / iCloud Drive and needs your Apple login, which the Studio never has. Three ways that work: (1) open it in the Claude Chrome tab group and ask Claude to pull the clips; (2) in Photos, put them in a Shared Album with \"Public Website\" on and paste that link (icloud.com/sharedalbum/#...); or (3) upload them to Frame.io and type or pick that folder here.";
export function classify(raw, projects = ["SOCIAL ACCORDS", "TAL STUDIOS", "THE SIDE QUESTER"]) {
  const s = String(raw || "").trim();
  if (!s) return { kind: "none" };
  if (s.length > 2000) return { kind: "bad", message: "That is too long to be a link or a folder path." };
  const looksUrl = /^[a-z][a-z0-9+.-]*:\/\//i.test(s) || /^(www\.)?[a-z0-9-]+(\.[a-z0-9-]+)+\/\S*/i.test(s) && !/\s/.test(s);
  if (looksUrl) {
    let u; try { u = new URL(/^[a-z][a-z0-9+.-]*:\/\//i.test(s) ? s : "https://" + s); } catch { return { kind: "bad", message: "That link could not be read." }; }
    if (u.protocol !== "https:") return { kind: "bad", message: "Only https links are accepted." };
    if (u.username || u.password || u.port) return { kind: "bad", message: "That link has a login or a port in it - paste the plain share link." };
    const h = u.hostname.toLowerCase(), is = (d) => h === d || h.endsWith("." + d);
    if (is("frame.io")) {
      const ids = [...u.pathname.matchAll(UUID)].map((m) => m[0].toLowerCase());
      const projectOnly = /\/project\/[0-9a-f-]{36}\/?$/i.test(u.pathname);
      if (!ids.length || projectOnly) return { kind: "bad", message: "That Frame.io link is a whole project. Open the folder you mean and paste its link, or type the folder path." };
      if (/\/(reviews?|presentations?|share)\//i.test(u.pathname)) return { kind: "bad", message: "That is a Frame.io share/review link. Paste the folder link from the address bar (next.frame.io/project/…), or type the folder path." };
      const id = ids[ids.length - 1];
      return { kind: "frameio-link", id, hint: /\/view\//.test(u.pathname) ? "file" : "folder", input: `https://${h}${u.pathname}`, label: `Frame.io ${/\/view\//.test(u.pathname) ? "clip (its whole folder is used)" : "folder"} link` };
    }
    if (is("drive.google.com") || is("docs.google.com")) {
      const m = u.pathname.match(/\/(?:file\/d|folders|d|document\/d|presentation\/d|spreadsheets\/d)\/([A-Za-z0-9_-]{10,})/);
      const id = m?.[1] || (u.searchParams.get("id") || "").match(/^[A-Za-z0-9_-]{10,}$/)?.[0];
      if (!id) return { kind: "bad", message: "That Google Drive link has no file or folder id in it. Use Share → Copy link." };
      if (/\/(document|presentation|spreadsheets)\/d\//.test(u.pathname)) return { kind: "bad", message: "That is a Google Doc/Sheet/Slides link, not a video or a folder." };
      const driveKind = /\/folders\//.test(u.pathname) ? "folder" : /\/(file\/)?d\//.test(u.pathname) ? "file" : "unknown";
      const input = driveKind === "folder" ? `https://drive.google.com/drive/folders/${id}` : `https://drive.google.com/file/d/${id}/view`;
      return { kind: "drive", id, driveKind, input, label: `Google Drive ${driveKind === "unknown" ? "link" : driveKind}` };
    }
    if (is("icloud.com")) {
      if (/\/sharedalbum\//i.test(u.pathname)) {
        const token = (u.hash || "").replace(/^#/, "").split(/[;&?/]/)[0];
        if (!/^[A-Za-z0-9]{10,40}$/.test(token)) return { kind: "bad", message: "That iCloud shared-album link has no album code after the # - copy the link again from Photos." };
        return { kind: "icloud-album", token, input: `https://www.icloud.com/sharedalbum/#${token}`, label: "iCloud public shared album" };
      }
      return { kind: "icloud-private", input: `https://${h}${u.pathname}`, label: "private iCloud link", message: ICLOUD_PRIVATE_MSG };
    }
    return { kind: "bad", message: "Only Frame.io, Google Drive and iCloud links are accepted here. (A reference video link goes in the Reference box.)" };
  }
  // not a URL: a Frame.io folder path. A Windows path is refused (drop the files instead).
  if (/^[a-z]:[\\/]|^\\\\|[<>|"*?]/i.test(s)) return { kind: "bad", message: "That looks like a path on the laptop. Drop the clips in the box instead." };
  if (/^[a-z][a-z0-9+.-]*:\S/i.test(s)) return { kind: "bad", message: "Only Frame.io, Google Drive and iCloud links are accepted here." };
  let segs = splitPath(s);
  if (segs.length && projects.some((p) => norm(p) === norm(segs[0])) && segs.length > 1) segs = segs.slice(1);   // "SOCIAL ACCORDS/…" -> from the project root
  if (!segs.length || segs.some((x) => x.length > 200)) return { kind: "bad", message: "Type a Frame.io folder path like SHOT IN ISRAEL/NEEDS TO BE EDITED/…" };
  return { kind: "frameio-path", segments: segs, input: segJoin(segs), label: "Frame.io folder" };
}

// ------------------------------------------------------------------ 2. the cached Frame.io folder tree (autocomplete + picker)
const TREE_F = join(PROJ, "_metricool-upload/tracker/frameio-tree.json"), INV_F = join(FIO, "inventory.json"), IDX_DIR = join(FIO, "index");
let TREE = null;
const mt = (f) => { try { return statSync(f).mtimeMs; } catch { return 0; } };
export function frameioFolders() {
  const key = `${mt(TREE_F)}|${mt(INV_F)}|${mt(IDX_DIR)}`;
  if (TREE?.key === key) return TREE.value;
  const F = new Map();     // key = segments joined with "/" (inner "/" escaped) -> {segs, project, n (direct files), t (latest)}
  const touch = (project, segs, created) => {
    for (let i = 1; i <= segs.length; i++) {
      const k = segJoin(segs.slice(0, i)); let e = F.get(k);
      if (!e) F.set(k, (e = { p: k, segs: segs.slice(0, i), project, n: 0, total: 0, t: "" }));
      e.total++; if (i === segs.length) e.n++;
      if (created && created > e.t) e.t = created;
    }
  };
  const tree = readJ(TREE_F, []);                               // " / " separators, so "SHALOM/SALAM" stays one folder
  const seen = new Set();
  for (const f of Array.isArray(tree) ? tree : []) {
    const parts = String(f.path || "").split(" / ").map((x) => x.trim()).filter(Boolean);
    if (parts.length < 2) continue;
    touch(parts[0], parts.slice(1), f.created || "");
    seen.add(norm(parts.join("/")));
  }
  const treeProjects = new Set((Array.isArray(tree) ? tree : []).map((f) => norm(String(f.path || "").split(" / ")[0])));
  const inv = readJ(INV_F, { files: [] });                       // older and "/"-separated: only what the tree does not cover
  for (const f of inv.files || []) {
    const p = String(f.path || ""); if (seen.has(norm(p))) continue;
    const parts = p.split("/").map((x) => x.trim()).filter(Boolean);
    if (parts.length < 2) continue;
    if (treeProjects.has(norm(parts[0])) && [...seen].some((x) => norm(p).startsWith(x + "/"))) continue;
    touch(parts[0], parts.slice(1), "");
  }
  // which folders already have every proxy on this laptop (frameio-discover / frameio-intake index files)
  const cached = new Map();
  for (const fn of (() => { try { return readdirSync(IDX_DIR).filter((x) => x.endsWith(".json")); } catch { return []; } })()) {
    const j = readJ(join(IDX_DIR, fn), null); if (!j?.target || !Array.isArray(j.files)) continue;
    const k = norm(segJoin(j.target.slice(1)));
    const have = j.files.filter((x) => existsSync(join(PROXIES, x.id + ".mp4"))).length;
    const prev = cached.get(k); if (!prev || have > prev.have) cached.set(k, { have, of: j.files.length });
  }
  const list = [...F.values()].map((e) => ({ p: e.p, segs: e.segs, project: e.project, n: e.n, total: e.total, t: e.t, cached: cached.get(norm(e.p)) || null }))
    .sort((a, b) => a.p.localeCompare(b.p));
  const recent = list.filter((e) => /(^|\/)NEEDS TO BE EDITED\//i.test(e.p) && e.n > 0)
    .sort((a, b) => (b.t || "").localeCompare(a.t || "") || b.n - a.n).slice(0, 20);
  const value = { at: new Date(Math.max(mt(TREE_F), mt(INV_F))).toISOString(), folders: list, recent };
  TREE = { key, value };
  return value;
}
export function describe(src) {           // a short line for the UI, no network
  if (src.kind !== "frameio-path") return null;
  const { folders } = frameioFolders();
  const want = norm(src.input);
  // exact path, else a UNIQUE folder whose path ends with what was typed ("CHRITSTIANS/NAS DAILY" -> the full path)
  let hit = folders.find((f) => norm(f.p) === want);
  if (!hit) { const ends = folders.filter((f) => norm(f.p).endsWith("/" + want)); if (ends.length === 1) hit = ends[0]; }
  return hit ? { path: hit.p, segs: hit.segs, project: hit.project, files: hit.total, latest: hit.t, cached: hit.cached } : null;
}

// ------------------------------------------------------------------ 3. the worker side
export function initIntake({ store, postThread, recordCost }) {
  const P = (slug, ...f) => join(PROJ, slug, ...f);
  const stF = (slug) => P(slug, "intake", "state.json");
  const state = (slug) => readJ(stF(slug), {});
  const saveSt = (slug, s) => { mkdirSync(P(slug, "intake"), { recursive: true }); writeJ(stF(slug), s); };
  const killTree = (pid) => { if (pid) try { spawn("taskkill", ["/PID", String(pid), "/T", "/F"], { windowsHide: true }); } catch {} };
  const prog = (job, ctx, pct, text) => { job.subProgress = pct == null ? null : Math.max(0, Math.min(100, Math.round(pct))); job.step = text + (pct == null ? "" : ` - ${job.subProgress}%`); ctx.save(); };
  const safeName = (n) => basename(String(n)).normalize("NFKC").replace(/[^\w.-]+/g, "_").replace(/^[._]+/, "").slice(-120) || "clip";
  const cancelled = (job) => { if (job._cancel) throw new Error("cancelled"); };

  // run a child, line by line (\r counts as a line end: discover and rclone redraw progress with \r)
  function runLines(job, ctx, cmd, args, onLine, { timeoutMin = 0, quiet = () => false } = {}) {
    return new Promise((resolve) => {
      const p = spawn(cmd, args, { cwd: SYS, windowsHide: true, env: { ...process.env, PYTHONUTF8: "1" } });
      try { os.setPriority(p.pid, os.constants.priority.PRIORITY_BELOW_NORMAL); } catch {}
      job._kill = () => killTree(p.pid);
      let out = "", buf = "";
      const t = timeoutMin ? setTimeout(() => { ctx.log(`timed out after ${timeoutMin} min`); killTree(p.pid); }, timeoutMin * 60000) : null;
      const take = (d) => {
        const s = d.toString(); out += s; if (out.length > 400000) out = out.slice(-200000);
        buf += s; const parts = buf.split(/\r\n|\r|\n/); buf = parts.pop();
        for (const l of parts) { if (!l.trim()) continue; try { onLine?.(l); } catch {} if (!quiet(l)) ctx.log(l.slice(0, 300)); }
      };
      p.stdout.on("data", take); p.stderr.on("data", take);
      p.on("close", (code) => { if (t) clearTimeout(t); if (buf.trim()) { try { onLine?.(buf); } catch {} } job._kill = null; resolve({ code: job._cancel ? 1 : code, out }); });
      p.on("error", (e) => { if (t) clearTimeout(t); resolve({ code: 1, out: String(e) }); });
    });
  }
  const lastJson = (out) => { for (const l of String(out).trim().split(/\r?\n/).reverse()) { try { return JSON.parse(l); } catch {} } return null; };

  // ---------------- Frame.io
  async function frameio(job, ctx, slug, src, st) {
    let segs = src.segments;
    if (src.kind === "frameio-link") {
      if (!st.resolved || st.resolved.id !== src.id) {
        prog(job, ctx, 2, "footage: Frame.io - opening the link");
        const r = await runLines(job, ctx, "node", ["studio/frameio-intake.mjs", "resolve", src.id], null, { timeoutMin: 3 });
        const j = lastJson(r.out); cancelled(job);
        if (!j || j.error || !j.segments?.length) throw new Error(`Frame.io: ${j?.error || "could not open that link"}`);
        st.resolved = { id: src.id, segments: j.segments, kind: j.kind, fileName: j.fileName }; saveSt(slug, st);
        if (j.kind === "file") postThread(slug, { role: "studio", text: `That Frame.io link is one clip (${j.fileName}). The editor gets its whole folder, ${j.segments.join(" / ")}, because the story usually spans the clips around it.`, jobId: job.id });
      }
      segs = st.resolved.segments;
    }
    const path = segJoin(segs);
    prog(job, ctx, 5, `footage: Frame.io - listing ${segs[segs.length - 1]}`);
    const r = await runLines(job, ctx, "node", ["studio/frameio-intake.mjs", "list", path], null, { timeoutMin: 5, quiet: () => true });
    const L = lastJson(r.out); cancelled(job);
    if (!L || L.error) throw new Error(`Frame.io: ${L?.error || "the folder could not be listed (exit " + r.code + ")"}`);
    if (!L.files.length) throw new Error(`Frame.io: the folder ${L.trail.join(" / ")} is empty`);
    const master = new Set((readJ(join(FIO, "discover-index.json"), { files: [] }).files || []).map((x) => x.id));
    const have = (f) => existsSync(join(PROXIES, f.id + ".mp4")) && statSync(join(PROXIES, f.id + ".mp4")).size > 0;
    const missing = () => L.files.filter((f) => !have(f) || !master.has(f.id));
    let note = "";
    const need = missing().length;
    if (need) {
      // discover --fetch: proxies only (its signed links stay in the cache files and are never logged here)
      const N = L.files.length;
      prog(job, ctx, 10, `footage: Frame.io - fetching proxies 0/${N}`);
      const d = await runLines(job, ctx, "node", ["scripts/frameio-discover.mjs", segJoin(L.trail.slice(1)), "--fetch"], (l) => {
        const m = l.match(/^\s*(\d+)\/(\d+)\s+\d+MB/); if (m) prog(job, ctx, 10 + 80 * (+m[1] / Math.max(1, +m[2])), `footage: Frame.io - fetching proxies ${m[1]}/${m[2]}`);
      }, { timeoutMin: 120, quiet: (l) => /^\s*\d+\/\d+\s+\d+MB/.test(l) || /https?:\/\//.test(l) });
      cancelled(job);
      if (d.code !== 0) ctx.log(`frameio-discover exited ${d.code} - filling the gaps with frameio-intake fetch`);
      for (const id of (readJ(join(FIO, "discover-index.json"), { files: [] }).files || []).map((x) => x.id)) master.add(id);
      const left = missing();
      if (left.length) {
        // discover pages with `page:` (ignored by the V4 API) and can list a big folder short; fetch what it missed
        mkdirSync(P(slug, "intake"), { recursive: true });
        const lf = P(slug, "intake", "frameio-missing.json"); writeJ(lf, { trail: L.trail, files: left });
        const f = await runLines(job, ctx, "node", ["studio/frameio-intake.mjs", "fetch", lf], (l) => {
          const m = l.match(/^fetch (\d+)\/(\d+)/); if (m) prog(job, ctx, 90 + 8 * (+m[1] / Math.max(1, +m[2])), `footage: Frame.io - fetching the last ${m[2]} proxies ${m[1]}/${m[2]}`);
        }, { timeoutMin: 60, quiet: (l) => /^fetch \d+\/\d+/.test(l) });
        cancelled(job);
        for (const id of (readJ(join(FIO, "discover-index.json"), { files: [] }).files || []).map((x) => x.id)) master.add(id);
        note = ` (${left.length} were missing after discover${f.code ? `, fetch exit ${f.code}` : ""})`;
      }
    }
    const ok = L.files.filter(have), lack = L.files.filter((f) => !have(f));
    const clips = ok.map((f) => ({ id: f.id, name: f.name, bucket: f.bucket, size_mb: f.size_mb, media_type: f.media_type, proxy: `projects/_frameio/cache/proxies/${f.id}.mp4` }));
    mkdirSync(P(slug, "intake"), { recursive: true });
    writeJ(P(slug, "intake", "frameio-list.json"), { target: L.trail, files: clips.map((c) => ({ id: c.id, name: c.name })) });     // footage-index --list
    writeJ(P(slug, "footage.json"), { source: { kind: "frameio", trail: L.trail, folderId: L.folderId, path: segJoin(L.trail.slice(1)) }, at: new Date().toISOString(),
      proxiesDir: "projects/_frameio/cache/proxies", note: "640x360 Frame.io proxies referenced in place (nothing copied). Clip ids are Frame.io file ids; originals come later with scripts/fetch-hq.mjs <slug>, only for the spans the edit uses.",
      clips, missing: lack.map((f) => ({ id: f.id, name: f.name, why: "Frame.io has no proxy for it yet (still processing, or not a video)" })) });
    st.frameio = { trail: L.trail, clips: clips.length, missing: lack.length }; saveSt(slug, st);
    prog(job, ctx, 100, "footage: Frame.io - proxies ready");
    const where = L.trail.slice(1).join(" / ");
    if (lack.length) postThread(slug, { role: "studio", text: `${lack.length} file(s) in ${where} have no proxy on Frame.io yet, so the editor will not see them: ${lack.slice(0, 6).map((f) => f.name).join(", ")}${lack.length > 6 ? "…" : ""}.`, jobId: job.id });
    return need ? `${clips.length} Frame.io proxies from ${where} (${need} fetched now${note})` : `${clips.length} Frame.io proxies from ${where}, all already cached - nothing downloaded`;
  }

  // ---------------- Google Drive (rclone, Tal's own login)
  const rcBase = () => ["--config", RCLONE_CONF];
  const rcQuiet = (l) => /shared Google Drive client_id|rclone\.org\/drive\/#making/i.test(l);
  // Two different Google refusals (measured 2026-12-09 on the first test: the second one, not the first):
  //   QUOTA = THIS FILE's download quota (too many downloads of it in 24 h) - nothing to do but wait or re-host it.
  //   RATE  = requests per MINUTE for the Google app rclone signs in with. This laptop's rclone uses rclone's SHARED
  //           client_id (all rclone users worldwide, and being retired in 2026), so it trips often. It clears in a
  //           minute or two: wait and retry by itself; a client_id of Tal's own would end it (rclone.org/drive).
  const QUOTA = /downloadQuotaExceeded|too many users have viewed or downloaded|download quota/i;
  const RATE = /rateLimitExceeded|RATE_LIMIT_EXCEEDED|userRateLimitExceeded|Queries per minute|Requests per minute/i;
  const RATE_MSG = "Google Drive is rate-limiting the Google app that rclone signs in with (rclone's shared one, used by everyone, which Google is retiring in 2026) - not your file. The Studio waited and retried; press Resume in a few minutes. For good: make your own Google client id for rclone (rclone.org/drive/#making-your-own-client-id).";
  async function rcRun(job, ctx, args, onLine, opts, label) {
    const waits = [30, 60, 120, 240];
    for (let t = 0; ; t++) {
      const r = await runLines(job, ctx, RCLONE, args, onLine, opts);
      cancelled(job);
      if (r.code === 0 || QUOTA.test(r.out) || !RATE.test(r.out) || t >= waits.length) return r;
      ctx.log(`Google Drive rate limit (requests per minute) - waiting ${waits[t]} s, then retrying`);
      for (let s = waits[t]; s > 0; s--) { if (job._cancel) throw new Error("cancelled"); job.step = `${label} - Google is rate-limiting, retrying in ${s} s`; if (s % 5 === 0) ctx.save(); await new Promise((r2) => setTimeout(r2, 1000)); }
    }
  }
  async function drive(job, ctx, slug, src, st) {
    if (!existsSync(RCLONE) || !existsSync(RCLONE_CONF)) throw new Error("Google Drive: rclone is not set up on this laptop (system/bin/rclone)");
    st.drive ||= { done: {} };
    let items = st.drive.items;
    if (!items) {
      prog(job, ctx, 2, "footage: Google Drive - reading the link");
      let listed = null;
      if (src.driveKind !== "file") {
        const r = await rcRun(job, ctx, ["lsjson", "gdrive:", ...rcBase(), "--drive-root-folder-id", src.id, "-R", "--max-depth", "3", "--files-only"], null, { timeoutMin: 5, quiet: () => true }, "footage: Google Drive - reading the link");
        if (r.code === 0) { try { listed = JSON.parse(r.out.slice(r.out.indexOf("["), r.out.lastIndexOf("]") + 1)); } catch {} }
        else if (src.driveKind === "folder") throw new Error("Google Drive: " + driveWhy(r.out, "the folder"));
      }
      if (listed && listed.length) {
        const vids = listed.filter((x) => !x.IsDir && (VIDEO_EXT.test(x.Name) || /^video\//.test(x.MimeType || "")));
        if (!vids.length) throw new Error(`Google Drive: the folder has ${listed.length} file(s) but no videos`);
        items = vids.map((x) => ({ id: x.ID, name: x.Path || x.Name, size: x.Size || 0 }));
        const skipped = listed.length - vids.length;
        if (skipped) postThread(slug, { role: "studio", text: `Google Drive folder: ${vids.length} video(s) to pull, ${skipped} other file(s) (photos, documents) left alone.`, jobId: job.id });
      } else {
        // a single file: --dry-run names it without downloading ("NOTICE: <name>: Skipped copy as --dry-run is set (size 3.477Mi)")
        const r = await rcRun(job, ctx, ["backend", "copyid", "gdrive:", src.id, P(slug, "intake", "probe") + "/", ...rcBase(), "--dry-run", "-v"], null, { timeoutMin: 3, quiet: rcQuiet }, "footage: Google Drive - reading the link");
        const m = r.out.match(/NOTICE: (.+?): Skipped copy as --dry-run is set \(size ([\d.]+)(\w*)\)/);
        if (!m) throw new Error("Google Drive: " + driveWhy(r.out, "the file"));
        const mult = { "": 1, Ki: 1024, Mi: 1048576, Gi: 1073741824 }[m[3]] ?? 1;
        if (!VIDEO_EXT.test(m[1])) throw new Error(`Google Drive: "${m[1]}" is not a video file`);
        items = [{ id: src.id, name: m[1], size: Math.round(+m[2] * mult) }];
      }
      st.drive.items = items; saveSt(slug, st);
    }
    const total = items.reduce((a, x) => a + (x.size || 0), 0) || 1;
    mkdirSync(P(slug, "src"), { recursive: true });
    let doneBytes = items.filter((x) => st.drive.done[x.id]).reduce((a, x) => a + (x.size || 0), 0);
    for (const [i, it] of items.entries()) {
      if (st.drive.done[it.id]) continue;
      cancelled(job);
      const label = `footage: Google Drive ${i + 1}/${items.length} ${basename(it.name)}`;
      prog(job, ctx, (doneBytes / total) * 100, label);
      const dl = P(slug, "intake", "dl", it.id.replace(/[^\w-]/g, ""));
      rmSync(dl, { recursive: true, force: true }); mkdirSync(dl, { recursive: true });     // a half file is restarted (Drive has no resume)
      const t0 = Date.now();
      const r = await rcRun(job, ctx, ["backend", "copyid", "gdrive:", it.id, dl + "/", ...rcBase(), "--stats", "1s", "--stats-one-line", "-v", "--retries", "2", "--low-level-retries", "5"], (l) => {
        const m = l.match(/,\s*(\d{1,3})%/); if (m) prog(job, ctx, ((doneBytes + (it.size || 0) * (+m[1] / 100)) / total) * 100, label);
      }, { timeoutMin: 180, quiet: (l) => rcQuiet(l) || /Transferred:|ETA/.test(l) }, label);
      const got = readdirSync(dl).filter((f) => !f.startsWith("."));
      if (r.code !== 0 || got.length !== 1) {
        rmSync(dl, { recursive: true, force: true });
        const n = Object.keys(st.drive.done).length;
        if (QUOTA.test(r.out)) {
          const msg = `Google Drive refused "${basename(it.name)}": its download quota is used up (Google allows only so many downloads of a file per day). ${n} of ${items.length} clip(s) are in so far and are kept. Press Resume later (Google resets it within 24 hours), or ask the owner to upload the clips to Frame.io.`;
          postThread(slug, { role: "studio", text: msg, jobId: job.id });
          throw new Error("Google Drive: download quota exceeded - " + `${n}/${items.length} pulled; Resume later`);
        }
        if (RATE.test(r.out)) {
          postThread(slug, { role: "studio", text: `${RATE_MSG} ${n} of ${items.length} clip(s) are in so far and are kept.`, jobId: job.id });
          throw new Error(`Google Drive: rate-limited (rclone's shared Google app) - ${n}/${items.length} pulled; Resume in a few minutes`);
        }
        throw new Error(`Google Drive: "${basename(it.name)}" did not download - ${driveWhy(r.out, "the file")}`);
      }
      const got1 = join(dl, got[0]), size = statSync(got1).size;
      if (!VIDEO_EXT.test(got[0])) { rmSync(dl, { recursive: true, force: true }); throw new Error(`Google Drive: "${got[0]}" is not a video file`); }
      // never overwrite: neither a waiting in_ file nor the .mp4 that "prepare footage" makes from one
      let base = safeName(got[0]), k = 1;
      const taken = (b) => existsSync(P(slug, "src", "in_" + b)) || existsSync(P(slug, "src", b.replace(/\.\w+$/, ".mp4")));
      while (taken(base)) base = `${k++}-` + safeName(got[0]);
      const dst = P(slug, "src", "in_" + base);
      renameSync(got1, dst); rmSync(dl, { recursive: true, force: true });
      st.drive.done[it.id] = { name: basename(dst), bytes: size, sec: Math.round((Date.now() - t0) / 1000) }; saveSt(slug, st);
      doneBytes += it.size || size;
      recordCost?.({ slug, jobId: job.id, step: "drive download", provider: "local", kind: "download", usd: 0, sec: Math.round((Date.now() - t0) / 1000), mb: +(size / 1e6).toFixed(1) });
    }
    rmSync(P(slug, "intake", "dl"), { recursive: true, force: true }); rmSync(P(slug, "intake", "probe"), { recursive: true, force: true });
    prog(job, ctx, 100, "footage: Google Drive - all in");
    return `${items.length} clip(s) from Google Drive`;
  }
  function driveWhy(out, what) {
    const s = String(out);
    if (QUOTA.test(s)) return "Google says this file's download quota is used up - try again within 24 hours";
    if (RATE.test(s)) return "Google is rate-limiting rclone's shared Google app (not your file) - Resume in a few minutes";
    if (/notFound|File not found|directory not found|404/i.test(s)) return `${what} was not found with your Google login - is it shared with you?`;
    if (/couldn't fetch token|invalid_grant|unauthorized|401/i.test(s)) return "rclone's Google login has expired (run: system/bin/rclone/rclone.exe config reconnect gdrive:)";
    const last = s.split(/\r?\n/).filter((l) => l.trim() && !rcQuiet(l)).pop() || "no output";
    return last.replace(/https?:\/\/\S+/g, "<link>").slice(0, 200);
  }

  // ---------------- iCloud public shared album (UNTESTED against a real album - see header)
  const B62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz";
  const b62 = (s) => [...s].reduce((a, c) => a * 62 + B62.indexOf(c), 0);
  const okAssetHost = (h) => /(^|\.)icloud-content\.com$|(^|\.)icloud\.com$|(^|\.)apple\.com$/i.test(h);
  async function icloudPost(job, host, token, what, body) {
    for (let hop = 0; hop < 3; hop++) {
      const ac = new AbortController(); job._kill = () => ac.abort(); const t = setTimeout(() => ac.abort(), 60000);
      let r;
      try { r = await fetch(`https://${host}/${token}/sharedstreams/${what}`, { method: "POST", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(body), redirect: "manual", signal: ac.signal }); }
      finally { clearTimeout(t); job._kill = null; }
      if (r.status === 330) {                 // Apple's "wrong partition": the JSON names the right host
        const j = await r.json().catch(() => ({})); const nh = j["X-Apple-MMe-Host"] || r.headers.get("x-apple-mme-host");
        if (!nh || !/^[a-z0-9-]+\.icloud\.com$/i.test(nh)) throw new Error("iCloud: the album redirected somewhere unexpected");
        host = nh; continue;
      }
      if (r.status === 404 || r.status === 410) throw new Error("iCloud: that shared album was not found - it may no longer be shared, or \"Public Website\" is off");
      if (!r.ok) throw new Error(`iCloud: the album answered HTTP ${r.status}`);
      return { host, json: await r.json() };
    }
    throw new Error("iCloud: too many redirects");
  }
  async function icloud(job, ctx, slug, src, st) {
    if (src.kind === "icloud-private") {
      postThread(slug, { role: "studio", text: ICLOUD_PRIVATE_MSG, jobId: job.id });
      throw new Error("iCloud: that link is private - see the thread for what to do instead");
    }
    st.icloud ||= { done: {} };
    const token = src.token;
    let host = `p${String(token[0] === "A" ? b62(token[1]) : b62(token.slice(1, 3))).padStart(2, "0")}-sharedstreams.icloud.com`;
    prog(job, ctx, 2, "footage: iCloud album - reading it");
    const ws = await icloudPost(job, host, token, "webstream", { streamCtag: null }); host = ws.host; cancelled(job);
    const photos = Array.isArray(ws.json?.photos) ? ws.json.photos : [];
    const vids = photos.filter((p) => String(p.mediaAssetType || "").toLowerCase() === "video");
    if (!vids.length) throw new Error(`iCloud: the album "${ws.json?.streamName || "?"}" has ${photos.length} item(s) and no videos`);
    const pick = (p) => Object.entries(p.derivatives || {}).filter(([k]) => !/poster/i.test(k)).map(([k, d]) => ({ k, ...d, fileSize: +d.fileSize || 0 })).sort((a, b) => b.fileSize - a.fileSize)[0];
    const items = vids.map((p) => ({ guid: p.photoGuid, d: pick(p), date: p.dateCreated || "" })).filter((x) => x.guid && x.d?.checksum);
    const total = items.reduce((a, x) => a + (x.d.fileSize || 0), 0) || 1;
    let doneBytes = items.filter((x) => st.icloud.done[x.guid]).reduce((a, x) => a + x.d.fileSize, 0);
    mkdirSync(P(slug, "src"), { recursive: true });
    const todo = items.filter((x) => !st.icloud.done[x.guid]);
    for (let i = 0; i < todo.length; i++) {
      const it = todo[i]; cancelled(job);
      // asset links expire within minutes (memory: icloud-footage-tal-provides): ask for each one right before its download
      const au = await icloudPost(job, host, token, "webasseturls", { photoGuids: [it.guid] }); host = au.host;
      const loc = au.json?.items?.[it.d.checksum];
      if (!loc?.url_location || !loc?.url_path) throw new Error("iCloud: Apple did not return a download link for a video in the album");
      const url = new URL(`https://${loc.url_location}${loc.url_path}`);
      if (url.protocol !== "https:" || !okAssetHost(url.hostname)) throw new Error("iCloud: the download link points outside Apple - refused");
      const ext = (extname(url.pathname).match(/^\.(mp4|mov|m4v)$/i) || [".mp4"])[0].toLowerCase();
      const name = `icloud-${String(it.date).replace(/\D/g, "").slice(0, 14) || "clip"}-${it.guid.replace(/\W/g, "").slice(0, 8)}${ext}`;
      const dst = P(slug, "src", "in_" + name), part = P(slug, "intake", name + ".part");   // never an in_ file until it is whole
      mkdirSync(P(slug, "intake"), { recursive: true });
      const label = `footage: iCloud ${items.length - todo.length + i + 1}/${items.length}`;
      const ac = new AbortController(); job._kill = () => ac.abort();
      try {
        const r = await fetch(url, { signal: ac.signal });
        if (!r.ok) throw new Error(`iCloud: a video download answered HTTP ${r.status}`);
        let got = 0;
        const meter = new Transform({ transform(c, _e, cb) { got += c.length; prog(job, ctx, ((doneBytes + got) / total) * 100, label); cb(null, c); } });
        await pipeline(Readable.fromWeb(r.body), meter, createWriteStream(part));
        renameSync(part, dst);
      } catch (e) { rmSync(part, { force: true }); if (job._cancel) throw new Error("cancelled"); throw e; }
      finally { job._kill = null; }
      st.icloud.done[it.guid] = { name: basename(dst), bytes: statSync(dst).size }; saveSt(slug, st);
      doneBytes += it.d.fileSize;
    }
    prog(job, ctx, 100, "footage: iCloud album - all in");
    postThread(slug, { role: "studio", text: `Pulled ${items.length} video(s) from the iCloud shared album "${ws.json?.streamName || ""}". Shared albums keep Apple's reduced copy (up to 720p / 1080p), not the originals: fine for the cut, and the editor will say if a shot needs the original.`, jobId: job.id });
    return `${items.length} clip(s) from the iCloud album`;
  }

  // ---------------- the footage step, whatever the source
  async function runFootage(job, ctx, slug, brief) {
    const src = brief.source && brief.source.kind && brief.source.kind !== "upload" ? brief.source : null;
    if (!src) return null;
    const st = state(slug);
    const key = `${src.kind}:${src.id || src.token || src.input}`;
    if (st.key !== key) { for (const k of ["resolved", "frameio", "drive", "icloud", "done"]) delete st[k]; st.key = key; }
    if (st.done) { job.subProgress = null; return st.done; }
    let note;
    if (src.kind === "frameio-path" || src.kind === "frameio-link") note = await frameio(job, ctx, slug, src, st);
    else if (src.kind === "drive") note = await drive(job, ctx, slug, src, st);
    else if (src.kind === "icloud-album" || src.kind === "icloud-private") note = await icloud(job, ctx, slug, src, st);
    else throw new Error(`unknown footage source "${src.kind}"`);
    st.done = note; st.doneAt = new Date().toISOString(); saveSt(slug, st);
    job.subProgress = null; ctx.save();
    return note;
  }

  // ---------------- index for Frame.io proxies: reuse an identical index, else footage-index --list (its per-clip cache)
  function frameioIndexPlan(slug) {
    const m = readJ(P(slug, "footage.json"), null);
    if (m?.source?.kind !== "frameio" || !existsSync(P(slug, "intake", "frameio-list.json"))) return null;
    return { folder: "projects/_frameio/cache/proxies", list: `projects/${slug}/intake/frameio-list.json`, ids: m.clips.map((c) => c.id) };
  }
  function reuseIndex(slug, ids) {
    const want = new Set(ids); if (!want.size) return null;
    // projects/_frameio is a junction to A:/CLAUDE WORK/studio-data, so an index may record either spelling of the folder
    const real = (p) => { let x = p; try { x = realpathSync.native(p); } catch {} return norm(String(x).replace(/\//g, "\\")); };
    const proxDir = real(PROXIES);
    for (const d of readdirSync(PROJ)) {
      if (d === slug || d.startsWith("_")) continue;
      const f = join(PROJ, d, "index", "index.json"); if (!existsSync(f)) continue;
      let j; try { j = JSON.parse(readFileSync(f, "utf8")); } catch { continue; }
      if (!j?.meta?.source_folder || real(j.meta.source_folder) !== proxDir || (j.meta.errors || []).length) continue;
      const have = new Set((j.clips || []).map((c) => String(c.file || "").replace(/\.mp4$/i, "")));
      if (have.size !== want.size || ![...want].every((x) => have.has(x))) continue;
      if (j.meta.tool !== "footage-index 1 (2026-12-09)") continue;
      mkdirSync(P(slug, "index"), { recursive: true });
      j.meta = { ...j.meta, slug, reused_from: d, reused_at: new Date().toISOString() };
      writeJ(P(slug, "index", "index.json"), j);
      const md = readFileSync(join(PROJ, d, "index", "INDEX.md"), "utf8").split(/\r?\n/);
      md[0] = `# Footage index - ${slug}`;
      md.splice(1, 0, ``, `(Reused as-is from projects/${d}/index: the same ${want.size} Frame.io clips, built ${j.meta.built_at}. Nothing was re-analysed.)`);
      writeFileSync(P(slug, "index", "INDEX.md"), md.join("\n"));
      writeFileSync(P(slug, "index", "progress.log"), `[${new Date().toTimeString().slice(0, 8)}] REUSED projects/${d}/index (${want.size} clips, identical set)\n`);
      return d;
    }
    return null;
  }
  return { runFootage, frameioIndexPlan, reuseIndex, runLines, prog };
}
