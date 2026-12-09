// INSERTS LIB — build one insert (kind + props) into a HyperFrames composition, render it ONCE, cache it.
// Used by scripts/apply-inserts.mjs and scripts/inserts-test.mjs. Components: system/inserts/components.mjs.
// Docs: skills/tal-video-editor/MOTION.md.
//
//   const r = await renderInsert({ kind: "big-number", props: {...}, dur: 2.8, layout: "overlay", engine: "hyperframes" })
//   -> { file, alpha, dur, layout, nocap, blurBehind, sfx:[{id, path, t, licence}], cached, renderSec, dir, key }
//
// Cache: A:/CLAUDE WORK/studio-data/inserts-cache/<kind>-<hash12>/ (out.mov | out.mp4 + done.json). The hash is the
// sha1 of the assembled index.html (= kind + props + duration + layout + component code) + every asset's bytes + the
// output format, so a change to any of them re-renders and nothing else does.
// Engine "hyperframes" (default): A:/tools/hyperframes-cli (0.9.106), HYPERFRAMES_NO_TELEMETRY=1, TEMP on A:,
// --workers 1, the process (and every child: Chrome, ffmpeg) at BELOW-NORMAL priority. Overlays render as MOV ProRes
// 4444 with alpha; "full" layouts as H.264 MP4 (no alpha needed). Engine "remotion": see renderRemotion() below.
import { existsSync, mkdirSync, writeFileSync, readFileSync, copyFileSync, statSync, rmSync, renameSync } from "node:fs";
import { createHash } from "node:crypto";
import { join, dirname, resolve, basename } from "node:path";
import { spawnSync } from "node:child_process";
import { setPriority, constants as OSC } from "node:os";
import { COMPONENTS, ASSETS, COMPONENTS_VERSION } from "../inserts/components.mjs";

export const ROOT = "C:/Users/taldo/Downloads/videos to edit/system";
export const CACHE = process.env.INSERTS_CACHE || "A:/CLAUDE WORK/studio-data/inserts-cache";
export const HFBIN = "A:/tools/hyperframes-cli/node_modules/hyperframes/bin/hyperframes.mjs";
const FFDIR = "C:/Users/taldo/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.1-full_build/bin";
export const FF = existsSync(join(FFDIR, "ffmpeg.exe")) ? join(FFDIR, "ffmpeg.exe") : "ffmpeg";
export const FP = existsSync(join(FFDIR, "ffprobe.exe")) ? join(FFDIR, "ffprobe.exe") : "ffprobe";
const RENDER_VERSION = "r1";
const ANCHOR = { top: 700, overlay: 820, bottom: 1440, full: 820, pip: 560 };

/** below-normal for this process; Windows children inherit it (Chrome, ffmpeg, the HF CLI). */
export function lowPriority() { try { setPriority(0, OSC.priority.PRIORITY_BELOW_NORMAL); } catch {} }

let _lib = null;
/** library id -> entry (system/library/library.json) */
export function libEntry(id) {
  _lib ??= JSON.parse(readFileSync(join(ROOT, "library/library.json"), "utf8"));
  return _lib.find((e) => e.id === id) || null;
}
export function sfxPath(idOrPath) {
  if (!idOrPath) return null;
  if (existsSync(idOrPath)) return { path: idOrPath, id: basename(idOrPath), licence: "given path" };
  const e = libEntry(idOrPath);
  if (!e) throw new Error(`sfx '${idOrPath}' is not a library id (python system/library/search.py "<cue>" --kind sfx) nor a file`);
  const p = /^[A-Za-z]:\//.test(e.path) ? e.path : join(ROOT, "..", e.path);
  if (!existsSync(p)) throw new Error(`sfx ${idOrPath}: file missing at ${p}`);
  if (/unknown/i.test(e.licence)) throw new Error(`sfx ${idOrPath}: licence unknown - not for posts (RETRIEVAL.md rule 3)`);
  return { path: p, id: e.id, licence: e.licence, attack_ms: e.attack_ms ?? 0 };
}

const PRELUDE = `
  function fit(el,maxW,maxH){ if(!el) return 0; let fs=parseFloat(getComputedStyle(el).fontSize), i=0;
    while((el.scrollWidth>maxW+0.5||el.offsetWidth>maxW+0.5||(maxH&&el.scrollHeight>maxH+0.5))&&fs>14&&i<300){ fs-=2; el.style.fontSize=fs+"px"; i++; }
    return fs; }
  // count-up rows (HyperFrames registry "count-up"): one precomputed string per frame, set with tl.set, seek-safe
  function rows(a,b,dur,dec,pre,suf){ const n=Math.max(2,Math.round(dur*30)), e=gsap.parseEase("sine.inOut"), out=[];
    for(let i=0;i<=n;i++){ const v=a+(b-a)*e(i/n); out.push(pre+Number(i===n?b:v).toLocaleString("en-US",{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf); }
    return out; }`;

const FONTS = `
  @font-face{font-family:"Anton";src:url("fonts/Anton-Regular.ttf") format("truetype");font-weight:400}
  @font-face{font-family:"Montserrat";src:url("fonts/Montserrat.ttf") format("truetype");font-weight:100 900}
  @font-face{font-family:"Inter";src:url("fonts/Inter-var.woff2") format("woff2");font-weight:100 900;font-style:normal}
  @font-face{font-family:"Inter";src:url("fonts/Inter-var.woff2") format("woff2");font-weight:100 900;font-style:italic}`;

/** kind + props -> { html, assets, meta } (no rendering). */
export function buildInsert(ins) {
  const kind = ins.kind, C = COMPONENTS[kind];
  if (!C) throw new Error(`unknown insert kind '${kind}' (have: ${Object.keys(COMPONENTS).join(", ")})`);
  const layout0 = ins.layout;
  const ctx = { layout: layout0 || "overlay", anchorY: ins.anchorY ?? ANCHOR[layout0 || "overlay"] ?? 820 };
  const c = C(ins.props || {}, ctx);
  const layout = layout0 || c.layout || defaultLayout(kind);
  if (!layout0 && layout !== ctx.layout) {                       // rebuild with the component's own default layout
    return buildInsert({ ...ins, layout });
  }
  const dur = +(ins.dur ?? c.dur ?? 3).toFixed(3);
  const alpha = layout === "full" ? (c.alpha ?? false) : true;
  const OUT = Math.max(0.5, dur - 0.32);
  const html = `<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>insert ${kind}</title><script src="gsap.min.js"></script>
<style>${FONTS}
  html,body{margin:0;padding:0;background:transparent;width:1080px;height:1920px;overflow:hidden}
  #root{position:relative;width:100%;height:100%;overflow:hidden}
  #clip{position:absolute;inset:0}
  ${c.css}
</style></head>
<body><div id="root" data-composition-id="ins" data-start="0" data-width="1080" data-height="1920" data-duration="${dur}" data-fps="30">
<div id="clip" class="clip" data-start="0" data-duration="${dur}" data-track-index="0">
${c.html}
</div></div>
<script>
  ${PRELUDE}
  document.fonts.ready.then(function(){
    const D=${dur}, OUT=${OUT.toFixed(3)};
    const tl=gsap.timeline({paused:true});
    ${c.js}
    tl.set({}, {}, D);
    window.__timelines["ins"]=tl;
    if (window.__hfForceTimelineRebind) window.__hfForceTimelineRebind();
  });
</script></body></html>
<!-- ${kind} ${COMPONENTS_VERSION} -->`;
  const sfx = (ins.sfx === false ? [] : ins.sfx ? [].concat(ins.sfx).map((s) => (typeof s === "string" ? { id: s, t: 0 } : s)) : (c.sfx || []))
    .map((s) => ({ ...s, t: typeof s.t === "function" ? s.t(dur) : +(s.t ?? 0) }));
  return {
    html, assets: c.assets || [], kind, layout, dur, alpha,
    nocap: ins.nocap ?? c.nocap ?? false, blurBehind: ins.blurBehind ?? c.blurBehind ?? false, hit: c.hit ?? 0, sfx,
  };
}
function defaultLayout(kind) {
  return { "map-flyto": "full", timeline: "overlay", waffle: "overlay", "lower-third": "bottom", counter: "top", "photo-pop": "overlay" }[kind] || "overlay";
}

function sha1(x) { return createHash("sha1").update(x).digest("hex"); }

/** Render (or reuse) one insert. Returns the cached file and its metadata. */
export async function renderInsert(ins, opts = {}) {
  if ((ins.engine || "hyperframes") === "remotion") return renderRemotion(ins, opts);
  const b = buildInsert(ins);
  const fmt = b.alpha ? "mov" : "mp4";
  const assetSig = b.assets.map((a) => a.name + ":" + sha1(readFileSync(a.src))).join("|");
  const key = sha1([RENDER_VERSION, fmt, opts.quality || "looks", b.html, assetSig].join("\n")).slice(0, 12);
  const dir = join(CACHE, `${b.kind}-${key}`).replace(/\\/g, "/");
  const out = join(dir, `out.${fmt}`).replace(/\\/g, "/");
  const meta = { ...b, html: undefined, file: out, key, dir };
  delete meta.html;
  if (existsSync(join(dir, "done.json")) && existsSync(out) && !opts.force) {
    const d = JSON.parse(readFileSync(join(dir, "done.json"), "utf8"));
    return { ...meta, cached: true, renderSec: d.renderSec, sfx: resolveSfx(b.sfx) };
  }
  mkdirSync(join(dir, "fonts"), { recursive: true });
  writeFileSync(join(dir, "index.html"), b.html);
  copyFileSync(join(ASSETS, "gsap.min.js"), join(dir, "gsap.min.js"));
  for (const f of ["Anton-Regular.ttf", "Montserrat.ttf", "Inter-var.woff2"]) copyFileSync(join(ASSETS, "fonts", f), join(dir, "fonts", f));
  for (const a of b.assets) copyFileSync(a.src, join(dir, a.name));
  writeFileSync(join(dir, "hyperframes.json"), JSON.stringify({ paths: { blocks: "compositions", components: "compositions/components", assets: "assets" } }, null, 1));
  writeFileSync(join(dir, "insert.json"), JSON.stringify({ kind: b.kind, props: ins.props, dur: b.dur, layout: b.layout, engine: "hyperframes", version: COMPONENTS_VERSION }, null, 1));
  if (opts.buildOnly) return { ...meta, cached: false, built: true, sfx: resolveSfx(b.sfx) };
  lowPriority();
  // one render per insert dir, even when two callers ask at once (the second waits, then reuses the first's result)
  const LOCK = join(dir, ".lock");
  for (;;) {
    try { writeFileSync(LOCK, String(process.pid), { flag: "wx" }); break; } catch {
      if (Date.now() - statSync(LOCK).mtimeMs > 20 * 60 * 1000) { rmSync(LOCK, { force: true }); continue; }
      await new Promise((r) => setTimeout(r, 5000));
      if (existsSync(join(dir, "done.json")) && existsSync(out)) { const d = JSON.parse(readFileSync(join(dir, "done.json"), "utf8")); return { ...meta, cached: true, renderSec: d.renderSec, sfx: resolveSfx(b.sfx) }; }
    }
  }
  try { return await hfRender(b, ins, dir, out, fmt, meta, opts); } finally { rmSync(LOCK, { force: true }); }
}

async function hfRender(b, ins, dir, out, fmt, meta, opts) {
  const env = { ...process.env, HYPERFRAMES_NO_TELEMETRY: "1", DO_NOT_TRACK: "1", TEMP: "A:/tools/hf-tmp", TMP: "A:/tools/hf-tmp" };
  mkdirSync("A:/tools/hf-tmp", { recursive: true });
  const part = join(dir, `out.part.${fmt}`);
  const t0 = Date.now();
  const args = [HFBIN, "render", dir, "-o", part, "--format", fmt, "--fps", "30", "--workers", "1", "--quality", opts.quality || "looks", "--quiet", "--strict"];
  // 2026-12-09: on this laptop's Intel iGPU the drawElement capture can stall ("PRINFRA-488", a 2.6 s counter took 630 s
  // and then failed its probe while other jobs loaded the CPU). One retry with software GPU (SwiftShader) capture.
  let r = spawnSync(process.execPath, args, { env, encoding: "utf8", timeout: 12 * 60 * 1000, windowsHide: true });
  if (r.status !== 0 || !existsSync(part)) {
    writeFileSync(join(dir, "render-error-1.log"), `${r.stdout}
${r.stderr}
${r.error || ""}`);
    rmSync(part, { force: true });
    r = spawnSync(process.execPath, [...args, "--no-browser-gpu"], { env, encoding: "utf8", timeout: 12 * 60 * 1000, windowsHide: true });
  }
  const renderSec = +((Date.now() - t0) / 1000).toFixed(1);
  if (r.status !== 0 || !existsSync(part) || statSync(part).size < 1000) {
    writeFileSync(join(dir, "render-error.log"), `${r.stdout}\n${r.stderr}\n${r.error || ""}`);
    throw new Error(`insert ${b.kind} render failed (${renderSec}s): ${(r.stderr || r.stdout || String(r.error)).split("\n").filter(Boolean).slice(-6).join(" | ")}`);
  }
  renameSync(part, out);
  const pr = probe(out);
  writeFileSync(join(dir, "done.json"), JSON.stringify({ renderSec, at: new Date().toISOString(), probe: pr }, null, 1));
  return { ...meta, cached: false, renderSec, probe: pr, sfx: resolveSfx(b.sfx) };
}

function resolveSfx(list) {
  return (list || []).map((s) => { const p = sfxPath(s.id || s.path); return { ...s, ...p }; });
}

export function probe(f) {
  const r = spawnSync(FP, ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,pix_fmt,width,height,r_frame_rate:format=duration", "-of", "json", f], { encoding: "utf8" });
  try { const j = JSON.parse(r.stdout); return { ...j.streams[0], duration: +j.format.duration }; } catch { return null; }
}

// ------------------------------------------------------------------------------------------------ engine: remotion
// Two uses, both cached the same way:
//  (a) props.effect = "glass" (kinds counter / big-number): REUSES src/effects/LiquidGlassGraph through
//      scripts/effect.mjs - the counter card refracts the real footage under it, so it needs that footage:
//      opts.under = { film, at } (apply-inserts passes the film and the insert's start). The result is OPAQUE and
//      replaces the film for its window.
//  (b) props.entry + props.composition (+ props.inputProps): any Remotion composition rendered as ProRes 4444 with
//      alpha, with --public-dir pointing at an empty folder so the bundle never copies system/public (5 GB, CLAUDE.md 7).
export async function renderRemotion(ins, opts = {}) {
  const p = ins.props || {}, dur = +(ins.dur ?? 3).toFixed(3);
  lowPriority();
  if (p.effect === "glass") {
    if (!opts.under?.film) throw new Error("remotion glass: needs the footage under it (apply-inserts passes it)");
    const segSig = sha1(`${opts.under.film}|${statSync(opts.under.film).size}|${opts.under.at}|${dur}`);
    const key = sha1(["glass", RENDER_VERSION, JSON.stringify(p), segSig].join("\n")).slice(0, 12);
    const dir = join(CACHE, `${ins.kind}-remotion-glass-${key}`).replace(/\\/g, "/"), out = join(dir, "out.mp4").replace(/\\/g, "/");
    const meta = { kind: ins.kind, layout: "full", dur, alpha: false, nocap: ins.nocap ?? true, blurBehind: false, hit: 0, file: out, key, dir, engine: "remotion" };
    const sfx = resolveSfx((ins.sfx ?? [{ id: "sfx-mg-mg_counter", t: (p.at ?? 0.4) }]).map((s) => (typeof s === "string" ? { id: s, t: 0 } : s)));
    if (existsSync(join(dir, "done.json")) && existsSync(out) && !opts.force) return { ...meta, cached: true, renderSec: JSON.parse(readFileSync(join(dir, "done.json"), "utf8")).renderSec, sfx };
    mkdirSync(dir, { recursive: true });
    const seg = join(dir, "under.mp4");
    run(FF, ["-v", "error", "-y", "-ss", String(opts.under.at), "-t", String(dur), "-i", opts.under.film, "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-color_range", "tv", seg]);
    const t0 = Date.now();
    const args = [join(ROOT, "scripts/effect.mjs"), "glass", seg, "--title", String(p.label || p.title || ""), "--end", `${p.prefix || ""}${p.value}${p.suffix || ""}`,
      "--at", String(p.at ?? 0.15), "--colour", p.colour || "#FACC27", "--out", out];
    const r = spawnSync(process.execPath, args, { cwd: ROOT, encoding: "utf8", timeout: 20 * 60 * 1000, windowsHide: true });
    const renderSec = +((Date.now() - t0) / 1000).toFixed(1);
    if (r.status !== 0 || !existsSync(out)) throw new Error(`remotion glass failed: ${(r.stderr || r.stdout).split("\n").slice(-5).join(" | ")}`);
    writeFileSync(join(dir, "done.json"), JSON.stringify({ renderSec, probe: probe(out) }, null, 1));
    return { ...meta, cached: false, renderSec, sfx };
  }
  if (!p.entry || !p.composition) throw new Error("engine remotion: props.effect='glass', or props.entry + props.composition (+ inputProps)");
  const key = sha1(["comp", RENDER_VERSION, JSON.stringify(p), dur, readFileSync(resolve(ROOT, p.entry))].join("\n")).slice(0, 12);
  const dir = join(CACHE, `${ins.kind}-remotion-${key}`).replace(/\\/g, "/"), out = join(dir, "out.mov").replace(/\\/g, "/");
  const meta = { kind: ins.kind, layout: ins.layout || "overlay", dur, alpha: true, nocap: ins.nocap ?? false, blurBehind: !!ins.blurBehind, hit: 0, file: out, key, dir, engine: "remotion" };
  const sfx = resolveSfx((ins.sfx || []).map((s) => (typeof s === "string" ? { id: s, t: 0 } : s)));
  if (existsSync(join(dir, "done.json")) && existsSync(out) && !opts.force) return { ...meta, cached: true, renderSec: JSON.parse(readFileSync(join(dir, "done.json"), "utf8")).renderSec, sfx };
  mkdirSync(join(dir, "public"), { recursive: true });
  writeFileSync(join(dir, "props.json"), JSON.stringify({ ...(p.inputProps || {}), durationInSeconds: dur }));
  const t0 = Date.now();
  const cli = join(ROOT, "node_modules/@remotion/cli/remotion-cli.js");
  const args = [cli, "render", p.entry, p.composition, out, "--codec=prores", "--prores-profile=4444", "--pixel-format=yuva444p10le", "--image-format=png",
    `--props=${join(dir, "props.json")}`, `--public-dir=${join(dir, "public")}`, `--frames=0-${Math.round(dur * 30) - 1}`, "--concurrency=1"];
  const r = spawnSync(process.execPath, args, { cwd: ROOT, encoding: "utf8", timeout: 20 * 60 * 1000, windowsHide: true });
  const renderSec = +((Date.now() - t0) / 1000).toFixed(1);
  if (r.status !== 0 || !existsSync(out)) throw new Error(`remotion render failed: ${(r.stderr || r.stdout).split("\n").slice(-6).join(" | ")}`);
  writeFileSync(join(dir, "done.json"), JSON.stringify({ renderSec, probe: probe(out) }, null, 1));
  return { ...meta, cached: false, renderSec, sfx };
}

export function run(bin, args, o = {}) {
  const r = spawnSync(bin, args, { encoding: "utf8", windowsHide: true, maxBuffer: 1 << 26, ...o });
  if (r.status !== 0) throw new Error(`${basename(bin)} failed: ${(r.stderr || "").split("\n").slice(-6).join(" | ")}`);
  return r;
}

/** HyperFrames' own gate on a built insert dir: lint + runtime + layout + contrast. Returns {errors, warnings, findings}. */
export function hfCheck(dir) {
  const env = { ...process.env, HYPERFRAMES_NO_TELEMETRY: "1", DO_NOT_TRACK: "1", TEMP: "A:/tools/hf-tmp", TMP: "A:/tools/hf-tmp" };
  const r = spawnSync(process.execPath, [HFBIN, "check", dir, "--json"], { env, encoding: "utf8", timeout: 10 * 60 * 1000, windowsHide: true, maxBuffer: 1 << 26 });
  let j = null;
  try { j = JSON.parse(r.stdout.slice(r.stdout.indexOf("{"))); } catch { return { errors: -1, raw: (r.stdout + r.stderr).slice(-1500) }; }
  const fs = [];
  for (const k of ["lint", "runtime", "layout", "contrast", "motion"]) for (const f of j?.[k]?.findings || []) fs.push({ area: k, severity: f.severity, code: f.code, time: f.time, message: (f.message || "").slice(0, 200) });
  return { errors: fs.filter((f) => f.severity === "error").length, warnings: fs.filter((f) => f.severity === "warning").length, findings: fs, browserSkipped: j.browserSkipped };
}
