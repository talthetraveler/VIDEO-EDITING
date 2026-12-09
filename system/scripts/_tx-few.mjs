// Transcribe a few named clips with Groq (word timings), cached as JSON next to the corpus. node _tx-few.mjs <outdir> <file>...
import { loadEnv, extractAudio, groqTranscribe, GROQ_LARGE } from "./lib/stt.mjs"; import { existsSync, writeFileSync } from "node:fs"; import { basename, join } from "node:path";
loadEnv(); const [out, ...files] = process.argv.slice(2);
for (const f of files) { const o = join(out, basename(f) + ".json"); if (existsSync(o)) { console.log("cached", o); continue; }
  const wav = join(out, basename(f) + ".wav"); extractAudio(f, wav);
  try { const r = await groqTranscribe(wav, { model: GROQ_LARGE, words: true }); writeFileSync(o, JSON.stringify(r)); console.log("==", basename(f), (r.text || "").slice(0, 900)); } catch (e) { console.log("FAIL", f, e.message); } }
