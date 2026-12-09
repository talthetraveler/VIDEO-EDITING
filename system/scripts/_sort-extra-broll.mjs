// Tal 2026-11-12: travel extra b roll -> his named files to their countries, everything else into GROWING UP / travel extra b roll. node _sort-extra-broll.mjs [--run]
import { makeClient } from "./lib/frameio-deliver.mjs";
const RUN = process.argv.includes("--run"); const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const kids = async (id) => { const o = []; let after; do { const r = await client.folders.index(acct, id, after ? { after } : {}); const d = one(r); o.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return o; };
const tops = await kids(root); const top = (n) => tops.find((t) => t.type === "folder" && t.name.trim() === n);
const RULES = [[/^IMG_3176\./i, "India"], [/^IMG_228\d?\./i, "GROWING UP"], [/^IMG_(1748|2202)\./i, "GROWING UP"], [/^IMG_949[78]\./i, "indonesia"], [/^IMG_7561\./i, "Vietnam"], [/^DSC_?110\d*\./i, "ECUADOR DONe"], [/^DJI_20240328/i, "Georgia"], [/^C2052\./i, "Egypt"]];
const src = top("travel extra b roll"); const files = (await kids(src.id)).filter((k) => k.type === "file");
const g = top("GROWING UP"); let gsub = (await kids(g.id)).find((k) => k.type === "folder" && k.name === "travel extra b roll");
const plan = files.map((f) => { const r = RULES.find(([re]) => re.test(f.name)); return { f, to: r ? r[1] : "GROWING UP/travel extra b roll" }; });
const c = {}; for (const p of plan) c[p.to] = (c[p.to] || 0) + 1; console.log(files.length, "files", JSON.stringify(c));
console.log(plan.filter((p) => !p.to.includes("/")).map((p) => `${p.f.name} -> ${p.to}`).join("\n"));
if (!RUN) process.exit(0);
if (!gsub) gsub = one(await client.folders.create(acct, g.id, { data: { name: "travel extra b roll" } }));
let ok = 0; for (const p of plan) { const dest = p.to.includes("/") ? gsub.id : top(p.to).id; await client.files.move(acct, p.f.id, { data: { parent_id: dest } }); ok++; await new Promise((s) => setTimeout(s, 650)); }
console.log("moved", ok);
