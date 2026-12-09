// Read-only: lists the root folders of every Frame.io project, and their direct subfolders whose name has "AI".
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
for (const p of arr(await client.projects.accountProjectsIndex(acct))) {
  console.log("PROJECT", p.name);
  for (const k of arr(await client.folders.list(acct, p.root_folder_id, { page_size: 100 }))) if (k.type === "folder") {
    console.log("  ", k.name, k.id);
    if (/ai/i.test(k.name)) continue;
    for (const c of arr(await client.folders.list(acct, k.id, { page_size: 100 }))) if (c.type === "folder" && /\bai\b|a\.i/i.test(c.name)) console.log("      ->", c.name, c.id);
  }
}
