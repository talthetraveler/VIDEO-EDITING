// Find Tal's "hi my name is Tal... Georgia by horseback" Sony line (2026-11-10). Reads only; first 25 s of each untranscribed Sony clip -> Groq.
import { execFileSync } from "node:child_process";
import { readdirSync, readFileSync, existsSync, writeFileSync, appendFileSync } from "node:fs";
const { groqTranscribe } = await import("file:///C:/Users/taldo/Downloads/videos%20to%20edit/system/scripts/lib/stt.mjs");
const SRC = "A:/COPY 12/georgia/sony clips/", W = "A:/CLAUDE WORK/reels/shorts/work/georgia-sony-scan/";
const corpus = readFileSync("A:/CLAUDE WORK/transcribe/corpus/Georgia.txt", "utf8");
const files = readdirSync(SRC).filter(f => /\.mp4$/i.test(f) && !corpus.includes(f));
console.log("untranscribed", files.length);
for (const f of files) {
  const out = W + f + ".txt"; if (existsSync(out)) continue;
  const a = W + "a.flac";
  try { execFileSync("ffmpeg", ["-v","error","-y","-t","25","-i",SRC+f,"-vn","-ac","1","-ar","16000","-c:a","flac",a]); } catch { writeFileSync(out, "(no audio)"); continue; }
  let t = ""; try { const r = await groqTranscribe(a, { language: "en" }); t = (r.text || "").trim(); } catch (e) { t = "(err) " + String(e.message).slice(0, 80); }
  writeFileSync(out, t);
  if (/name|horse|georgia/i.test(t)) { appendFileSync(W + "HITS.txt", `${f}: ${t.slice(0, 200)}\n`); console.log("HIT", f, t.slice(0, 120)); }
}
console.log("done");
