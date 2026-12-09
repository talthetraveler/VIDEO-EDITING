// One-off: prove the new country-order PDF is fully on Frame.io, then delete MY older version of it (Tal 2026-11-14 pasted the real order).
import { makeClient } from "./lib/frameio-deliver.mjs"; import { appendFileSync, statSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const NEW = "1d9533b2-fc3f-4990-88d3-37be3d4aee50", OLD = "3ce6f8c0-77fa-4435-a496-66b197159e81", LOCAL = "A:/CLAUDE WORK/guide/Country_Order.pdf";
let d, http;
for (let i = 0; i < 30; i++) {
  d = one(await client.files.show(acct, NEW, { include: "media_links.original" }));
  const u = d?.media_links?.original?.download_url;
  if (u && d.status !== "created") { const r = await fetch(u, { headers: { Range: "bytes=0-1023" } }); http = r.status; if (http === 206 || http === 200) break; }
  await sleep(4000);
}
console.log("new:", d.name, d.status, d.file_size, "local", statSync(LOCAL).size, "http", http);
if (!(http === 206 || http === 200) || d.file_size !== statSync(LOCAL).size) { console.log("NOT VERIFIED - old one left alone"); process.exit(1); }
const o = one(await client.files.show(acct, OLD)); console.log("old:", o.name, o.status, o.file_size);
await client.files.delete(acct, OLD);
appendFileSync("A:/CLAUDE WORK/guide/_deleted.log", `${new Date().toISOString()} ${OLD} THE SIDE QUESTER / ${o.name} | my older version, replaced by ${NEW} (Tal's own country order, 2026-11-14)\n`);
console.log("deleted old", OLD);
