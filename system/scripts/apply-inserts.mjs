#!/usr/bin/env node
// APPLY-INSERTS — the INSERTS track: motion-graphics inserts (maps, numbers, flags, cards) laid on a build-edit film,
// each landing ON its word, each with its own SFX at -7 dB under the voice. Runs AFTER build-edit and BEFORE
// phrase-captions / stamp-logo, and never touches build-edit (a separate post-composite step).
//
//   node system/scripts/apply-inserts.mjs <slug> [--spec edit-v2.json] [--in film.mp4] [--out film.mp4]
//                                         [--stills] [--dry] [--force] [--quality draft|looks|delivery]
//
// edit.json (or --spec):
//   "inserts": [
//     { "at": 12.4 | {"beat": 3, "word": "Nazareth", "nth": 1} | {"word": "Israel"} | {"beat": 3, "sec": 1.2},
//       "dur": 2.8,                    // optional: the component's own default otherwise
//       "kind": "map-flyto|big-number|counter|waffle|timeline|kinetic-headline|lower-third|flag-pop|quote-card|receipt-card|photo-pop|custom",
//       "props": { ... },              // per kind, skills/tal-video-editor/MOTION.md
//       "layout": "full|overlay|pip|top|bottom",   // optional, the component knows its default
//       "engine": "hyperframes|remotion",          // optional, hyperframes by default
//       "sfx": "<library id>" | [{"id": "...", "t": 0.3}] | false,  // optional, the component's own SFX otherwise
//       "sfxDb": 0,                    // optional trim on top of the -7 dB-under-voice rule
//       "lead": 0.06,                  // seconds the insert starts BEFORE the word onset (its entrance lands on the word)
//       "nocap": true|false,           // optional: drop captions under it (cards default true; lower-third/flag false)
//       "blurBehind": true|false }     // optional: blur + dim the footage under it (quote/receipt cards default true)
//   ]
//
// WORD TIMING: "word" resolves exactly as phrase-captions.py resolves its "pops": the beat's film offset (sum of the
// rendered beats_*/NN.mp4 lengths) + the word's WhisperX onset in that clip's transcript, minus the beat's in-point.
// When the clip is not in English the word is looked up in the English wording the captions use (projects/<slug>/
// phrases.json, then _frameio/cache/translate/<id>.json), placed inside its phrase by character position (logged as
// "approx"), and finally in a previous cues.json.
// OUTPUT: <out>_INS_RAW.mp4 next to the film (the film itself is never overwritten) + projects/<slug>/inserts.resolved.json
// (source, output, every window). phrase-captions.py reads that file: it captions the _INS film when it is newer than
// the RAW, and drops captions inside "nocap" windows (never a white caption on a white card).
import { existsSync, readFileSync, writeFileSync, readdirSync, statSync, mkdirSync, statfsSync } from "node:fs";
import { join, resolve, basename, dirname, isAbsolute } from "node:path";
import { spawnSync } from "node:child_process";
import { renderInsert, FF, FP, ROOT, lowPriority, run } from "./inserts-lib.mjs";

const argv = process.argv.slice(2);
const slug = argv[0];
const opt = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : undefined; };
const has = (k) => argv.includes(k);
if (!slug || slug.startsWith("--")) { console.error("usage: node system/scripts/apply-inserts.mjs <slug> [--spec edit.json] [--in film] [--out film] [--stills] [--dry]"); process.exit(2); }
lowPriority();
const P = join(ROOT, "projects", slug);
const CACHE = join(ROOT, "projects/_frameio/cache");
const specPath = opt("--spec") ? (isAbsolute(opt("--spec")) ? opt("--spec") : join(P, opt("--spec"))) : join(P, "edit.json");
const cfg = JSON.parse(readFileSync(specPath, "utf8"));
const inserts = cfg.inserts || [];
if (!inserts.length) { console.log("no inserts in", specPath); process.exit(0); }
const film = opt("--in") ? resolve(P, opt("--in")) : join(P, cfg.out);
if (!existsSync(film)) { console.error("missing film", film); process.exit(2); }
const outFile = opt("--out") ? resolve(P, opt("--out")) : join(dirname(film), basename(film).replace(/(_RAW)?\.mp4$/i, (m, r) => (r ? "_INS_RAW.mp4" : "_INS.mp4")));
if (resolve(outFile) === resolve(film)) { console.error("refusing to overwrite the source film"); process.exit(2); }

const sh = (bin, args) => spawnSync(bin, args, { encoding: "utf8", windowsHide: true, maxBuffer: 1 << 26 });
const dur = (f) => +sh(FP, ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout.trim();
const norm = (w) => String(w || "").toLowerCase().replace(/[^\p{L}\p{N}']/gu, "");

// ------------------------------------------------------------------------------------ beats -> film offsets
const nb = (cfg.beats || []).length;
const bdirs = readdirSync(P).filter((d) => d.startsWith("beats_") && statSync(join(P, d)).isDirectory())
  .map((d) => ({ d, n: readdirSync(join(P, d)).filter((f) => /^\d+\.mp4$/.test(f)).length, m: statSync(join(P, d)).mtimeMs }))
  .sort((a, b) => b.m - a.m);
const BD = (bdirs.find((x) => x.n === nb) || bdirs[0])?.d;
const BEATS = {};
let off = 0;
if (BD && nb) {
  for (let n = 1; n <= nb; n++) {
    const b = cfg.beats[n - 1], push = (b[6] || {}), f = join(P, BD, `${String(n).padStart(2, "0")}.mp4`);
    const d = existsSync(f) ? dur(f) : 0;
    BEATS[n] = { off, A: push.audio?.at ?? b[1], d, aid: push.audio?.id ?? b[0] };
    off += d;
  }
}
const FILM_DUR = dur(film);
if (nb && Math.abs(off - FILM_DUR) > 0.3) console.warn(`  !! beats (${BD}) add up to ${off.toFixed(2)} s, the film is ${FILM_DUR.toFixed(2)} s - word times may be off`);

const tcache = {};
const transcript = (aid) => (tcache[aid] ??= existsSync(join(CACHE, "transcripts", `${aid}.json`)) ? JSON.parse(readFileSync(join(CACHE, "transcripts", `${aid}.json`), "utf8")) : null);
const hand = existsSync(join(P, "phrases.json")) ? JSON.parse(readFileSync(join(P, "phrases.json"), "utf8")) : {};
function englishPhrases(aid) {
  const k = Object.keys(hand).find((k) => aid.startsWith(k) || k.startsWith(aid.slice(0, 8)));
  if (k) return hand[k];
  const tf = join(CACHE, "translate", `${aid}.json`);
  if (existsSync(tf)) { const t = JSON.parse(readFileSync(tf, "utf8")); return Array.isArray(t) ? t : t.segments || t.phrases || []; }
  return [];
}
function wordInBeat(n, word, nth = 1) {
  const B = BEATS[n]; if (!B) return null;
  const key = norm(word), t = transcript(B.aid);
  const hits = (t?.words || []).filter((w) => w.start >= B.A - 0.05 && w.start <= B.A + B.d && norm(w.word) === key).sort((a, b) => a.start - b.start);
  if (hits.length >= nth) return { t: B.off + hits[nth - 1].start - B.A, how: `beat ${n} word '${word}' (${t.aligned ? "aligned" : "whisper"})` };
  // the English wording the captions use, for a clip that is not in English
  const ph = englishPhrases(B.aid).filter((s) => s.start >= B.A - 0.6 && s.start <= B.A + B.d).sort((a, b) => a.start - b.start);
  let seen = 0;
  for (const s of ph) {
    const ws = String(s.text).split(/\s+/);
    for (let i = 0; i < ws.length; i++) if (norm(ws[i]) === key && ++seen === nth) {
      const pos = ws.slice(0, i).join(" ").length / Math.max(1, String(s.text).length);
      return { t: B.off + s.start + pos * (s.end - s.start) - B.A, how: `beat ${n} word '${word}' in phrase "${s.text}" (approx, by character position)` };
    }
  }
  return null;
}
function resolveAt(a) {
  if (typeof a === "number") return { t: a, how: "film seconds" };
  if (a && typeof a === "object") {
    if (a.beat && a.sec != null) return BEATS[a.beat] ? { t: BEATS[a.beat].off + a.sec, how: `beat ${a.beat} + ${a.sec}s` } : null;
    if (a.word && a.beat) return wordInBeat(a.beat, a.word, a.nth || 1);
    if (a.word) {
      let seen = 0;
      for (let n = 1; n <= nb; n++) for (let k = 1; ; k++) { const r = wordInBeat(n, a.word, k); if (!r) break; if (++seen === (a.nth || 1)) return r; }
      // last resort: a previous caption pass (cues.json words with their film onsets)
      const cf = join(P, "cues.json");
      if (existsSync(cf)) for (const c of JSON.parse(readFileSync(cf, "utf8")).cues || []) {
        const ws = String(c.text).split(/\s+/); const i = ws.findIndex((w) => norm(w) === norm(a.word));
        if (i >= 0 && c.wst?.[i] != null) return { t: c.wst[i], how: `cues.json '${a.word}'` };
      }
    }
  }
  return null;
}

// ------------------------------------------------------------------------------------ resolve + render
const free = statfsSync(dirname(outFile)); const freeGB = (free.bavail * free.bsize) / 1e9;
if (freeGB < 3) { console.error(`only ${freeGB.toFixed(1)} GB free on the output disk - stop (CLAUDE.md: check free disk before every render)`); process.exit(2); }
const plan = [];
for (const [i, ins] of inserts.entries()) {
  const r = resolveAt(ins.at);
  if (!r) { console.error(`  !! insert ${i} (${ins.kind}): could not resolve at=${JSON.stringify(ins.at)} - SKIPPED`); continue; }
  plan.push({ i, ins, word: r.t, how: r.how, start: Math.max(0, r.t - (ins.lead ?? 0.06)) });
}
console.log(`${plan.length}/${inserts.length} inserts resolved on ${basename(film)} (${FILM_DUR.toFixed(2)} s, beats ${BD || "-"})`);
if (has("--dry")) {                        // timing only: nothing is rendered
  for (const p of plan) console.log(`  [${p.i}] ${p.ins.kind.padEnd(16)} word ${p.word.toFixed(2)} s -> starts ${p.start.toFixed(2)} s  <- ${p.how}`);
  process.exit(0);
}
// FACE-AWARE PLACEMENT (2026-12-09 proof: the default flag-pop sat on the shop owner's face). scripts/face-eyes.py
// (CenterFace, the detector effect.mjs trusts) measures the face over the insert's window; a flag goes BESIDE it, a
// headline / big number moves above or below it when there is room. Explicit props.x/props.y or ins.anchorY win.
function face(at, len) {
  const r = sh("python", [join(ROOT, "scripts/face-eyes.py"), film, at.toFixed(2), (at + len).toFixed(2), "5"]);
  try { const j = JSON.parse(r.stdout.trim().split(/\r?\n/).pop()); return j.found >= 2 ? j : null; } catch { return null; }
}
function placeAroundFace(p) {
  const ins = p.ins, k = ins.kind, pr = ins.props || {};
  if (ins.avoidFace === false || (ins.layout || "overlay") !== "overlay") return ins;
  if (k === "flag-pop" && pr.x == null && pr.y == null) {
    const f = face(p.start, ins.dur ?? 1.8); if (!f) return ins;
    const L = f.cx - f.w / 2, R = 1 - (f.cx + f.w / 2);
    let x = 0.5, y = Math.min(0.55, Math.max(0.28, (f.top + f.bot) / 2));
    if (Math.max(L, R) >= 0.37) x = R >= L ? Math.min(0.72, f.cx + f.w / 2 + 0.21) : Math.max(0.28, f.cx - f.w / 2 - 0.21);
    else y = Math.min(0.58, f.bot + 0.1);
    console.log(`  [${p.i}] flag-pop beside the face (face x ${f.cx.toFixed(2)} y ${f.top.toFixed(2)}-${f.bot.toFixed(2)}) -> x ${x.toFixed(2)} y ${y.toFixed(2)}`);
    return { ...ins, props: { ...pr, x: +x.toFixed(3), y: +y.toFixed(3) } };
  }
  if ((k === "kinetic-headline" || k === "big-number") && ins.anchorY == null) {
    const f = face(p.start, ins.dur ?? 2.6); if (!f) return ins;
    const half = k === "big-number" ? 300 : 360, top = f.top * 1920, bot = f.bot * 1920, Y = 820;
    if (Y + half < top || Y - half > bot) return ins;                         // already clear of the face
    const below = bot + half + 30, above = top - half - 30;
    const anchorY = below <= 1180 ? below : above >= 300 ? above : null;     // stay out of the caption band / top UI
    if (anchorY == null) { console.log(`  [${p.i}] ${k}: the face fills the frame (${f.top.toFixed(2)}-${f.bot.toFixed(2)}) - stays centred over its dim`); return ins; }
    console.log(`  [${p.i}] ${k} moved off the face -> anchorY ${Math.round(anchorY)}`);
    return { ...ins, anchorY: Math.round(anchorY) };
  }
  return ins;
}

const done = [];
for (const p of plan) {
  p.ins = placeAroundFace(p);
  const t0 = Date.now();
  const r = await renderInsert(p.ins, { quality: opt("--quality"), force: has("--force"), under: { film, at: p.start } });
  const end = Math.min(FILM_DUR, p.start + r.dur);
  console.log(`  [${p.i}] ${p.ins.kind.padEnd(16)} ${p.start.toFixed(2)}-${end.toFixed(2)} s  ${r.layout}${r.nocap ? " nocap" : ""}${r.blurBehind ? " blur" : ""}  ${r.cached ? "cached" : `rendered ${r.renderSec}s`}  <- ${p.how}`);
  done.push({ ...p, r, end, wallSec: +((Date.now() - t0) / 1000).toFixed(1) });
}
for (let a = 0; a < done.length; a++) for (let b = a + 1; b < done.length; b++)
  if (done[a].start < done[b].end && done[b].start < done[a].end) console.warn(`  !! inserts ${done[a].i} and ${done[b].i} overlap`);
// ------------------------------------------------------------------------------------ loudness: SFX at -7 dB under the voice
function filmLUFS(f) {
  const r = sh(FF, ["-hide_banner", "-nostats", "-i", f, "-map", "0:a:0", "-af", "ebur128", "-f", "null", "-"]);
  const m = [...(r.stderr || "").matchAll(/I:\s+(-?[\d.]+) LUFS/g)].pop();
  return m ? +m[1] : -16;
}
const sfxLvl = {};
function sfxPeakRms(f) {           // loudest 50 ms RMS window of the cue (a short hit has no gated LUFS)
  if (sfxLvl[f] != null) return sfxLvl[f];
  const r = sh(FF, ["-hide_banner", "-nostats", "-i", f, "-af", "astats=measure_overall=RMS_peak:measure_perchannel=none:length=0.05", "-f", "null", "-"]);
  const m = (r.stderr || "").match(/RMS peak dB:\s*(-?[\d.]+|-inf)/);
  return (sfxLvl[f] = m && m[1] !== "-inf" ? +m[1] : -20);
}
const VOICE = filmLUFS(film);

// ------------------------------------------------------------------------------------ one ffmpeg pass
const inputs = ["-i", film];
let fc = [], cur = "[0:v]", k = 1, audio = ["[0:a]"], ai = 0;
const blurs = done.filter((d) => d.r.blurBehind);
if (blurs.length) { fc.push(`[0:v]split=${blurs.length + 1}[vb0]${blurs.map((_, j) => `[bsrc${j}]`).join("")}`); cur = "[vb0]"; }
blurs.forEach((d, j) => {
  const S = d.start.toFixed(3), E = d.end.toFixed(3);
  fc.push(`[bsrc${j}]trim=start=${S}:end=${E},setpts=PTS-STARTPTS+${S}/TB,boxblur=26:3,eq=brightness=-0.07:saturation=0.8,format=yuva420p,` +
    `fade=t=in:st=${S}:d=0.22:alpha=1,fade=t=out:st=${(d.end - 0.28).toFixed(3)}:d=0.28:alpha=1[blur${j}]`);
  fc.push(`${cur}[blur${j}]overlay=0:0:eof_action=pass[vbl${j}]`); cur = `[vbl${j}]`;
});
const sfxPlaced = [];
for (const d of done) {
  inputs.push("-i", d.r.file);
  const S = d.start.toFixed(3), E = d.end.toFixed(3), n = k++;
  const alpha = d.r.alpha ? "" : `,format=yuva420p,fade=t=in:st=${S}:d=0.12:alpha=1,fade=t=out:st=${(d.end - 0.16).toFixed(3)}:d=0.16:alpha=1`;
  fc.push(`[${n}:v]trim=duration=${(d.end - d.start).toFixed(3)},setpts=PTS-STARTPTS+${S}/TB${alpha}[ins${n}]`);
  fc.push(`${cur}[ins${n}]overlay=0:0:eof_action=pass:enable='between(t,${S},${E})'[v${n}]`); cur = `[v${n}]`;
  for (const s of d.r.sfx || []) {
    // a hit or whoosh is shifted so its PEAK lands on the cue; a long build-up (a tick run, a riser: attack > 0.35 s) starts on it
    const at = d.start + s.t - ((s.attack_ms || 0) <= 350 ? (s.attack_ms || 0) / 1000 : 0);
    if (at >= FILM_DUR - 0.05) continue;
    const g = Math.max(-30, Math.min(6, VOICE - 7 - sfxPeakRms(s.path) + (d.ins.sfxDb ?? 0)));
    inputs.push("-i", s.path); const m = k++;
    const ms = Math.max(0, Math.round(at * 1000));
    fc.push(`[${m}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=${g.toFixed(1)}dB,adelay=${ms}|${ms}[s${ai}]`);
    audio.push(`[s${ai++}]`);
    sfxPlaced.push({ insert: d.i, id: s.id, at: +at.toFixed(3), gainDb: +g.toFixed(1), licence: s.licence });
  }
}
fc.push(`${cur}format=yuv420p[vout]`);
if (audio.length > 1) fc.push(`${audio.join("")}amix=inputs=${audio.length}:duration=first:dropout_transition=0:normalize=0[aout]`);
const args = ["-v", "error", "-y", ...inputs, "-filter_complex", fc.join(";"), "-map", "[vout]", "-map", audio.length > 1 ? "[aout]" : "0:a?",
  "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
  "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", outFile];
const t0 = Date.now();
run(FF, args);
const compSec = +((Date.now() - t0) / 1000).toFixed(1);
const od = dur(outFile);
console.log(`composited ${done.length} inserts + ${sfxPlaced.length} sfx in ${compSec}s -> ${outFile} (${od.toFixed(2)} s; voice ${VOICE} LUFS, sfx at voice -7 dB)`);
if (Math.abs(od - FILM_DUR) > 0.1) console.warn(`  !! output ${od.toFixed(2)} s vs film ${FILM_DUR.toFixed(2)} s`);

const resolved = {
  built: new Date().toISOString(), spec: basename(specPath), source: basename(film), sourceSize: statSync(film).size, sourceMtimeMs: statSync(film).mtimeMs,
  output: basename(outFile), voiceLUFS: VOICE, compositeSec: compSec,
  windows: done.map((d) => ({ i: d.i, kind: d.ins.kind, word: +d.word.toFixed(3), at: +d.start.toFixed(3), to: +d.end.toFixed(3), layout: d.r.layout, nocap: !!d.r.nocap, blurBehind: !!d.r.blurBehind,
    how: d.how, file: d.r.file, cached: d.r.cached, renderSec: d.r.renderSec, engine: d.ins.engine || "hyperframes" })),
  sfx: sfxPlaced,
};
writeFileSync(join(P, "inserts.resolved.json"), JSON.stringify(resolved, null, 1));

// ------------------------------------------------------------------------------------ stills at every insert (LOOK at them)
if (has("--stills")) {
  const SD = join(P, "_review", "inserts"); mkdirSync(SD, { recursive: true });
  for (const d of done) for (const [tag, t] of [["word", d.word + 0.15], ["mid", (d.start + d.end) / 2]]) {
    const f = join(SD, `${String(d.i).padStart(2, "0")}-${d.ins.kind}-${tag}.jpg`);
    sh(FF, ["-v", "error", "-y", "-ss", t.toFixed(3), "-i", outFile, "-frames:v", "1", "-q:v", "3", f]);
    console.log("  still", f);
  }
}
