// Trials batch prep, one Frame.io file at a time:
//   download original -> <=47 MB H.264/AAC copy (HDR tone-mapped) -> English transcript -> Supabase -> local copy deleted.
//   node scripts/_trials-prepare.mjs <manifest.json> <workdir> <fileId>...
// Resumable: anything already in the manifest with a url is skipped. Nothing on Frame.io is changed.
import { readFileSync, writeFileSync, existsSync, mkdirSync, rmSync, statSync, createReadStream } from "node:fs";
import { execFileSync } from "node:child_process";
import { makeClient } from "./lib/frameio-deliver.mjs";
import { extractAudio, groqTranslate, loadEnv } from "./lib/stt.mjs";
loadEnv();
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const [manPath, work, ...ids] = process.argv.slice(2);
mkdirSync(work, { recursive: true });
const man = existsSync(manPath) ? JSON.parse(readFileSync(manPath, "utf8")) : {};
const save = () => writeFileSync(manPath, JSON.stringify(man, null, 1));
const SB = process.env.SUPABASE_URL, KEY = process.env.SUPABASE_ANON_KEY, BUCKET = "metricool-videos";
const probe = (f) => JSON.parse(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,color_transfer,pix_fmt", "-of", "json", f]).toString());
const LIMIT = 47 * 1048576;

for (const id of ids) {
  if (man[id]?.url) continue;
  const k = id.slice(0, 8), src = `${work}/${k}.src`, mp4 = `${work}/${k}.mp4`, flac = `${work}/${k}.flac`;
  try {
    const d = one(await client.files.show(acc.id, id, { include: "media_links.original" }));
    const res = await fetch(d.media_links.original.download_url);
    writeFileSync(src, Buffer.from(await res.arrayBuffer()));
    const p = probe(src), v = p.streams.find((s) => s.codec_type === "video"), au = p.streams.some((s) => s.codec_type === "audio");
    const dur = +p.format.duration, hdr = /arib-std-b67|smpte2084/.test(v.color_transfer || "");
    const ok = !hdr && v.codec_name === "h264" && /yuv420p/.test(v.pix_fmt) && statSync(src).size <= LIMIT && (!au || p.streams.find((s) => s.codec_type === "audio").codec_name === "aac");
    if (ok) execFileSync("ffmpeg", ["-v", "error", "-y", "-i", src, "-c", "copy", "-movflags", "+faststart", mp4]);
    else {
      const kbps = Math.floor((45 * 1048576 * 8) / dur / 1000) - 160;
      const vf = (hdr ? "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv," : "") +
        "scale='min(1080,iw)':-2:flags=lanczos,format=yuv420p";
      execFileSync("ffmpeg", ["-v", "error", "-y", "-i", src, "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-b:v", `${Math.min(kbps, 12000)}k`,
        "-maxrate", `${Math.min(kbps, 12000) * 1.5 | 0}k`, "-bufsize", `${Math.min(kbps, 12000) * 2}k`, "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        ...(au ? ["-c:a", "aac", "-b:a", "128k"] : ["-an"]), "-movflags", "+faststart", mp4], { maxBuffer: 1 << 26 });
    }
    rmSync(src, { force: true });
    const size = statSync(mp4).size;
    if (size > 49.5 * 1048576) throw new Error(`copy still ${(size / 1048576).toFixed(1)} MB`);
    let text = "";
    if (au) { extractAudio(mp4, flac); try { const r = await groqTranslate(flac); text = (r.segments ?? []).map((x) => x.text).join(" ").trim(); } finally { rmSync(flac, { force: true }); } }
    const key = `tb1122-${k}${process.env.KEY_SUFFIX || ""}.mp4`;   // KEY_SUFFIX: a fresh name when an earlier failed try left an object behind
    const up = await fetch(`${SB}/storage/v1/object/${BUCKET}/${key}`, { method: "POST", headers: { Authorization: `Bearer ${KEY}`, apikey: KEY, "Content-Type": "video/mp4" }, body: readFileSync(mp4), duplex: "half" });
    if (!up.ok && up.status !== 409) { const t = await up.text(); if (!/KeyAlreadyExists/.test(t)) throw new Error(`upload ${up.status} ${t.slice(0, 200)}`); }   // already there: the size check below decides
    const url = `${SB}/storage/v1/object/public/${BUCKET}/${key}`;
    const head = await fetch(url, { method: "HEAD" });
    const got = +head.headers.get("content-length");
    if (got !== size) throw new Error(`stored ${got} != local ${size}`);
    // small contact sheet (6 frames) so a caption can be written for a clip with little or no speech
    try { execFileSync("ffmpeg", ["-v", "error", "-y", "-i", mp4, "-vf", `fps=6/${dur.toFixed(2)},scale=180:-2,tile=6x1`, "-frames:v", "1", "-q:v", "5", `${work}/${k}.jpg`]); } catch {}
    rmSync(mp4, { force: true });
    man[id] = { name: d.name, dur: +dur.toFixed(2), size, w: v.width, h: v.height, hdr, reencoded: !ok, url, text };
    save();
    console.log("ok", k, (size / 1048576).toFixed(1) + "MB", d.name);
  } catch (e) {
    man[id] = { ...(man[id] || {}), error: String(e.message).slice(0, 300) }; save();
    rmSync(src, { force: true }); rmSync(mp4, { force: true });
    console.log("FAIL", k, e.message);
  }
}
