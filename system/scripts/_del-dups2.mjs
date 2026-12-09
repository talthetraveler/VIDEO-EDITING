// Delete my own double uploads from batch 2, only pairs _same-bytes.mjs proved identical; the first copy stays. Logged to _deleted.log.
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const acct = (one(await client.accounts.index()) || [])[0]?.id;
let n = 0;
for (const { keep, extra } of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
  const k = one(await client.files.show(acct, keep.id)); if (k.file_size !== extra.size) { console.log("SKIP keep not intact", keep.name); continue; }
  await client.files.delete(acct, extra.id); n++;
  appendFileSync("A:/CLAUDE WORK/guide/_deleted.log", `${new Date().toISOString()} ${extra.id} THE SIDE QUESTER / ${extra.to} / ${extra.name} | ${process.argv[3] || "my own double upload (A: drive dropped mid-upload)"}, same bytes as ${keep.id}\n`);
  await new Promise((s) => setTimeout(s, 1500));
}
console.log("deleted", n);
