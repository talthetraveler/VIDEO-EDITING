// Independent check after _upload-plan.mjs: list each destination folder fresh and require every planned file there by name + exact bytes.
// node _verify-plan.mjs <plan.json>  -> prints missing/mismatched; exit 1 if any.
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
import { readFileSync, statSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
const list = async (id) => { const out = []; let after; do { const r = await client.folders.list(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const tops = await list(proj.root_folder_id); const plan = JSON.parse(readFileSync(process.argv[2], "utf8"));
const byFolder = {}; let bad = 0, ok = 0;
for (const p of plan) {
  if (!byFolder[p.to]) { const [top, sub] = [p.to.slice(0, p.to.indexOf("/")), p.to.slice(p.to.indexOf("/") + 1)];
    const c = tops.find((t) => t.name.trim() === top.trim() && t.type === "folder"); const f = (await list(c.id)).find((k) => k.name === sub && k.type === "folder");
    byFolder[p.to] = f ? await filesIn(client, acct, f.id) : []; }
  const hits = byFolder[p.to].filter((k) => k.name === p.name);
  const sz = p.size ?? statSync(p.local).size;
  if (hits.some((h) => h.file_size === sz)) ok++; else { bad++; console.log("BAD", p.to, p.name, hits.map((h) => h.file_size), sz); }
  if (hits.length > 1) console.log("DUP", p.to, p.name, hits.length);
}
for (const [k, v] of Object.entries(byFolder)) console.log(k, "items on Frame.io:", v.length);
console.log("verified", ok, "bad", bad); process.exit(bad ? 1 : 0);
