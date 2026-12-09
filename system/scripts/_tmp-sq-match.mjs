import { readdirSync, statSync, readFileSync, writeFileSync } from "node:fs";
import { join, basename } from "node:path";
const J = "A:/CLAUDE WORK/transcribe/sidequester-frameio-only.json";
const fio = JSON.parse(readFileSync(J, "utf8")).files;
const local = new Map();
function* w(d){ let es=[]; try{ es=readdirSync(d,{withFileTypes:true}); }catch{ return; } for(const e of es){ const p=join(d,e.name); if(e.isDirectory()) yield* w(p); else yield p; } }
for (const root of ["A:/COPY 12","A:/CLAUDE WORK/REELS FOR TAL","A:/CLAUDE WORK/TRAVEL REELS TO REVIEW"]) for (const p of w(root)) { const n=basename(p).toLowerCase(); let s=0; try{s=statSync(p).size;}catch{} if(!local.has(n)) local.set(n,[]); local.get(n).push([s,p]); }
const bySize = new Map(); for (const [n, arr] of local) for (const [s,p] of arr) { if (!bySize.has(s)) bySize.set(s, []); bySize.get(s).push(p); }
const only = [], renamed = [];
for (const f of fio) { const h = local.get(f.name.toLowerCase()); if (h && h.some(([s]) => Math.abs(s - f.bytes) < 1024)) continue;
  const same = f.bytes > 100000 ? bySize.get(f.bytes) : null; if (same) { renamed.push({ ...f, local: same[0] }); continue; } only.push(f); }
const agg = a => { const o={}; for (const f of a) { const k=f.path.split("/").slice(0,3).join("/")||"/"; o[k]=o[k]||{n:0,gb:0}; o[k].n++; o[k].gb+=f.bytes/1e9; } return o; };
writeFileSync("A:/CLAUDE WORK/transcribe/sidequester-compare.json", JSON.stringify({ total: fio.length, only: only.length, renamed: renamed.length, onlyByFolder: agg(only), renamedByFolder: agg(renamed), onlyFiles: only, renamedFiles: renamed }, null, 1));
console.log("frame.io", fio.length, "| only on Frame.io", only.length, (only.reduce((a,f)=>a+f.bytes,0)/1e9).toFixed(1), "GB | on drive under another name", renamed.length);
for (const [k,v] of Object.entries(agg(only)).sort((a,b)=>b[1].gb-a[1].gb).slice(0,25)) console.log(`ONLY ${v.n}\t${v.gb.toFixed(2)} GB\t${k}`);
for (const [k,v] of Object.entries(agg(renamed)).sort((a,b)=>b[1].n-a[1].n).slice(0,12)) console.log(`RENAMED ${v.n}\t${k}`);
