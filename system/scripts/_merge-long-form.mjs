// Tal 2026-11-12: "We shouldn't have a folder called edited content or short form edited ... and then a tab edited.
// It should just be short form edited ... the videos from Tab should be there also. You can just write tab edit."
// Per country: SHORT FORM (Tal's edits) -> renamed SHORT FORM EDITED; every file from EDITED BY TAB and the
// edited-type folders moves into it (Tab's renamed "TAB EDIT - <name>"); anything over 3 min goes to LONG FORM EDITED.
// Emptied folders are left in place (uploads still running recreate drive folder names). node _merge-short-form.mjs [--run]
import { makeClient } from "./lib/frameio-deliver.mjs"; import { appendFileSync, writeFileSync } from "node:fs";
const RUN = process.argv.includes("--run"); const LOG = "A:/CLAUDE WORK/guide/_merge-long-form.log";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const sleep = (ms) => new Promise((s) => setTimeout(s, ms));
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct));
const root = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).root_folder_id;
async function call(fn) { for (let t = 0; t < 6; t++) { try { return await fn(); } catch (e) { if (t === 5) throw e; await sleep(/429|rate/i.test(e.message) ? 20000 : 3000); } } }
const pages = async (fn) => { const out = []; let after; do { const r = await call(() => fn(after ? { after } : {})); const d = one(r); out.push(...(Array.isArray(d) ? d : d?.data ?? [])); const nx = (r?.response?.links ?? r?.links)?.next; after = nx ? new URL(nx, "https://x").searchParams.get("after") : null; } while (after); return out; };
const kids = (id) => pages((o) => client.folders.index(acct, id, o));
async function filesUnder(id) { const out = []; for (const k of await kids(id)) { if (k.type === "folder") out.push(...(await filesUnder(k.id))); else out.push(k); } return out; }
async function duration(id) { const f = one(await call(() => client.files.show(acct, id, { include: "metadata" }))); const m = (f.metadata || []).find((x) => /^duration$/i.test(x.field_definition_name)); return m ? Number(m.value) : null; }
const SKIP = /^(ALL EDITED VIDEOS|Travel Videos edited by Tab|B ROLLS|ALL PICTURES|israel|podcast|TAL STUDIOS|eytan|A\. Best)/i;
const SRC = /^(long form edited|long form content edited|long form edited contnet|edited youtube video|YOUTUBE EDITED VIDEO|LONG FORM \(Tal's edits\))$/i;   // Tal 2026-11-12: 'a long form, then a youtube edited, but it's the same, should be one folder'
const PENDING = /^(India|a pakistan|Thailamd)$/;   // drive uploads still landing in their long-form folders: merge those after the upload
const BUSINESS = /C5905|37133B62/i;   // Tal named these business (Philippines)
const plan = [];
for (const top of (await kids(root)).filter((k) => k.type === "folder" && !SKIP.test(k.name))) {
  const subs = (await kids(top.id)).filter((k) => k.type === "folder");
  if (PENDING.test(top.name)) continue;
  const srcs = subs.filter((s) => SRC.test(s.name.trim()) && !/^LONG FORM EDITED$/i.test(s.name)); if (!srcs.length) continue;
  let short = subs.find((s) => /^SHORT FORM (EDITED|\(Tal's edits\))$/i.test(s.name)); let long = subs.find((s) => /^LONG FORM (EDITED|\(Tal's edits\))$/i.test(s.name));
  let biz = subs.find((s) => /^BUSINESS VIDEOS$/i.test(s.name));
  for (const s of srcs) for (const f of await filesUnder(s.id)) {
    const d = null;
    const tab = /EDITED BY TAB/i.test(s.name); const nm = tab && !/^TAB EDIT/i.test(f.name) ? `TAB EDIT - ${f.name}` : f.name;
    const to = "LONG FORM EDITED";
    plan.push({ country: top.name, from: s.name, id: f.id, name: f.name, newName: nm, dur: d, to });
  }
  if (!RUN) continue;
  if (short && short.name !== "SHORT FORM EDITED") await call(() => client.folders.update(acct, short.id, { data: { name: "SHORT FORM EDITED" } }));
  if (long && long.name !== "LONG FORM EDITED") await call(() => client.folders.update(acct, long.id, { data: { name: "LONG FORM EDITED" } }));
  const ensure = async (cur, name) => cur || one(await call(() => client.folders.create(acct, top.id, { data: { name } })));
  for (const m of plan.filter((p) => p.country === top.name)) {
    try {
      if (m.to === "SHORT FORM EDITED") short = await ensure(short, m.to); else if (m.to === "LONG FORM EDITED") long = await ensure(long, m.to); else biz = await ensure(biz, m.to);
      const dest = m.to === "SHORT FORM EDITED" ? short : m.to === "LONG FORM EDITED" ? long : biz;
      await call(() => client.files.move(acct, m.id, { data: { parent_id: dest.id } }));
      if (m.newName !== m.name) await call(() => client.files.update(acct, m.id, { data: { name: m.newName } }));
      appendFileSync(LOG, `ok ${top.name} | ${m.from} | ${m.name} -> ${m.to}${m.newName !== m.name ? " as " + m.newName : ""}\n`);
    } catch (e) { appendFileSync(LOG, `FAIL ${top.name} | ${m.name}: ${e.message}\n`); }
    await sleep(650);
  }
}
writeFileSync("A:/CLAUDE WORK/guide/_merge-long-form-plan.json", JSON.stringify(plan, null, 1));
const c = {}; for (const p of plan) c[p.to] = (c[p.to] || 0) + 1;
console.log(RUN ? "RAN" : "DRY", plan.length, JSON.stringify(c), "tab renamed", plan.filter((p) => p.newName !== p.name).length, "no duration", plan.filter((p) => p.dur == null).length);
