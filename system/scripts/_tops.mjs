import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
const seen = new Map();
for (let page = 1; page <= 20; page++) { const d = one(await client.folders.list(acct, proj.root_folder_id, { page, page_size: 50 })); const b = seen.size; for (const k of d) seen.set(k.id, k); if (d.length < 50 || seen.size === b) break; }
for (const k of [...seen.values()].sort((a, b) => a.name.localeCompare(b.name))) console.log(JSON.stringify(k.name), k.id);
const fs_ = await filesIn(client, acct, proj.root_folder_id); console.log("root files:", fs_.map((f) => f.name).join(" | "));
