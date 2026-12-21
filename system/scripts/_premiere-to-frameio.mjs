// Upload Premiere XML packages: <dest>/<NAME> - PREMIERE/{NAME.xml, NAME.srt, HOW TO OPEN.txt, media/cap_*.png}.
// Resume-safe: skips names already in a folder. Usage: node scripts/_premiere-to-frameio.mjs "<dest path>" <slug>...
import { readdirSync, readFileSync, writeFileSync, existsSync } from "node:fs";
import { makeClient, resolveFolder, deliver, filesIn } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const [destPath, ...slugs] = process.argv.slice(2);
const dest = await resolveFolder(client, destPath.split("/").map((s) => s.trim()));
console.log("DEST", dest.trail.join(" / "));
const locs = JSON.parse(readFileSync(process.env.LOCS, "utf8"));
async function ensure(parent, name) {
  const kids = one(await client.folders.list(dest.accountId, parent)) ?? [];
  const hit = (Array.isArray(kids) ? kids : [kids]).find((k) => k.type === "folder" && k.name.trim() === name);
  return hit ? hit.id : one(await client.folders.create(dest.accountId, parent, { data: { name } })).id;
}
const names = async (fid) => new Set((await filesIn(client, dest.accountId, fid)).map((f) => f.name));
async function up(path, fid, have) {
  const n = path.split("/").pop(); if (have.has(n)) return "skip";
  for (let t = 1; t <= 6; t++) {
    try { await deliver(path, { accountId: dest.accountId, folderId: fid, trail: [...dest.trail, "pkg"] }, { client }); return "up"; }
    catch (e) { console.log("  retry", n, t, String(e.message).slice(0, 120)); await new Promise((r) => setTimeout(r, 5000 * t)); }
  }
  throw new Error("UPLOAD FAILED " + n);
}
for (const slug of slugs) {
  const dir = `projects/${slug}/premiere`; const x = readdirSync(dir).find((n) => n.endsWith(".xml")); const NAME = x.slice(0, -4);
  const L = locs[slug]; const shoot = [...new Set(L.map((l) => l.folder))].join(" + ");
  // a package finished by premiere-extras.py (premiere.json) carries its own HOW TO OPEN.txt, music, logo, outro and
  // reference render: keep that text, and send every media file, not only the caption PNGs (2026-12-21, Sivan V3)
  const full = existsSync(`projects/${slug}/premiere.json`);
  if (!full) writeFileSync(`${dir}/HOW TO OPEN.txt`, [
    `${NAME} - Premiere Pro timeline (FCP7 XML). Works in Premiere Pro 2025 / 2026, Mac or Windows.`, ``,
    `1. Download this whole folder (keep the "media" folder next to the .xml).`,
    `2. Download the ${L.length} original clips below from Frame.io (SOCIAL ACCORDS / ${shoot})`,
    `   and put them INSIDE the "media" folder, with the caption PNGs.`,
    `3. Premiere: File > Import > ${NAME}.xml. It opens as a sequence called ${NAME} (1080x1920, 30 fps).`,
    `4. Premiere will say media is offline (the paths were written on a Windows laptop). In "Link Media" click Locate,`,
    `   open the media folder, pick the file it asks for, keep "Relink others automatically" ticked: every clip and caption links.`, ``,
    `Tracks: V1 = every shot at its exact in/out with the 9:16 crop (Motion > Scale/Position). V2 (+V3 for the end text) =`,
    `the captions as transparent PNGs in the preview's look - move, retime or delete freely. A1/A2 = the original sound.`,
    `${NAME}.srt = the same captions as text, if you want Premiere's own editable captions instead (File > Import, then drag`,
    `onto the timeline; turn V2/V3 off). Not in the XML: denoise, loudness, music, and any slow-motion or photo pop-up effects.`, ``,
    `Originals (${L.reduce((t, l) => t + (l.mb || 0), 0)} MB):`, ...L.map((l) => `  ${l.name}  (${l.mb} MB)`), ``].join("\n"));
  const top = await ensure(dest.folderId, `${NAME} - PREMIERE`); const med = await ensure(top, "media");
  let h = await names(top);
  const tops = [x, `${NAME}.srt`, "HOW TO OPEN.txt", ...readdirSync(dir).filter((n) => full && n.endsWith("_REFERENCE.mp4"))];
  for (const f of tops) { try { console.log(f, await up(`${dir}/${f}`, top, h)); } catch (e) { console.log("FAILED", f, e.message); if (f === x) throw e; } }
  h = await names(med); let k = 0;
  for (const f of readdirSync(`${dir}/media`).filter((n) => n.startsWith("cap_") || (full && /^[^_].*\.(png|wav|mp4)$/.test(n))).sort()) { if ((await up(`${dir}/media/${f}`, med, h)) === "up") k++; }
  const nT = (await names(top)).size, nM = (await names(med)).size, want = readdirSync(`${dir}/media`).filter((n) => n.startsWith("cap_") || (full && /^[^_].*\.(png|wav|mp4)$/.test(n))).length;
  console.log(`DONE ${NAME}: files beside the xml ${nT}/${tops.length}, captions on Frame.io ${nM}/${want}, uploaded now ${k}`);
}
