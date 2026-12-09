// Download ONE Frame.io file's original (read-only).  node _frameio-get-original.mjs <file-id> <out path>
import { makeClient } from "./lib/frameio-deliver.mjs";
import { createWriteStream } from "node:fs"; import { pipeline } from "node:stream/promises"; import { Readable } from "node:stream";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const d = one(await client.files.show(acct, process.argv[2], { include: "media_links.original" }));
const url = d?.media_links?.original?.download_url ?? d?.media_links?.original?.url;
const r = await fetch(url); await pipeline(Readable.fromWeb(r.body), createWriteStream(process.argv[3])); console.log("saved");
