// Reads Frame.io status + size for a JSON list of file ids. node _status-list.mjs <ids.json> <out.jsonl>   (read-only)
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync, existsSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id; const [inp, out] = process.argv.slice(2);
const have = new Set(existsSync(out) ? readFileSync(out, "utf8").split("\n").filter(Boolean).map((l) => JSON.parse(l).id) : []);
let n = 0;
for (const id of JSON.parse(readFileSync(inp, "utf8"))) {
  if (have.has(id)) continue;
  let rec;
  for (let t = 0; t < 4; t++) {
    try { const f = one(await client.files.show(acct, id)); rec = { id, name: f.name, status: f.status, file_size: f.file_size, parent_id: f.parent_id }; break; }
    catch (e) { const s = e?.statusCode ?? e?.status; if (s === 404) { rec = { id, status: "GONE" }; break; } await new Promise((r) => setTimeout(r, 15000 * (t + 1))); }
  }
  appendFileSync(out, JSON.stringify(rec ?? { id, status: "ERROR" }) + "\n"); n++;
  await new Promise((r) => setTimeout(r, 250));
}
console.log("done", n);
