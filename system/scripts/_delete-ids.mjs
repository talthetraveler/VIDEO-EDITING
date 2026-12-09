// Deletes Frame.io files by id from a JSON list [{id,name,why}], logging each to A:/CLAUDE WORK/guide/_deleted.log. node _delete-ids.mjs <list.json>
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id; let ok = 0;
for (const f of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
  try { await client.files.delete(acct, f.id); ok++; appendFileSync("A:/CLAUDE WORK/guide/_deleted.log", `${new Date().toISOString()} ${f.id} ${f.name} | ${f.why}\n`); }
  catch (e) { console.log("FAIL", f.name, e.message); }
  await new Promise((s) => setTimeout(s, 400));
}
console.log("deleted", ok);
