#!/usr/bin/env node
// DELIVER a finished render to Frame.io.
//
//   node scripts/frameio-deliver.mjs projects/jamaica-bike/JAMAICA_V14.mp4
//   node scripts/frameio-deliver.mjs <file> --name "JAMAICA — BIKE — V14.mp4"
//   node scripts/frameio-deliver.mjs --resolve          # just prove the folder resolves
//
// SAFETY: the destination is locked to FINAL VIDEOS / EDITED BY CLAUDE.
// Passing --folder requires --allow-any-folder as well, so a typo can never
// drop a render into a source-footage folder.
//
// QA GATE (2026-12-09): deliver() refuses a video without a passing, sha256-matched <file>.qa.json. When that record
// is missing or stale, this CLI runs scripts/qa-gate.mjs on the file first (so Tal Studio, deliver.sh, _povfinal.sh,
// _outro1s.sh - every caller of this CLI - get the gate without changes). A FAILED record is not re-run: fix the video.
//   --expect-logo / --mode <m> / --slug <s> / --edit <EDIT.json> are passed to the gate.   --no-auto-qa skips the auto-run.
//   Override, with a reason that is logged: TAL_QA_OVERRIDE="<why>" node scripts/frameio-deliver.mjs <file>
import { deliver, resolveFolder, makeClient, filesIn, DELIVERY_PATH, DeliverError } from "./lib/frameio-deliver.mjs";
import { qaState, isGatedVideo } from "./lib/qa-gate-check.mjs";
import { spawnSync } from "node:child_process";
import { basename, join } from "node:path";
import { statSync, existsSync, readFileSync, writeFileSync } from "node:fs";

const ROOT_DIR = "C:/Users/taldo/Downloads/videos to edit/system";

const args = process.argv.slice(2);
const flag = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : null; };
const has = (n) => args.includes(n);

const VALUED = new Set(["--name", "--folder", "--mode", "--slug", "--edit"]);
const file = args.find((a, i) => !a.startsWith("--") && !VALUED.has(args[i - 1]));
const folderArg = flag("--folder");
const mb = (b) => (b / 1048576).toFixed(1) + " MB";

if (folderArg && !has("--allow-any-folder")) {
  console.error("--folder is locked. The delivery destination is FINAL VIDEOS / EDITED BY CLAUDE.");
  console.error("If you really mean another folder, add --allow-any-folder. Never point it at source footage.");
  process.exit(2);
}
const destination = folderArg ?? DELIVERY_PATH;

if (has("--resolve")) {
  const client = makeClient();
  const d = await resolveFolder(client, destination);
  const existing = await filesIn(client, d.accountId, d.folderId);
  console.log(`RESOLVED: ${d.trail.join(" / ")}`);
  console.log(`  folder_id : ${d.folderId}`);
  console.log(`  account_id: ${d.accountId}`);
  console.log(`  contains  : ${existing.length} file(s)`);
  for (const f of (process.env.FRAMEIO_LIST_ALL ? existing : existing.slice(0, 20))) console.log(`      - ${f.name}`);
  process.exit(0);
}

if (!file) {
  console.error("usage: node scripts/frameio-deliver.mjs <render.mp4> [--name \"Display Name.mp4\"] [--resolve]");
  process.exit(2);
}

const size = statSync(file).size;

// the QA gate: run it when this exact file has no current record (deliver() is what actually enforces it)
if (isGatedVideo(file) && !has("--no-auto-qa")) {
  const st = await qaState(file);
  if (!st.ok && st.state !== "failed") {
    console.log(`QA record ${st.state} for ${basename(file)} - running the gate first`);
    const pass = [];
    if (has("--expect-logo")) pass.push("--expect-logo");
    for (const k of ["--mode", "--slug", "--edit"]) if (flag(k)) pass.push(k, flag(k));
    spawnSync(process.execPath, [join(ROOT_DIR, "scripts/qa-gate.mjs"), file, ...pass], { stdio: "inherit" });
  }
}

console.log(`DELIVERING  ${basename(file)}  (${mb(size)})`);

try {
  const res = await deliver(file, destination, {
    displayName: flag("--name") ?? undefined,
    onProgress: (p) => console.log(`  … ${p.stage}${p.bytes ? ` (${mb(p.bytes)})` : ""}`),
  });
  // Record it the same way auto-deliver.mjs does. Without this, a file
  // uploaded by hand is invisible to the rest of the system — frameio-remove
  // refused to clean one up because it "was not delivered by this system".
  try {
    const log = join(ROOT_DIR, "projects/_frameio/delivered.json");
    const all = existsSync(log) ? JSON.parse(readFileSync(log, "utf8")) : [];
    all.push({ slug: "(manual)", render: file, render_mtime: statSync(file).mtimeMs,
      delivered_at: new Date().toISOString(), ...res });
    writeFileSync(log, JSON.stringify(all, null, 2), "utf8");
  } catch (e) { console.error(`  (could not update delivered.json: ${e.message})`); }

  console.log("");
  console.log("FRAME.IO UPLOAD OK");
  console.log(`  file      : ${res.name}`);
  console.log(`  file_id   : ${res.file_id}`);
  console.log(`  folder    : ${res.folder_path}`);
  console.log(`  folder_id : ${res.folder_id}`);
  console.log(`  size      : ${mb(res.size)} in ${res.parts} part(s)`);
  console.log(`  status    : ${res.status ?? "(none reported)"}${res.upload_status ? ` / upload ${res.upload_status}` : ""}`);
  if (res.view_url) console.log(`  url       : ${res.view_url}`);
} catch (e) {
  // Never mark an edit delivered on a failure, and never delete the local file.
  console.error("");
  console.error("RENDER COMPLETE");
  console.error("FRAME.IO UPLOAD FAILED");
  console.error(`Local file: ${file}  (kept — nothing was deleted)`);
  console.error(`Stage: ${e instanceof DeliverError ? e.stage : "unknown"}`);
  console.error(`Error: ${e.message}`);
  process.exit(1);
}
