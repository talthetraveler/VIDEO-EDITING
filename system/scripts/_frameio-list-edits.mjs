// Read-only: every file in <country>/{SHORT FORM EDITED,LONG FORM EDITED,BUSINESS VIDEOS}, Travel Videos edited by Tab/**, ALL EDITED VIDEOS/** -> JSONL {path,name,size,id}
import { makeClient } from "./lib/frameio-deliver.mjs"; import { writeFileSync, appendFileSync } from "node:fs";
const out = process.argv[2]; writeFileSync(out, "");
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const kids = async (id) => { const o = []; let after; do { const r = await client.folders.index(acct, id, after ? { after } : {}); const d = one(r); o.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return o; };
async function walk(id, path) { for (const k of await kids(id)) { if (k.type === "folder") await walk(k.id, path + "/" + k.name); else appendFileSync(out, JSON.stringify({ path, name: k.name, size: k.file_size, id: k.id, media: k.media_type }) + "\n"); } }
for (const top of (await kids(root)).filter((k) => k.type === "folder" && !/^(israel|ALL PICTURES|A\. Best|B ROLLS|podcast|eytan|TAL STUDIOS|travel extra)/i.test(k.name))) {
  if (/^(Travel Videos edited by Tab|ALL EDITED VIDEOS)/i.test(top.name)) { await walk(top.id, top.name); continue; }
  for (const s of (await kids(top.id)).filter((k) => k.type === "folder" && /^(SHORT FORM EDITED|LONG FORM EDITED|BUSINESS VIDEOS)$/i.test(k.name))) await walk(s.id, top.name + "/" + s.name);
}
console.log("done");
