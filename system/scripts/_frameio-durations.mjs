// Read-only: duration of Frame.io files by ffprobing the original's signed URL (headers only).
//   node scripts/_frameio-durations.mjs <out.json> <fileId>...
import { writeFileSync, readFileSync } from "node:fs";
import { execFile } from "node:child_process";
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const [out, ...ids] = process.argv.slice(2);
const res = {};
const probe = (url) => new Promise((ok) => execFile("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", url], { timeout: 90000 }, (e, so) => ok(e ? null : +so.trim())));
let i = 0;
async function worker() {
  while (i < ids.length) {
    const id = ids[i++];
    try {
      const d = one(await client.files.show(acc.id, id, { include: "media_links.original" }));
      res[id] = await probe(d.media_links.original.download_url);
    } catch (e) { res[id] = null; }
  }
}
await Promise.all(Array.from({ length: 6 }, worker));
writeFileSync(out, JSON.stringify(res, null, 1));
console.log(Object.values(res).filter((x) => x).length, "/", ids.length, "durations");
