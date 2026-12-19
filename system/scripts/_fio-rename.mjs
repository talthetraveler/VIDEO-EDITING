// Renames Frame.io files (only when Tal asks) and reads each back.  node _fio-rename.mjs <id>=<new name> ...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const c = makeClient(); const acct = arr(await c.accounts.index())[0].id;
for (const a of process.argv.slice(2)) {
  const i = a.indexOf("="); const id = a.slice(0, i), name = a.slice(i + 1);
  try { await c.files.update(acct, id, { data: { name } }); const f = one(await c.files.show(acct, id));
    console.log(f.name === name ? "RENAMED" : "NOT RENAMED", id.slice(0, 8), "->", f.name); }
  catch (e) { console.log("FAIL", id.slice(0, 8), String(e?.message).slice(0, 200)); }
}
