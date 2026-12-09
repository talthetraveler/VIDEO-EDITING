// Tal approved 2026-11-17: delete the second (re-rendered) copy of two reels, keep the first. Checks both exist and have the same duration first.
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs"; import { appendFileSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient(); const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name));
const kids = async (id) => { const d = one(await client.folders.list(acct, id, { page_size: 50 })); return Array.isArray(d) ? d : []; };
const T = [["26. Jordan q", "TAB EDIT - Jordan - I offered a horse stable a video for a ride.mp4"], ["31. sri lanka", "TAB EDIT - Sri Lanka - the restaurant had no budget, so I made an offer.mp4"]];
const tops = []; for (let page = 1; page <= 3; page++) { const d = one(await client.folders.list(acct, proj.root_folder_id, { page, page_size: 50 })); tops.push(...d); if (d.length < 50) break; }
for (const [top, name] of T) {
  const t = tops.find((x) => x.name.trim() === top); const sf = (await kids(t.id)).find((k) => k.name === "SHORT FORM EDITED");
  const g = (await filesIn(client, acct, sf.id)).filter((f) => f.name === name).sort((a, b) => a.created_at.localeCompare(b.created_at));
  if (g.length !== 2) { console.log("SKIP", name, "copies:", g.length, g.map((f) => f.created_at + " " + f.file_size + " " + f.status).join(" ; ")); continue; }
  const m = await Promise.all(g.map(async (f) => one(await client.files.show(acct, f.id, { include: "media_links.original" }))));
  const dur = m.map((x) => x.duration ?? x.media_info?.duration ?? null); console.log(name, "sizes", m.map((x) => x.file_size), "dur", dur, "status", m.map((x) => x.status));
  if (dur[0] == null || Math.abs(dur[0] - dur[1]) > 0.1) { console.log("SKIP duration differs/unknown", name); continue; }
  await client.files.delete(acct, g[1].id);
  appendFileSync("A:/CLAUDE WORK/guide/_deleted.log", `${new Date().toISOString()} ${g[1].id} THE SIDE QUESTER / ${top}/SHORT FORM EDITED / ${name} | re-render copy (same reel, same duration ${dur[1]}s, ${m[1].file_size} vs ${m[0].file_size} bytes), Tal approved cleanup 2026-11-17, kept ${g[0].id}\n`);
  console.log("deleted second copy of", name);
}
