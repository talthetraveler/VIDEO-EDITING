// Read-only: for each Premiere XML, where its originals live on Frame.io (folder path + id + size).
import { readFileSync, readdirSync, writeFileSync } from "node:fs";
import { makeClient } from "./lib/frameio-deliver.mjs";
const one = (r) => r?.response?.data ?? r?.data ?? r;
const client = makeClient();
const a = one(await client.accounts.index()); const acc = Array.isArray(a) ? a[0] : a;
const probe = JSON.parse(readFileSync("projects/_frameio/cache/original-probe.json", "utf8"));
const byName = {}; for (const [id, p] of Object.entries(probe)) (byName[p.name] ??= []).push(id);
const fcache = {};
async function fpath(id) { const out = []; let cur = id;
  for (let i = 0; i < 12 && cur; i++) { if (!fcache[cur]) fcache[cur] = one(await client.folders.show(acc.id, cur).catch(() => null)); const f = fcache[cur]; if (!f || !f.parent_id) break; out.unshift(f.name); cur = f.parent_id; }
  return out.join(" / "); }
const res = {};
for (const slug of process.argv.slice(2)) {
  const dir = `projects/${slug}/premiere`; const x = readdirSync(dir).find((n) => n.endsWith(".xml"));
  const s = readFileSync(`${dir}/${x}`, "utf8");
  const names = [...new Set([...s.matchAll(/premiere\/media\/([^<]+)<\/pathurl>/g)].map((m) => decodeURIComponent(m[1])))];
  res[slug] = [];
  for (const n of names) for (const id of byName[n] ?? [null]) {
    if (!id) { res[slug].push({ name: n, id: null }); continue; }
    const f = one(await client.files.show(acc.id, id).catch(() => null));
    res[slug].push({ name: n, id, mb: f ? +((f.file_size ?? 0) / 1048576).toFixed(0) : null, folder: f ? await fpath(f.parent_id) : "NOT FOUND" });
  }
  console.log(slug, res[slug].length, [...new Set(res[slug].map((r) => r.folder))].join(" | "), res[slug].reduce((t, r) => t + (r.mb || 0), 0), "MB");
}
writeFileSync(process.env.OUT, JSON.stringify(res, null, 1));
