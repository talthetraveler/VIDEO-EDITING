// Read-only: list files (id, name, size, folder) in the trial-related Frame.io folders -> JSON.
//   node scripts/_trials-audit-list.mjs <out.json>
import { writeFileSync } from "node:fs";
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const F = { approved: "f77f3cb5-3d67-4d41-9106-9b9ccdf3c298", scheduled: "1ef8d2fa-04ad-4fbf-bc3a-121d19f06757", montana: "b0e1d8f2-d415-4924-8348-dd6f8940ce48", posted: "a555fd61-ed24-40e4-8641-89b73aff07f3" };
const out = { folders: {}, files: [] };
const subs = one(await client.folders.list(acc.id, F.posted)) ?? [];
for (const s of (Array.isArray(subs) ? subs : [subs])) if (s.type === "folder") { out.folders["posted/" + s.name] = s.id; }
out.folders = { ...F, ...out.folders };
for (const [k, id] of Object.entries(out.folders)) {
  const fs = await filesIn(client, acc.id, id);
  for (const f of fs) if (f.type !== "folder") out.files.push({ id: f.id, name: f.name, mb: +((f.file_size ?? 0) / 1048576).toFixed(1), folder: k, created: (f.created_at || "").slice(0, 16) });
  console.log(k, id, fs.length);
}
writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
