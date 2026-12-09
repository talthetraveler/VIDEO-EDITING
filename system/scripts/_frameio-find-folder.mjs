// Read-only: finds folders whose name contains <text> in THE SIDE QUESTER (3 levels deep), prints id, path, child count.
// node _frameio-find-folder.mjs "<text>"
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const q = (process.argv[2] || "").toLowerCase();
const acct = arr(await client.accounts.index())[0].id;
const proj = arr(await client.projects.accountProjectsIndex(acct)).find((p) => /side quester/i.test(p.name));
console.log("project", proj.name, proj.id);
async function kids(id) { const out = []; let after; do { const r = await client.folders.list(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); after = (r?.response?.links ?? r?.links)?.next ? new URL((r.response?.links ?? r.links).next, "https://x").searchParams.get("after") : null; } while (after); return out; }
let frontier = [{ id: proj.root_folder_id, path: "" }];
for (let depth = 0; depth < 3; depth++) {
  const next = [];
  for (const n of frontier) for (const k of await kids(n.id)) {
    if (k.type && k.type !== "folder") continue;
    const p = n.path + "/" + k.name;
    if (k.name.toLowerCase().includes(q)) console.log(k.id, p, "| items:", k.item_count ?? "?");
    next.push({ id: k.id, path: p });
  }
  frontier = next;
}
