// Same-name files inside edited / reel folders of THE SIDE QUESTER (double deliveries). Report only; writes _same-bytes input for same-size groups.
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs"; import { writeFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
async function sub(id) { const all = new Map(); for (let page = 1; page <= 20; page++) { let d; for (let t = 0; t < 5; t++) { try { d = one(await client.folders.list(acct, id, { page, page_size: 50 })); break; } catch (e) { await wait(15000); } } d = Array.isArray(d) ? d : []; const b = all.size; for (const k of d) all.set(k.id, k); if (d.length < 50 || all.size === b) break; } await wait(300); return [...all.values()]; }
const RX = /edited|recreat|voiceover|reels|tab|short form|business/i; const pairs = []; const report = [];
async function walk(id, path, depth) {
  if (RX.test(path)) { let files = []; for (let t = 0; t < 5; t++) { try { files = await filesIn(client, acct, id); break; } catch (e) { await wait(15000); } }
    const by = {}; for (const x of files) (by[x.name] ||= []).push(x);
    for (const [n, g] of Object.entries(by)) if (g.length > 1) { g.sort((a, b) => a.created_at.localeCompare(b.created_at)); report.push(`${path} | ${n} | x${g.length} | sizes ${g.map((x) => x.file_size).join(",")} | ${g.map((x) => x.created_at.slice(0, 16)).join(",")}`);
      for (const e of g.slice(1)) if (e.file_size === g[0].file_size) pairs.push({ keep: { id: g[0].id, size: g[0].file_size, name: n, to: path }, extra: { id: e.id, size: e.file_size, name: n, to: path } }); } }
  if (depth < 4) for (const k of await sub(id)) await walk(k.id, path ? path + "/" + k.name : k.name, depth + 1);
}
await walk(proj.root_folder_id, "", 0);
console.log(report.join("\n")); writeFileSync(process.argv[2], JSON.stringify(pairs, null, 1)); console.log("same-name groups", report.length, "| same-size extras", pairs.length);
