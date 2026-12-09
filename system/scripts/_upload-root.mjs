// Uploads one file to the ROOT of THE SIDE QUESTER project (Tal 2026-11-14: "upload to frame io ... to the side quester").
// node _upload-root.mjs <file> "<display name>"   -> uploads, then reads it back and checks the stored bytes.
import { makeClient, deliver } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const accountId = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(accountId));
const p = (Array.isArray(ps) ? ps : ps.data).find((x) => /side quester/i.test(x.name));
const r = await deliver(process.argv[2], { accountId, folderId: p.root_folder_id, trail: [p.name] }, { displayName: process.argv[3], client, ingest: true });   // raw footage: QA-gate exempt (2026-12-09)
console.log(JSON.stringify({ project: p.name, root: p.root_folder_id, result: r?.fileId ?? r?.id ?? r }));
