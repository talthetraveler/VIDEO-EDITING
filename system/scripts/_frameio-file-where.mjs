// Prints a Frame.io file's folder path (read-only). node _frameio-file-where.mjs <file id>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const f = one(await client.files.show(acct, process.argv[2]));
let pid = f?.parent_id, path = [];
for (let i = 0; i < 12 && pid; i++) {
  let x; try { x = one(await client.folders.show(acct, pid)); } catch { break; }
  path.unshift(x?.name); pid = x?.parent_id;
}
console.log(f?.name, "=>", path.join(" / "));
