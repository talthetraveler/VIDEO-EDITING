#!/usr/bin/env node
// Tal 2026-11-10: "move everything from drive that's not on frame, to frame io !!!"
// Uploads every A:/COPY 12 media file that is NOT on Frame.io (list: A:/CLAUDE WORK/transcribe/drive-not-on-frameio.json)
// into THE SIDE QUESTER / <same folder path as on the drive>, reusing existing folders case-insensitively (Frame.io "Georgia" = drive "georgia").
// Read-only on the drive. Upload only, never deletes. Resumable: verified uploads are logged and skipped on a rerun.
// Order: travel folders Tal named first; the israel folder is skipped (travel project; ask Tal where it goes).
import { readFileSync, existsSync, appendFileSync, statSync } from "node:fs";
import { dirname } from "node:path";
import { makeClient, deliver } from "./lib/frameio-deliver.mjs";
const args = process.argv.slice(2);
// 2026-11-12: --list <file> picks another upload list (the per-folder recount found 6,179 files the first list missed).
const LIST = args.includes("--list") ? args[args.indexOf("--list") + 1] : "A:/CLAUDE WORK/transcribe/drive-not-on-frameio.json", LOG = "A:/CLAUDE WORK/transcribe/drive-only-upload.jsonl";
const _a2 = 0, DRY = args.includes("--dry"), CONC = args.includes("--concurrency") ? +args[args.indexOf("--concurrency") + 1] : 2;
const ORDER = ["georgia/sony clips","georgia","Thailamd","albania","japan","RHODES GREECE","Spain. Canary islands","cyprus","Portugal","AFTER PORTUGAL= south of france","california","miami","malasyia","bulgaria sking","A. Best PICs","travel extra b roll","a pakistan","PHILLIPINES","India","Turkey","ALL PICTURES TAKEN","podcast and lectures","eytan engage"];
const SKIP = /^israel\/|(^|\/)\._/i;   // israel folder, and macOS "._" resource-fork stubs
const one = (r) => r?.response?.data ?? r?.data ?? r, arr = (x) => { const d = one(x); return Array.isArray(d) ? d : d ? [d] : []; };
const gb = (b) => (b / 1e9).toFixed(2);
const done = new Set(existsSync(LOG) ? readFileSync(LOG, "utf8").split("\n").filter(Boolean).map(l => JSON.parse(l)).filter(r => r.ok).map(r => r.local) : []);
const rank = (p) => { const i = ORDER.findIndex(o => p.toLowerCase().startsWith(o.toLowerCase() + "/")); return i < 0 ? 999 : i; };
const todo = JSON.parse(readFileSync(LIST, "utf8")).files.filter(f => !SKIP.test(f.p) && !done.has(f.p)).sort((a, b) => rank(a.p) - rank(b.p) || a.p.localeCompare(b.p));
console.log(`${todo.length} files, ${gb(todo.reduce((t, r) => t + r.bytes, 0))} GB to upload (${done.size} already done)`);
if (DRY) { for (const r of todo.slice(0, 15)) console.log("  ", r.p); process.exit(0); }
const client = makeClient();
// THE SIDE QUESTER is a PROJECT, not a folder: find it by name and start at its root folder.
const acct = arr(await client.accounts.index())[0]?.id;
const proj = arr(await client.projects.accountProjectsIndex(acct)).find(p => (p.name || "").trim().toUpperCase() === "THE SIDE QUESTER");
if (!proj) throw new Error("project THE SIDE QUESTER not found");
const base = { accountId: acct, projectId: proj.id, folderId: proj.root_folder_id ?? proj.root_asset_id, trail: [proj.name.trim()] };
console.log("project", base.trail[0], base.folderId);
const cache = new Map();
async function child(parentId, name) {
  const key = parentId + "/" + name.toLowerCase(); if (cache.has(key)) return cache.get(key);
  const kids = [], seen = new Set();
  for (let page = 1; page <= 40; page++) { const d = arr(await client.folders.list(acct, parentId, { page, page_size: 50 }).catch(() => [])); const b = seen.size;
    for (const k of d) if (k?.id && !seen.has(k.id)) { seen.add(k.id); kids.push(k); } if (d.length < 50 || seen.size === b) break; }
  let hit = kids.find(k => k.type === "folder" && k.name.trim() === name) || kids.find(k => k.type === "folder" && k.name.trim().toLowerCase() === name.toLowerCase());
  if (!hit) hit = one(await client.folders.create(acct, parentId, { data: { name } }));
  if (!hit?.id) throw new Error(`could not create folder ${name}`); cache.set(key, hit.id); return hit.id;
}
const chain = new Map();
const folderFor = (rel) => { if (!chain.has(rel)) chain.set(rel, (async () => { let cur = base.folderId; for (const s of rel.split("/").filter(Boolean)) cur = await child(cur, s); return cur; })()); return chain.get(rel); };
let ok = 0, bad = 0, bytes = 0; const queue = [...todo];
async function worker() {
  for (let r = queue.shift(); r; r = queue.shift()) {
    const local = "A:/COPY 12/" + r.p;
    // wifi drops: wait and retry the same file instead of burning through the list
    for (let tries = 0; tries < 30; tries++) {
      try { await fetch("https://api.frame.io", { method: "HEAD" }); break; } catch { if (tries === 0) console.log(new Date().toTimeString().slice(0,5), "offline, waiting"); await new Promise(r => setTimeout(r, 60000)); }
    }
    try {
      if (!existsSync(local) || statSync(local).size !== r.bytes) throw new Error("local file changed since the list was made");
      const rel = dirname(r.p); const folderId = await folderFor(rel);
      const res = await deliver(local, { accountId: acct, folderId, projectId: base.projectId, trail: [...base.trail, ...rel.split("/")] }, { client, ingest: true });   // raw footage: QA-gate exempt (2026-12-09)
      appendFileSync(LOG, JSON.stringify({ ok: true, local: r.p, bytes: r.bytes, file_id: res.file_id, at: new Date().toISOString() }) + "\n");
      ok++; bytes += r.bytes; if ((ok + bad) % 10 === 0 || ok < 5) console.log(`${new Date().toTimeString().slice(0,5)} ok ${ok} fail ${bad} of ${todo.length}  ${gb(bytes)} GB  ${r.p}`);
    } catch (e) {
      appendFileSync(LOG, JSON.stringify({ ok: false, local: r.p, error: String(e.message).slice(0, 300), at: new Date().toISOString() }) + "\n");
      bad++; console.log(`FAIL ${r.p}: ${String(e.message).slice(0, 200)}`);
    }
  }
}
await Promise.all(Array.from({ length: CONC }, worker));
console.log(`DONE uploaded ${ok}, failed ${bad}, ${gb(bytes)} GB -> THE SIDE QUESTER`);
