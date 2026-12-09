// Tal 2026-11-12: moves ALL EDITED VIDEOS into <country>/SHORT FORM (Tal's edits), <country>/BUSINESS VIDEOS, or TEMPLATE REELS / GENERAL inside ALL EDITED VIDEOS.
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const plan = JSON.parse(readFileSync("A:/CLAUDE WORK/guide/_alledited-moves3.json", "utf8")); const LOG = "A:/CLAUDE WORK/guide/_alledited-moves3.log";
const list = async (id) => { const out = []; let after; do { const r = await client.folders.list(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const tops = await list(root); const cache = {};
async function dest(path) {
  if (cache[path]) return cache[path];
  const i_ = path.lastIndexOf("/"); const country = path.slice(0, i_), sub = path.slice(i_ + 1); const c = tops.find((t) => t.name === country); if (!c) throw new Error("no folder " + country);
  let f = (await list(c.id)).find((k) => k.name === sub);
  if (!f) f = one(await client.folders.create(acct, c.id, { data: { name: sub } }));
  return (cache[path] = f.id);
}
let ok = 0;
for (const m of plan) {
  try { const to = await dest(m.to); await client.files.move(acct, m.id, { data: { parent_id: to } }); ok++; appendFileSync(LOG, `ok ${m.name} -> ${m.to}\n`); }
  catch (e) { appendFileSync(LOG, `FAIL ${m.name}: ${e.message}\n`); }
  await new Promise((s) => setTimeout(s, 700));
}
console.log("moved", ok, "of", plan.length);
