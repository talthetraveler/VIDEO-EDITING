#!/usr/bin/env node
// frameio-intake.mjs - the small Frame.io lookups the Studio's footage intake needs (2026-12-09i). READ-ONLY on Frame.io.
//
//   node studio/frameio-intake.mjs resolve <folder-or-file-id>   -> {"kind":"folder"|"file","segments":[...],"fileName"?}
//   node studio/frameio-intake.mjs list "<A>/<B>/<C>"            -> {"trail":[...],"folderId","files":[{id,name,bucket,size_mb,media_type}]}
//   node studio/frameio-intake.mjs fetch <list.json>              -> pulls the 640x360 "efficient" proxy of each file in
//        list.json ({trail, files:[{id,name,bucket}]}) that is not cached yet, into projects/_frameio/cache/proxies/<id>.mp4,
//        and records them in cache/index/studio-<folder>.json + the merged discover-index.json, the same shape and merge
//        frameio-discover.mjs writes (fetch-hq.mjs reads that master to find originals later). Prints "fetch k/n" lines.
//
// "resolve" turns a pasted next.frame.io link into a folder path (walks parent_id up to the project root).
// "list" = the folder plus ONE level of sub-folders (discover's buckets) WITHOUT per-file files.show calls, so the Studio
// can tell in a few seconds whether every proxy is already cached and skip discovery.
// Why "fetch" exists: frameio-discover.mjs pages with `page:`, which the V4 API ignores (it pages with an `after`
// cursor); a folder with more than 50 files then lists short at random (measured 2026-12-09 on NAS DAILY: 95 or 96 of
// 96 on repeated runs). This lister follows the cursor (as lib/frameio-deliver.mjs pagedList does), and "fetch" fills
// whatever discover missed. A folder name may contain "/" ("SHALOM/SALAM"): escape it as "\/", the same rule as discover.
// Auth: the existing SPA login via lib/frameio-deliver makeClient. No token or signed URL is ever printed.
import { makeClient } from "../scripts/lib/frameio-deliver.mjs";
import { createWriteStream, existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { pipeline } from "node:stream/promises";
import { Readable } from "node:stream";

const SYS = "C:/Users/taldo/Downloads/videos to edit/system";
const CACHE = join(SYS, "projects/_frameio/cache"), PROXY_DIR = join(CACHE, "proxies"), INDEX_DIR = join(CACHE, "index");
const LIGHT = "media_links.thumbnail,media_links.scrub_sheet,media_links.video_h264_180,media_links.efficient";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (Array.isArray(d?.data) ? d.data : d ? [d] : []); };
const nm = (o) => String(o?.name ?? "").trim();
const norm = (x) => String(x).replace(/\s+/g, " ").trim().toLowerCase();
const out = (o) => { process.stdout.write(JSON.stringify(o) + "\n"); };
const fail = (msg, code = 2) => { out({ error: msg }); process.exit(code); };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// cursor paging (links.next -> after=...); the SDK's own loadNextPage URL-encodes the "?" and 404s
// A STABLE sort is required: unsorted, the API orders each page differently, page 2 overlaps page 1 and the list comes
// back short (measured 2026-12-09: 75 / 83 of 96). name_asc first; if an endpoint refuses it (422), created_at_asc.
async function paged(fn, a, f) {
  for (const sort of ["name_asc", "created_at_asc"]) {
    try { return await pagedSorted(fn, a, f, sort); } catch (e) { if (e?.statusCode !== 422) throw e; }
  }
  throw new Error("Frame.io refused both list sort orders");
}
async function pagedSorted(fn, a, f, sort) {
  const seen = new Map(); let after;
  for (let i = 0; i < 60; i++) {
    let r = null, err = null;
    for (let t = 0; t < 3 && r === null; t++) {
      try { r = await fn(a, f, after ? { page_size: 50, sort, after } : { page_size: 50, sort }); } catch (e) { if (e?.statusCode === 422) throw e; err = e; await sleep(1500 * (t + 1)); }
    }
    if (r === null) throw new Error("Frame.io list failed: " + String(err?.message || err).slice(0, 120));
    const before = seen.size; for (const x of arr(r)) if (x?.id) seen.set(x.id, x);
    if (seen.size === before && i > 0) break;
    const next = r?.response?.links?.next ?? r?.links?.next;
    const m = next && String(next).match(/[?&]after=([^&]+)/);
    if (!m) break;
    after = decodeURIComponent(m[1]);
  }
  return [...seen.values()];
}

const [cmd, arg] = process.argv.slice(2);
if (!cmd || !arg) fail("usage: resolve <id> | list <path> | fetch <list.json>", 1);
let client;
try { client = makeClient(); } catch (e) { fail("Frame.io is not signed in on this laptop (" + String(e.message).slice(0, 120) + ")", 3); }
const acct = arr(await client.accounts.index())[0];
if (!acct?.id) fail("no Frame.io account visible", 3);

if (cmd === "resolve") {
  if (!/^[0-9a-f-]{36}$/i.test(arg)) fail("not a Frame.io id");
  const projects = arr(await client.projects.accountProjectsIndex(acct.id));
  const roots = new Set(projects.map((p) => p.root_folder_id ?? p.root_asset_id).filter(Boolean));
  let kind = "folder", fileName = null, id = arg, f = null;
  try { f = one(await client.folders.show(acct.id, id)); } catch {}
  if (!f?.id) {
    try { const file = one(await client.files.show(acct.id, id)); if (file?.id) { kind = "file"; fileName = nm(file); id = file.parent_id; } } catch {}
    if (kind !== "file") fail("that Frame.io link does not open a folder or a file this login can see");
  }
  const segs = [];
  for (let guard = 0; id && guard < 12; guard++) {
    if (roots.has(id)) break;                                      // the project root itself is not a path segment
    const x = one(await client.folders.show(acct.id, id));
    if (!x?.id) break;
    segs.unshift(nm(x)); id = x.parent_id;
  }
  out({ kind, segments: segs, fileName });
} else if (cmd === "list") {
  const target = String(arg).split(/(?<!\\)\//).map((s) => s.replace(/\\\//g, "/").trim()).filter(Boolean);
  if (!target.length) fail("empty folder path");
  const projects = arr(await client.projects.accountProjectsIndex(acct.id));
  let found = null;
  for (const p of projects) {
    const root = p.root_folder_id ?? p.root_asset_id; if (!root) continue;
    let cur = root, trail = [nm(p)], ok = true;
    for (const seg of target) {
      const kids = await paged((a, b, q) => client.folders.list(a, b, q), acct.id, cur);
      const hit = kids.find((k) => norm(nm(k)) === norm(seg)) ?? kids.find((k) => norm(nm(k)).includes(norm(seg)));
      if (!hit) { ok = false; break; }
      trail.push(nm(hit)); cur = hit.id;
    }
    if (ok) { found = { id: cur, trail }; break; }
  }
  if (!found) fail(`could not find the Frame.io folder "${target.join(" / ")}"`);
  const buckets = [{ label: "(root)", id: found.id }];
  for (const sf of await paged((a, b, q) => client.folders.list(a, b, q), acct.id, found.id)) buckets.push({ label: nm(sf), id: sf.id });
  const files = [];
  for (const b of buckets) for (const f of await paged((a, x, q) => client.files.list(a, x, q), acct.id, b.id))
    files.push({ id: f.id, name: nm(f), bucket: b.label, size_mb: f.file_size ? +(f.file_size / 1048576).toFixed(1) : null, media_type: f.media_type ?? null });
  out({ trail: found.trail, folderId: found.id, files });
} else if (cmd === "fetch") {
  const L = JSON.parse(readFileSync(arg, "utf8"));
  if (!Array.isArray(L.files) || !Array.isArray(L.trail)) fail("list.json needs {trail, files}");
  mkdirSync(PROXY_DIR, { recursive: true }); mkdirSync(INDEX_DIR, { recursive: true });
  const todo = L.files.filter((f) => /^[0-9a-f-]{36}$/i.test(f.id) && !(existsSync(join(PROXY_DIR, f.id + ".mp4")) && statSync(join(PROXY_DIR, f.id + ".mp4")).size > 0));
  const rows = []; let got = 0, failed = 0;
  console.log(`fetch 0/${todo.length}`);
  for (const f of todo) {
    let d = f;
    try { d = one(await client.files.show(acct.id, f.id, { include: LIGHT })) ?? f; } catch {}
    const ml = d.media_links ?? {};
    const pick = (k) => ml[k]?.download_url ?? ml[k]?.url ?? null;
    const links = { thumbnail: pick("thumbnail"), scrub_sheet: pick("scrub_sheet"), p180: pick("video_h264_180"), efficient: pick("efficient") };
    rows.push({ id: f.id, bucket: f.bucket || "(root)", name: f.name || nm(d), size_mb: f.size_mb ?? null, duration: d.media_metadata?.duration ?? null, media_type: d.media_type ?? f.media_type ?? null, links });
    const url = links.efficient ?? links.p180;              // efficient = 640x360 H.264 + AAC (the 180p one has no audio)
    const dest = join(PROXY_DIR, f.id + ".mp4");
    if (!url) { failed++; console.log(`  ${f.name}: Frame.io has no proxy for it (still processing, or not a video)`); }
    else {
      try {
        const r = await fetch(url);
        if (!r.ok) { failed++; console.log(`  ${f.name}: HTTP ${r.status}`); }
        else { await pipeline(Readable.fromWeb(r.body), createWriteStream(dest + ".part")); renameSync(dest + ".part", dest); got++; }
      } catch (e) { failed++; rmSync(dest + ".part", { force: true }); console.log(`  ${f.name}: ${String(e.message).slice(0, 80)}`); }
    }
    console.log(`fetch ${got + failed}/${todo.length}`);
  }
  if (rows.length) {
    const slug = "studio-" + L.trail[L.trail.length - 1].toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
    const fi = join(INDEX_DIR, slug + ".json");
    const prev = existsSync(fi) ? JSON.parse(readFileSync(fi, "utf8")) : { target: L.trail, files: [] };
    const byId = new Map(prev.files.map((x) => [x.id, x])); for (const r of rows) byId.set(r.id, r);
    writeFileSync(fi, JSON.stringify({ target: L.trail, files: [...byId.values()] }, null, 2));
    // the same merge frameio-discover.mjs does, so fetch-hq.mjs can find these ids
    const merged = new Map();
    for (const fn of readdirSync(INDEX_DIR).filter((x) => x.endsWith(".json"))) {
      try { const j = JSON.parse(readFileSync(join(INDEX_DIR, fn), "utf8")); for (const x of j.files) merged.set(x.id, { ...x, shoot: j.target[j.target.length - 1] }); } catch {}
    }
    writeFileSync(join(CACHE, "discover-index.json.tmp"), JSON.stringify({ target: L.trail, files: [...merged.values()] }, null, 2));
    renameSync(join(CACHE, "discover-index.json.tmp"), join(CACHE, "discover-index.json"));
  }
  out({ fetched: got, failed, recorded: rows.length });
} else fail("unknown command " + cmd, 1);
