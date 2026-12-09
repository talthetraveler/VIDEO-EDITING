import { makeClient, resolveFolder, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const c = makeClient(); const d = await resolveFolder(c, process.argv[2].split("/"));
const kids = one(await c.folders.list(d.accountId, d.folderId)); console.log(d.trail.join(" / "));
for (const k of kids) { console.log(k.type, k.id, k.name); if (k.type === "folder" && k.name.includes("PREMIERE")) {
  for (const f of await filesIn(c, d.accountId, k.id)) console.log("   ", f.type, f.id, f.name, f.file_size); } }
