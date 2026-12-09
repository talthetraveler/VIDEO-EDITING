// Tal 2026-11-10: which hard-drive folders are NOT on Frame.io (so he can upload them). Read-only. Match by name+size, else exact size (>100 KB).
import { readdirSync, statSync, readFileSync, writeFileSync } from "node:fs";
import { join, relative, extname } from "node:path";
const fio = JSON.parse(readFileSync("A:/CLAUDE WORK/transcribe/sidequester-frameio-only.json", "utf8")).files;
const byName = new Map(), sizes = new Set();
for (const f of fio) { const n = f.name.toLowerCase(); if (!byName.has(n)) byName.set(n, []); byName.get(n).push(f.bytes); sizes.add(f.bytes); }
const MEDIA = /\.(mp4|mov|insv|insp|mts|m4v|avi|mkv|jpg|jpeg|png|heic|dng|arw|raw|lrv|360)$/i;
function* w(d){ let es=[]; try{ es=readdirSync(d,{withFileTypes:true}); }catch{ return; } for(const e of es){ const p=join(d,e.name); if(e.isDirectory()){ if(/System Volume Information|\$RECYCLE/i.test(e.name)) continue; yield* w(p);} else yield p; } }
const agg = {}, tot = {}, files = [];
for (const p of w("A:/COPY 12")) {
  if (!MEDIA.test(p)) continue; let s = 0; try { s = statSync(p).size; } catch { continue; } if (s < 1000) continue;
  const rel = relative("A:/COPY 12", p).split(String.fromCharCode(92)); const top = rel[0], sub = rel.length > 2 ? rel[1] : "(files in top folder)";
  const k = top + " / " + sub; tot[top] = tot[top] || { n: 0, gb: 0, miss: 0, mgb: 0 }; tot[top].n++; tot[top].gb += s / 1e9;
  const h = byName.get(rel[rel.length-1].toLowerCase()); const on = (h && h.some(b => Math.abs(b - s) < 1024)) || (s > 100000 && sizes.has(s));
  if (on) continue; files.push({ p: rel.join("/"), bytes: s }); tot[top].miss++; tot[top].mgb += s / 1e9; agg[k] = agg[k] || { n: 0, gb: 0 }; agg[k].n++; agg[k].gb += s / 1e9;
}
writeFileSync("A:/CLAUDE WORK/transcribe/drive-not-on-frameio.json", JSON.stringify({ tot, agg, files }, null, 1));
console.log("TOP FOLDER | files | GB | NOT on Frame.io files | GB | % missing");
for (const [k, v] of Object.entries(tot).sort((a, b) => b[1].mgb - a[1].mgb)) console.log(`${k} | ${v.n} | ${v.gb.toFixed(1)} | ${v.miss} | ${v.mgb.toFixed(1)} | ${(100*v.miss/v.n).toFixed(0)}%`);
console.log("\nSUBFOLDERS missing (>=0.3 GB):");
for (const [k, v] of Object.entries(agg).sort((a, b) => b[1].gb - a[1].gb)) if (v.gb >= 0.3) console.log(`${v.n}\t${v.gb.toFixed(1)} GB\t${k}`);
