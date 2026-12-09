// Read-only: are a Frame.io file and a Metricool media URL the same video? Compare 3 tiny gray frames.
//   node scripts/_frame-compare.mjs <pairs.json [{fid, url, dur}]> <out.json>
import { readFileSync, writeFileSync } from "node:fs";
import { execFile } from "node:child_process";
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const [inp, out] = process.argv.slice(2);
const pairs = JSON.parse(readFileSync(inp, "utf8"));
const grab = (url, t) => new Promise((ok) => execFile("ffmpeg", ["-v", "error", "-ss", String(t), "-i", url, "-frames:v", "1",
  "-vf", "scale=16:28,format=gray", "-f", "rawvideo", "-"], { encoding: "buffer", timeout: 120000, maxBuffer: 1 << 20 }, (e, so) => ok(e || !so.length ? null : so)));
const urls = {};
async function fio(fid) { if (!urls[fid]) urls[fid] = one(await client.files.show(acc.id, fid, { include: "media_links.original" })).media_links.original.download_url; return urls[fid]; }
let i = 0; const res = [];
async function worker() {
  while (i < pairs.length) {
    const p = pairs[i++]; const diffs = [];
    try {
      const fu = await fio(p.fid);
      for (const f of [0.25, 0.5, 0.8]) {
        const [x, y] = await Promise.all([grab(fu, (p.dur * f).toFixed(2)), grab(p.url, (p.dur * f).toFixed(2))]);
        if (!x || !y) { diffs.push(null); continue; }
        let s = 0; for (let k = 0; k < Math.min(x.length, y.length); k++) s += Math.abs(x[k] - y[k]); diffs.push(+(s / x.length).toFixed(1));
      }
    } catch (e) { diffs.push("err " + e.message); }
    res.push({ ...p, diffs }); 
  }
}
await Promise.all(Array.from({ length: 5 }, worker));
writeFileSync(out, JSON.stringify(res, null, 1)); console.log(res.length, "pairs compared");
