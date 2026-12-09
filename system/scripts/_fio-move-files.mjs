// Moves Frame.io files (by id) into a folder, then reads each back to confirm. Only when Tal asks for the move.
//   node _fio-move-files.mjs <targetFolderId> <fileId>...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
const [to, ...ids] = process.argv.slice(2); let ok = 0;
for (const id of ids) {
  try { await client.files.move(acct, id, { data: { parent_id: to } }); const f = one(await client.files.show(acct, id));
    if (f.parent_id === to) { ok++; console.log("MOVED", f.name); } else console.log("NOT MOVED", f.name); }
  catch (e) { console.log("FAIL", id, String(e?.message).slice(0, 200)); }
}
console.log(ok, "/", ids.length, "moved");
