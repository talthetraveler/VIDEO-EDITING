// Moves Frame.io files per a plan, creating "<country>/<sub>" when the subfolder is missing (Tal 2026-11-14: "if there's no folder, make that").
// node _move-plan.mjs <moves.json>   moves: [{id, name, from, to: "<top folder>/<sub folder>"}]. Each file is read back after the move.
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const list = async (id) => { const out = []; let after; do { const r = await client.folders.list(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const tops = await list(root); const cache = {}; const LOG = "A:/CLAUDE WORK/guide/_tidy-final.log";
async function dest(path) {
  if (cache[path]) return cache[path];
  const i = path.indexOf("/"); const top = path.slice(0, i), sub = path.slice(i + 1);
  const c = tops.find((t) => t.name === top && t.type === "folder") || tops.find((t) => t.name === top); if (!c) throw new Error("no top folder " + top);
  let f = (await list(c.id)).find((k) => k.name === sub && k.type === "folder");
  if (!f) { f = one(await client.folders.create(acct, c.id, { data: { name: sub } })); appendFileSync(LOG, `${new Date().toISOString()} CREATE-FOLDER ${path} ${f.id}\n`); console.log("created folder", path); }
  return (cache[path] = f.id);
}
let ok = 0;
for (const m of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
  try {
    const to = await dest(m.to);
    await client.files.move(acct, m.id, { data: { parent_id: to } });
    const back = one(await client.files.show(acct, m.id));
    if (back.parent_id !== to) throw new Error("read-back parent " + back.parent_id + " != " + to);
    ok++; appendFileSync(LOG, `${new Date().toISOString()} MOVE ${m.id} ${m.from} / ${m.name} -> ${m.to} (Tal 2026-11-14 sheet answers)\n`); console.log("moved", m.name, "->", m.to, back.status);
  } catch (e) { console.log("FAIL", m.name, String(e.message).slice(0, 160)); }
  await sleep(600);
}
console.log("moved", ok);
