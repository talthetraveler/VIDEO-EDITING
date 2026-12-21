// Read-only: download the ORIGINAL of Frame.io files (for posting). node _sq-fetch-original.mjs <outDir> <fileId>...
import { makeClient } from "./lib/frameio-deliver.mjs";
import { createWriteStream, mkdirSync } from "node:fs";
import { Readable } from "node:stream"; import { pipeline } from "node:stream/promises";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const [out, ...ids] = process.argv.slice(2); mkdirSync(out, { recursive: true });
const client = makeClient(); const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
for (const id of ids) {
  const d = one(await client.files.show(acc.id, id, { include: "media_links.original" }));
  const res = await fetch(d.media_links.original.download_url);
  const dest = `${out}/${d.name.replace(/[\\/:*?"<>|]/g, "_")}`;
  await pipeline(Readable.fromWeb(res.body), createWriteStream(dest));
  console.log(dest);
}
