// Sets Frame.io Status and moves files (Tal's trial workflow, asked 2026-12-08). node _mark-status.mjs <posted|scheduled> <destFolderId> <fileId>...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient(); const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const PROJECT = "74af6ae5-c17c-461a-9448-bd630af8dbe5", FIELD = "4f00ee5a-b21c-4ee2-b4ef-d73ae4db5f7c";
const OPT = { posted: "1fafac7c-7380-4b2a-b9e2-09d7429d85cb", scheduled: "9848f24a-6b7d-4606-952b-d3f9e5dde113" };
const [st, dest, ...ids] = process.argv.slice(2); let ok = 0;
for (let i = 0; i < ids.length; i += 20) {
  const chunk = ids.slice(i, i + 20);
  try { await client.metadata.bulkUpdate(acc.id, PROJECT, { data: { file_ids: chunk, values: [{ field_definition_id: FIELD, value: [OPT[st]] }] } }); } catch (e) { console.log("STATUS FAIL", String(e.message).slice(0, 150)); }
  for (const id of chunk) {
    try { const f0 = one(await client.files.show(acc.id, id)); if (f0.parent_id !== dest) await client.files.move(acc.id, id, { data: { parent_id: dest } });
      const f = one(await client.files.show(acc.id, id)); if (f.parent_id === dest) ok++; else console.log("NOT MOVED", f.name); }
    catch (e) { console.log("FAIL", id, String(e.message).slice(0, 150)); }
  }
}
console.log(st, ok, "/", ids.length, "in place");
