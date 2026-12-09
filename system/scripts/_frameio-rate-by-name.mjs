// Stars + a note by FILE NAME inside named folders. node _frameio-rate-by-name.mjs <plan.json> [--run]
// plan: [{folder:"PHILLIPINES/SHORT FORM EDITED", match:"regex", stars:5, note:"..."}]  (dry run prints what each rule hits)
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, writeFileSync } from "node:fs";
const RUN = process.argv.includes("--run");
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const kids = async (id) => { const out = []; let after; do { const r = await client.folders.index(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const cache = {};
async function folder(path) { if (cache[path]) return cache[path]; let cur = root; for (const seg of path.split("/")) { const k = (await kids(cur)).find((x) => x.type === "folder" && x.name.trim().toLowerCase() === seg.trim().toLowerCase()); if (!k) throw new Error("no folder " + path); cur = k.id; } return (cache[path] = cur); }
const out = [];
for (const r of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
  const files = (await kids(await folder(r.folder))).filter((k) => k.type === "file" && new RegExp(r.match, "i").test(k.name));
  console.log(`${files.length} hit  ${r.stars}*  ${r.folder} / ${r.match}  ->  ${files.map((f) => f.name).join(" ; ").slice(0, 220)}`);
  if (files.length) out.push({ ids: files.map((f) => f.id), stars: r.stars, note: r.note });
}
writeFileSync("A:/CLAUDE WORK/guide/_rate-plan-resolved.json", JSON.stringify(out, null, 1));
if (RUN) console.log("now run: node _frameio-rate.mjs A:/CLAUDE WORK/guide/_rate-plan-resolved.json");
