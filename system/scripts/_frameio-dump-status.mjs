// Read-only: dumps every file in THE SIDE QUESTER as JSON lines {path, name, size, id, folder_id}. node _frameio-dump.mjs <out.jsonl>
import { makeClient } from "./lib/frameio-deliver.mjs";
import { appendFileSync, writeFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const out = process.argv[2];
writeFileSync(out, "");
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
async function children(id) {
  const res = []; let after;
  do {
    let r; for (let t = 0; t < 5; t++) { try { r = await client.folders.index(acct, id, after ? { after, page_size: 100 } : { page_size: 100 }); break; } catch (e) { await new Promise((s) => setTimeout(s, 3000 * (t + 1))); } }
    const d = one(r); res.push(...(Array.isArray(d) ? d : d?.data ?? []));
    const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null;
  } while (after);
  return res;
}
let n = 0;
async function walk(id, path) {
  for (const k of await children(id)) {
    if (k.type === "folder") await walk(k.id, path ? path + "/" + k.name : k.name);
    else { appendFileSync(out, JSON.stringify({ path, name: k.name, size: k.file_size ?? null, id: k.id, folder_id: id, status: k.status ?? null, created_at: k.created_at ?? null }) + "\n"); n++; }
  }
}
await walk(root, "");
console.log("files", n);
