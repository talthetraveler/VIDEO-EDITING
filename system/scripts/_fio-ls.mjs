// Read-only: every child (files and folders) of a Frame.io folder, paginated.  node _fio-ls.mjs <folderId>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
let after, n = 0;
do { const r = await client.folders.index(acct, process.argv[2], after ? { after, page_size: 100 } : { page_size: 100 });
  for (const k of arr(r)) { n++; console.log(k.id, k.type, ((k.file_size ?? 0) / 1048576).toFixed(1) + "MB", (k.created_at || "").slice(0, 16), "|", k.name); }
  const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after);
console.log(n, "items");
