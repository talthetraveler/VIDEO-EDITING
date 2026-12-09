// _list-folder-names.mjs <folderId> [nameSubstring]: one level, files+folders with id + created_at (read-only)
import { makeClient } from "./lib/frameio-deliver.mjs";
const [id, sub] = process.argv.slice(2); const one = (r) => r?.response?.data ?? r?.data ?? r;
const c = makeClient(); const acct = (one(await c.accounts.index()) || [])[0]?.id;
const seen = new Map();
for (let page = 1; page <= 40; page++) { const d = one(await c.folders.list(acct, id, { page, page_size: 50 })) || []; const b = seen.size; for (const k of d) seen.set(k.id, k); if (d.length < 50 || seen.size === b) break; }
for (const f of seen.values()) if (!sub || (f.name || "").toLowerCase().includes(sub.toLowerCase())) console.log(f.type, f.id, f.created_at, f.name);
console.log("total", seen.size);
