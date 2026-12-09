// Read-only: signed original download URLs for many Frame.io file ids -> JSON {id: url}.  node _fio-urls.mjs <out.json> <id>...
import { writeFileSync } from "node:fs";
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
const [out, ...ids] = process.argv.slice(2); const res = {}; let i = 0;
async function w() { while (i < ids.length) { const id = ids[i++]; try { res[id] = one(await client.files.show(acct, id, { include: "media_links.original" })).media_links.original.download_url; } catch { res[id] = null; } } }
await Promise.all(Array.from({ length: 6 }, w)); writeFileSync(out, JSON.stringify(res)); console.log(Object.values(res).filter(Boolean).length, "/", ids.length);
