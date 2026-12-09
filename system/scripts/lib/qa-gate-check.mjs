// QA GATE ENFORCEMENT — the check deliver() and uploadToFolder() run before any video leaves this machine.
//
// 2026-12-09 audit: only 1 of 21 Frame.io upload paths ran any QA (finish.mjs -> selfreview). Everything else -
// Studio, auto-deliver, deliver.sh, _povfinal.sh, the CLI, ~130 scripts importing the lib - uploaded ungated.
// So the gate lives HERE, in the primitive every path goes through:
//
//   a video (.mp4 .mov .m4v) is refused unless <file>.qa.json exists, its sha256 matches the file
//   being uploaded byte for byte, and its `pass` is true.  That file is written by scripts/qa-gate.mjs.
//
// Override, for a defect Tal has looked at and accepted:   TAL_QA_OVERRIDE="<the reason, in words>"
//   printed loudly, and appended to projects/_frameio/qa-overrides.jsonl (who/when/what/why). Never silent.
// Raw footage INGEST (icloud-ingest, _upload-*, frameio-archive) passes { ingest: true }: those are source
//   clips, not edits, and have no QA to pass. An ingest upload into FINAL VIDEOS is refused.
import { createHash } from "node:crypto";
import { createReadStream, existsSync, readFileSync, appendFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, extname, basename, resolve } from "node:path";
import { hostname, userInfo } from "node:os";

export const QA_VIDEO_EXT = new Set([".mp4", ".mov", ".m4v"]);
export const QA_LEDGER = "C:/Users/taldo/Downloads/videos to edit/system/projects/_frameio/qa-overrides.jsonl";

export const qaJsonPath = (file) => `${file}.qa.json`;
export const isGatedVideo = (file) => QA_VIDEO_EXT.has(extname(String(file)).toLowerCase());

export function sha256File(file) {
  return new Promise((res, rej) => {
    const h = createHash("sha256");
    createReadStream(file).on("data", (d) => h.update(d)).on("error", rej).on("end", () => res(h.digest("hex")));
  });
}

/** What state is this file's QA record in? { ok, state: missing|unreadable|stale|failed|passed, ... } */
export async function qaState(file) {
  const p = qaJsonPath(file);
  if (!existsSync(p)) return { ok: false, state: "missing", qaJson: p, why: `no QA record (${basename(p)})` };
  let rec;
  try { rec = JSON.parse(readFileSync(p, "utf8")); }
  catch (e) { return { ok: false, state: "unreadable", qaJson: p, why: `QA record unreadable: ${e.message}` }; }
  const sha = await sha256File(file);
  if (rec.sha256 !== sha) {
    return { ok: false, state: "stale", qaJson: p, sha256: sha, recorded: rec.sha256,
      why: `QA record is for a DIFFERENT file (recorded sha256 ${String(rec.sha256).slice(0, 12)}…, this file ${sha.slice(0, 12)}…) - the file changed after QA` };
  }
  if (rec.pass !== true) {
    const hard = (rec.checks ?? []).filter((c) => c.severity === "hard" && !c.pass).map((c) => `${c.name}=${JSON.stringify(c.value)}`);
    return { ok: false, state: "failed", qaJson: p, sha256: sha, why: `QA FAILED: ${hard.join(", ") || "pass is not true"}` };
  }
  return { ok: true, state: "passed", qaJson: p, sha256: sha, record: rec };
}

/**
 * Throw unless this upload may proceed. Non-video files pass untouched.
 * makeError(stage, message) builds the error the caller throws (DeliverError in the lib).
 */
export async function enforceQaGate(file, { ingest = false, displayName, destination, makeError } = {}) {
  const mk = makeError ?? ((stage, m) => Object.assign(new Error(m), { stage }));
  if (!isGatedVideo(file) && !isGatedVideo(displayName ?? "")) return { gated: false };
  if (ingest) return { gated: false, ingest: true };

  const st = await qaState(file);
  if (st.ok) return { gated: true, state: st.state, sha256: st.sha256 };

  const reason = (process.env.TAL_QA_OVERRIDE ?? "").trim();
  if (reason.length >= 10) {
    const entry = {
      at: new Date().toISOString(), file: resolve(file), name: displayName ?? basename(file),
      size: statSync(file).size, sha256: st.sha256 ?? null, qa_state: st.state, qa_why: st.why,
      reason, destination: Array.isArray(destination) ? destination.join(" / ") : (destination?.trail?.join?.(" / ") ?? String(destination ?? "")),
      host: hostname(), user: (() => { try { return userInfo().username; } catch { return null; } })(),
      argv: process.argv.slice(1).join(" ").slice(0, 400),
    };
    mkdirSync(dirname(QA_LEDGER), { recursive: true });
    appendFileSync(QA_LEDGER, JSON.stringify(entry) + "\n", "utf8");
    const bar = "!".repeat(78);
    console.error(`\n${bar}\n!!! QA GATE OVERRIDDEN - ${basename(file)}\n!!! state : ${st.state} - ${st.why}\n!!! reason: ${reason}\n!!! logged: ${QA_LEDGER}\n${bar}\n`);
    return { gated: true, overridden: true, state: st.state, reason };
  }
  if (reason) {
    throw mk("qa", `TAL_QA_OVERRIDE is set but too short ("${reason}"). Write the actual reason (10+ characters).`);
  }
  throw mk("qa",
    `QA GATE: refusing to upload ${basename(file)} - ${st.why}.\n` +
    `  Run:  node system/scripts/qa-gate.mjs "${file}"\n` +
    `  Only a passing <file>.qa.json whose sha256 matches this exact file lets it through.\n` +
    `  Override (Tal looked and accepted the defect): TAL_QA_OVERRIDE="<reason>" - logged to ${QA_LEDGER}`);
}
