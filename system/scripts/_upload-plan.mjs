// Upload local files to THE SIDE QUESTER on Frame.io per a plan, creating "<top>/<sub>" when the subfolder is missing.
// node _upload-plan.mjs <plan.json>   plan: [{local, to: "<top folder>/<sub folder>", name}]
// Resumable: <plan>.done lists finished locals. Each upload is read back (status not "created", bytes match) before it counts.
// Tal 2026-11-15: iCloud picks "that align with my storyline and trip, that are not on my frame io, let's update that" -> "Yes, upload all".
import { makeClient, deliver } from "./lib/frameio-deliver.mjs";
import { readFileSync, appendFileSync, existsSync, statSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)); const root = proj.root_folder_id;
const list = async (id) => { const out = []; let after; do { const r = await client.folders.list(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const tops = await list(root); const cache = {}; const LOG = "A:/CLAUDE WORK/icloud/_upload.log";
async function dest(path) {
  if (cache[path]) return cache[path];
  const i = path.indexOf("/"); const top = path.slice(0, i), sub = path.slice(i + 1);
  const c = tops.find((t) => t.name.trim() === top.trim() && t.type === "folder"); if (!c) throw new Error("no top folder " + top);
  let f = (await list(c.id)).find((k) => k.name === sub && k.type === "folder");
  if (!f) { f = one(await client.folders.create(acct, c.id, { data: { name: sub } })); appendFileSync(LOG, `${new Date().toISOString()} CREATE-FOLDER ${path} ${f.id}\n`); console.log("created folder", path); }
  return (cache[path] = f.id);
}
const planFile = process.argv[2]; const doneFile = planFile + ".done";
const done = new Set(existsSync(doneFile) ? readFileSync(doneFile, "utf8").split("\n").filter(Boolean) : []);
let ok = 0, fail = 0;
for (const p of JSON.parse(readFileSync(planFile, "utf8"))) {
  if (done.has(p.local)) continue;
  try {
    const folderId = await dest(p.to);
    const r = await deliver(p.local, { accountId: acct, folderId, trail: [proj.name, ...p.to.split("/")] }, { displayName: p.name, client, ingest: true });   // raw footage: QA-gate exempt (2026-12-09)
    const id = r?.fileId ?? r?.file_id ?? r?.id;
    let back; for (let t = 0; t < 20; t++) { back = one(await client.files.show(acct, id)); if (back.status && back.status !== "created") break; await sleep(3000); }
    if (back.file_size !== statSync(p.local).size) throw new Error(`size ${back.file_size} != ${statSync(p.local).size} (status ${back.status})`);
    appendFileSync(doneFile, p.local + "\n"); appendFileSync(LOG, `${new Date().toISOString()} UPLOAD ${id} ${p.to} / ${p.name} ${back.status} ${back.file_size}\n`);
    ok++; console.log("ok", ok, p.to, p.name, back.status);
  } catch (e) { fail++; console.log("FAIL", p.name, String(e.message).slice(0, 160)); }
}
console.log("uploaded", ok, "failed", fail);
