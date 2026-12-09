#!/usr/bin/env node
// Frame.io "tap to schedule": Tal sets a video's Status to "scheduled" in
// Frame.io, and this moves it into SHOT IN ISRAEL / FINAL VIDEOS / SCHEDULED TO POST,
// so the folder alone shows what is already scheduled.
// Tal, 2026-11-27: "make a status ... add to schedule, and then it moves to like
// another folder so that I know it's scheduled."
//
//   node system/scripts/frameio-schedule-watch.mjs            # dry run: lists what it WOULD move
//   node system/scripts/frameio-schedule-watch.mjs --apply    # moves them
//
// Runs every 10 minutes from Windows Task Scheduler ("Frame.io schedule watch",
// --apply) while the laptop is on. Watches every folder under FINAL VIDEOS except
// POSTED, the two trial folders and the destination itself. Moves only - never
// deletes, renames or changes the status. Every move is appended to
// system/projects/_frameio/scheduled-queue.json (name, file id, view link, time)
// so a later session can put it on the CRM schedule (the CRM has no API key yet).
import { readFileSync, writeFileSync, existsSync, appendFileSync } from "node:fs";
import { join } from "node:path";
import { makeClient, resolveFolder, filesIn } from "./lib/frameio-deliver.mjs";

const ROOT = "C:/Users/taldo/Downloads/videos to edit/system";
const QUEUE = join(ROOT, "projects/_frameio/scheduled-queue.json");
const LOG = join(ROOT, "projects/_frameio/schedule-watch.log");
const APPLY = process.argv.includes("--apply");
const WANT = "scheduled";                         // the Status option Tal taps
const DEST_NAME = "SCHEDULED TO POST";
const SKIP = /^(POSTED|SCHEDULED FOR TRIALS|APPROVED FOR TRIALS|SCHEDULED TO POST)\s*$/i;

const one = (r) => r?.response?.data ?? r?.data ?? r;
const log = (s) => { const line = `${new Date().toISOString()} ${s}`; console.log(line); try { appendFileSync(LOG, line + "\n"); } catch {} };
// Hard stop at 7 min: Task Scheduler's 8-min limit kills the wrapper but not this node process, and hung runs piled up
// (9 of them alive at once, the oldest 4 h, 2026-11-27).
setTimeout(() => { log("timed out after 7 min - exiting"); process.exit(2); }, 7 * 60e3).unref();

async function run() {
  const client = makeClient();
  const final = await resolveFolder(client, ["SHOT IN ISRAEL", "FINAL VIDEOS"]);
  const acct = final.accountId;
  // folders.list returns SUBFOLDERS only and files.list (filesIn) FILES only -
  // both are needed (measured 2026-11-27). folders.list replays page 1 for any
  // page number, so dedupe and stop when nothing new.
  const kids = async (id) => {
    const seen = new Map();
    for (let p = 1; p <= 20; p++) {
      let b = [];
      try { b = one(await client.folders.list(acct, id, { page: p, page_size: 100 })); } catch { break; }
      b = Array.isArray(b) ? b : b ? [b] : [];
      const n = seen.size; b.forEach((k) => seen.set(k.id, k));
      if (seen.size === n) break;
    }
    for (const f of await filesIn(client, acct, id).catch(() => [])) seen.set(f.id, f);
    return [...seen.values()];
  };

  // destination: find it, create it once if missing
  let top = await kids(final.folderId);
  let dest = top.find((k) => k.type === "folder" && k.name.trim().toUpperCase() === DEST_NAME);
  if (!dest && APPLY) {
    dest = one(await client.folders.create(acct, final.folderId, { data: { name: DEST_NAME } }));
    log(`created folder ${DEST_NAME}`);
  }

  const statusOf = async (id) => {
    const m = one(await client.metadata.show(acct, id, { show_null: true }));
    return (m.metadata ?? m).find((x) => x.field_definition_name === "Status")?.value?.[0]?.display_name ?? null;
  };

  // walk FINAL VIDEOS, skipping posted / trials / destination folders.
  // Only videos can be scheduled, so project files (.xml/.srt/.txt) are not
  // checked; and Status is read 8 at a time - one by one took 15 min for 1,450
  // files (2026-11-27).
  const t0 = Date.now();
  const files = [];
  const walk = async (folderId, path) => {
    for (const k of await kids(folderId)) {
      if (k.type === "folder") { if (!SKIP.test(k.name)) await walk(k.id, `${path}/${k.name.trim()}`); continue; }
      if (k.type !== "file" && k.type !== "version_stack") continue;
      if (k.type === "file" && !/\.(mp4|mov|m4v)$/i.test(k.name)) continue;
      files.push({ id: k.id, name: k.name, from: path, view_url: k.view_url ?? null });
    }
  };
  await walk(final.folderId, "FINAL VIDEOS");
  const hits = [];
  for (let i = 0; i < files.length; i += 8) {
    const batch = files.slice(i, i + 8);
    const sts = await Promise.all(batch.map((f) => statusOf(f.id).catch(() => null)));
    batch.forEach((f, j) => { if ((sts[j] ?? "").toLowerCase() === WANT) hits.push(f); });
  }
  const checked = files.length;
  const secs = Math.round((Date.now() - t0) / 1000);

  if (!hits.length) { log(`checked ${checked} video(s) in ${secs}s, none set to "${WANT}"`); return; }

  const queue = existsSync(QUEUE) ? JSON.parse(readFileSync(QUEUE, "utf8")) : [];
  for (const h of hits) {
    if (!APPLY) { log(`would move: ${h.from}/${h.name}`); continue; }
    await client.files.move(acct, h.id, { data: { parent_id: dest.id } });
    const f = one(await client.files.show(acct, h.id));
    const ok = f.parent_id === dest.id;
    log(`${ok ? "moved" : "NOT MOVED"}: ${h.from}/${h.name} -> ${DEST_NAME}`);
    if (ok) queue.push({ file_id: h.id, name: h.name, from: h.from, view_url: f.view_url ?? h.view_url, scheduled_at: new Date().toISOString(), in_crm: false });
  }
  if (APPLY) writeFileSync(QUEUE, JSON.stringify(queue, null, 1));
}

// One Frame.io request timing out ("timeout", first scheduled run 2026-11-27)
// should not cost a whole cycle: retry once after 30 s, then give up until the
// next 10-minute run. A rerun is safe - moved files are no longer in the walk.
for (let attempt = 1; ; attempt++) {
  try { await run(); break; }
  catch (e) {
    log(`ERROR (attempt ${attempt}) ${e.message}`);
    if (attempt >= 2) process.exit(1);
    await new Promise((r) => setTimeout(r, 30000));
  }
}
