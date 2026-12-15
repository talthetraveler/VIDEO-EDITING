#!/usr/bin/env node
// TAL'S OUTRO, ready to join onto a video.  (make-outro.mjs, 2026-12-15: NO JUDDER)
//
// 2026-12-15 (AUDIT-2026-12-15 item 4): his file is 25 fps motion inside a 30 fps container (a repeated frame every 6th). The
// 12-06 hand rebuild (outro-efafcbe042.mp4) still had a frozen frame at 0.60 s, and make-outro.mjs itself would rebuild the
// JUDDERING version from scratch on --force or a new source. Here the repeats are dropped (mpdecimate), the 25 unique frames a
// second are put back on their own clock, and motion-interpolated to 30 fps (minterpolate mci): 30 different frames a second.
// Cached as outro2-<key>.mp4 next to the old one (the old make-outro.mjs only ever deletes outro-*.mp4, so the two never clash).
//
//   node scripts/make-outro.mjs [--force]   -> prints the path of the joinable outro, or nothing (exit 3) if none
//
// Section 11: "after he says bye, every video ends on his animated Social Accords logo outro." The outro is HIS
// file. Tal, 2026-10-21, on one designed here from the logo: "forget that, I'll give you the outro file." So
// there is no built-in outro: drop his file at assets/brand/ as social-accords-outro.<mp4|mov|webm> and it is
// used from then on. Until it is there, no outro is added anywhere (stamp-logo.py says so).
//
// His file is not touched. A copy is conformed once to the house format (1080x1920 fitted on black, 30 fps CFR,
// limited-range yuv420p, stereo AAC 48 kHz - a silent track if it has none) so it joins any cut, and reused,
// keyed by the file's bytes, until he replaces it.
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync } from "node:fs";
import { join } from "node:path";
import { execFileSync } from "node:child_process";

const ROOT = "C:/Users/taldo/Downloads/videos to edit/system";
const BRAND = join(ROOT, "../assets/brand");
const src = ["mp4", "mov", "webm", "MP4", "MOV"].map((e) => join(BRAND, `social-accords-outro.${e}`)).find(existsSync);
if (!src) process.exit(3);

// Tal, 2026-11-26: "new rule, the ending screens should only be one second." His 5 s file is cut to its FIRST second: the gold
// flash and the logo landing (clear from 0.6 s). The length is part of the cache key, so the old 5 s copy is never reused.
const SECONDS = 1.8;          // Tal 2026-12-15 (Sapir V4): "for more stories ... a 1 second ... a glitch. It's way too fast." -> 1.8 s, joined by a 0.35 s cross-fade in append-outro.sh
const key = createHash("sha1").update(readFileSync(src)).update(`len=${SECONDS}|interp=mci-v1`).digest("hex").slice(0, 10);
const DIR = join(ROOT, "projects/_brand");
const out = join(DIR, `outro2-${key}.mp4`);
if (existsSync(out) && statSync(out).size > 0 && !process.argv.includes("--force")) { console.log(out); process.exit(0); }

mkdirSync(DIR, { recursive: true });
const hasAudio = execFileSync("ffprobe", ["-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", src],
  { encoding: "utf8" }).trim() !== "";
const hdr = /arib-std-b67|smpte2084/.test(execFileSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries",
  "stream=color_transfer", "-of", "csv=p=0", src], { encoding: "utf8" }));
// HDR phone export -> SDR as neutrally as possible (section 11). FIT, not crop: an outro is a graphic, and cropping
// a landscape file to 9:16 would cut its logo; it sits whole on black instead. Range + colour fields are tagged in
// the graph (ffmpeg 9 writes the range only with all four set - stamp-logo.py, 2026-10-21).
const tone = hdr ? "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv," : "";
const DEJUDDER = "mpdecimate=hi=64*2:lo=64*1:frac=0.33,setpts=N/25/TB,fps=25,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,";
const vf = `${DEJUDDER}${tone}scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos:out_range=tv,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,` +
  "fps=30,setsar=1,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709";
execFileSync("ffmpeg", ["-v", "error", "-y", "-i", src,
  ...(hasAudio ? [] : ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]),
  "-map", "0:v:0", "-map", hasAudio ? "0:a:0" : "1:a", ...(hasAudio ? [] : ["-shortest"]),
  "-t", String(SECONDS), "-af", `afade=t=out:st=${SECONDS - 0.15}:d=0.15`,
  "-vf", vf, "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-color_range", "tv",
  "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", out]);
for (const f of readdirSync(DIR)) if (/^outro2-[0-9a-f]+\.mp4$/.test(f) && join(DIR, f) !== out) rmSync(join(DIR, f));
console.log(out);
