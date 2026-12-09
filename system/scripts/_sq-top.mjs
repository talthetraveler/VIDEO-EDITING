import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const c = makeClient(); const acct = (one(await c.accounts.index()) || [])[0]?.id;
const p = one(await c.projects.show(acct, "8845f104-d9ff-4ee8-80f6-e898889ec7b8"));
const d = one(await c.folders.list(acct, p.root_folder_id, { page_size: 100 })) || [];
for (const k of d) if (k.type === "folder") console.log(k.name);
