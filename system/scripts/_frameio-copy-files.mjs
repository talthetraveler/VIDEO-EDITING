// Tal 2026-12-06: "move that there to be posted on other platforms" / "just add the things there".
// COPIES files (originals stay where they are) into a destination folder.  node _frameio-copy-files.mjs <destFolderId> <fileId>...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const a = one(await client.accounts.index()); const acct = (Array.isArray(a) ? a[0] : a).id;
const [dest, ...ids] = process.argv.slice(2);
for (const id of ids) {
  try { const r = one(await client.files.copy(acct, id, { copy_metadata: true, copy_comments: "none", data: { parent_id: dest } })); console.log("copied", id, "->", r?.id ?? JSON.stringify(r).slice(0, 120)); }
  catch (e) { console.log("FAILED", id, e?.message ?? e); }
}
