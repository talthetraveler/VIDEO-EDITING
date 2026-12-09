// Tal 2026-11-10: "If you're gonna delete a video and then fix it up with a new and better version, then that's okay."
// Deletes ONE file by id after printing its name and folder; refuses unless --yes and the name matches --expect.
import { makeClient } from "./lib/frameio-deliver.mjs";
const a = process.argv.slice(2), id = a[0], expect = a[a.indexOf("--expect") + 1];
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const f = one(await client.files.show(acct, id)); console.log("file:", f?.name, "| parent:", f?.parent_id, "| created:", f?.created_at);
if (!a.includes("--yes")) process.exit(0);
if (!expect || f?.name !== expect) { console.log("REFUSED: name does not match --expect"); process.exit(1); }
await client.files.delete(acct, id); console.log("deleted", id);
