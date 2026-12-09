// Transcribe every clip of the iCloud shoot with Groq (words + detected language), cached per clip.
import { readdirSync, existsSync, writeFileSync, rmSync } from "node:fs";
import { join } from "node:path";
import { tmpdir } from "node:os";
import { loadEnv, extractAudio, groqTranscribe, pool } from "../../scripts/lib/stt.mjs";
loadEnv();
const SRC = "C:/Users/taldo/Downloads/videos to edit/FOOTAGE IN/2026-10-28 icloud arabic q&a";
const OUT = join(import.meta.dirname, "cache");
const files = readdirSync(SRC).filter((f) => /^IMG_/.test(f));
await pool(files, 4, async (f) => {
  const o = join(OUT, f.replace(/\.\w+$/, ".json"));
  if (existsSync(o)) return;
  const a = join(tmpdir(), f + ".flac"); extractAudio(join(SRC, f), a);
  try { const r = await groqTranscribe(a, { words: true }); writeFileSync(o, JSON.stringify(r)); console.log(f, r.language, (r.segments || []).map((s) => s.text).join(" ").slice(0, 160)); }
  catch (e) { console.log(f, "FAILED", e.message); } finally { rmSync(a, { force: true }); }
});
