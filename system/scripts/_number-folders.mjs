// Tal 2026-11-16: "rename the folders ... put a number beforehand" -> "1. growing up, 2. europe trip, 3. italy, 4. greece, 5. turkey".
// One number per THE SIDE QUESTER folder, in his 43-stop order (a folder that holds several stops gets the number of its first stop).
// Keeps his own folder text after the number. Old -> new written to A:/CLAUDE WORK/guide/_renames.json (undo: node _number-folders.mjs --undo).
import { makeClient } from "./lib/frameio-deliver.mjs"; import { writeFileSync, readFileSync, appendFileSync, existsSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id; const LOG = "A:/CLAUDE WORK/guide/_renames.json";
const ORDER = ["GROWING UP", "EUROPE TRIP GRADUATION", "ITALY", "Greece", "Turkey", "dubai", "India", "malasyia", "Thailamd", "Laos", "Vietnam", "taiwan",
  "PHILLIPINES", "indonesia", "japan", "california", "miami", "ECUADOR DONe", "cuba", "Georgia", "cyprus", "Egypt", "Spain. Canary islands", "a. Mauritania",
  "Africa Tour - Ethiopia, tanz, vic falls", "Jordan q", "a mongolia done", "china", "a pakistan", "oman", "sri lanka", "RHODES GREECE", "albania", "Portugal",
  "AFTER PORTUGAL= south of france", "bulgaria sking", "JAMAICA"];
if (process.argv[2] === "--undo") { for (const r of JSON.parse(readFileSync(LOG, "utf8"))) { await client.folders.update(acct, r.id, { data: { name: r.old } }); console.log("undo", r.old); } process.exit(0); }
const ps = one(await client.projects.accountProjectsIndex(acct)); const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
const seen = new Map(); for (let page = 1; page <= 20; page++) { const d = one(await client.folders.list(acct, proj.root_folder_id, { page, page_size: 50 })); const b = seen.size; for (const k of d) seen.set(k.id, k); if (d.length < 50 || seen.size === b) break; }
const tops = [...seen.values()]; const done = existsSync(LOG) ? JSON.parse(readFileSync(LOG, "utf8")) : [];
for (const [i, n] of ORDER.entries()) {
  const f = tops.find((t) => t.name.replace(/^\d\d\. /, "").trim() === n); if (!f) { console.log("NOT FOUND", n); continue; }
  const name = `${String(i + 1).padStart(2, "0")}. ${n}`; if (f.name === name) continue;
  let back; for (let t = 0; ; t++) { try { back = one(await client.folders.update(acct, f.id, { data: { name } })); break; } catch (e) { if (e.statusCode !== 429 || t > 8) throw e; await new Promise((s) => setTimeout(s, 15000)); } }
  await new Promise((s) => setTimeout(s, 2500));
  if (back.name !== name) throw new Error("rename did not stick: " + n);
  done.push({ id: f.id, old: f.name, new: name, at: new Date().toISOString() }); writeFileSync(LOG, JSON.stringify(done, null, 1)); console.log(name);
}
console.log("renamed", done.length, "| left unnumbered:", tops.filter((t) => !ORDER.includes(t.name.replace(/^\d\d\. /, "").trim())).map((t) => t.name).join(" | "));
