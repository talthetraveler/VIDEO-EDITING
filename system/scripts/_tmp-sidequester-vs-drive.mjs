// READ-ONLY (2026-11-10): every file in Frame.io project "THE SIDE QUESTER" vs files on A:/ (name + size). Tal is planning a move to Google Drive.
import { readdirSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { makeClient, filesIn } from "./lib/frameio-deliver.mjs";
const one = r => r?.response?.data ?? r?.data ?? r, arr = x => { const d = one(x); return Array.isArray(d) ? d : d ? [d] : []; };
const client = makeClient();
const acc = arr(await client.accounts.index())[0];
const proj = arr(await client.projects.accountProjectsIndex(acc.id)).find(p => /side quester/i.test(p.name));
async function subs(id){ const seen=new Map(); for(let p=1;p<=40;p++){ const d=arr(await client.folders.list(acc.id,id,{page:p,page_size:50}).catch(()=>[])); const b=seen.size; for(const k of d) if(k?.id&&k.type==="folder") seen.set(k.id,k); if(d.length<50||seen.size===b) break;} return [...seen.values()]; }
const fio = [];
async function walk(id, path){ for (const f of await filesIn(client, acc.id, id).catch(()=>[])) if (f.type!=="folder") fio.push({ name:f.name, bytes:f.file_size??0, path }); for (const k of await subs(id)) await walk(k.id, `${path}/${k.name.trim()}`); }
await walk(proj.root_folder_id, "");
const local = new Map();
function* w(d){ let es=[]; try{ es=readdirSync(d,{withFileTypes:true}); }catch{ return; } for(const e of es){ const p=join(d,e.name); if(e.isDirectory()) yield* w(p); else yield p; } }
for (const root of ["A:/COPY 12","A:/CLAUDE WORK/REELS FOR TAL","A:/CLAUDE WORK/TRAVEL REELS TO REVIEW"]) for (const p of w(root)) { const n=p.split(/[\/]/).pop().toLowerCase(); let s=0; try{s=statSync(p).size;}catch{} if(!local.has(n)) local.set(n,[]); local.get(n).push(s); }
const only = fio.filter(f => { const h=local.get(f.name.toLowerCase()); return !h || !h.some(s => Math.abs(s - f.bytes) < 1024); });
const byFolder = {}; for (const f of only) { const k=f.path.split("/").slice(0,3).join("/")||"/"; byFolder[k]=byFolder[k]||{n:0,gb:0}; byFolder[k].n++; byFolder[k].gb+=f.bytes/1e9; }
writeFileSync("A:/CLAUDE WORK/transcribe/sidequester-frameio-only.json", JSON.stringify({ total: fio.length, onlyOnFrameio: only.length, byFolder, files: only }, null, 1));
console.log("Frame.io files", fio.length, "| only on Frame.io", only.length, "|", (only.reduce((a,f)=>a+f.bytes,0)/1e9).toFixed(1), "GB");
for (const [k,v] of Object.entries(byFolder).sort((a,b)=>b[1].gb-a[1].gb)) console.log(`${v.n}\t${v.gb.toFixed(1)} GB\t${k}`);
