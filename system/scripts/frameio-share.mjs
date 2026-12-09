#!/usr/bin/env node
// List the files inside a Frame.io share link (READ-ONLY).
//   node system/scripts/frameio-share.mjs <share-uuid | f.io / next.frame.io url>
// Prints JSON [{id,name,type}] to stdout. f.io short links: resolve with
// `curl -sI <url>` first, the Location header carries the share uuid.
import { FrameioClient } from "frameio";
import { loadAuth } from "./frameio-login-spa.mjs";
const ACCOUNT = "81f57ddf-de4c-40fb-bd14-afef691a48b2";
const arg = process.argv[2] ?? "";
const id = (arg.match(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/) ?? [])[0];
if (!id) { console.error("give a share uuid or URL"); process.exit(1); }
const auth = loadAuth();
const client = new FrameioClient({ token: () => auth.getToken() });
const data = (r) => r?.response?.data ?? r?.data ?? r;
const share = data(await client.shares.show(ACCOUNT, id));
console.error("SHARE:", share?.name, "| assets:", share?.asset_count ?? "?");
const seen = new Map();
let after;
for (let i = 0; i < 40; i++) {
  const r = await client.shares.listAssets(ACCOUNT, id, after ? { after, page_size: 50 } : { page_size: 50 });
  const d = data(r); const list = Array.isArray(d) ? d : [];
  let added = 0;
  for (const a of list) if (!seen.has(a.id)) { seen.set(a.id, a); added++; }
  after = r?.links?.next ? new URL(r.links.next, "https://x").searchParams.get("after") : (r?.response?.links?.next ? new URL(r.response.links.next, "https://x").searchParams.get("after") : null);
  if (!added || !after) break;
}
console.log(JSON.stringify([...seen.values()].map((a) => ({ id: a.id, name: a.name, type: a.type, parent_id: a.parent_id })), null, 1));

// --fetch: pull each file's `efficient` proxy (640x360 H.264+AAC, tiny) into the
// shared proxy cache so frameio-transcribe.mjs --only <ids> can read them.
// Never downloads an original.
if (process.argv.includes("--fetch")) {
  const { existsSync, statSync, createWriteStream, mkdirSync, writeFileSync } = await import("node:fs");
  const { pipeline } = await import("node:stream/promises");
  const { Readable } = await import("node:stream");
  const DIR = "C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/cache/proxies";
  mkdirSync(DIR, { recursive: true });
  const meta = [];
  for (const a of seen.values()) {
    if (a.type !== "file") continue;
    const f = data(await client.files.show(ACCOUNT, a.id, { include: "media_links.efficient" }));
    meta.push({ id: a.id, name: a.name, duration: f?.duration ?? null, size_mb: f?.file_size ? +(f.file_size / 1048576).toFixed(1) : null });
    const url = f?.media_links?.efficient?.download_url ?? f?.media_links?.efficient?.url;
    const dest = `${DIR}/${a.id}.mp4`;
    if (existsSync(dest) && statSync(dest).size > 0) continue;
    if (!url) { console.error(`  ${a.name}: no efficient proxy`); continue; }
    const r = await fetch(url);
    if (!r.ok) { console.error(`  ${a.name}: HTTP ${r.status}`); continue; }
    await pipeline(Readable.fromWeb(r.body), createWriteStream(dest));
    console.error(`  ${a.name}  ${(statSync(dest).size / 1048576).toFixed(1)}MB`);
  }
  const out = process.argv[process.argv.indexOf("--fetch") + 1];
  if (out && !out.startsWith("--")) writeFileSync(out, JSON.stringify(meta, null, 1));
}
