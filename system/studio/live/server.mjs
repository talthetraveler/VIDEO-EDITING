// LIVE EDIT SCREEN - watch an edit being built.   node system/studio/live/server.mjs   ->  http://localhost:4410
// Shows whichever project wrote Edit_Project/live.json last (tools/live events). Read-only, this computer only.
import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import { spawn } from "node:child_process"; import { fileURLToPath } from "node:url"; import { createHash } from "node:crypto";
const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = process.env.LIVE_ROOT || "A:/CLAUDE WORK/The_Social_Accords", PORT = 4410;
const TYPES = { ".html": "text/html; charset=utf-8", ".json": "application/json", ".mp4": "video/mp4", ".jpg": "image/jpeg", ".png": "image/png", ".ttf": "font/ttf" };
function current() {
  let best = null;
  for (const d of fs.readdirSync(ROOT)) { const f = path.join(ROOT, d, "Edit_Project", "live.json"); try { const m = fs.statSync(f).mtimeMs; if (!best || m > best.m) best = { f, m, dir: path.join(ROOT, d) }; } catch {} }
  return best;
}
// ---- past videos: the newest watchable version of every project
const PROJ = path.resolve(HERE, "../../projects"), TH = path.join(HERE, "thumbs"); fs.mkdirSync(TH, { recursive: true });
const SKIP = /^(_|node_modules|mezz|build|src|raw|cache|proxies|parts|clips|photos|beats|tmp|shots|broll|assets)/i, BAD = /(^|[^a-z])(final_draft|draft|_?raw|nocap|clean|test|tmp|part\d|seg\d|beat|picture|silent|noaudio|fio)([^a-z]|$)/i, OK = /(v\d+|preview|phone|small|final|review)/i;
let past = { t: 0, list: [] };
function scan() {
  if (Date.now() - past.t < 120000) return past.list;
  const out = new Map(), nice = s => s.replace(/\.mp4$/i, "").replace(/\((phone|fio)\)|[-_ ]*(preview|small|phone|final|review)\b/gi, " ").replace(/^(ai-story|pov|podcast)-/i, "").replace(/[_-]+/g, " ").replace(/\s+/g, " ").trim().replace(/^./, c => c.toUpperCase());
  const add = (key, group, f, title) => { let st; try { st = fs.statSync(f); } catch { return; } if (st.size < 6e5 || st.size > 9e8) return; const o = out.get(key), day = Math.floor(st.mtimeMs / 864e5), rank = day * 10 + (/phone|small|preview/i.test(f) ? 1 : 0); if (!o || rank > o.rank) out.set(key, { rank, group, f, title, m: st.mtimeMs }); };
  const ls = d => { try { return fs.readdirSync(d, { withFileTypes: true }); } catch { return []; } };
  for (const d of ls(PROJ)) {
    if (!d.isDirectory()) continue; const p = path.join(PROJ, d.name);
    if (d.name.startsWith("_previews")) { for (const f of ls(p)) if (/\.mp4$/i.test(f.name)) { const base = nice(f.name.replace(/\s*-?\s*[_ ]?V\d+/i, "").replace(/Rough_Cut/i, "")); add("p:" + base.toLowerCase(), /social/i.test(d.name) ? "Social Accords" : "Street", path.join(p, f.name), nice(f.name)); } continue; }
    if (SKIP.test(d.name) || d.name.startsWith("zz-")) continue;
    const g = /^ai-story/.test(d.name) ? "Stories" : /^pov/.test(d.name) ? "Walk-ups" : /^podcast/.test(d.name) ? "Podcasts" : /travel|side|quest/i.test(d.name) ? "Travel" : "Street";
    const look = (q, depth) => { for (const e of ls(q)) { if (e.isDirectory()) { if (depth && !SKIP.test(e.name)) look(path.join(q, e.name), depth - 1); } else if (/\.mp4$/i.test(e.name) && OK.test(e.name) && !BAD.test(e.name)) add("d:" + d.name, g, path.join(q, e.name), nice(d.name)); } };
    look(p, 1);
  }
  past = { t: Date.now(), list: [...out.values()].sort((a, b) => b.m - a.m).map(x => ({ id: createHash("sha1").update(x.f).digest("hex").slice(0, 12), ...x })) }; return past.list;
}
let chain = Promise.resolve(); const doing = new Map();
const thumb = x => { const o = path.join(TH, x.id + ".jpg"); if (fs.existsSync(o)) return Promise.resolve(o);      // one small picture at a time, so it never slows an edit
  if (!doing.has(x.id)) doing.set(x.id, chain = chain.then(() => new Promise(ok => { const c = spawn("ffmpeg", ["-v", "error", "-y", "-ss", "2", "-i", x.f, "-frames:v", "1", "-vf", "scale=240:-2", "-threads", "1", o], { stdio: "ignore", windowsHide: true }); c.on("exit", () => ok(o)); c.on("error", () => ok(o)); })));
  return doing.get(x.id); };
let job = null;
const body = q => new Promise((ok, no) => { let b = ""; q.on("data", d => { b += d; if (b.length > 2e5) { q.destroy(); no(new Error("too big")); } }); q.on("end", () => ok(b)); q.on("error", no); });
const reply = (r, c, o) => { r.writeHead(c, { "content-type": TYPES[".json"] }); r.end(JSON.stringify(o)); };
http.createServer(async (q, r) => {
  try {
    if (!/^(localhost|127\.0\.0\.1)(:\d+)?$/.test(q.headers.host || "")) { r.writeHead(403); return r.end(); }
    const u = new URL(q.url, "http://localhost"); let file;
    if (q.method === "POST") {                     // only this page may write: same origin + JSON
      if (!/^http:\/\/(localhost|127\.0\.0\.1):4410$/.test(q.headers.origin || "") || !/^application\/json/.test(q.headers["content-type"] || "")) return reply(r, 403, { ok: false });
      const c = current(); if (!c) return reply(r, 404, { ok: false }); const ep = path.join(c.dir, "Edit_Project"), ef = path.join(ep, "caption_edits.json");
      if (u.pathname === "/caption") {
        const { id, text } = JSON.parse(await body(q)), S = JSON.parse(fs.readFileSync(c.f, "utf8")), cap = (S.captions || []).find(x => x.id === id);
        if (!cap || typeof text !== "string" || text.length > 200) return reply(r, 400, { ok: false });
        const t = text.replace(/[{}\\\r\n]/g, " ").replace(/\s+/g, " ").trim();
        let E = {}; try { E = JSON.parse(fs.readFileSync(ef, "utf8")); } catch {}
        if (t === cap.orig) delete E[id]; else E[id] = { orig: cap.orig, t };
        fs.writeFileSync(ef + ".tmp", JSON.stringify(E, null, 1)); fs.renameSync(ef + ".tmp", ef);
        cap.t = t; S.unsaved = true; fs.writeFileSync(c.f + ".tmp", JSON.stringify(S)); fs.renameSync(c.f + ".tmp", c.f); return reply(r, 200, { ok: true, text: t });
      }
      if (u.pathname === "/note") {                // a note for Claude about this video
        const { text } = JSON.parse(await body(q)); if (typeof text !== "string" || !text.trim() || text.length > 2000) return reply(r, 400, { ok: false });
        fs.appendFileSync(path.join(ep, "notes-from-tal.jsonl"), JSON.stringify({ at: new Date().toISOString(), text: text.trim() }) + "\n"); return reply(r, 200, { ok: true });
      }
      if (u.pathname === "/look") {
        const o = JSON.parse(await body(q)); if (!["md", "clean", "classic", "gothic", "loud"].includes(o.look) || !(o.size >= .6 && o.size <= 1.6) || !(o.y >= .2 && o.y <= .85)) return reply(r, 400, { ok: false });
        const v = { look: o.look, size: +o.size, y: +o.y }; fs.writeFileSync(path.join(ep, "caption_look.json"), JSON.stringify(v));
        const S = JSON.parse(fs.readFileSync(c.f, "utf8")); if (S.phase === "done") { S.look = v; S.unsaved = true; fs.writeFileSync(c.f + ".tmp", JSON.stringify(S)); fs.renameSync(c.f + ".tmp", c.f); } return reply(r, 200, { ok: true });
      }
      if (u.pathname === "/apply") {               // burn the captions into the video again (shots are reused)
        if (job) return reply(r, 409, { ok: false, why: "busy" });
        const S = JSON.parse(fs.readFileSync(c.f, "utf8")); if (S.phase !== "done") return reply(r, 409, { ok: false, why: "busy" });
        S.unsaved = false; fs.writeFileSync(c.f, JSON.stringify(S));
        job = spawn("python", ["build_edit.py", "--captions"], { cwd: ep, env: { ...process.env, PYTHONUTF8: "1" }, stdio: "ignore", windowsHide: true }); job.on("exit", () => (job = null)); job.on("error", () => (job = null)); return reply(r, 200, { ok: true });
      }
      return reply(r, 404, { ok: false });
    }
    if (u.pathname === "/font.ttf") file = path.join(ROOT, "_tools", "fonts", "CapInter.ttf");
    else if (u.pathname === "/") file = path.join(HERE, "index.html");
    else if (u.pathname === "/state") { const c = current(); r.writeHead(200, { "content-type": TYPES[".json"], "cache-control": "no-store" }); return r.end(c ? fs.readFileSync(c.f) : "{}"); }
    else if (u.pathname === "/past") { r.writeHead(200, { "content-type": TYPES[".json"], "cache-control": "no-store" }); return r.end(JSON.stringify(scan().map(({ id, group, title, m }) => ({ id, group, title, m })))); }
    else if (/^\/past\/[0-9a-f]{12}(\.jpg)?$/.test(u.pathname)) { const x = scan().find(x => x.id === u.pathname.slice(6, 18)); if (x) file = u.pathname.endsWith(".jpg") ? await thumb(x) : x.f; }
    else if (u.pathname.startsWith("/media/")) {
      const c = current(); if (!c) { r.writeHead(404); return r.end(); }
      const base = path.resolve(c.dir); file = path.resolve(base, decodeURIComponent(u.pathname.slice(7)));
      if (!file.startsWith(base + path.sep) || ![".mp4", ".jpg", ".png"].includes(path.extname(file).toLowerCase())) { r.writeHead(403); return r.end(); }
    }
    if (!file || !fs.existsSync(file)) { r.writeHead(404); return r.end(); }
    const size = fs.statSync(file).size, h = { "content-type": TYPES[path.extname(file).toLowerCase()], "accept-ranges": "bytes", "cache-control": "no-cache" };
    const m = /bytes=(\d+)-(\d*)/.exec(q.headers.range || "");
    if (m) { const a = +m[1], b = Math.min(m[2] ? +m[2] : size - 1, size - 1); if (a > b) { r.writeHead(416); return r.end(); }
      r.writeHead(206, { ...h, "content-range": `bytes ${a}-${b}/${size}`, "content-length": b - a + 1 }); return fs.createReadStream(file, { start: a, end: b }).on("error", () => r.destroy()).pipe(r); }
    r.writeHead(200, { ...h, "content-length": size }); fs.createReadStream(file).on("error", () => r.destroy()).pipe(r);
  } catch (e) { try { r.writeHead(500); r.end(); } catch {} }
}).listen(PORT, "127.0.0.1", () => console.log("live edit screen: http://localhost:" + PORT));
