// Pairs of same-name same-size files in the batch-2 folders (my double uploads after the A: drive dropped). Writes the _same-bytes input list.
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs"; import { readFileSync, writeFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
const seen = new Map(); for (let page = 1; page <= 20; page++) { const d = one(await client.folders.list(acct, proj.root_folder_id, { page, page_size: 50 })); const b = seen.size; for (const k of d) seen.set(k.id, k); if (d.length < 50 || seen.size === b) break; }
const tops = [...seen.values()]; const plan = JSON.parse(readFileSync(process.argv[2], "utf8")); const pairs = [];
for (const to of [...new Set(plan.map((p) => p.to))]) {
  const [top, sub] = [to.slice(0, to.indexOf("/")), to.slice(to.indexOf("/") + 1)];
  const c = tops.find((t) => t.name.trim() === top.trim()); const kids = one(await client.folders.list(acct, c.id, {})); const f = (Array.isArray(kids) ? kids : []).find((k) => k.name === sub);
  const files = await filesIn(client, acct, f.id); const by = {};
  for (const x of files) (by[x.name + "|" + x.file_size] ||= []).push(x);
  for (const g of Object.values(by)) if (g.length > 1) { g.sort((a, b) => a.created_at.localeCompare(b.created_at)); for (const e of g.slice(1)) pairs.push({ keep: { id: g[0].id, size: g[0].file_size, name: g[0].name, to }, extra: { id: e.id, size: e.file_size, name: e.name, to } }); }
}
writeFileSync(process.argv[3], JSON.stringify(pairs, null, 1)); console.log("duplicate pairs", pairs.length);
