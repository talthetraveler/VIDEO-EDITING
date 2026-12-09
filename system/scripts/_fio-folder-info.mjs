// Read-only: folder path up to the project root.  node _fio-folder-info.mjs <folderId>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
let id = process.argv[2], path = [];
while (id) { const f = one(await client.folders.show(acct, id)); path.unshift(f.name); id = f.parent_id; if (path.length > 8) break; }
console.log(path.join(" / "));
