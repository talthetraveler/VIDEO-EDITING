// Uploads one local mp4 to the public Supabase bucket metricool-videos and verifies the stored size.  node scripts/_sb-upload.mjs <file> <key>
import { readFileSync, statSync } from "node:fs";
import { loadEnv } from "./lib/stt.mjs";
loadEnv();
const [file, key] = process.argv.slice(2), SB = process.env.SUPABASE_URL, KEY = process.env.SUPABASE_ANON_KEY;
const up = await fetch(`${SB}/storage/v1/object/metricool-videos/${key}`, { method: "POST", headers: { Authorization: `Bearer ${KEY}`, apikey: KEY, "Content-Type": "video/mp4" }, body: readFileSync(file), duplex: "half" });
if (!up.ok) console.log("upload", up.status, (await up.text()).slice(0, 200));
const url = `${SB}/storage/v1/object/public/metricool-videos/${key}`;
const got = +(await fetch(url, { method: "HEAD" })).headers.get("content-length");
console.log(got === statSync(file).size ? "OK" : "SIZE MISMATCH " + got, url);
