// Refuse a composition whose timeline script does not parse: a stray "# comment" in the generated JS killed every animation
// (maps frozen, captions never shown) in four renders on 2026-11-23.   node jscheck.mjs index.html
import { readFileSync } from "node:fs";
const html = readFileSync(process.argv[2], "utf8");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]);
try { for (const s of scripts) new Function(s); console.log("timeline script parses"); }
catch (e) { console.error("TIMELINE SCRIPT DOES NOT PARSE:", e.message); process.exit(1); }
