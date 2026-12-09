// Read-only: view_url of Frame.io files / version stacks.  node _fio-viewurl.mjs <id>...
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient(); const acct = arr(await client.accounts.index())[0].id;
for (const id of process.argv.slice(2)) {
  let x; try { x = one(await client.versionStacks.show(acct, id)); } catch { x = one(await client.files.show(acct, id)); }
  console.log(id.slice(0, 8), x.name, x.view_url ?? JSON.stringify(Object.keys(x)));
}
