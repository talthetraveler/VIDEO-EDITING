#!/usr/bin/env node
// READ-ONLY, fast: every file under one folder path, walked in parallel. node _frameio-live-tree.mjs "SOCIAL ACCORDS/SHOT IN ISRAEL" [out.json]
import { writeFileSync } from "node:fs";
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (x) => { const d = one(x); return Array.isArray(d) ? d : d ? [d] : []; };
const client = makeClient(); const want = process.argv[2].split("/").map((s) => s.trim().toUpperCase());
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function tryit(f) { for (let i = 0; i < 6; i++) { try { return await f(); } catch (e) { if (i === 5) { console.error("FAILED", e.message?.slice(0, 120)); return []; } await sleep(1500 * 2 ** i); } } }
async function subs(a, id) { const seen = new Map(); for (let page = 1; page <= 40; page++) { const d = arr(await tryit(() => client.folders.list(a, id, { page, page_size: 50 }))); const n = seen.size; for (const k of d) if (k?.id && k.type === "folder") seen.set(k.id, k); if (d.length < 50 || seen.size === n) break; } return [...seen.values()]; }
const out = []; let act = 0; const q = [];
for (const acc of arr(await client.accounts.index())) for (const pr of arr(await client.projects.accountProjectsIndex(acc.id))) {
  if (pr.name.trim().toUpperCase() !== want[0]) continue;
  let at = { id: pr.root_folder_id, path: pr.name.trim() };
  for (const w of want.slice(1)) { const k = (await subs(acc.id, at.id)).find((x) => x.name.trim().toUpperCase() === w); if (!k) throw new Error("no folder " + w); at = { id: k.id, path: at.path + "/" + k.name.trim() }; }
  q.push({ a: acc.id, ...at });
}
await new Promise((done) => { const go = () => { if (!q.length && !act) return done(); while (act < 4 && q.length) { const n = q.shift(); act++; (async () => {
  for (const f of await tryit(() => filesIn(client, n.a, n.id))) if (f.type !== "folder") out.push({ id: f.id, name: f.name, bytes: f.file_size ?? null, at: f.created_at, path: n.path });
  for (const k of await subs(n.a, n.id)) q.push({ a: n.a, id: k.id, path: n.path + "/" + k.name.trim() }); })().finally(() => { act--; go(); }); } }; go(); });
if (process.argv[3]) writeFileSync(process.argv[3], JSON.stringify(out, null, 1));
const c = {}; for (const f of out) c[f.path] = (c[f.path] || 0) + 1; for (const p of Object.keys(c).sort()) console.log(String(c[p]).padStart(4), p);
