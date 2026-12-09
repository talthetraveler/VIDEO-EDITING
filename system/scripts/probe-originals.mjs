// PROBE THE ORIGINALS ON FRAME.IO WITHOUT DOWNLOADING THEM: name, size in pixels, frame rate, length, rotation.
//
//   node scripts/probe-originals.mjs <slug> [<slug> ...]
//
// Built 2026-11-17 for the Premiere Pro XML export (Tal: "can u give me all xml files for premiere pro"). A Premiere
// timeline that points at the originals needs THEIR frame rate (the proxy's can differ) and THEIR pixel size (the
// zoom on each shot is a percentage of it). ffprobe reads the header over the presigned URL with HTTP ranges, a few
// MB at most. Results are cached in projects/_frameio/cache/original-probe.json, keyed by Frame.io file id.
import { readFileSync, writeFileSync, existsSync, readdirSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { join } from "node:path";
import { makeClient } from "./lib/frameio-deliver.mjs";

const ROOT = "C:/Users/taldo/Downloads/videos to edit/system";
const CACHE = join(ROOT, "projects/_frameio/cache");
const OUT = join(CACHE, "original-probe.json");
const ACCOUNT = "81f57ddf-de4c-40fb-bd14-afef691a48b2";
const slugs = process.argv.slice(2);
if (!slugs.length) { console.error("usage: node scripts/probe-originals.mjs <slug> ..."); process.exit(2); }

const probe = existsSync(OUT) ? JSON.parse(readFileSync(OUT, "utf8")) : {};
const proxies = readdirSync(join(CACHE, "proxies"));
const full = (id) => (proxies.find((f) => f.startsWith(id)) ?? id).replace(/\.mp4$/, "");

const ids = new Set();
for (const s of slugs) {
  const e = JSON.parse(readFileSync(join(ROOT, "projects", s, "edit.json"), "utf8"));
  for (const b of e.beats) {
    if (b[0] && b[0] !== "CARD") ids.add(full(b[0]));
    const a = b[6]?.audio?.id; if (a) ids.add(full(a));
  }
}

const client = makeClient();
const one = (r) => r?.response?.data ?? r?.data ?? r;
let n = 0;
for (const id of ids) {
  if (probe[id]?.width) continue;
  const meta = one(await client.files.show(ACCOUNT, id, { include: "media_links.original" }));
  const url = meta?.media_links?.original?.download_url ?? meta?.media_links?.original?.url;
  if (!url) { console.error(`  ! no original link for ${id}`); continue; }
  const r = spawnSync("ffprobe", ["-v", "error", "-print_format", "json", "-show_format", "-show_streams", url],
    { encoding: "utf8", maxBuffer: 1 << 26 });
  let j; try { j = JSON.parse(r.stdout); } catch { console.error(`  ! ffprobe failed on ${meta.name}: ${r.stderr.slice(0, 200)}`); continue; }
  const v = j.streams.find((s) => s.codec_type === "video"), a = j.streams.find((s) => s.codec_type === "audio");
  const rot = Number(v?.side_data_list?.find((d) => d.rotation !== undefined)?.rotation ?? v?.tags?.rotate ?? 0);
  const [fn, fd] = (v?.r_frame_rate ?? "30/1").split("/").map(Number);
  probe[id] = {
    name: meta.name, width: v?.width, height: v?.height, rotation: rot, fps: +(fn / fd).toFixed(3),
    duration: +Number(j.format?.duration ?? 0).toFixed(3), audio_channels: a?.channels ?? 0, audio_rate: Number(a?.sample_rate ?? 48000),
  };
  n++;
  console.log(`  ${meta.name}  ${v?.width}x${v?.height} rot ${rot}  ${probe[id].fps} fps  ${probe[id].duration}s`);
  writeFileSync(OUT, JSON.stringify(probe, null, 1));
}
console.log(`${n} probed, ${ids.size} clips in ${slugs.length} edit(s) -> ${OUT}`);
