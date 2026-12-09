// Read-only: for each "name|folder|localfile" line, every Frame.io copy of <name> in <folder>: id, size, status, vs local size.
import { readFileSync, existsSync, statSync } from "node:fs";
import { makeClient, resolveFolder, filesIn } from "./lib/frameio-deliver.mjs";
const c = makeClient(); const cache = {};
for (const l of readFileSync(process.argv[2], "utf8").split("\n").filter(Boolean)) {
  const [name, folder, local] = l.split("|");
  try {
    if (!cache[folder]) { const d = await resolveFolder(c, folder.split("/").map((s) => s.trim())); cache[folder] = { d, files: await filesIn(c, d.accountId, d.folderId) }; }
    const hits = cache[folder].files.filter((f) => f.name === name);
    const ls = local && existsSync(local) ? statSync(local).size : null;
    if (!hits.length) console.log(`MISSING | ${name} | ${folder}`);
    for (const h of hits) console.log(`${ls == null ? "NOLOCAL" : h.file_size === ls ? "SAME" : "DIFF"} | ${h.status} | ${h.file_size} | local ${ls} | ${h.id} | ${name} | ${cache[folder].d.trail.join("/")}`);
  } catch (e) { console.log(`ERR | ${name} | ${folder} | ${e.message.slice(0, 100)}`); }
}
