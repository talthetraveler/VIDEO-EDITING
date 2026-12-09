// transcribe a locked.wav with two Groq models (turbo + large-v3) for cross-checking
import { loadEnv, groqTranscribe } from "../../scripts/lib/stt.mjs";
import { writeFileSync } from "node:fs";
loadEnv();
const dir = process.argv[2];
for (const [tag, model] of [["turbo", "whisper-large-v3-turbo"], ["large", "whisper-large-v3"]]) {
  const r = await groqTranscribe(`${dir}/locked.flac`, { model, language: "en", words: true });
  writeFileSync(`${dir}/stt-${tag}.json`, JSON.stringify(r, null, 1));
  const words = r.words || [];
  console.log(`\n=== ${tag}  (${words.length} words)`);
  let line = "";
  for (const w of words) { line += `${(w.word || w.text).trim()}[${w.start.toFixed(2)}] `; if (line.length > 160) { console.log(line); line = ""; } }
  console.log(line);
}
