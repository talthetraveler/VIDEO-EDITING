// Find sub-folders by name under a Frame.io path (read-only): node scripts/_fio-find-sub.mjs "SHOT IN ISRAEL/FINAL VIDEOS" "edited|christmas" [depth]
import { makeClient, resolveFolder } from "./lib/frameio-deliver.mjs";
const client = makeClient(); const f = await resolveFolder(client, process.argv[2]);
const re = new RegExp(process.argv[3], "i"), max = +(process.argv[4] ?? 3);
const arr = (r) => { const d = r?.response?.data ?? r?.data ?? r; return Array.isArray(d) ? d : d ? [d] : []; };
const kids = async (id) => { const seen = new Map(); for (let page = 1; page <= 20; page++) { const b = arr(await client.folders.list(f.accountId, id, { page, page_size: 50 })); const n = seen.size; b.forEach((x) => seen.set(x.id, x)); if (seen.size === n) break; } return [...seen.values()]; };
async function walk(id, path, d) { for (const k of await kids(id)) { const p = `${path}/${k.name}`; if (d === 0 || re.test(k.name)) console.log(re.test(k.name) ? "HIT " : "    ", k.id, p); if (d + 1 < max) await walk(k.id, p, d + 1); } }
await walk(f.folderId, process.argv[2], 0);
