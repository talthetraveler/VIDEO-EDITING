// jobstore.mjs - the Studio's persistent job queue (Tal Studio v2, 2026-12-09).
//
// One JSON file per job in system/studio/jobs/<id>.json: status, steps, log tail, timestamps, costs. The old Studio kept
// jobs in memory, so a restart lost the queue; AIEVv2 keeps a persistent job table (SQLite) and resumes. We keep plain
// files instead of SQLite so a job can be read (and fixed by hand) in any editor, and so nothing here needs a schema.
//
// Lanes:
//   "render"   - render, final render, prepare footage, Frame.io upload, approve. One at a time.
//   "director" - the headless Claude jobs (brief, revise). One at a time.
// Anything heavy (an encode, a render, a Claude step that may render an insert) runs inside heavy(): ONE mutex for the
// whole Studio, so there is never more than one render on this laptop, whichever lane asked for it.
//
// Restart: a job that was "running" becomes "interrupted"; the Resume button puts it back to "waiting" and its runner
// skips the steps whose output already exists. "waiting" jobs simply wait again.
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const LOG_MAX = 400;
const TERMINAL = new Set(["done", "failed", "cancelled"]);
export const isTerminal = (s) => TERMINAL.has(s);

export function createStore(dir, { lanes = ["render", "director"] } = {}) {
  mkdirSync(dir, { recursive: true });
  const jobs = new Map();
  const runners = {};                       // kind -> { lane, run(job, ctx) }
  const running = Object.fromEntries(lanes.map((l) => [l, null]));
  const timers = new Map();
  let seq = 0;

  const file = (id) => join(dir, `${id}.json`);
  const strip = (j) => { const { _child, _cancel, _kill, ...rest } = j; return rest; };
  function saveNow(job) {
    clearTimeout(timers.get(job.id)); timers.delete(job.id);
    const f = file(job.id);
    try { writeFileSync(f + ".tmp", JSON.stringify(strip(job), null, 1)); renameSync(f + ".tmp", f); } catch {}
  }
  function save(job) {                       // throttled: a render prints hundreds of lines
    if (timers.has(job.id)) return;
    timers.set(job.id, setTimeout(() => saveNow(job), 1500));
  }

  // ---- load from disk
  for (const f of readdirSync(dir).filter((x) => /^[\w-]+\.json$/.test(x))) {
    try {
      const j = JSON.parse(readFileSync(join(dir, f), "utf8"));
      if (!j.id) continue;
      if (j.status === "running") {
        j.status = "interrupted"; j.step = null;
        j.log = [...(j.log || []), `-- interrupted (Studio stopped at ${new Date().toISOString()}); press Resume to continue`];
        for (const s of j.steps || []) if (s.status === "running") s.status = "interrupted";
        saveNow(j);
      }
      jobs.set(j.id, j);
    } catch {}
  }
  // housekeeping: finished jobs older than 30 days go (only this folder's own files)
  for (const j of [...jobs.values()]) if (isTerminal(j.status) && Date.now() - (j.ended || j.added || 0) > 30 * 864e5) {
    jobs.delete(j.id); rmSync(file(j.id), { force: true });
  }

  // ---- heavy mutex (FIFO)
  let heavyBusy = false; const heavyWait = [];
  async function heavy(fn) {
    if (heavyBusy) await new Promise((r) => heavyWait.push(r));
    heavyBusy = true;
    try { return await fn(); } finally { heavyBusy = false; const n = heavyWait.shift(); if (n) n(); }
  }

  const newId = () => Date.now().toString(36) + (seq++ % 36).toString(36) + Math.random().toString(36).slice(2, 5);
  function log(job, line) {
    for (const l of String(line).split(/\r?\n/)) if (l.trim()) job.log.push(l.slice(0, 400));
    if (job.log.length > LOG_MAX) job.log.splice(1, job.log.length - LOG_MAX);
    save(job);
  }
  function add(spec) {
    const r = runners[spec.kind];
    if (!r) throw new Error(`no runner for ${spec.kind}`);
    const job = { id: newId(), lane: r.lane, status: "waiting", log: [], steps: [], added: Date.now(), params: {}, costs: {}, ...spec };
    jobs.set(job.id, job); saveNow(job); setTimeout(pump, 10);
    return job;
  }
  function update(job, patch) { Object.assign(job, patch); saveNow(job); }

  async function pump() {
    for (const lane of Object.keys(running)) {
      if (running[lane]) continue;
      const job = [...jobs.values()].filter((j) => j.lane === lane && j.status === "waiting").sort((a, b) => a.added - b.added)[0];
      if (!job) continue;
      running[lane] = job;
      (async () => {
        job.status = "running"; job.started = Date.now(); job.ended = null; job.error = null; saveNow(job);
        const r = runners[job.kind];
        const ctx = { log: (l) => log(job, l), save: () => save(job), saveNow: () => saveNow(job), heavy, store: api };
        try {
          if (!r) throw new Error(`no runner for ${job.kind}`);
          // render-lane jobs hold the heavy mutex for their whole run; director jobs take it per step
          const out = r.lane === "render" ? await heavy(() => r.run(job, ctx)) : await r.run(job, ctx);
          if (job.status === "running") job.status = out?.status || "done";
        } catch (e) {
          if (job.status === "running") { job.status = job._cancel ? "cancelled" : "failed"; job.error = String(e?.message || e); log(job, "FAILED: " + job.error); }
        }
        job.ended = Date.now(); job.step = job.status === "done" ? null : job.step; job._child = null;
        saveNow(job); running[lane] = null; setTimeout(pump, 50);
      })();
    }
  }

  function cancel(id) {
    const j = jobs.get(id); if (!j) return false;
    if (j.status === "waiting" || j.status === "interrupted" || j.status === "needs approval" || j.status === "needs login") { j.status = "cancelled"; j.ended = Date.now(); saveNow(j); return true; }
    if (j.status === "running") { j._cancel = true; try { j._kill ? j._kill() : j._child?.kill?.(); } catch {} log(j, "cancel requested"); return true; }
    return false;
  }
  function resume(id) {
    const j = jobs.get(id); if (!j) return false;
    if (!["interrupted", "failed", "needs approval", "needs login"].includes(j.status)) return false;
    j.status = "waiting"; j.resumed = (j.resumed || 0) + 1; j._cancel = false;
    log(j, `-- resumed (${j.resumed})`); saveNow(j); setTimeout(pump, 10); return true;
  }
  const list = () => [...jobs.values()].sort((a, b) => b.added - a.added);
  const api = { add, update, log, save, saveNow, pump, cancel, resume, list, get: (id) => jobs.get(id), heavy, running,
    register: (kind, lane, run) => { runners[kind] = { lane, run }; }, public: (j) => ({ ...strip(j), log: (j.log || []).slice(-60) }) };
  return api;
}
