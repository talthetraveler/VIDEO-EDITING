// Upload finished Social Accords carousels to Frame.io for review.
//
//   node system/scripts/frameio-upload-carousels.mjs <slug> [<slug>...] [--dry]
//
// Destination (Tal, 2026-11-23): SHOT IN ISRAEL / FINAL VIDEOS / FOR MONTANA TO REVIEW /
//   CAROUSEL / <PERSON NAME> / 01.png ... NN.png  +  "<PERSON NAME> - REVIEW.jpg" (all slides on one sheet)
// Folders are created if missing; an existing file with the same name is skipped, never replaced.
// Every upload is verified by deliver() before the next one starts.
import { readFileSync, existsSync, readdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";
import { makeClient, resolveFolder, filesIn, deliver } from "./lib/frameio-deliver.mjs";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..", "projects", "carousels");
const BASE = ["SHOT IN ISRAEL", "FINAL VIDEOS", "FOR MONTANA TO REVIEW"];
const args = process.argv.slice(2);
const dry = args.includes("--dry");
const slugs = args.filter((a) => !a.startsWith("--"));
if (!slugs.length) { console.error("usage: frameio-upload-carousels.mjs <slug>... [--dry]"); process.exit(2); }

const one = (r) => r?.response?.data ?? r?.data ?? r;
const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : d ? [d] : []; };
const title = (slug) => slug.split("-").map((w) => w.toUpperCase()).join(" ");

async function childFolder(client, accountId, parentId, name) {
  const kids = arr(await client.folders.list(accountId, parentId, { page_size: 100 }));
  let hit = kids.find((k) => k.type === "folder" && k.name.trim().toUpperCase() === name.toUpperCase());
  if (!hit && !dry) hit = one(await client.folders.create(accountId, parentId, { data: { name } }));
  return hit?.id;
}

const client = makeClient();
const base = await resolveFolder(client, BASE);
console.log("base:", base.trail.join(" / "));
const carouselId = await childFolder(client, base.accountId, base.folderId, "CAROUSEL");

for (const slug of slugs) {
  const dir = join(ROOT, slug, "slides");
  if (!existsSync(dir)) { console.log(`SKIP ${slug}: no slides/`); continue; }
  // video slides ship as NN.mp4 (2026-12-04), photo slides as NN.png
  const slides = readdirSync(dir).filter((f) => /^\d\d\.(png|mp4)$/.test(f)).sort();
  // review sheet: all slides on one image
  execFileSync("python", [join(dirname(fileURLToPath(import.meta.url)), "carousel-sheet.py"), dir]);
  const sheet = join(ROOT, slug, "_sheet.jpg");
  // spec.json "title" overrides the slug-derived folder name (myron-gaines-ucla was really FIU)
  const specPath = join(ROOT, slug, "spec.json");
  const name = (existsSync(specPath) && JSON.parse(readFileSync(specPath, "utf8")).title) || title(slug);
  const folderId = carouselId && await childFolder(client, base.accountId, carouselId, name);
  const have = folderId ? await filesIn(client, base.accountId, folderId) : [];
  const existing = new Set(have.map((f) => f.name));
  // --replace <slug>: a carousel that changed after upload. Upload the new file first,
  // then delete the old one of the same name (Tal 2026-11-10: replacing an old
  // version of my own upload with a better one is OK).
  const replace = args.includes("--replace");
  // Tal 2026-11-23: "title the carousel post like 1, 2. That should just be the title."
  // -> slides are "1.png", "2.png" ... in posting order; the sheet is "REVIEW.jpg".
  const jobs = [...slides.map((f) => [join(dir, f), `${parseInt(f, 10)}.${f.slice(-3)}`]), [sheet, "REVIEW.jpg"]];
  const wanted = new Set(jobs.map(([, d]) => d));
  for (const [path, display] of jobs) {
    const old = have.filter((f) => f.name === display);
    if (old.length && !replace) { console.log(`  have ${display}`); continue; }
    if (dry) { console.log(`  would upload ${display}`); continue; }
    // deliver() needs .trail when handed a resolved folder (it logs the path)
    const dest = { accountId: base.accountId, projectId: base.projectId, folderId, trail: [...base.trail, "CAROUSEL", name] };
    await deliver(path, dest, { displayName: display, client });
    console.log(`  ok   ${display}`);
    for (const o of old) { await client.files.delete(base.accountId, o.id); console.log(`  replaced old ${display} (${o.id})`); }
  }
  // --replace also clears this carousel's stale files from earlier namings/versions
  // (e.g. "ARNO MICHAELIS - 05.png" after the carousel shrank or got renamed).
  // Only runs after every new file above was uploaded and verified.
  if (replace && !dry) {
    for (const f of have) {
      if (wanted.has(f.name)) continue;
      await client.files.delete(base.accountId, f.id);
      console.log(`  removed stale ${f.name} (${f.id})`);
    }
  }
}
