// Tal 2026-11-10 "Yes, set it up" (move to Google Drive): download the ORIGINALS of the 1,767 files that exist only on
// Frame.io (list: A:/CLAUDE WORK/transcribe/sidequester-compare.json) into A:/CLAUDE WORK/frameio-only-dl/<Frame.io path>/<name>.
// READ-ONLY on Frame.io. Resumable; each file is checked against Frame.io's byte size.
import { createWriteStream, existsSync, mkdirSync, readFileSync, renameSync, statSync, appendFileSync } from "node:fs";
import { join } from "node:path";
import { pipeline } from "node:stream/promises";
import { Readable } from "node:stream";
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const OUT = "A:/CLAUDE WORK/frameio-only-dl", LOG = OUT + "/download.log";
mkdirSync(OUT, { recursive: true });
const want = new Map(JSON.parse(readFileSync("A:/CLAUDE WORK/transcribe/sidequester-compare.json", "utf8")).onlyFiles.map(f => [f.path + "/" + f.name, f.bytes]));
const one = r => r?.response?.data ?? r?.data ?? r, arr = x => { const d = one(x); return Array.isArray(d) ? d : d ? [d] : []; };
const client = makeClient(); const acc = arr(await client.accounts.index())[0];
const proj = arr(await client.projects.accountProjectsIndex(acc.id)).find(p => /side quester/i.test(p.name));
async function subs(id){ const seen=new Map(); for(let p=1;p<=40;p++){ const d=arr(await client.folders.list(acc.id,id,{page:p,page_size:50}).catch(()=>[])); const b=seen.size; for(const k of d) if(k?.id&&k.type==="folder") seen.set(k.id,k); if(d.length<50||seen.size===b) break;} return [...seen.values()]; }
let ok=0, skip=0, bad=0;
async function walk(id, path) {
  for (const f of await filesIn(client, acc.id, id).catch(()=>[])) {
    if (f.type === "folder") continue; const key = path + "/" + f.name; if (!want.has(key)) continue;
    const dir = join(OUT, ...path.split("/").filter(Boolean).map(s => s.replace(/[<>:"|?*]/g, "_"))); mkdirSync(dir, { recursive: true });
    const dest = join(dir, f.name.replace(/[<>:"|?*\/]/g, "_"));
    if (existsSync(dest) && statSync(dest).size === want.get(key)) { skip++; continue; }
    try {
      const d = one(await client.files.show(acc.id, f.id, { include: "media_links.original" }));
      const url = d?.media_links?.original?.download_url ?? d?.media_links?.original?.url; if (!url) throw new Error("no original link");
      const r = await fetch(url); if (!r.ok) throw new Error("HTTP " + r.status);
      await pipeline(Readable.fromWeb(r.body), createWriteStream(dest + ".part")); renameSync(dest + ".part", dest);
      const sz = statSync(dest).size; if (sz !== want.get(key)) throw new Error(`size ${sz} != ${want.get(key)}`);
      ok++; if (ok % 50 === 0) console.log(new Date().toTimeString().slice(0,5), "downloaded", ok, "skipped", skip, "bad", bad);
    } catch (e) { bad++; appendFileSync(LOG, `FAIL ${key} ${String(e.message).slice(0,120)}\n`); }
  }
  for (const k of await subs(id)) await walk(k.id, `${path}/${k.name.trim()}`);
}
await walk(proj.root_folder_id, "");
console.log("DONE downloaded", ok, "skipped", skip, "failed", bad, "of", want.size);
