// Tal 2026-11-10: "you can use Groq to transcribe all the clips you haven't transcribed."
// Reads A:/COPY 12 only. For every video not already in A:/CLAUDE WORK/transcribe/corpus/*.txt, extract mono 16 kHz audio
// (first 20 min max) and send it to Groq; append "[folder/file · dur s] text" to corpus-extra/<top folder>.txt. Resumable.
import { execFileSync } from "node:child_process";
import { readdirSync, readFileSync, statSync, existsSync, appendFileSync } from "node:fs";
import { join, relative, basename, extname } from "node:path";
const { groqTranscribe } = await import("file:///C:/Users/taldo/Downloads/videos%20to%20edit/system/scripts/lib/stt.mjs");
const ROOT = "A:/COPY 12", OUT = "A:/CLAUDE WORK/transcribe/corpus-extra/", TMP = OUT + "_g.flac";
const lines = readdirSync("A:/CLAUDE WORK/transcribe/corpus").map(f => readFileSync("A:/CLAUDE WORK/transcribe/corpus/" + f, "utf8")).join("\n").toLowerCase().split("\n");
const done = new Set(readdirSync(OUT).filter(f => f.endsWith(".txt")).flatMap(f => readFileSync(OUT + f, "utf8").split("\n").map(l => (l.match(/^\[([^·\]]+)/) || [])[1]?.trim().toLowerCase()).filter(Boolean)));
const byName = new Map(); for (const l of lines) { const m = l.match(/([\w\-\.()]+\.(mp4|mov|insv|mts))/g); if (m) for (const n of m) { if (!byName.has(n)) byName.set(n, []); byName.get(n).push(l); } }
const top = p => p.split("/")[0].toLowerCase().replace(/^a\.? /, "").trim();
function* walk(d) { for (const e of readdirSync(d, { withFileTypes: true })) { const p = join(d, e.name); if (e.isDirectory()) yield* walk(p); else if (/\.(mp4|mov|insv|mts)$/i.test(e.name) && !/^LRV_/i.test(e.name)) yield p; } }
let n = 0, skip = 0;
for (const p of walk(join(ROOT, "georgia"))) {
  const rel = relative(ROOT, p).split(String.fromCharCode(92)).join("/"), name = basename(p).toLowerCase(), t = top(rel);
  const hits = byName.get(name) || []; if (hits.some(l => l.includes(t.split(" ")[0]))) { skip++; continue; }
  if (done.has(rel.toLowerCase())) continue;
  let dur = 0; try { dur = +execFileSync("ffprobe", ["-v","error","-show_entries","format=duration","-of","csv=p=0",p]).toString().trim(); } catch {}
  if (!(dur > 1.5)) continue;
  try { execFileSync("ffmpeg", ["-v","error","-y","-t","1200","-i",p,"-vn","-ac","1","-ar","16000","-c:a","flac",TMP]); } catch { continue; }
  let txt = ""; try { const r = await groqTranscribe(TMP, {}); txt = (r.text || "").replace(/\s+/g, " ").trim(); } catch (e) { txt = "(groq error)"; }
  appendFileSync(OUT + rel.split("/")[0].replace(/[^\w\- ,.]/g, "_") + ".txt", `[${rel} · ${dur.toFixed(0)}s] ${txt}\n`);
  if (++n % 25 === 0) console.log(new Date().toTimeString().slice(0, 5), "transcribed", n, "skipped(already in corpus)", skip);
}
console.log("DONE transcribed", n, "skipped", skip);
