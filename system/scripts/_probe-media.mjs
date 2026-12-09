// Read-only: does a Frame.io file really hold its bytes? node _probe-media.mjs <id>...  -> status, declared size, bytes the storage really has
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
for (const id of process.argv.slice(2)) {
  try {
    const d = one(await client.files.show(acct, id, { include: "media_links.original" }));
    const u = d?.media_links?.original?.download_url; let real = "no link";
    if (u) { const r = await fetch(u, { headers: { Range: "bytes=0-15" } }); real = r.status + " " + (r.headers.get("content-range") || r.headers.get("content-length") || ""); }
    console.log(JSON.stringify({ id, name: d.name, status: d.status, file_size: d.file_size, storage: real }));
  } catch (e) { console.log(JSON.stringify({ id, error: String(e.message).slice(0, 120) })); }
}
