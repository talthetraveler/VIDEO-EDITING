// Sets Frame.io Status on files in THE SIDE QUESTER project (Tal 2026-12-21: mark what is already posted).
//   node _sq-status-set.mjs <posted|APPROVED TO POST|MOVE TO TRIALS|not approved> <fileId>...   (status only, never moves)
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient(); const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const ps = one(await client.projects.accountProjectsIndex(acc.id));
const PROJECT = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).id;
const FIELD = "4f00ee5a-b21c-4ee2-b4ef-d73ae4db5f7c";
const OPT = { posted: "1fafac7c-7380-4b2a-b9e2-09d7429d85cb" };
const [st, ...ids] = process.argv.slice(2);
if (!OPT[st]) { console.log("only 'posted' is wired"); process.exit(1); }
let ok = 0;
for (let i = 0; i < ids.length; i += 20) {
  const chunk = ids.slice(i, i + 20);
  try { await client.metadata.bulkUpdate(acc.id, PROJECT, { data: { file_ids: chunk, values: [{ field_definition_id: FIELD, value: [OPT[st]] }] } }); }
  catch (e) { console.log("FAIL", String(e?.message).slice(0, 300)); continue; }
  for (const id of chunk) {
    const m = one(await client.metadata.show(acc.id, id, { show_null: true }));
    const v = JSON.stringify((m.metadata ?? m).find((x) => x.field_definition_name === "Status")?.value ?? null);
    if (v.includes(st)) ok++; else console.log("NOT SET", id, v);
  }
}
console.log(st, ok, "/", ids.length, "verified");
