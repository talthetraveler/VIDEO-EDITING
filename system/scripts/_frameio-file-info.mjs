// Prints one Frame.io file's name, size and status (read-only). node _frameio-file-info.mjs <id>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const f = one(await client.files.show(acct, process.argv[2]));
console.log(f?.name, "| size", f?.file_size, "| status", f?.status, "| media", f?.media_type);
