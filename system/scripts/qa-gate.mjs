#!/usr/bin/env node
// QA-GATE — the one mandatory check between a render and Frame.io (2026-12-09).
//
//   node system/scripts/qa-gate.mjs <render.mp4> [--slug <slug>] [--edit <EDIT.json>] [--expect-logo]
//        [--mode economy|professional|premium] [--kind edit|story] [--cues <cues.json>]
//        [--size 1080x1920] [--fps 30] [--max-len 125] [--min-len 5] [--no-sheet] [--no-logo]
//
// WHY: the 2026-12-09 audit found ONE of 21 upload paths ran any QA. deliver() in lib/frameio-deliver.mjs now refuses
// a video unless <file>.qa.json exists, its sha256 matches the file, and pass is true. This script writes that file.
//
// WHAT IT DOES: runs the checks that already exist and work, and adds the cheap ones that were missing.
//   existing, reused   blackcheck.sh (black), qa-check.py (freezes), min-shot.mjs (flash cuts + every cut),
//                      caption-sync.py (captions vs speech, when cues exist), glitchcheck/framescan/cutscan
//                      (AI stories, when timeline.json matches the file), audioscan.py, qa-final.mjs (legacy, soft)
//   added              ffprobe: size, 30 fps CFR, h264+aac, yuv420p, tv range / bt709; one audio pass: loudness
//                      (-14 LUFS ±2), true peak (< -1 dBTP), clipping, silence gaps > 2 s; length; logo top right
//                      (qa-logo.py); duplicate adjacent shots (dHash around every cut); a 12-frame contact sheet.
// It writes <render>.qa.json (sha256, size, every check {name, pass, value, threshold, severity}, pass,
// needs_human_look) and <render>.qa.jpg (the sheet - LOOK at it; the judgement items are not measured).
// Exit 0 only when every HARD check passes. 1 = a hard check failed. 2 = could not run.
//
// MODES: professional (default) is the house standard. caption sync is SOFT here: on 2026-12-09 it failed both real
// captioned cuts it was tried on (muslim-message V2: 3 captions over silence; pov-shabbat: 12) - an instrument that
// condemns sent work is not a gate yet (LESSONS 39/53). economy downgrades the noisy picture checks (freezes, flash
// cuts, duplicates, silence gaps, caption sync) to soft. premium makes freezes, 48 kHz and caption sync hard. glitchcheck (AI stories) is hard except in economy.
// The format, loudness, peak, clipping, black and logo checks are hard in every mode.
import { spawn } from "node:child_process";
import { existsSync, readFileSync, writeFileSync, statSync, mkdirSync, rmSync, readdirSync } from "node:fs";
import { join, dirname, basename, resolve } from "node:path";
import { tmpdir, setPriority, constants as osc } from "node:os";
import { sha256File, qaJsonPath } from "./lib/qa-gate-check.mjs";

export const GATE_VERSION = "2026-12-09.1";
// THE single loudness standard for social (2026-12-09: qa-final said -16 ±3.5, qa-check -14 ±4, renderq2 masters to
// -14 / TP -1.5). One target now, here and in qa-final.mjs.
export const LOUDNESS_TARGET = -14, LOUDNESS_TOL = 2, TRUE_PEAK_MAX = -1.0;
const MIN_SHOT = 1.2, SILENCE_GAP_S = 2.0, SILENCE_DB = -50, OUTRO_S = 1.6, DUP_HAMMING = 5;

const ROOT = "C:/Users/taldo/Downloads/videos to edit/system";
const KIT = join(ROOT, "projects/ai-story-kit");
const FFDIR = "C:/Users/taldo/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.1-full_build/bin";
const FF = existsSync(join(FFDIR, "ffmpeg.exe")) ? join(FFDIR, "ffmpeg.exe") : "ffmpeg";
const FP = existsSync(join(FFDIR, "ffprobe.exe")) ? join(FFDIR, "ffprobe.exe") : "ffprobe";
// never the WSL bash in System32 - blackcheck.sh is a Git-Bash script
const BASH = ["C:/Program Files/Git/bin/bash.exe", "C:/Program Files/Git/usr/bin/bash.exe"].find((p) => existsSync(p)) ?? "bash";

// ------------------------------------------------------------------ args
const argv = process.argv.slice(2);
const opt = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : undefined; };
const has = (k) => argv.includes(k);
const VALUED = new Set(["--slug", "--edit", "--mode", "--kind", "--cues", "--size", "--fps", "--max-len", "--min-len"]);
const positional = argv.filter((a, i) => !a.startsWith("--") && !VALUED.has(argv[i - 1]));
if (!positional[0]) {
  console.error("usage: node scripts/qa-gate.mjs <render.mp4> [--slug s] [--edit EDIT.json] [--expect-logo] [--mode economy|professional|premium]");
  process.exit(2);
}
const FILE = resolve(positional[0]);
if (!existsSync(FILE) || !statSync(FILE).isFile()) { console.error(`no such file: ${FILE}`); process.exit(2); }
const MODE = opt("--mode") ?? "professional";
if (!["economy", "professional", "premium"].includes(MODE)) { console.error(`--mode must be economy|professional|premium`); process.exit(2); }

// ------------------------------------------------------------------ helpers
function run(cmd, args, { cwd, timeout = 20 * 60 * 1000, binary = false } = {}) {
  return new Promise((res) => {
    const t0 = Date.now();
    let p;
    try { p = spawn(cmd, args, { cwd, windowsHide: true, env: { ...process.env, PYTHONUTF8: "1" } }); }
    catch (e) { res({ code: -1, out: "", err: String(e), ms: 0 }); return; }
    try { setPriority(p.pid, osc.priority.PRIORITY_BELOW_NORMAL); } catch {}   // renders keep the CPU (render-one-queue)
    const outB = [], errB = [];
    p.stdout.on("data", (d) => outB.push(d));
    p.stderr.on("data", (d) => errB.push(d));
    let killed = false;
    const timer = setTimeout(() => { killed = true; try { p.kill(); } catch {} }, timeout);
    p.on("error", (e) => errB.push(Buffer.from(String(e))));
    p.on("close", (code) => {
      clearTimeout(timer);
      const o = Buffer.concat(outB);
      res({ code: killed ? -2 : code, out: binary ? o : o.toString("utf8"), err: Buffer.concat(errB).toString("utf8"), ms: Date.now() - t0, killed });
    });
  });
}
async function pool(tasks, n) {
  const out = new Array(tasks.length); let i = 0;
  await Promise.all(Array.from({ length: Math.min(n, tasks.length) }, async () => {
    while (i < tasks.length) { const k = i++; out[k] = await tasks[k](); }
  }));
  return out;
}
const num = (x) => (x == null || x === "" || isNaN(+x) ? null : +x);
const frac = (s) => { const [a, b] = String(s ?? "0/1").split("/").map(Number); return b ? a / b : a; };
const r2 = (x) => (x == null ? null : Math.round(x * 100) / 100);
const tail = (s, n = 6) => String(s ?? "").trim().split(/\r?\n/).slice(-n).join(" | ").slice(0, 600);

// ------------------------------------------------------------------ context
const slug = opt("--slug") ?? (/[\\/]projects[\\/]([^\\/]+)[\\/]/i.exec(FILE.replace(/\\/g, "/"))?.[1]);
const projDir = slug && existsSync(join(ROOT, "projects", slug)) ? join(ROOT, "projects", slug) : null;
const editPath = opt("--edit") ? resolve(opt("--edit")) : (projDir ? ["edit.json", "EDIT.json"].map((f) => join(projDir, f)).find((p) => existsSync(p)) : null);
let edit = null;
try { if (editPath) edit = JSON.parse(readFileSync(editPath, "utf8")); } catch (e) { console.error(`(could not read ${editPath}: ${e.message})`); }
const fileDir = dirname(FILE);
const timelinePath = existsSync(join(fileDir, "timeline.json")) ? join(fileDir, "timeline.json") : null;
const KIND = opt("--kind") ?? (timelinePath && existsSync(join(fileDir, "_eng.log")) ? "story" : (edit?.beats ? "edit" : "unknown"));
// the mark is expected when asked for, when the edit says so, or when this project's pipeline stamps it (_povbuild /
// _povfinal leave logo-*.log / logofinal-*.log next to the edit) - a deliverable of such a project without it is a defect
const logoLogs = projDir ? (() => { try { return readdirSync(projDir).filter((f) => /^logo(final)?-.*\.log$/i.test(f)); } catch { return []; } })() : [];
const EXPECT_LOGO_WHY = has("--expect-logo") ? "--expect-logo"
  : [edit?.logo, edit?.expectLogo, edit?.stampLogo].some((v) => v === true) ? "edit JSON logo flag"
  : logoLogs.length && !has("--no-logo") ? `project stamps the mark (${logoLogs[0]})` : null;
const EXPECT_LOGO = !!EXPECT_LOGO_WHY && !has("--no-logo");
const [EXP_W, EXP_H] = (opt("--size") ?? (edit?.width && edit?.height ? `${edit.width}x${edit.height}` : "1080x1920")).split("x").map(Number);
const EXP_FPS = num(opt("--fps")) ?? 30;
const MAX_LEN = num(opt("--max-len")) ?? num(edit?.maxLen) ?? 125;
const MIN_LEN = num(opt("--min-len")) ?? 5;

// severity by mode: [economy, professional, premium]
const SEV = {
  resolution: "HHH", fps_cfr: "HHH", codecs: "HHH", pix_fmt: "HHH", color_range: "HHH", color_space: "SSH", audio_rate: "SSH",
  length: "HHH", black_frames: "HHH", freezes: "SSH", flash_cuts: "SHH", loudness: "HHH", true_peak: "HHH", clipping: "HHH",
  silence_gaps: "SHH", logo: "HHH", duplicate_shots: "SHH", caption_sync: "SSH", glitches: "SHH", frame_glitches: "SSS",
  cut_glitches: "SSS", audio_clicks: "SSS", qa_final_legacy: "SSS",
};
const sevOf = (name) => (SEV[name] ?? "SSS")["economy professional premium".split(" ").indexOf(MODE)] === "H" ? "hard" : "soft";

const checks = [];
function add(name, pass, value, threshold, { severity, tool, detail, measured = true } = {}) {
  checks.push({ name, pass: !!pass, value, threshold, severity: severity ?? sevOf(name), tool: tool ?? "qa-gate", measured, ...(detail ? { detail } : {}) });
}

// ------------------------------------------------------------------ 0. probe
const t0 = Date.now();
console.log(`\nQA-GATE ${GATE_VERSION}  ${basename(FILE)}   mode=${MODE} kind=${KIND}${slug ? ` slug=${slug}` : ""}${EXPECT_LOGO ? " expect-logo" : ""}\n`);
const pr = await run(FP, ["-v", "error", "-show_entries",
  "stream=index,codec_type,codec_name,width,height,pix_fmt,color_range,color_space,color_primaries,color_transfer,r_frame_rate,avg_frame_rate,sample_rate,channels:stream_side_data=rotation:format=duration,size,bit_rate",
  "-of", "json", FILE]);
let P;
try { P = JSON.parse(pr.out); } catch { console.error(`ffprobe could not read the file: ${tail(pr.err)}`); process.exit(2); }
const V = (P.streams ?? []).find((s) => s.codec_type === "video");
const A = (P.streams ?? []).find((s) => s.codec_type === "audio");
const DUR = num(P.format?.duration);
if (!V || !DUR) { console.error("no video stream or no duration (still being written?)"); process.exit(2); }

add("resolution", V.width === EXP_W && V.height === EXP_H, `${V.width}x${V.height}`, `${EXP_W}x${EXP_H}`);
// CFR: every frame interval within 10% of 1/fps (packets sorted by pts; B-frames arrive out of order)
const pk = await run(FP, ["-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time", "-of", "csv=p=0", FILE]);
const pts = pk.out.split(/\r?\n/).map(num).filter((x) => x != null).sort((a, b) => a - b);
const dts = pts.slice(1).map((t, i) => t - pts[i]);
const step = 1 / EXP_FPS;
const offStep = dts.filter((d) => Math.abs(d - step) > step * 0.1).length;
const rfr = frac(V.r_frame_rate), afr = frac(V.avg_frame_rate);
const cfrOk = dts.length > 0 && offStep / dts.length <= 0.005;
add("fps_cfr", Math.abs(rfr - EXP_FPS) < 0.01 && Math.abs(afr - EXP_FPS) < 0.1 && cfrOk,
  { r_frame_rate: V.r_frame_rate, avg_frame_rate: r2(afr), frames: pts.length, off_interval: offStep }, `${EXP_FPS} fps constant (<=0.5% of frame intervals off by >10%)`);
add("codecs", V.codec_name === "h264" && A?.codec_name === "aac", { video: V.codec_name, audio: A?.codec_name ?? "NO AUDIO" }, "h264 + aac");
add("pix_fmt", V.pix_fmt === "yuv420p", V.pix_fmt, "yuv420p");
add("color_range", V.color_range === "tv", V.color_range ?? "unset", "tv (limited) - CLAUDE.md §7 yuvj420p full-range bug");
const csOk = [V.color_space, V.color_primaries, V.color_transfer].every((x) => x == null || x === "bt709" || x === "unknown");
const csSet = V.color_space === "bt709";
add("color_space", csOk && csSet, { space: V.color_space ?? "unset", primaries: V.color_primaries ?? "unset", trc: V.color_transfer ?? "unset" },
  "bt709 tagged (anything else, e.g. bt2020/HLG, is HARD regardless of mode)", { severity: csOk ? sevOf("color_space") : "hard" });
add("audio_rate", num(A?.sample_rate) === 48000, num(A?.sample_rate), 48000);
add("length", DUR >= MIN_LEN && DUR <= MAX_LEN, r2(DUR), `${MIN_LEN}-${MAX_LEN} s`);

// ------------------------------------------------------------------ 1. the passes (3 at a time)
const TMP = join(tmpdir(), `qa-gate-${process.pid}-${Date.now()}`);
mkdirSync(TMP, { recursive: true });
const story = (() => {
  if (!timelinePath) return null;
  try {
    const tl = JSON.parse(readFileSync(timelinePath, "utf8"));
    const gap = DUR - num(tl.DUR);
    return { tl, gap, matches: gap >= -0.05 && gap <= OUTRO_S + 0.1 };
  } catch { return null; }
})();

// captions: cues.json (absolute film time, phrase-captions) or the AI-story timeline's caps, only when they fit this file
function findCues() {
  const cand = opt("--cues") ? resolve(opt("--cues")) : (projDir && existsSync(join(projDir, "cues.json")) ? join(projDir, "cues.json") : null);
  if (cand) {
    try {
      const c = JSON.parse(readFileSync(cand, "utf8"));
      const total = num(c.total) ?? Math.max(...(c.cues ?? c).map((x) => num(x.to ?? x.t1) ?? 0));
      const gap = DUR - total;
      if (opt("--cues") || (gap >= -0.1 && gap <= OUTRO_S + 0.1)) return { path: cand, source: "cues.json", gap: r2(gap) };
      return { skip: `cues.json is for a ${total}s film, this file is ${r2(DUR)}s - not this render's captions` };
    } catch (e) { return { skip: `cues unreadable: ${e.message}` }; }
  }
  if (story?.matches && Array.isArray(story.tl.caps) && story.tl.caps.length) {
    const caps = story.tl.caps;
    const cues = caps.map((c, i) => ({ at: c[0], to: c[3] ?? (caps[i + 1]?.[0] ?? c[0] + 2), text: String(c[1]).replace(/<[^>]+>/g, ""), beat: c[2], src: "story" }));
    const p = join(TMP, "story-cues.json");
    writeFileSync(p, JSON.stringify({ total: story.tl.DUR, cues }), "utf8");
    return { path: p, source: "timeline.json caps", gap: r2(story.gap) };
  }
  return { skip: "no cues for this render" };
}
const CUES = findCues();

const jobs = {
  black: () => run(BASH, [join(KIT, "blackcheck.sh").replace(/\\/g, "/"), FILE.replace(/\\/g, "/")]),
  qacheck: () => run("python", [join(ROOT, "tools/qa-check.py"), FILE, "--out", join(TMP, "qa-check.json")]),
  minshot: () => run(process.execPath, [join(ROOT, "scripts/min-shot.mjs"), FILE, "--json"]),
  audio: () => run(FF, ["-hide_banner", "-nostats", "-i", FILE, "-vn", "-af",
    `ebur128=peak=true,astats=metadata=0,silencedetect=noise=${SILENCE_DB}dB:d=${SILENCE_GAP_S}`, "-f", "null", "-"]),
  hashes: () => run(FF, ["-v", "error", "-i", FILE, "-an", "-vf", "fps=10,scale=9:8:flags=area,format=gray", "-f", "rawvideo", "-"], { binary: true }),
  logo: () => run("python", [join(ROOT, "scripts/qa-logo.py"), FILE]),
  qafinal: () => run(process.execPath, [join(ROOT, "scripts/qa-final.mjs"), FILE]),
  audioscan: () => run("python", [join(KIT, "audioscan.py"), FILE]),
};
if (CUES.path) jobs.capsync = () => run("python", [join(ROOT, "scripts/caption-sync.py"), "--render", FILE, "--cues", CUES.path, "--json"]);
if (story?.matches) {
  jobs.glitch = () => run("python", [join(KIT, "glitchcheck.py"), fileDir, FILE], { cwd: fileDir });
  jobs.framescan = () => run("python", [join(KIT, "framescan.py"), FILE, timelinePath]);
  jobs.cutscan = () => run("python", [join(KIT, "cutscan.py"), FILE, timelinePath]);
}
const names = Object.keys(jobs);
const results = Object.fromEntries((await pool(names.map((n) => jobs[n]), 3)).map((r, i) => [names[i], r]));
const R = (k) => results[k];
const failed = (r) => r.code === -1 || r.code === -2;

// ------------------------------------------------------------------ 2. read them
// black (blackcheck.sh: 0.2 s at pix_th 0.10, a fade in the last second allowed)
{
  const r = R("black");
  const hits = [...(r.out + r.err).matchAll(/black_start:([\d.]+) black_end:([\d.]+)/g)].map((m) => [+m[1], +m[2]]);
  if (failed(r) || (r.code !== 0 && r.code !== 1)) add("black_frames", false, `not measured (exit ${r.code}: ${tail(r.err || r.out)})`, "none >= 0.2 s", { tool: "blackcheck.sh", measured: false });
  else add("black_frames", r.code === 0, hits.length ? hits : 0, "no black stretch >= 0.2 s (except the last 1 s)", { tool: "blackcheck.sh" });
}
// freezes (qa-check.py freezedetect -60 dB 0.5 s); its loudness/black verdicts are superseded by the checks here
{
  let rep = null;
  try { rep = JSON.parse(readFileSync(join(TMP, "qa-check.json"), "utf8")); } catch {}
  if (!rep) add("freezes", false, `not measured (${tail(R("qacheck").err || R("qacheck").out)})`, "none >= 2 s", { tool: "qa-check.py", measured: false });
  else {
    const fz = rep.issues.filter((i) => /Frozen frame/.test(i.problem)).map((i) => ({ from: i.start, to: i.end, s: r2(i.end - i.start) }))
      .filter((f) => f.from < DUR - OUTRO_S);                        // the outro is a still logo on purpose
    const long = fz.filter((f) => f.s >= 2.0);
    add("freezes", long.length === 0, { over_2s: long, all_over_0_5s: fz.length }, "no frozen picture >= 2.0 s (0.5 s stretches are listed, not failed)", { tool: "qa-check.py" });
  }
}
// cuts: min-shot (scene > 0.3). The appended outro is its own ~1 s shot at the very end - not a flash.
let CUTS = null;
{
  const r = R("minshot");
  const m = /MINSHOT-JSON (.+)/.exec(r.out);
  if (!m) add("flash_cuts", false, `not measured (exit ${r.code}: ${tail(r.err || r.out)})`, `every shot >= ${MIN_SHOT} s`, { tool: "min-shot.mjs", measured: false });
  else {
    const j = JSON.parse(m[1]);
    CUTS = j.cuts;
    const short = j.short.filter((s) => !(s.to >= DUR - 0.05 && s.from >= DUR - OUTRO_S - 0.2)).map((s) => ({ from: r2(s.from), to: r2(s.to), s: r2(s.len) }));
    // where the shot logic applies: a cut edit. An AI story plans sub-1.2 s shots; a fast-cut format (edit.minShot: 0) too.
    const applies = KIND !== "story" && edit?.minShot !== 0;
    add("flash_cuts", short.length === 0, { short, cuts: j.cuts.length }, `every shot >= ${MIN_SHOT} s (scene > 0.3)`,
      { tool: "min-shot.mjs", severity: applies ? sevOf("flash_cuts") : "soft", detail: applies ? undefined : `soft: ${KIND === "story" ? "AI story plans short shots; glitchcheck owns this" : "edit.minShot = 0"}` });
  }
}
// audio: ebur128 integrated + true peak, astats clipping, silencedetect gaps
{
  const s = R("audio").err;
  if (!A) {
    for (const n of ["loudness", "true_peak", "clipping", "silence_gaps"]) add(n, false, "NO AUDIO STREAM", "-", { measured: false });
  } else {
    const I = num(/Integrated loudness:\s*\n\s*I:\s*(-?[\d.]+|-inf)\s*LUFS/.exec(s)?.[1]);
    const TP = num(/True peak:\s*\n\s*Peak:\s*(-?[\d.]+|-inf)\s*dBFS/.exec(s)?.[1]);
    const ov = s.slice(s.lastIndexOf("Overall"));
    const peakDb = num(/Peak level dB:\s*(-?[\d.]+|-inf)/.exec(ov)?.[1]);
    const peakCount = num(/Peak count:\s*([\d.]+)/.exec(ov)?.[1]);
    add("loudness", I != null && Math.abs(I - LOUDNESS_TARGET) <= LOUDNESS_TOL, I, `${LOUDNESS_TARGET} LUFS ±${LOUDNESS_TOL} (integrated)`, { tool: "ffmpeg ebur128", measured: I != null });
    add("true_peak", TP != null && TP < TRUE_PEAK_MAX, TP, `< ${TRUE_PEAK_MAX} dBTP`, { tool: "ffmpeg ebur128", measured: TP != null });
    const clipped = peakDb != null && (peakDb > 0.05 || (peakDb >= -0.05 && (peakCount ?? 0) >= 3));
    add("clipping", peakDb != null && !clipped, { sample_peak_db: peakDb, samples_at_peak: peakCount }, "sample peak below 0 dBFS (or < 3 samples at full scale)", { tool: "ffmpeg astats", measured: peakDb != null });
    const starts = [...s.matchAll(/silence_start:\s*(-?[\d.]+)/g)].map((m) => +m[1]);
    const ends = [...s.matchAll(/silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)/g)].map((m) => [+m[1], +m[2]]);
    const gaps = starts.map((st, i) => ({ from: r2(Math.max(0, st)), to: r2(ends[i]?.[0] ?? DUR), s: r2(ends[i]?.[1] ?? DUR - st) }))
      .filter((g) => g.from < DUR - OUTRO_S && g.s >= SILENCE_GAP_S);
    add("silence_gaps", gaps.length === 0, gaps, `no stretch quieter than ${SILENCE_DB} dB for >= ${SILENCE_GAP_S} s (outside the outro)`, { tool: "ffmpeg silencedetect" });
  }
}
// logo (qa-logo.py, matched filter on the median of 8 frames)
{
  const r = R("logo");
  let j = null; try { j = JSON.parse(r.out.trim().split(/\r?\n/).pop()); } catch {}
  if (!j || j.error) add("logo", !EXPECT_LOGO, `not measured (${j?.error ?? tail(r.err)})`, "SA mark top right", { tool: "qa-logo.py", measured: false, severity: EXPECT_LOGO ? "hard" : "soft" });
  else add("logo", EXPECT_LOGO ? j.found : true, { found: j.found, by_place: j.by_place }, EXPECT_LOGO ? `SA mark top right (score >= ${j.score_min})` : "not required for this render (--expect-logo / edit.logo); reported only",
    { tool: "qa-logo.py", severity: EXPECT_LOGO ? sevOf("logo") : "soft" });
}
// duplicate adjacent shots: dHash (9x8 gray, 64 bits) of each shot's middle frame vs the next shot's middle frame
{
  const buf = R("hashes").out;
  if (!CUTS || !Buffer.isBuffer(buf) || buf.length < 72) add("duplicate_shots", false, "not measured", `adjacent shots differ (dHash distance > ${DUP_HAMMING})`, { measured: false });
  else {
    const nF = Math.floor(buf.length / 72);
    const hashAt = (t) => {
      const k = Math.max(0, Math.min(nF - 1, Math.round(t * 10)));
      const f = buf.subarray(k * 72, k * 72 + 72);
      const bits = [];
      for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) bits.push(f[y * 9 + x] > f[y * 9 + x + 1] ? 1 : 0);
      return { bits, flat: Math.max(...f) - Math.min(...f) < 12 };
    };
    const ham = (a, b) => a.bits.reduce((n, v, i) => n + (v !== b.bits[i]), 0);
    const bounds = [0, ...CUTS, DUR];
    const shots = bounds.slice(0, -1).map((b, i) => ({ from: b, to: bounds[i + 1] })).filter((s) => s.to - s.from >= 0.3 && s.from < DUR - OUTRO_S);
    const dups = [];
    for (let i = 0; i + 1 < shots.length; i++) {
      const a = hashAt((shots[i].from + shots[i].to) / 2), b = hashAt((shots[i + 1].from + shots[i + 1].to) / 2);
      if (a.flat || b.flat) continue;                                  // a flat card hashes to noise
      const d = ham(a, b);
      if (d <= DUP_HAMMING) dups.push({ at: r2(shots[i].to), distance: d });
    }
    add("duplicate_shots", dups.length === 0, { duplicates: dups, shots_compared: shots.length }, `adjacent shots differ (dHash distance > ${DUP_HAMMING} of 64)`);
  }
}
// captions vs speech (caption-sync.py)
if (CUES.path) {
  const r = R("capsync");
  let j = null; try { j = JSON.parse(/CAPTION-SYNC-JSON (.+)/.exec(r.out)[1]); } catch {}
  const sev = KIND === "story" ? "soft" : sevOf("caption_sync");
  if (!j || !j.measured) add("caption_sync", false, `not measurable (${tail(r.out || r.err, 2)})`, "on-words >= 70%, <= 2 captions over silence", { tool: "caption-sync.py", measured: false, severity: "soft" });
  else add("caption_sync", !j.flagged, { captions: j.n, on_words_pct: j.on_words, over_silence: j.over_silence, open_median_s: j.open_median, worst: j.bad, cues: CUES.source },
    "on-words >= 70% and <= 2 captions over silence", { tool: "caption-sync.py", severity: sev, detail: KIND === "story" ? "soft for AI stories: TTS over music, not validated as a gate" : undefined });
} else {
  add("caption_sync", true, `skipped: ${CUES.skip}`, "-", { tool: "caption-sync.py", measured: false, severity: "soft" });
}
// AI-story checks, only when timeline.json is this render's
if (story && !story.matches) {
  add("glitches", true, `skipped: timeline.json is a ${story.tl.DUR}s film, this file is ${r2(DUR)}s (an older/newer version)`, "-", { tool: "glitchcheck.py", measured: false, severity: "soft" });
} else if (story?.matches) {
  const g = R("glitch");
  const flags = [...g.out.matchAll(/GLITCH\?\s+([\d.]+)s[^\n]*/g)].map((m) => m[0].trim());
  add("glitches", g.code === 0, g.code === 0 || g.code === 1 ? flags : `not measured (exit ${g.code}: ${tail(g.err)})`, "no picture cut the plan did not ask for",
    { tool: "glitchcheck.py", measured: g.code === 0 || g.code === 1 });
  const f = R("framescan");
  add("frame_glitches", f.code === 0, tail(f.out, 3), "no flash frame or hard jump off a planned cut", { tool: "framescan.py", measured: f.code === 0 || f.code === 1 });
  const c = R("cutscan");
  add("cut_glitches", c.code === 0, tail(c.out, 4), "no double jump within 5 frames of a planned cut", { tool: "cutscan.py", measured: c.code === 0 || c.code === 1 });
}
{
  const r = R("audioscan");
  add("audio_clicks", r.code === 0, tail(r.out, 3), "no clicks or hard drop-outs", { tool: "audioscan.py", measured: r.code === 0 || r.code === 1 });
}
{
  const r = R("qafinal");
  add("qa_final_legacy", r.code === 0, tail(r.out.split("QA-FINAL")[1] ?? r.out, 4), "qa-final.mjs (title-card luma heuristic fails pill-less videos - soft)", { tool: "qa-final.mjs", measured: r.code === 0 || r.code === 1 });
}

// ------------------------------------------------------------------ 3. contact sheet (12 frames, outro excluded)
let sheet = null, sheetTimes = [];
if (!has("--no-sheet")) {
  const span = Math.max(0.5, DUR - (DUR > 6 ? 1.0 : 0));
  sheetTimes = Array.from({ length: 12 }, (_, i) => r2(((i + 0.5) * span) / 12));
  await pool(sheetTimes.map((t, i) => () => run(FF, ["-v", "error", "-y", "-ss", String(t), "-i", FILE, "-frames:v", "1", "-vf", "scale=270:-2", join(TMP, `s${String(i).padStart(2, "0")}.jpg`)])), 4);
  sheet = `${FILE}.qa.jpg`;
  const t = await run(FF, ["-v", "error", "-y", "-framerate", "1", "-i", join(TMP, "s%02d.jpg"), "-vf", "tile=4x3:margin=4:padding=4:color=black", "-frames:v", "1", "-q:v", "4", sheet]);
  if (t.code !== 0 || !existsSync(sheet)) { console.error(`(contact sheet failed: ${tail(t.err)})`); sheet = null; }
}

// ------------------------------------------------------------------ 4. verdict + record
const hardFail = checks.filter((c) => c.severity === "hard" && !c.pass);
const softFail = checks.filter((c) => c.severity === "soft" && !c.pass);
const pass = hardFail.length === 0;
const st = statSync(FILE);
const sha256 = await sha256File(FILE);
const needs = [
  "STORY: the opening creates a question in the first 2 s; every retained exchange advances it; the ending pays off",
  "HOOK: opens on a human (face / reaction / line), never an empty street",
  "STYLE: matches the format preset (captions look, title, grade, logo + 1 s outro) - see formats/*.md",
  "FACTS: every number, name, map label and graphic is correct (nothing here reads them)",
  "WORDING: read every caption as English; translations are timing-verified only, never wording-verified",
  "COLOUR: skin tone and range look right (LESSONS 57: a contact sheet cannot see a range bug; the probe can)",
  "TONE: nothing negative, everyone treated well; COMPILATION-ORDER diversity if it is a compilation",
].map((item) => ({ item, measured: false, look_at: sheet ? basename(sheet) : "the render" }));
const record = {
  gate_version: GATE_VERSION, file: FILE, name: basename(FILE), sha256, size: st.size,
  created: new Date().toISOString(), file_mtime: new Date(st.mtimeMs).toISOString(),
  duration_s: r2(DUR), mode: MODE, kind: KIND, slug: slug ?? null, edit: editPath ?? null, expect_logo: EXPECT_LOGO, expect_logo_why: EXPECT_LOGO_WHY,
  cues: CUES.path ? { source: CUES.source, path: CUES.path.startsWith(TMP) ? "(built from timeline.json)" : CUES.path } : { skipped: CUES.skip },
  standard: { loudness_lufs: LOUDNESS_TARGET, loudness_tol_lu: LOUDNESS_TOL, true_peak_max_dbtp: TRUE_PEAK_MAX, min_shot_s: MIN_SHOT,
    silence_gap_s: SILENCE_GAP_S, size: `${EXP_W}x${EXP_H}`, fps: EXP_FPS, length_s: [MIN_LEN, MAX_LEN] },
  checks, hard_failures: hardFail.map((c) => c.name), soft_failures: softFail.map((c) => c.name), pass,
  needs_human_look: needs, contact_sheet: sheet, contact_sheet_times_s: sheetTimes, runtime_s: r2((Date.now() - t0) / 1000),
};
writeFileSync(qaJsonPath(FILE), JSON.stringify(record, null, 2), "utf8");
rmSync(TMP, { recursive: true, force: true });

const show = (v) => (typeof v === "string" ? v : JSON.stringify(v)).slice(0, 110);
for (const c of checks) {
  const mark = c.pass ? "ok  " : c.severity === "hard" ? "FAIL" : "warn";
  console.log(`${mark} ${c.severity.padEnd(4)} ${c.name.padEnd(17)} ${show(c.value)}${c.pass ? "" : `   (want ${show(c.threshold)})`}`);
}
console.log(`\n${pass ? "PASS" : "FAIL"} - ${hardFail.length} hard failure(s)${hardFail.length ? ": " + hardFail.map((c) => c.name).join(", ") : ""}; ${softFail.length} soft warning(s)${softFail.length ? ": " + softFail.map((c) => c.name).join(", ") : ""}`);
console.log(`record : ${qaJsonPath(FILE)}`);
if (sheet) console.log(`sheet  : ${sheet}   <- LOOK at it: story, hook, style, facts, wording, colour are NOT measured`);
console.log(`took ${record.runtime_s}s`);
process.exitCode = pass ? 0 : 1;
