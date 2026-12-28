// Add NEW numbered slides to a Frame.io folder (refuses if the name exists): node _fio-add-new.mjs <folderId> <file.png> <name> ...
import { makeClient, deliver } from "./lib/frameio-deliver.mjs";
const arr = (r) => { const d = r?.response?.data ?? r?.data ?? r; return Array.isArray(d) ? d : (d?.data ?? []); };
const c = makeClient(); const A = arr(await c.accounts.index())[0].id;
const [folder, ...rest] = process.argv.slice(2);
const have = [...arr(await c.files.list(A, folder, { page_size: 50 })), ...arr(await c.versionStacks.list(A, folder, { page_size: 50 }))].map((k) => k.name); // folders.list returns sub-folders only;
for (let i = 0; i < rest.length; i += 2) {
  const [file, name] = [rest[i], rest[i + 1]];
  if (have.includes(name) || have.includes(name + ".png")) { console.log("REFUSED, exists:", name); continue; }
  const up = await deliver(file, { accountId: A, folderId: folder, trail: ["IRAN WOMEN 2 - MONTANA"] }, { displayName: name + ".png" });
  const id = up?.file_id ?? up?.fileId ?? up?.id ?? up?.file?.id;
  await c.files.update(A, id, { data: { name } }); console.log("added", name, id);
}
process.exit(0);
