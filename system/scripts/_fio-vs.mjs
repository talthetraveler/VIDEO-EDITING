// Read-only: head file of each Frame.io version stack.  node _fio-vs.mjs <versionStackId>...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
for (const id of process.argv.slice(2)) {
  const vs = one(await client.versionStacks.show(acct, id)); const h = vs.head_version?.id ?? vs.head_version_id;
  const f = one(await client.files.show(acct, h));
  console.log(id.slice(0, 8), vs.name, "-> head", h, ((f.file_size ?? 0) / 1048576).toFixed(1) + "MB", (f.created_at || "").slice(0, 16), f.name);
}
