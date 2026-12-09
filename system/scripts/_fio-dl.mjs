// Downloads a Frame.io file's original to a local path (read-only on Frame.io).  node _fio-dl.mjs <fileId> <out>
import { writeFileSync } from "node:fs";
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
const d = one(await client.files.show(acct, process.argv[2], { include: "media_links.original" }));
const res = await fetch(d.media_links.original.download_url); writeFileSync(process.argv[3], Buffer.from(await res.arrayBuffer())); console.log("ok", d.name);
