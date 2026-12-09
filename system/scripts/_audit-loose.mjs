// Read-only audit: loose files at each country root + contents of long-form-ish folders. node _audit-loose.mjs > out.txt
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const kids = async (id) => { const out = []; let after; do { const r = await client.folders.index(acct, id, after ? { after, page_size: 100 } : { page_size: 100 }); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const mb = (f) => ((f.file_size || 0) / 1048576).toFixed(0) + "MB";
const LONG = /long|youtube/i;
for (const top of (await kids(root)).filter((k) => k.type === "folder")) {
  const k = await kids(top.id); const files = k.filter((x) => x.type !== "folder");
  console.log(`\n## ${top.name}`);
  for (const f of files) console.log(`  ROOT ${f.name} | ${mb(f)} | ${f.id}`);
  for (const s of k.filter((x) => x.type === "folder" && LONG.test(x.name))) {
    const sk = await kids(s.id); console.log(`  [${s.name}] ${sk.length}`);
    for (const f of sk) console.log(`     ${f.type === "folder" ? "DIR " : ""}${f.name} | ${mb(f)} | ${f.id}`);
  }
}
