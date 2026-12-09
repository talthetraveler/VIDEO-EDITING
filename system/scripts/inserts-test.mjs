#!/usr/bin/env node
// INSERTS-TEST — render one 3-4 s sample of every insert component and make contact sheets to LOOK at.
//
//   node system/scripts/inserts-test.mjs [--only big-number,flag-pop] [--check] [--force] [--bg <frame.png|film.mp4@sec>]
//
// Per sample: renders through inserts-lib (cached on A:), grabs 5 frames (in, mid-in, middle, pre-out, out), lays
// alpha overlays over a REAL footage frame (pov-hummus RAW at 30 s unless --bg) so readability is judged on footage,
// and writes  A:/CLAUDE WORK/studio-data/inserts-test/<kind>.jpg   (5 frames, 360x640 each, safe-area guides drawn)
//             A:/CLAUDE WORK/studio-data/inserts-test/ALL.jpg      (every component at its middle frame)
//             A:/CLAUDE WORK/studio-data/inserts-test/report.json  (render seconds, cached?, probe, hf check findings)
// --check also runs `hyperframes check` (lint + runtime + layout + contrast) on each built composition.
// Guides on the sheets: red = Reels UI zones (top 220 px, bottom 330 px, right 120 px from y 1000), blue = caption band.
import { existsSync, mkdirSync, writeFileSync, readFileSync, rmSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";
import { renderInsert, buildInsert, hfCheck, FF, lowPriority, ROOT } from "./inserts-lib.mjs";

const argv = process.argv.slice(2);
const opt = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : undefined; };
const only = opt("--only")?.split(",");
const OUT = "A:/CLAUDE WORK/studio-data/inserts-test";
mkdirSync(OUT, { recursive: true });
lowPriority();

const FILM = "A:/videos-to-edit-offload/system/projects/pov-hummus/POV_HUMMUS_RAW.mp4";
const bgArg = opt("--bg") || `${FILM}@30`;
const BG = join(OUT, "_bg.png");
if (!existsSync(BG) || opt("--bg")) {
  const [f, s] = bgArg.includes("@") ? bgArg.split("@") : [bgArg, "0"];
  if (/\.(png|jpe?g)$/i.test(f)) spawnSync(FF, ["-v", "error", "-y", "-i", f, "-vf", "scale=1080:1920", BG]);
  else spawnSync(FF, ["-v", "error", "-y", "-ss", s, "-i", f, "-frames:v", "1", BG]);
}
const PHOTO = join(OUT, "_photo.jpg");
if (!existsSync(PHOTO)) spawnSync(FF, ["-v", "error", "-y", "-ss", "62", "-i", FILM, "-frames:v", "1", "-vf", "crop=1080:810:0:420", PHOTO]);

export const SAMPLES = [
  { kind: "map-flyto", props: { country: "Israel", city: "Nazareth" } },
  { kind: "big-number", props: { value: 60, suffix: " YEARS", lead: "the same family, for", label: "one hummus shop" } },
  { kind: "counter", layout: "top", props: { value: 176, label: "tour agencies messaged" } },
  { kind: "waffle", props: { value: 78.7, total: 100, label: "sample: 78.7 of every 100" } },
  { kind: "waffle", name: "waffle-10", props: { value: 8, total: 10, display: "8 IN 10", label: "sample: eight in ten" } },
  { kind: "timeline", props: { title: "One hummus shop", items: [{ year: "1965", label: "His grandfather opens the shop" }, { year: "Then", label: "His father takes it over" }, { year: "Today", label: "Third generation, 60 years on" }] } },
  { kind: "kinetic-headline", props: { text: "ARAB CHRISTIAN", gold: ["CHRISTIAN"] } },
  { kind: "lower-third", props: { name: "Sample Name", role: "Hummus shop owner, third generation", flag: "il" } },
  { kind: "flag-pop", props: { country: "Israel" } },
  { kind: "quote-card", props: { quote: "Muslims, Jewish, Christians, we say it together.", who: "the shop owner", highlight: "together" } },
  { kind: "receipt-card", props: { publisher: "Sample Source", date: "Dec 2026", headline: "Placeholder headline for the layout test, with one highlighted phrase in it", highlight: "highlighted phrase", url: "example.org/layout-test" } },
  { kind: "photo-pop", props: { src: PHOTO, credit: "Photo: Tal Dooreck Aloni", caption: "the shop" } },
].filter((s) => !only || only.includes(s.kind) || only.includes(s.name));

const report = existsSync(join(OUT, "report.json")) ? JSON.parse(readFileSync(join(OUT, "report.json"), "utf8")) : {};
const sheets = [];
for (const s of SAMPLES) {
  const name = s.name || s.kind;
  process.stdout.write(`== ${name} ... `);
  let r;
  try {
    r = await renderInsert(s, { force: argv.includes("--force") });
  } catch (e) { console.log("FAILED", e.message); report[name] = { error: e.message }; continue; }
  console.log(`${r.cached ? "cached" : "rendered"} ${r.renderSec}s  ${r.dur}s ${r.layout} ${r.alpha ? "alpha mov" : "mp4"}  -> ${r.file}`);
  const ts = [0.12, 0.45, r.dur * 0.5, Math.max(0.6, r.dur - 0.55), r.dur - 0.08].map((t) => +t.toFixed(2));
  const frames = ts.map((t, i) => {
    const f = join(OUT, `_${name}_${i}.png`);
    spawnSync(FF, ["-v", "error", "-y", "-ss", String(t), "-i", r.file, "-frames:v", "1", "-pix_fmt", r.alpha ? "rgba" : "rgb24", f]);
    return f;
  });
  const entry = { file: r.file, renderSec: r.renderSec, cached: r.cached, dur: r.dur, layout: r.layout, alpha: r.alpha, nocap: r.nocap, blurBehind: r.blurBehind,
    sfx: r.sfx.map((x) => `${x.id}@${x.t.toFixed(2)}`), probe: r.probe };
  if (argv.includes("--check")) { entry.check = hfCheck(r.dir); console.log(`   hf check: ${entry.check.errors} errors, ${entry.check.warnings} warnings`);
    for (const f of (entry.check.findings || []).filter((f) => f.severity !== "info").slice(0, 8)) console.log(`     ${f.severity} ${f.area} ${f.code} t=${f.time ?? ""} ${f.message}`); }
  report[name] = { ...(report[name]?.renderSec && r.cached ? { firstRenderSec: report[name].firstRenderSec ?? report[name].renderSec } : { firstRenderSec: r.renderSec }), ...entry };
  sheets.push({ name, frames, ts, alpha: r.alpha, blur: r.blurBehind });
}
writeFileSync(join(OUT, "report.json"), JSON.stringify(report, null, 1));

// ---- contact sheets (PIL)
const py = `
import json, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
cfg = json.loads(sys.stdin.read())
bg0 = Image.open(cfg["bg"]).convert("RGB").resize((1080, 1920))
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
def comp(f, alpha, blur):
    im = Image.open(f)
    if not alpha:
        return im.convert("RGB").resize((1080, 1920))
    b = bg0.filter(ImageFilter.GaussianBlur(18)) if blur else bg0.copy()
    if blur: b = ImageEnhance.Brightness(b).enhance(0.85)
    b.paste(im.convert("RGBA"), (0, 0), im.convert("RGBA"))
    return b
def guides(im):
    d = ImageDraw.Draw(im, "RGBA")
    for box in [(0,0,1080,220),(0,1590,1080,1920),(960,1000,1080,1590)]:
        d.rectangle(box, outline=(255,40,40,200), width=4)
    d.rectangle((0,1200,1080,1350), outline=(60,140,255,200), width=4)
    return im
mids = []
for s in cfg["sheets"]:
    tiles = []
    for f, t in zip(s["frames"], s["ts"]):
        im = guides(comp(f, s["alpha"], s["blur"])).resize((360, 640))
        ImageDraw.Draw(im).text((8, 8), f"{s['name']} t={t}", fill=(255,255,0), font=font, stroke_width=2, stroke_fill=(0,0,0))
        tiles.append(im)
    sh = Image.new("RGB", (360*len(tiles)+8*(len(tiles)-1), 640), (20,20,20))
    for i, im in enumerate(tiles): sh.paste(im, (i*368, 0))
    sh.save(cfg["out"] + "/" + s["name"] + ".jpg", quality=86)
    mids.append(tiles[2])
    import os
    os.makedirs(cfg["previews"], exist_ok=True)            # library preview: the clean middle frame, no guides
    comp(s["frames"][2], s["alpha"], s["blur"]).resize((360, 640)).save(cfg["previews"] + "/" + s["name"] + ".jpg", quality=86)
if mids and cfg.get("all"):
    cols = 6; rows = (len(mids)+cols-1)//cols
    A = Image.new("RGB", (cols*368, rows*648), (20,20,20))
    for i, im in enumerate(mids): A.paste(im, ((i%cols)*368, (i//cols)*648))
    A.save(cfg["out"] + "/ALL.jpg", quality=86)
print("sheets:", len(cfg["sheets"]))
`;
const r = spawnSync("python", ["-c", py], { input: JSON.stringify({ bg: BG, out: OUT, sheets, all: !only, previews: ROOT + "/inserts/previews" }), encoding: "utf8" });
console.log(r.stdout.trim(), r.stderr.trim());
for (const s of sheets) for (const f of s.frames) rmSync(f, { force: true });
console.log(`sheets in ${OUT}  (report.json has render seconds per component)`);
