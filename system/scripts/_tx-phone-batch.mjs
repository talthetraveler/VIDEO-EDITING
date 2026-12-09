// Background: transcribes every phone clip in A:/CLAUDE WORK/transcribe/phone-todo.json with Groq (cached, resumable, silent clips skipped).
// Output A:/CLAUDE WORK/transcribe/extra/<country>/<file>.json  {path, language, duration, text, segments, words}
import { loadEnv, extractAudio, groqTranscribe, looksSilent, GROQ_TURBO } from "./lib/stt.mjs"; import { existsSync, mkdirSync, writeFileSync, readFileSync, unlinkSync, appendFileSync } from "node:fs"; import { basename, join } from "node:path";
loadEnv(); const todo = JSON.parse(readFileSync("A:/CLAUDE WORK/transcribe/phone-todo.json", "utf8")); const LOG = "A:/CLAUDE WORK/transcribe/extra/_log.txt";
mkdirSync("A:/CLAUDE WORK/transcribe/extra", { recursive: true }); let ok = 0, skip = 0, fail = 0, i = 0;
async function one(p) {
  const country = p.split("/")[2]; const dir = join("A:/CLAUDE WORK/transcribe/extra", country); mkdirSync(dir, { recursive: true });
  const o = join(dir, basename(p) + ".json"); if (existsSync(o)) { skip++; return; }
  const wav = join(dir, basename(p) + ".wav");
  try { extractAudio(p, wav); if (looksSilent(wav)) { writeFileSync(o, JSON.stringify({ path: p, silent: true, text: "" })); skip++; return; }
    const r = await groqTranscribe(wav, { model: GROQ_TURBO, words: true }); writeFileSync(o, JSON.stringify({ path: p, ...r, text: (r.segments || []).map((s) => s.text.trim()).join(" ") })); ok++;
  } catch (e) { fail++; appendFileSync(LOG, `FAIL ${p}: ${e.message}\n`); } finally { try { unlinkSync(wav); } catch {} }
}
const workers = Array.from({ length: 3 }, async () => { while (i < todo.length) { const p = todo[i++]; await one(p); if ((ok + skip + fail) % 50 === 0) appendFileSync(LOG, `${new Date().toTimeString().slice(0, 5)} ok ${ok} skip ${skip} fail ${fail} of ${todo.length}\n`); } });
await Promise.all(workers); appendFileSync(LOG, `DONE ok ${ok} skip ${skip} fail ${fail}\n`); console.log("DONE", ok, skip, fail);
