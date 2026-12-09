// Read-only: prints the raw Frame.io record of one file. node _show-file.mjs <id> [<id>...]
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
for (const id of process.argv.slice(2)) { const f = one(await client.files.show(acct, id)); console.log(JSON.stringify(f).slice(0, 700)); }
