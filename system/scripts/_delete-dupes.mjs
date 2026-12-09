// Deletes confirmed duplicate copies. node _delete-dupes.mjs <list.json>   list: [{keep:{id,name,path,size}, extra:{id,name,path,size}, why}]
// Tal 2026-11-13: "if you could confirm that they are the exact same, then you can actually delete them."
// Safety: before each delete the KEEPER is read back from Frame.io; it must still exist, be fully processed and have
// the same byte size as the copy (unless the list says sizes differ on purpose: re-encodes carry "reencode": true).
// Resumable (<list>.done). Every delete is logged to A:/CLAUDE WORK/guide/_deleted.log.
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync, existsSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id; const LIST = process.argv[2]; const DONE = LIST + ".done";
const done = new Set(existsSync(DONE) ? readFileSync(DONE, "utf8").split(/\r?\n/).filter(Boolean) : []);
async function call(fn) { for (let t = 0; ; t++) { try { return await fn(); } catch (e) { const m = String(e.message) + (e.name || ""); if (/404|NotFound/i.test(m) || t >= 6) throw e; await sleep(/403|429|rate/i.test(m) ? 45000 * (t + 1) : 4000); } } }
let ok = 0, skip = 0, gone = 0; const seenKeep = new Map();
for (const d of JSON.parse(readFileSync(LIST, "utf8"))) {
  if (done.has(d.extra.id)) continue;
  if (d.keep.id === d.extra.id) { skip++; continue; }
  try {
    let k = seenKeep.get(d.keep.id);
    if (!k) { k = one(await call(() => client.files.show(acct, d.keep.id))); seenKeep.set(d.keep.id, k); }
    const good = k && /transcoded|uploaded/i.test(k.status || "") && (d.reencode || k.file_size === d.extra.size);
    if (!good) { skip++; console.log("SKIP keeper not safe", d.keep.name, k?.status, k?.file_size, d.extra.size); continue; }
    await call(() => client.files.delete(acct, d.extra.id)); ok++;
    appendFileSync("A:/CLAUDE WORK/guide/_deleted.log", `${new Date().toISOString()} ${d.extra.id} ${d.extra.path} / ${d.extra.name} | duplicate (${d.why}) of ${d.keep.id} ${d.keep.path} / ${d.keep.name}\n`);
    appendFileSync(DONE, d.extra.id + "\n");
  } catch (e) { const m = String(e.message) + (e.name || ""); if (/404|NotFound/i.test(m)) { gone++; appendFileSync(DONE, d.extra.id + "\n"); } else { skip++; console.log("FAIL", d.extra.name, m.slice(0, 100)); } }
  if ((ok + skip + gone) % 100 === 0) console.log("progress deleted", ok, "skipped", skip, "already gone", gone);
  await sleep(350);
}
console.log("DONE deleted", ok, "skipped", skip, "already gone", gone);
