// rendercheck.mjs <render.mp4> <out.json> - re-transcribe the RENDERED audio with Groq (words), then compare every word
// with the source words at their film times (filmwords.json): a missing / changed / shifted word at a join = a glitch.
import { loadEnv, groqTranscribe } from "../../../scripts/lib/stt.mjs";
import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";
const [render, out] = process.argv.slice(2);
loadEnv();
const wav = out.replace(/\.json$/, ".flac");
execFileSync("ffmpeg", ["-v", "error", "-y", "-i", render, "-ac", "1", "-ar", "16000", wav]);
const r = await groqTranscribe(wav, { words: true, language: "en" });
const got = (r.words || []).map((w) => ({ w: String(w.word).trim(), s: +w.start, e: +w.end }));
const want = JSON.parse(readFileSync(new URL("../filmwords.json", import.meta.url), "utf8"));
const norm = (x) => x.toLowerCase().replace(/[^a-z0-9']/g, "");
// align by greedy match within +-0.6 s
let j = 0; const rows = [];
for (const w of want) {
  let hit = null;
  for (let k = Math.max(0, j - 3); k < Math.min(got.length, j + 8); k++) {
    if (norm(got[k].w) === norm(w.w) && Math.abs(got[k].s - w.t) < 0.6) { hit = k; break; }
  }
  if (hit !== null) { rows.push({ word: w.w, film: w.t, got: got[hit].s, d: +(got[hit].s - w.t).toFixed(2) }); j = hit + 1; }
  else rows.push({ word: w.w, film: w.t, got: null, near: got.filter((g) => Math.abs(g.s - w.t) < 0.5).map((g) => g.w).join(" ") });
}
writeFileSync(out, JSON.stringify({ text: r.text, words: got, rows }, null, 1));
const miss = rows.filter((x) => x.got === null);
console.log(`${want.length} source words, ${got.length} heard, ${miss.length} not matched`);
for (const m of miss) console.log(`  MISS ${m.film.toFixed(2)} "${m.word}"  heard nearby: ${m.near}`);
