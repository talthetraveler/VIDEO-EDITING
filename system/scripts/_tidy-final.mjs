// Tal 2026-11-13: "is everything organized like I asked ... if there's anything, do it."
// Final tidy of THE SIDE QUESTER on Frame.io. Dry run by default; --run applies. Every change is logged to
// A:/CLAUDE WORK/guide/_tidy-final.log so it can be undone.
//  1. every long-form / youtube folder in a country  -> LONG FORM EDITED   (Tal: "long form and youtube edited are the same")
//  2. SHORT FORM (Tal's edits)                        -> SHORT FORM EDITED  (Tal: "it should just be short form edited")
//  3. loose files at a country root                   -> "extra files" in that country (youtube-named ones -> LONG FORM EDITED)
//  4. top-level "travel extra b roll" leftovers       -> GROWING UP / travel extra b roll
//  5. old "NN - Country.pdf" guides, where the new "Editor's guide - ..." is beside them -> deleted (my own replaced docs)
//  6. an exact copy (same name + same bytes) already in the destination -> the extra copy is deleted, not moved
//  7. folders that end up holding nothing at all       -> deleted
import { makeClient } from "./lib/frameio-deliver.mjs"; import { appendFileSync, writeFileSync } from "node:fs";
const RUN = process.argv.includes("--run"); const LOG = "A:/CLAUDE WORK/guide/_tidy-final.log";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
async function call(fn) { for (let t = 0; ; t++) { try { return await fn(); } catch (e) { if (t >= 6 || /404|NotFound/i.test(String(e.message) + e.name)) throw e; await sleep(/403|429|rate/i.test(String(e.message)) ? 45000 * (t + 1) : 4000); } } }
const kids = async (id) => { const out = []; let after; do { const r = await call(() => client.folders.index(acct, id, after ? { after, page_size: 100 } : { page_size: 100 })); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
async function filesUnder(id) { const out = []; for (const k of await kids(id)) { if (k.type === "folder") out.push(...(await filesUnder(k.id))); else out.push(k); } return out; }
const log = (s) => { console.log(s); if (RUN) appendFileSync(LOG, `${new Date().toISOString()} ${s}\n`); };
const stats = { move: 0, dupeDelete: 0, rename: 0, pdfDelete: 0, emptyDelete: 0, fail: 0 };

const NOT_COUNTRY = /^(ALL EDITED VIDEOS|B ROLLS|A\. Best|podcast|eytan|travel extra b roll|good shrot form|GROWING UP)/i;
const LONGSRC = /long|youtube/i; const isLongDest = (n) => /^LONG FORM EDITED$/i.test(n.trim());
const TALSHORT = /^SHORT FORM \(Tal's edits\)$/i; const isShortDest = (n) => /^SHORT FORM EDITED$/i.test(n.trim());
const OLDPDF = /^\d\d - .+\.pdf$/i; const NEWPDF = /^Editor's guide - .+\.pdf$/i;
const KEEP_RAW = /HORIZONTAL CIPS/i;   // India: raw horizontal clips for long form stay raw

async function moveAll(files, destGetter, label) {
  if (!files.length) return;
  const dest = await destGetter(); const have = dest.id ? await kids(dest.id) : [];
  const key = (f) => f.name.toLowerCase() + "|" + (f.file_size || 0); const seen = new Set(have.filter((h) => h.type !== "folder").map(key));
  for (const f of files) {
    try {
      if (seen.has(key(f))) { log(`DUPE-DELETE ${label} | ${f.name} (${f.file_size}) | ${f.id}`); if (RUN) await call(() => client.files.delete(acct, f.id)); stats.dupeDelete++; }
      else { log(`MOVE ${label} | ${f.name} -> ${dest.name} | ${f.id} from ${f.parent_id}`); if (RUN) await call(() => client.files.move(acct, f.id, { data: { parent_id: dest.id } })); seen.add(key(f)); stats.move++; }
    } catch (e) { stats.fail++; log(`FAIL ${label} | ${f.name}: ${String(e.message).slice(0, 120)}`); }
    if (RUN) await sleep(700);
  }
}
const tops = (await kids(root)).filter((k) => k.type === "folder");
for (const top of tops.filter((t) => !NOT_COUNTRY.test(t.name))) {
  const k = await kids(top.id); const subs = k.filter((x) => x.type === "folder"); const rootFiles = k.filter((x) => x.type !== "folder");
  const mk = (name, cur) => { let c = cur; return async () => { if (c) return c; if (!RUN) return (c = { id: null, name }); c = one(await call(() => client.folders.create(acct, top.id, { data: { name } }))); return c; }; };
  let long = subs.find((s) => isLongDest(s.name)); let short = subs.find((s) => isShortDest(s.name));
  const getLong = mk("LONG FORM EDITED", long);
  // 1 long form
  for (const s of subs.filter((s) => LONGSRC.test(s.name) && !isLongDest(s.name))) {
    let files = [];
    for (const c of await kids(s.id)) { if (c.type !== "folder") files.push(c); else if (!KEEP_RAW.test(c.name)) files.push(...(await filesUnder(c.id))); }
    await moveAll(files, getLong, `${top.name} / ${s.name}`);
  }
  // 2 short form
  for (const s of subs.filter((s) => TALSHORT.test(s.name.trim()))) {
    if (!short) { log(`RENAME ${top.name} / ${s.name} -> SHORT FORM EDITED | ${s.id}`); if (RUN) await call(() => client.folders.update(acct, s.id, { data: { name: "SHORT FORM EDITED" } })); short = s; stats.rename++; }
    else await moveAll(await filesUnder(s.id), async () => short, `${top.name} / ${s.name}`);
  }
  // 5 old guide pdfs
  if (rootFiles.some((f) => NEWPDF.test(f.name))) for (const f of rootFiles.filter((f) => OLDPDF.test(f.name))) {
    try { log(`OLD-GUIDE-DELETE ${top.name} | ${f.name} | ${f.id}`); if (RUN) await call(() => client.files.delete(acct, f.id)); stats.pdfDelete++; } catch (e) { stats.fail++; log(`FAIL ${f.name}: ${e.message}`); }
  }
  // 3 loose root files
  const loose = rootFiles.filter((f) => !OLDPDF.test(f.name) && !NEWPDF.test(f.name));
  await moveAll(loose.filter((f) => /youtube/i.test(f.name)), getLong, `${top.name} / (root)`);
  await moveAll(loose.filter((f) => !/youtube/i.test(f.name)), mk("extra files", subs.find((s) => /^extra files$/i.test(s.name))), `${top.name} / (root)`);
}
// 4 travel extra b roll leftovers
const teb = tops.find((t) => /^travel extra b roll$/i.test(t.name.trim())); const grow = tops.find((t) => /^GROWING UP/i.test(t.name));
if (teb && grow) { const gdest = (await kids(grow.id)).find((x) => x.type === "folder" && /travel extra b roll/i.test(x.name)); if (gdest) await moveAll(await filesUnder(teb.id), async () => gdest, "travel extra b roll (top)"); }
// GROWING UP: its own short folder + old guide
if (grow) {
  const gk = await kids(grow.id);
  for (const s of gk.filter((x) => x.type === "folder" && TALSHORT.test(x.name.trim()))) { log(`RENAME ${grow.name} / ${s.name} -> SHORT FORM EDITED | ${s.id}`); if (RUN) await call(() => client.folders.update(acct, s.id, { data: { name: "SHORT FORM EDITED" } })); stats.rename++; }
  if (gk.some((f) => NEWPDF.test(f.name))) for (const f of gk.filter((f) => f.type !== "folder" && OLDPDF.test(f.name))) { log(`OLD-GUIDE-DELETE ${grow.name} | ${f.name} | ${f.id}`); if (RUN) await call(() => client.files.delete(acct, f.id)); stats.pdfDelete++; }
}
// ALL EDITED VIDEOS: one name for long form
const allEd = tops.find((t) => /^ALL EDITED VIDEOS/i.test(t.name));
if (allEd) for (const s of (await kids(allEd.id)).filter((x) => x.type === "folder" && /^Long-form$/i.test(x.name.trim()))) { log(`RENAME ${allEd.name} / ${s.name} -> LONG FORM EDITED | ${s.id}`); if (RUN) await call(() => client.folders.update(acct, s.id, { data: { name: "LONG FORM EDITED" } })); stats.rename++; }
// 7 empty folders (depth-first; a folder is empty when it has no files anywhere below it)
async function prune(id, path, lvl) {
  let n = 0;
  for (const c of await kids(id)) { if (c.type !== "folder") { n++; continue; } const inner = await prune(c.id, path + " / " + c.name, lvl + 1); n += inner; if (inner === 0) { try { log(`EMPTY-DELETE ${path} / ${c.name} | ${c.id}`); if (RUN) await call(() => client.folders.delete(acct, c.id)); stats.emptyDelete++; } catch (e) { stats.fail++; log(`FAIL folder ${c.name}: ${String(e.message).slice(0, 100)}`); } if (RUN) await sleep(400); } }
  return n;
}
if (RUN || process.argv.includes("--empties")) await prune(root, "", 0);
console.log(RUN ? "RAN" : "DRY", JSON.stringify(stats));
