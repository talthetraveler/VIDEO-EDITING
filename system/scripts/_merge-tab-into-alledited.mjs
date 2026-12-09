// Tal 2026-11-12: "ALL EDITED VIDEOS ... and Travel Videos edited by Tab ... should be together". Tab's Template videos -> TEMPLATE REELS (files renamed TAB EDIT - ...),
// every other Tab subfolder moves in whole, loose Tab files -> GENERAL. The emptied Tab folder is deleted only if it is verified empty. node _merge-tab-into-alledited.mjs [--run]
import { makeClient } from "./lib/frameio-deliver.mjs"; import { appendFileSync } from "node:fs";
const RUN = process.argv.includes("--run"); const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const kids = async (id) => { const o = []; let after; do { const r = await client.folders.index(acct, id, after ? { after } : {}); const d = one(r); o.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return o; };
const tops = await kids(root); const ae = tops.find((t) => /^ALL EDITED VIDEOS/i.test(t.name)); const tab = tops.find((t) => /^Travel Videos edited by Tab/i.test(t.name));
const aeKids = await kids(ae.id); const tpl = aeKids.find((k) => k.name === "TEMPLATE REELS"); const gen = aeKids.find((k) => k.name === "GENERAL");
const tabKids = await kids(tab.id); const LOG = "A:/CLAUDE WORK/guide/_merge-tab.log";
for (const k of tabKids) {
  if (k.type === "file") { console.log("file -> GENERAL:", k.name); if (RUN) { await client.files.move(acct, k.id, { data: { parent_id: gen.id } }); await client.files.update(acct, k.id, { data: { name: /^TAB EDIT/.test(k.name) ? k.name : `TAB EDIT - ${k.name}` } }); appendFileSync(LOG, `file ${k.name} -> GENERAL\n`); await sleep(600); } continue; }
  if (/^Template videos$/i.test(k.name)) {
    const fs = (await kids(k.id)).filter((x) => x.type === "file"); console.log(fs.length, "Template videos files -> TEMPLATE REELS");
    if (RUN) { for (const f of fs) { await client.files.move(acct, f.id, { data: { parent_id: tpl.id } }); if (!/^TAB EDIT/.test(f.name)) await client.files.update(acct, f.id, { data: { name: `TAB EDIT - ${f.name}` } }); appendFileSync(LOG, `tpl ${f.name}\n`); await sleep(600); }
      if ((await kids(k.id)).length === 0) { await client.folders.delete(acct, k.id); console.log("deleted empty Template videos"); } }
    continue;
  }
  console.log("folder moves in whole:", k.name); if (RUN) { await client.folders.move(acct, k.id, { data: { parent_id: ae.id } }); appendFileSync(LOG, `folder ${k.name}\n`); await sleep(800); }
}
if (RUN) { const left = await kids(tab.id); if (left.length === 0) { await client.folders.delete(acct, tab.id); console.log("deleted the empty Travel Videos edited by Tab folder"); } else console.log("Tab folder not empty:", left.map((x) => x.name)); }
