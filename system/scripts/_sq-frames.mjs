// Read-only: grabs the first frame (and one at 1.5 s) of Frame.io files from the original's signed URL, small JPGs.
//   node _sq-frames.mjs <outDir> <fileId>...   -> <outDir>/<id>_0.jpg, <id>_1.jpg
import { existsSync, mkdirSync } from "node:fs";
import { execFile } from "node:child_process";
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient(); const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const [out, ...ids] = process.argv.slice(2); const EXTRA = (process.env.SQ_TIMES || "").split(",").filter(Boolean); mkdirSync(out, { recursive: true });
const grab = (url, t, dest) => new Promise((ok) => execFile("ffmpeg", ["-v", "error", "-y", "-ss", String(t), "-i", url, "-frames:v", "1", "-vf", "scale=180:-2", dest], { timeout: 90000 }, (e) => ok(!e)));
let i = 0, n = 0;
async function worker() {
  while (i < ids.length) {
    const id = ids[i++];
    if (!EXTRA.length && existsSync(`${out}/${id}_0.jpg`)) { n++; continue; }
    try {
      const d = one(await client.files.show(acc.id, id, { include: "media_links.original" }));
      const url = d.media_links.original.download_url;
      if (EXTRA.length) { for (const t of EXTRA) { const dest = `${out}/${id}_t${t}.jpg`; if (!existsSync(dest)) await grab(url, t, dest); } n++; continue; }
      if (await grab(url, 0, `${out}/${id}_0.jpg`)) n++;
      await grab(url, 1.5, `${out}/${id}_1.jpg`);
    } catch (e) { console.log("fail", id, String(e?.message).slice(0, 100)); }
  }
}
await Promise.all(Array.from({ length: 6 }, worker));
console.log(n, "/", ids.length, "frames");
