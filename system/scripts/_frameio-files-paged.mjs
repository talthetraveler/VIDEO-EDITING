#!/usr/bin/env node
// READ-ONLY. List every file (recursive) under folder ids, using folders.index with cursor paging.
//   node system/scripts/_frameio-files-paged.mjs <folderId>[=label] ...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const arr = (x) => (Array.isArray(x) ? x : x?.data && Array.isArray(x.data) ? x.data : x ? [x] : []);
const client = makeClient();
const acct = arr(one(await client.accounts.index()))[0].id;
async function kids(id) {
  const out = []; let after;
  do {
    const r = await client.folders.index(acct, id, after ? { after, page_size: 100 } : { page_size: 100 });
    out.push(...arr(one(r)));
    const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null;
  } while (after);
  return out;
}
for (const a of process.argv.slice(2)) {
  const [id, label] = a.split("=");
  const walk = async (fid, path) => {
    for (const k of await kids(fid)) {
      if (k.type === "folder") await walk(k.id, `${path}/${k.name}`);
      else console.log(`${path}\t${k.id}\t${k.type}\t${k.file_size ? (k.file_size/1048576).toFixed(1) : "?"}MB\t${(k.created_at||"").slice(0,10)}\t${k.name}`);
    }
  };
  await walk(id, label || id);
}
