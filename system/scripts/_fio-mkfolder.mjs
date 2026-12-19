// Creates a folder under a parent (only when Tal asks). node _fio-mkfolder.mjs <parentId> <name>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const c = makeClient(); const acct = arr(await c.accounts.index())[0].id;
const [pid, name] = process.argv.slice(2);
const f = one(await c.folders.create(acct, pid, { data: { name } })); console.log(f.id, f.name, f.parent_id);
