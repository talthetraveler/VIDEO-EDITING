// Read-only: prints the signed original download URL of a Frame.io file.  node _fio-url.mjs <fileId>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
console.log(one(await client.files.show(acct, process.argv[2], { include: "media_links.original" })).media_links.original.download_url);
