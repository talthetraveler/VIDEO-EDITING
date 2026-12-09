// Compare every local carousel (projects/carousels/<slug>/slides) with Frame.io CAROUSEL/<NAME>.
// Prints per slug: OK / MISSING / OUTDATED (byte size differs or count differs) / NOT-RENDERED.
import { readdirSync, existsSync, statSync, readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { makeClient, resolveFolder, filesIn } from "./lib/frameio-deliver.mjs";
const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..", "projects", "carousels");
const one = (r) => r?.response?.data ?? r?.data ?? r;
const arr = (r) => { const d = one(r); return Array.isArray(d) ? d : d ? [d] : []; };
const title = (s) => s.split("-").map((w) => w.toUpperCase()).join(" ");
const client = makeClient();
const base = await resolveFolder(client, ["SHOT IN ISRAEL", "FINAL VIDEOS", "FOR MONTANA TO REVIEW"]);
const car = arr(await client.folders.list(base.accountId, base.folderId, { page_size: 100 })).find((k) => k.type === "folder" && k.name.toUpperCase() === "CAROUSEL");
const kids = [];
let page = arr(await client.folders.list(base.accountId, car.id, { page_size: 100 }));
kids.push(...page.filter((k) => k.type === "folder"));
const remote = new Map(kids.map((k) => [k.name.trim().toUpperCase(), k]));
const seen = new Set();
for (const slug of readdirSync(ROOT).sort()) {
  const dir = join(ROOT, slug);
  if (!statSync(dir).isDirectory() || slug.startsWith("_")) continue;
  const sd = join(dir, "slides");
  const slides = existsSync(sd) ? readdirSync(sd).filter((f) => /^\d\d\.(png|mp4)$/.test(f)).sort() : [];
  const sp = join(dir, "spec.json");
  const name = ((existsSync(sp) && JSON.parse(readFileSync(sp, "utf8")).title) || title(slug)).toUpperCase(); const r = remote.get(name); if (r) seen.add(name);
  if (!slides.length) { console.log(`NOT-RENDERED ${slug}${r ? " (but on Frame.io!)" : ""}`); continue; }
  if (!r) { console.log(`MISSING      ${slug} (${slides.length} slides)`); continue; }
  const files = await filesIn(client, base.accountId, r.id);
  const by = new Map(files.map((f) => [f.name, f]));
  const diffs = [];
  for (const f of slides) {
    const n = `${parseInt(f, 10)}.${f.slice(-3)}`; const rf = by.get(n);
    if (!rf) diffs.push(`no ${n}`); else if (rf.file_size && rf.file_size !== statSync(join(sd, f)).size) diffs.push(`${n} size`);
  }
  const extra = files.filter((f) => f.name !== "REVIEW.jpg" && !slides.some((s) => `${parseInt(s, 10)}.${s.slice(-3)}` === f.name)).map((f) => f.name);
  if (!by.has("REVIEW.jpg")) diffs.push("no REVIEW.jpg");
  if (extra.length) diffs.push("extra " + extra.join(","));
  console.log(`${diffs.length ? "OUTDATED    " : "OK          "} ${slug}${diffs.length ? "  " + diffs.join("; ") : ""}`);
}
for (const [n] of remote) if (!seen.has(n)) console.log(`REMOTE-ONLY  ${n}`);
