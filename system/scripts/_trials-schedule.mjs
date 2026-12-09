// Assign the prepared trials batch to slots: 5 a day (08:00 11:00 14:00 17:00 20:30), skipping taken slots.
// Rules: versions of one video (a "family") at least 3 days apart; never the same kind of video twice in a row;
// cuts whose other version is already posted wait until notBefore. Writes trials-batch-schedule.json. Books nothing.
import { readFileSync, writeFileSync } from "node:fs";
const D = "projects/_metricool-upload/";
const all = JSON.parse(readFileSync(D + "trials-batch-all.json", "utf8"));
const fam = {
  phone: "310c2670 b43af187 8b7545fa 06f6a9a7", jewarabic: "e37f1268 291f03f2", cousins: "35a6ce35 de3a54a3",
  vilma: "04c2a1ac 1edebb42 45c054b1 9576d8ef", fhta: "86bb5785 db104d05 6e5dbd85 e989b795", hugme: "96c02937 76e58482 597cb2ac",
  bench: "6b878c20 19a02ac1 ab09c651", hava: "d7e9aa95 9858ba46", gnghana: "bfe982fe d9906c67", gnfam: "88c987ba 7f65d6b2 79cc933f",
  venice: "bf109876 50cc3419 4eec3977", yoav: "ced66613 b090ae5d", knafe: "da0e13c6 52349dfa", mustafa: "bbe1341e 09aff457",
  juice: "c108d068 640a9123", johnny: "46051369 6a610375", roman: "c413bd78 f8cd4dda", homeless2: "0facdf01 f6f96233",
  morocco: "10cdffd4 18cd33f6", cleaner: "0d3ccc9f 9b1a61ca", srilanka: "4820cf8b d97bf3a4", dubai: "baf8497e 23ebda81",
  nyfeed: "4438f169 ff1c0c04", nissim: "af11c1b6 b4b357c7 c1c000ac", qureshi: "03591962 5b6fde1b", holo: "1d639440 5854d478 d7b33d7b",
  shana: "0b23a815 01ca5021 31678f49", hospital: "2d94179e 2739c60a",
};
const type = {
  kt: "da0e13c6 46051369 cf0b4c85 a3e0f730 bbe1341e c108d068 ba41ce16 80b3f2af 52349dfa f705aa3e 6a610375 09aff457 f5f808a7 640a9123 108b9117",
  flowers: "960b4c9f 0d3ccc9f a79404ab 10cdffd4 6b878c20 19a02ac1 18cd33f6 9b1a61ca ab09c651 c38245ee",
  doc: "9f647e12 8fe49cb9 03591962 31331f75 41583b35 31b501ec c4f2a9d1 d2c9f3cd 0e23941f 5b6fde1b a60a066c c1c000ac 2badb96f ee9f4fd9 d7b33d7b",
  street: "e37f1268 291f03f2 35a6ce35 de3a54a3 45f3a143 f8fdcfac f3a622a2 e491f9a9 08111052 baef10b0 1432b067 af11c1b6 b4b357c7 c0b71600",
  happy: "310c2670 b43af187 8b7545fa 06f6a9a7 8d310a09 802578e4 aaef76d4 d4cee39b 448c24dd d9906c67 bfe982fe 88c987ba 7f65d6b2 79cc933f 678d88f8 7485f09e baf8497e 23ebda81 295d29e9 b70eb7a6 572af30a d834b624 ff139efa 66031d30",
  hugs: "86bb5785 db104d05 6e5dbd85 e989b795 96c02937 76e58482 597cb2ac 0609bba2 513686db",
  elder: "1d639440 5854d478", talk: "bf109876 50cc3419 4eec3977",
};
const notBefore = { e491f9a9: "2026-12-04", "1432b067": "2026-12-02", "45f3a143": "2026-12-06", af11c1b6: "2026-12-01", b4b357c7: "2026-12-01",
  c1c000ac: "2026-12-01", d7b33d7b: "2026-12-03", "41583b35": "2026-12-01", "80b3f2af": "2026-12-05", f705aa3e: "2026-12-05",
  "96c02937": "2026-11-28", "76e58482": "2026-11-28", "597cb2ac": "2026-11-28", "6b878c20": "2026-11-30", "19a02ac1": "2026-11-30", ab09c651: "2026-11-30" };
const look = (m) => Object.fromEntries(Object.entries(m).flatMap(([k, v]) => v.split(" ").map((id) => [id, k])));
const F = look(fam), T = look(type);
const items = Object.entries(all).filter(([, v]) => v.caption).map(([id, v]) => ({ id, k: id.slice(0, 8), name: v.name, fam: F[id.slice(0, 8)] || id.slice(0, 8), type: T[id.slice(0, 8)] || "giving", nb: notBefore[id.slice(0, 8)] || "" }));
const taken = new Set(["2026-11-23T08:00", "2026-11-23T11:00", "2026-11-23T14:00", "2026-11-23T20:30", "2026-11-24T08:00", "2026-11-24T11:00", "2026-11-26T14:00", "2026-11-27T14:00"]);
const slots = [];
for (let d = new Date("2026-11-23T00:00:00Z"); slots.length < items.length; d.setUTCDate(d.getUTCDate() + 1)) {
  const day = d.toISOString().slice(0, 10);
  for (const t of ["08:00", "11:00", "14:00", "17:00", "20:30"]) { const s = `${day}T${t}`; if (s >= "2026-11-23T17:00" && !taken.has(s) && slots.length < items.length) slots.push(s); }
}
const left = [...items], out = [], lastFam = {}, GAP = 15;
for (let i = 0; i < slots.length; i++) {
  const s = slots[i], prev = out[i - 1]?.type, prev2 = out[i - 2]?.type;
  let pick = null;
  for (const gap of [GAP, 8, 3, 0]) {
    const ok = left.filter((x) => (!x.nb || s.slice(0, 10) >= x.nb) && (lastFam[x.fam] === undefined || i - lastFam[x.fam] >= gap));
    if (!ok.length) continue;
    const famLeft = (f) => left.filter((y) => y.fam === f).length, typeLeft = (t) => left.filter((y) => y.type === t).length;
    const score = (x) => (x.type === prev ? -100 : 0) + (x.type === prev2 ? -20 : 0) + famLeft(x.fam) * 6 + typeLeft(x.type) * 2 + (x.nb ? 8 : 0);
    pick = ok.sort((a, b) => score(b) - score(a))[0]; break;
  }
  if (!pick) pick = left[0];
  left.splice(left.indexOf(pick), 1); lastFam[pick.fam] = i; out.push({ when: s, ...pick });
}
writeFileSync(D + "trials-batch-schedule.json", JSON.stringify(out, null, 1));
let viol = 0; out.forEach((x, i) => { if (i && x.type === out[i - 1].type) { viol++; console.log("same type in a row:", x.when, x.type); } });
const seen = {}; out.forEach((x, i) => { if (seen[x.fam] !== undefined && i - seen[x.fam] < GAP) console.log("family close:", x.fam, out[seen[x.fam]].when, x.when); seen[x.fam] = i; });
out.forEach((x) => { if (x.nb && x.when.slice(0, 10) < x.nb) console.log("too early:", x.k, x.when); });
console.log(out.length, "slots", out[0].when, "->", out.at(-1).when);
for (const x of out) console.log(x.when, x.type.padEnd(7), x.fam.padEnd(9), x.name.slice(0, 60));
