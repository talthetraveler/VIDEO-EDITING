// Replace a slide on Frame.io IN PLACE: upload the new file into the folder, then move it INTO the existing version
// stack (or stack it on top of a plain file), so it becomes the head and the old versions + comments stay underneath.
// Tal 2026-12-21: "just replace the current one on the frame".
//   node _fio-stack-replace.mjs <folderId> --list
//   node _fio-stack-replace.mjs <folderId> <localFile> "<existing item name>" "<new display name>"
import { makeClient, deliver } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : (d?.data ?? []); };
const client = makeClient();
const acct = arr(await client.accounts.index())[0].id;
const [folder, a2, target, newName] = process.argv.slice(2);

async function kids() {
  const out = [];
  for (let page = 1; page <= 10; page++) {
    const d = arr(await client.folders.list(acct, folder, { page, page_size: 50 }));
    out.push(...d); if (d.length < 50) break;
  }
  return out;
}
const items = [...arr(await client.files.list(acct, folder, { page_size: 50 })).map((x) => ({ ...x, type: "file" })),
  ...arr(await client.versionStacks.list(acct, folder, { page_size: 50 })).map((x) => ({ ...x, type: "version_stack" }))];
async function list() {
  for (const k of items) {
    let extra = "";
    if (k.type === "version_stack") {
      const vs = arr(await client.versionStacks.index(acct, k.id));
      extra = " [" + vs.map((f) => f.name).join(" | ") + "]";
    }
    console.log(k.type.padEnd(14), k.id, k.name + extra);
  }
}
async function replace() {
const hit = items.filter((k) => k.name === target);
if (hit.length !== 1) { console.log(`REFUSED: ${hit.length} items named "${target}"`); return; }
const old = hit[0];
const up = await deliver(a2, { accountId: acct, folderId: folder, trail: ["IRAN WOMEN 2 - MONTANA"] }, { displayName: newName });
const newId = up?.file_id ?? up?.fileId ?? up?.id ?? up?.file?.id;
if (!newId) { console.log("upload returned no id", JSON.stringify(up).slice(0, 300)); return; }
console.log("uploaded", newName, newId);
try { await client.files.update(acct, newId, { data: { name: target } }); console.log("renamed to", target); } catch (e) { console.log("rename failed:", e.message); }
let stackId;
if (old.type === "version_stack") {
  await client.files.move(acct, newId, { data: { parent_id: old.id } });
  stackId = old.id;
} else {
  stackId = one(await client.versionStacks.create(acct, folder, { data: { file_ids: [old.id, newId] } })).id;
}
const vs = one(await client.versionStacks.show(acct, stackId));
const head = vs.head_version?.id ?? vs.head_version_id;
const all = arr(await client.versionStacks.index(acct, stackId)).map((f) => f.name);
console.log(head === newId ? "HEAD OK" : "HEAD NOT NEW (" + head + ")", "| stack", stackId, "| versions:", all.join(" | "));
}
if (a2 === "--list") await list(); else await replace();
