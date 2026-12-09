// Read-only: how many copies of each named reel are in its folder now.
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
const tops = []; for (let page = 1; page <= 3; page++) { const d = one(await client.folders.list(acct, proj.root_folder_id, { page, page_size: 50 })); tops.push(...d); if (d.length < 50) break; }
const T = [["04. Greece", "SHORT FORM EDITED", "ferry"], ["26. Jordan q", "SHORT FORM EDITED", "horse stable"], ["31. sri lanka", "SHORT FORM EDITED", "no budget"], ["30. oman", "SHORT FORM EDITED", "every restaurant"], ["29. a pakistan", "SHORT FORM EDITED", "Lahore"], ["ALL EDITED VIDEOS. REELS AND MORE FROM TRAVELS", "GENERAL", "2 Years"], ["12. taiwan", "SHORT FORM EDITED", "TAB EDIT"], ["ALL EDITED VIDEOS. REELS AND MORE FROM TRAVELS", "Recreates", ""]];
for (const [top, sub, k] of T) { const t = tops.find((x) => x.name.trim() === top); if (!t) { console.log("no folder", top); continue; }
  const s = (one(await client.folders.list(acct, t.id, { page_size: 50 })) || []).find((x) => x.name === sub); if (!s) { console.log("no sub", top, sub); continue; }
  const fs = (await filesIn(client, acct, s.id)).filter((f) => f.name.includes(k)); const by = {}; for (const f of fs) (by[f.name] ||= []).push(f.created_at.slice(0, 10));
  for (const [n, d] of Object.entries(by)) if (k || d.length > 1) console.log(`${top}/${sub} | ${n} | x${d.length} | ${d.join(",")}`); }
