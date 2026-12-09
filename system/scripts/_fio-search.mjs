// Read-only: walks a Frame.io folder tree and prints every file/stack whose name matches a regex.
//   node _fio-search.mjs <rootFolderId> "<regex>"
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
const re = new RegExp(process.argv[3], "i");
async function kids(id) { const out = []; let after; do { const r = await client.folders.index(acct, id, after ? { after, page_size: 100 } : { page_size: 100 }); out.push(...arr(r)); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; }
async function walk(id, path) { for (const k of await kids(id)) {
  if (re.test(k.name)) console.log(k.type, k.id, ((k.file_size ?? 0) / 1048576).toFixed(1) + "MB", (k.created_at || "").slice(0, 16), path + "/" + k.name);
  if (k.type === "folder") await walk(k.id, path + "/" + k.name); } }
await walk(process.argv[2], "");
