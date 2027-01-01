// THE STORYBOARD GATE. Tal, 2027-01-02: no render before he has seen the storyboard and said yes.
// A project with a storyboard.json needs his approval on exactly that version. A project folder made after the rule
// needs a storyboard at all. Older projects are left alone. A small fix he named himself: STORYBOARD_SKIP="his words".
import { appendFileSync, existsSync, statSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
const SINCE = Date.parse("2027-01-02T00:00:00+09:00");
export function storyboardGate(dir) {
  const board = join(dir, "storyboard.json"), why = (process.env.STORYBOARD_SKIP || "").trim();
  const need = existsSync(board) || statSync(dir).birthtimeMs >= SINCE;
  if (!need) return;
  if (why) { appendFileSync(join(dir, "storyboard-skips.log"), `${new Date().toISOString()} ${why}\n`); console.log(`storyboard check skipped: ${why}`); return; }
  if (!existsSync(board)) { console.error("NO STORYBOARD: make storyboard.json, run storyboard.py make, send the pages to Tal, wait for his yes."); process.exit(3); }
  const r = spawnSync("python", [fileURLToPath(new URL("../storyboard.py", import.meta.url)), "check", board], { encoding: "utf8", env: { ...process.env, PYTHONUTF8: "1" } });
  console.log((r.stdout || r.stderr || "storyboard check did not run").trim());
  if (r.status !== 0) process.exit(3);
}
