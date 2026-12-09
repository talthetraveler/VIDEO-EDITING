// Read-only: are two Frame.io files the same bytes? node _same-bytes.mjs <list.json> <out.json>
// list: [{keep:{id,size,...}, extra:{id,size,...}}]. Compares sha1 of three byte ranges (start, middle, end) of the stored originals.
// Writes the pairs that MATCH to <out.json>; prints every pair that does not.
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, writeFileSync } from "node:fs"; import { createHash } from "node:crypto";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
async function sig(id) {
  const d = one(await client.files.show(acct, id, { include: "media_links.original" }));
  const u = d?.media_links?.original?.download_url; const n = d.file_size; if (!u || !n) return { status: d.status, size: n, sig: null };
  const C = 262144; const ranges = [[0, Math.min(C, n) - 1], [Math.max(0, Math.floor(n / 2) - C / 2), Math.min(n, Math.floor(n / 2) + C / 2) - 1], [Math.max(0, n - C), n - 1]];
  const h = createHash("sha1");
  for (const [a, b] of ranges) { const r = await fetch(u, { headers: { Range: `bytes=${a}-${b}` } }); if (r.status !== 206 && r.status !== 200) return { status: d.status, size: n, sig: null, http: r.status }; h.update(Buffer.from(await r.arrayBuffer())); }
  return { status: d.status, size: n, sig: h.digest("hex") };
}
const ok = []; let bad = 0;
for (const p of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
  try {
    const [k, e] = [await sig(p.keep.id), await sig(p.extra.id)];
    const same = k.sig && e.sig && k.sig === e.sig && k.size === e.size && /transcoded|uploaded/.test(k.status || "");
    if (same) ok.push(p); else { bad++; console.log("NOT PROVEN", p.extra.path, "/", p.extra.name, JSON.stringify(k), JSON.stringify(e)); }
  } catch (err) { bad++; console.log("ERROR", p.extra.name, String(err.message).slice(0, 100)); }
}
writeFileSync(process.argv[3], JSON.stringify(ok, null, 0));
console.log("same bytes", ok.length, "not proven", bad);
