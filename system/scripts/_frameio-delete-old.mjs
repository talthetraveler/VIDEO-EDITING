// Deletes OLD versions of Claude's own reels once the replacement is verified up (Tal 2026-11-10 rule). node _frameio-delete-old.mjs "<folder/path>" "<exact file name>" ... [--run]
import { makeClient } from "./lib/frameio-deliver.mjs";
const RUN = process.argv.includes("--run"); const a = process.argv.slice(2).filter((x) => x !== "--run");
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
const kids = async (id) => { const out = []; let after; do { const r = await client.folders.index(acct, id, after ? { after } : {}); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
for (let i = 0; i < a.length; i += 2) {
  let cur = root; for (const seg of a[i].split("/")) cur = (await kids(cur)).find((x) => x.type === "folder" && x.name.trim().toLowerCase() === seg.trim().toLowerCase())?.id;
  const hits = (await kids(cur)).filter((k) => k.type === "file" && k.name === a[i + 1]);
  console.log(hits.length, "x", a[i], "/", a[i + 1], hits.map((h) => h.file_size).join(","));
  if (RUN) for (const h of hits) { await client.files.delete(acct, h.id); console.log("  deleted", h.id); }
}
