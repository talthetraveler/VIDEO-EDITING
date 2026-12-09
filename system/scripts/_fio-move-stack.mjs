// Moves Frame.io version stacks into a folder and reads each back. Only when Tal asks.  node _fio-move-stack.mjs <targetFolderId> <stackId>...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
const [to, ...ids] = process.argv.slice(2);
for (const id of ids) {
  try { await client.versionStacks.move(acct, id, { data: { parent_id: to } }); const v = one(await client.versionStacks.show(acct, id));
    console.log(v.parent_id === to ? "MOVED" : "NOT MOVED", v.name); }
  catch (e) { console.log("FAIL", id, String(e?.message).slice(0, 300), JSON.stringify(e?.body ?? "").slice(0, 300)); }
}
