// Download ONE Frame.io original by file id. READ-ONLY on Frame.io.
//   node system/scripts/_dl-one.mjs <fileId> <out.mp4>
import { makeClient } from "./lib/frameio-deliver.mjs";
import { writeFileSync } from "node:fs";
const one = (r) => r?.data ?? r;
const [id, out] = process.argv.slice(2);
const client = makeClient();
const acc = (one(await client.accounts.index()))[0];
const d = one(await client.files.show(acc.id, id, { include: "media_links.original" }));
const url = d?.media_links?.original?.download_url ?? d?.media_links?.original?.url;
if (!url) throw new Error("no original link");
const r = await fetch(url); if (!r.ok) throw new Error("HTTP " + r.status);
const buf = Buffer.from(await r.arrayBuffer());
writeFileSync(out, buf);
console.log(d.name, buf.length, "bytes (Frame.io says", d.file_size, ")");
