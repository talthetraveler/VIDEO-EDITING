// Tal 2026-11-12: "sidequester, not posted yet, that folder on my frame io, we can move that to the edited by tab".
// Moves ONE folder into another folder (Frame.io keeps everything inside it). node _frameio-move-folder.mjs <folder_id> <parent_id>
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id; const [fid, pid] = process.argv.slice(2);
const r = await client.folders.move(acct, fid, { data: { parent_id: pid } });
const f = one(r); console.log("moved", f?.name, "-> parent", f?.parent_id);
