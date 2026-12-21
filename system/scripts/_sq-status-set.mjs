// Sets a select field on files in THE SIDE QUESTER project. Sets values only, never moves files,
// and NEVER edits a field's options (an API options update wipes every file's value - LESSONS 2026-12-21).
//   node _sq-status-set.mjs [--field "SQ PLAN"] <option name> <fileId>...
//   Status options: posted / scheduled / "APPROVED TO POST" / "MOVE TO TRIALS" / "not approved"
//   SQ PLAN options: "TOP VIRAL" / "READY TO POST" / "NEEDS MINOR EDIT" / "NEEDS FULL EDIT" / "NEEDS VOICEOVER" /
//                    "LONG-FORM IDEA" / "FOLLOW-UP" / DUPLICATE / B-ROLL / ARCHIVE
// ("scheduled" is safe here: the schedule-watch mover only walks SHOT IN ISRAEL / FINAL VIDEOS.)
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const args = process.argv.slice(2);
let fieldName = "Status";
if (args[0] === "--field") { fieldName = args[1]; args.splice(0, 2); }
const [st, ...ids] = args;
const client = makeClient(); const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const ps = one(await client.projects.accountProjectsIndex(acc.id));
const PROJECT = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).id;
const defs = one(await client.metadataFields.metadataFieldDefinitionsIndex(acc.id, { page_size: 100 }));
const field = (Array.isArray(defs) ? defs : defs.data).find((f) => f.name === fieldName);
if (!field) { console.log("no field named", fieldName); process.exitCode = 1; }
const opt = field?.field_configuration.options.find((o) => o.display_name.toLowerCase() === String(st).toLowerCase());
if (field && (!opt || !ids.length)) { console.log(`${fieldName} options:`, field.field_configuration.options.map((o) => o.display_name).join(" / ")); process.exitCode = 1; }
let ok = 0;
for (let i = 0; opt && i < ids.length; i += 20) {
  const chunk = ids.slice(i, i + 20);
  try { await client.metadata.bulkUpdate(acc.id, PROJECT, { data: { file_ids: chunk, values: [{ field_definition_id: field.id, value: [opt.id] }] } }); }
  catch (e) { console.log("FAIL", String(e?.message).slice(0, 300)); continue; }
  for (const id of chunk) {
    const m = one(await client.metadata.show(acc.id, id, { show_null: true }));
    const v = JSON.stringify((m.metadata ?? m).find((x) => x.field_definition_id === field.id)?.value ?? null);
    if (v.includes(opt.id)) ok++; else console.log("NOT SET", id, v);
  }
}
if (opt) console.log(`${fieldName}=${opt.display_name}`, ok, "/", ids.length, "verified");
