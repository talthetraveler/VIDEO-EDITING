// Sets Rating (stars) and Notes on Frame.io files. node _frameio-rate.mjs <plan.json>  plan: [{ids:[...], stars:1-5, note:"..."}]
// Resumable: every finished group is recorded in <plan>.done, and a re-run skips it. A 404 (the file was deleted, e.g. a
// duplicate copy) is skipped at once, never retried: retrying 404s cost 36 minutes each on 2026-11-13.
import { makeClient } from "./lib/frameio-deliver.mjs"; import { readFileSync, appendFileSync, existsSync } from "node:fs";
const one = (r) => r?.response?.data ?? r?.data ?? r; const client = makeClient();
const acct = (one(await client.accounts.index()) || [])[0]?.id;
const ps = one(await client.projects.accountProjectsIndex(acct)); const proj = (Array.isArray(ps) ? ps : ps.data).find((p) => /side quester/i.test(p.name)).id;
const RATING = "ca404010-f9be-4e0e-8bdc-32c4f72988c5", NOTES = "5a427c9c-627a-416e-928f-c0e9e3701858";
const DONE = process.argv[2] + ".done"; const done = new Set(existsSync(DONE) ? readFileSync(DONE, "utf8").split(/\r?\n/).filter(Boolean) : []);
const sleep = (ms) => new Promise((s) => setTimeout(s, ms)); let ok = 0, gone = 0, failed = 0;
const write = (ids, g) => client.metadata.bulkUpdate(acct, proj, { data: { file_ids: ids, values: [{ field_definition_id: RATING, value: g.stars }, { field_definition_id: NOTES, value: g.note }] } });
for (const g of JSON.parse(readFileSync(process.argv[2], "utf8"))) {
  for (let i = 0; i < g.ids.length; i += 100) {
    const ids = g.ids.slice(i, i + 100); const key = ids[0] + ":" + ids.length; if (done.has(key)) continue;
    let state = "failed";
    for (let t = 0; t < 7; t++) {
      try { await write(ids, g); state = "ok"; break; }
      catch (e) {
        const m = String(e.message) + (e.name || "");
        if (/404|NotFound/i.test(m)) {
          if (ids.length === 1) { state = "gone"; break; }
          // one deleted file fails the whole batch: write them one at a time
          let any = 0; for (const id of ids) { try { await write([id], g); any++; } catch (e2) { if (!/404|NotFound/i.test(String(e2.message) + e2.name)) await sleep(30000); } await sleep(1500); }
          state = any ? "ok" : "gone"; break;
        }
        await sleep(45000 * (t + 1));   // 403/429: Frame.io is throttling, back off
      }
    }
    if (state === "ok") ok += ids.length; else if (state === "gone") gone += ids.length; else failed += ids.length;
    console.log(state === "ok" ? "rated" : state === "gone" ? "GONE" : "FAILED", ids.length, "files", g.stars, "stars", ids[0]);
    if (state !== "failed") appendFileSync(DONE, key + "\n");
    await sleep(6000);
  }
}
console.log("TOTAL rated", ok, "gone", gone, "failed", failed);
