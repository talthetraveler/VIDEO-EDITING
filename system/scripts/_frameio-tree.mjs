// Read-only: prints THE SIDE QUESTER folder tree to a depth, with each folder's direct file count by type.
// node _frameio-tree.mjs [depth=3] [startPath] > tree.txt
import { makeClient, resolveFolder } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient(); const depth = +(process.argv[2] || 3); const start = process.argv[3];
const acct = (one(await client.accounts.index()) || [])[0]?.id;
let root;
if (start) root = (await resolveFolder(client, start)).folderId;
else { const ps = one(await client.projects.accountProjectsIndex(acct)); root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id; }
async function children(id) {
  const out = []; let after;
  do {
    const r = await client.folders.index(acct, id, after ? { after, page_size: 100 } : { page_size: 100 });
    const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? []));
    const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null;
  } while (after);
  return out;
}
async function walk(id, path, lvl) {
  const kids = await children(id);
  const folders = kids.filter((k) => k.type === "folder");
  const files = kids.filter((k) => k.type !== "folder");
  const kinds = {}; for (const f of files) { const e = (f.name.match(/\.[^.]+$/) || ["?"])[0].toLowerCase(); kinds[e] = (kinds[e] || 0) + 1; }
  console.log(`${"  ".repeat(lvl)}${path.split("/").pop() || "/"}  [${files.length} files${files.length ? ": " + Object.entries(kinds).map(([k, v]) => k + " " + v).join(", ") : ""}]  id=${id}`);
  if (lvl < depth) for (const f of folders) await walk(f.id, path + "/" + f.name, lvl + 1);
}
await walk(root, start || "", 0);
