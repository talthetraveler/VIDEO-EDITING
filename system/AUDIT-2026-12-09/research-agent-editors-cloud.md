# Research: agent video editors, TimelineBench, and a cloud option

Date: 2026-12-09. Code review only. Shallow clones (`--depth 1`) in `C:/Users/taldo/claude-review/audit-1209-agents/`
(Crayotter f7d17d7 2026-10-31, agentshot e996f94 2026-12-07, Kinewright e66c180 2026-12-07, cutscene f1b011d 2026-12-03,
VideoAgent 8bf8926 2026-11-27). Nothing installed, built or run. No sign-ups, no paid calls, no secrets read.
Stars/dates via anonymous GitHub API. Rubric as in research-aiev-v2-models.md: real? maintained? architecture, which
component of ours it improves, security, Windows fit, verdict.

## 1. Projects

| Project | Real / maintained | Licence | Windows | Verdict |
|---|---|---|---|---|
| Crayotter | Real. github.com/idwts/Crayotter, 260 stars, created 2026-03, last push 2026-10-31 (v1.1.0), AACL 2026 demo paper arXiv 2606.07636 + RL follow-up 2608.02694 | **PolyForm Noncommercial** | Yes (release builds) | Borrow idea, never the code |
| Cutscene | Real but tiny. github.com/BryceOB13/cutscene (several same-name repos exist; this is the right one), 5 stars, pushed 2026-12-03, v0.1.0.dev0 | MIT | **No** (macOS/Linux only, stated in its Limits) | Borrow ideas |
| AgentShot | Real. github.com/hormuz-labs/agentshot, 32 stars, pushed 2026-12-07 (not to be confused with 3 screenshot-tool repos of the same name) | GPL-3.0 | Yes (installer) | Borrow idea, skip code |
| Kinewright | Real, early. github.com/CanadaApollo6/Kinewright, 8 stars, pushed 2026-12-08 | GPL-3.0 | Native Rust; multi-agent Studio mode Linux-only | Borrow idea |
| VideoAgent | Real. github.com/HKUDS/VideoAgent, 2,225 stars, pushed 2026-11-27, paper arXiv 2606.23327. **EMNLP 2026, not ACL** (I found no ACL VideoAgent) | MIT | Linux/Windows claimed | Skip (idea only) |
| TimelineBench | Real paper, see section 2 | n/a | n/a | Adopt the method |
| OpenTimelineIO (OTIO) | Real. AcademySoftwareFoundation, 2,151 stars, pushed 2026-12-03 | Apache-2.0 | Python wheel | Adopt as an export, later |

Note: all single-commit shallow clones, so commit counts are unknown (not a sign of a one-commit repo).

**Crayotter.** Three phases: planner emits a dependency DAG, a deterministic scheduler checks deps, resource pools,
retries and write conflicts; a Material Gap Evaluator decides whether to source more (max 2 rounds); Phase 2 is pure
"editing research" producing one JSON blueprint (narrative, visual, pacing, narration strategies); Phase 3 runs a
controlled editing DAG, with parallel cutting and serial merge/mix/QA/export, falling back to a ReAct editor. Full
tool-call trajectory logged for a trace viewer. It is built to search and download other people's videos (yt-dlp,
Bilibili/Douyin), which is the opposite of Tal's own-footage workflow. Maps to: Tal Studio worker + `edit-<version>.json`.
Concrete idea: the **blueprint-before-build JSON** plus the **trace of every tool call per job** stored beside the job
in `system/studio/jobs`. Concern: noncommercial licence blocks use for an Instagram business account; downloads
third-party video. Skip the code.

**Cutscene.** Agent writes an `edl.json`; the tool validates it against a schema before rendering (9 JSON schemas in
`schema/`), renders with FFmpeg, runs 30 checks on the rendered file, writes a **per-output-frame provenance row naming
its source frame**, exports SRT/FCPXML ("N parts kept, M approximated, K dropped, reads back the same"), and reports
**tokens, dollars and minutes per edit** (dated price files in `prices/`; recorded sessions $1.25 and $2.21 for a 7 s
reel). Its failures log (`docs/failures.md`) records what each agent failure changed in code. Maps to: build-edit.mjs
(edit.json) and selfreview/QA gate. Ideas worth taking: (1) JSON-schema validation of edit.json before any render;
(2) frame-provenance table so a bad frame traces to a clip and timestamp; (3) per-job cost line in the Studio queue;
(4) a lossy-export report. No network calls (it says it uploads nothing); the LLM reads text and stills only.
macOS/Linux only, so unusable as code on Tal's PC.

**AgentShot.** Electron desktop app. Measures footage locally (words, voices, shots, faces, beats), the model reads that
text plus stills, writes a timeline, renders only what changed, and every change returns as a **new version with
Before/After, Keep or Send back**; nothing is overwritten. Optional account service, credits gateway, phone app and
remote access (telemetry off until ticked). Maps to: Tal Studio's review step and revision loop. Idea: make every
Studio revision a stored version with an explicit Before/After pair and a "send back with a note" button, and log the
note, which also feeds the learning loop. GPL-3.0 means do not copy code. The account/gateway pieces add network
surface we do not want.

**Kinewright.** Rust editor; core idea is that **every mutation, human or agent, is a typed `Operation` through one
actor and the agent tools are generated from the operation set**; atomic multi-operation plans get one undo entry; a
**typed incident card** with a safe, undoable recovery when something fails; crash recovery from an operation journal; a
scored eval suite (`kinewright-eval`) with a finished-cut benchmark that renders, probes, hashes and sends the MP4 for
separate human review. Agent runs through the user's own CLI subscription with shell/web tools disabled (Claude Code
and Codex) - the same posture as our headless worker. Maps to: Tal Studio's EDITABLE key list in server.mjs (our
equivalent of an operation set) and the job queue's failure handling. Idea: grow EDITABLE into a small typed op list
with undo and a journal. Skip the code (Rust, GPL).

**VideoAgent (HKUDS).** Python multi-agent (shot planning, semantic retrieval, trimming; beat-synced edits, meme remakes,
video QA). General-purpose, generation-leaning, large dependency set. Nothing it does beats our indexer plus
story-editor. Skip. Idea only: its claimed ~60% cost saving comes from routing cheap models to retrieval, which we
already do per step.

**OpenTimelineIO + Remotion.** Remotion can **import** an .otio as an editable composition (Studio File menu from
4.0.542, `npx remotion open-timeline import x.otio --media-dir`, from 4.0.543); reverse playback, custom transitions
and app-specific crop/colour are not interpreted. **Export is not deterministic**: Remotion says it uses an agent skill
that recreates the .otio and prerenders text/effects. So for us OTIO is a **delivery/interchange format** (hand a cut to
Premiere/Resolve, which both read OTIO), generated from edit.json beats by a small Python script using the `opentimelineio`
package. Do not make it the source of truth: our captions, grade and logo stamp do not survive it.

## 2. TimelineBench

Two things share the name. The one asked about is **Timeline-Bench: Evaluating Agents on Realistic Video-Editing Tasks,
from Raw Footage to Final Cut**, arXiv 2609.35143 (Gupta, Arora, Tankala; 28 Sep 2026; preprint under review),
page https://timelinebench.tensortest.com. A separate NeurIPS 2026 "TimelineBench" (100 tasks, computer-use agents,
scored on project-state diffs) is a different paper (neurips.cc/virtual/2026/166886). Cassette-Editor (2610.37690)
and VEDIT-Bench (2611.38660) are related.

- **Tasks:** 56 from raw footage to final cut: EditStock 11, Cinestudy 15, UGC 15 (all portrait, captions, colour match and
  reframing required), Commercial 15. 33 hours of source. Dialog take selection, interview-to-story, product-spot cuts.
- **Resolved =** passes every test: 4 delivery tests (file, video, duration, audio), 6 content tests (reject silent or
  frozen output), 180 brief tests (153 programmatic: frame/audio match, OCR, Whisper; 27 judged by a 2-of-3 panel of
  Gemini, GPT, Claude), and a **quality test**: the edit's panel score must beat the reference edit's by a margin.
  The three judge scores are z-scored over 919 videos; margins were fitted on 2,582 blind judgments from 43 editors.
  Per-edit agreement of the panel with the human majority is only kappa 0.15; it is valid per agent, not per edit.
- **Result:** 16 agent/harness pairs (Codex, Claude Code, OpenCode). Best 15/56 (26.8%), mean 14.0%. **Agents'
  final messages claimed full success in 93% of runs, including 95.5% of runs that failed a test.** Humans preferred
  the reference edit 83.5% of the time.
- **Failure modes:** 73% of failures pass everything except quality (craft, not defects). Agents cut at 0.72x the
  reference rate and hold the longest static shot 1.5x longer. They spend 54% of actions perceiving, 17% verifying
  renders, 9% building; only 5.5% of the problems they report concern pacing, story or shot choice. Slates, crew talk
  and retakes left in 18.5% of rejected computer-use edits. Curated editorial guidance (1,909 words) gave +0.6 points,
  not significant. Mean cost $0.13 to $41 per run; best about $9.76.
- **What it means for us:** our selfreview/QA gate catches defects, which is the part agents already do; the missing
  piece is a taste check against a reference, and the benchmark shows agent self-reports cannot be trusted.

### Our own small benchmark (proposal, ~2 days to set up)

- **Set:** 10 jobs, from Tal's shoots with a known approved result: 4 POV walk-up, 2 voiceover B-roll, 2 compilation,
  2 podcast clips. Each has raw footage (read in place, nothing copied), a one-paragraph brief, and the references
  Tal would give. Freeze them in `assets/bench/<id>/job.json`.
- **Arms:** (a) our system (Studio queue, Claude worker); (b) TAB, run from the same brief by Tal over WhatsApp
  (36 finished TAB outputs already sit in `assets/references/tab-finished` for the matching format); (c) one human
  editor on the same brief, plus Tal's own approved cut as the reference where it exists.
- **Rubric (1-5 each, plus hard counts):** storytelling, editing/pacing, animation/graphics, sound, emotional impact,
  captions (accuracy, read as English), **technical defects (count, from QA gate: flash frames, clipped words,
  empty frames)**, speed (wall-clock to first preview), cost (model + render, from the job log), **revisions to
  approval (how many notes Tal needs; the single best real-world metric)**.
- **Judging:** blind, randomised, same size; Tal ranks pairs (A/B/C) for 10 jobs = about 30 minutes. A resolved job =
  no hard-gate failure (QA gate, selfreview) AND Tal ranks it above or equal to TAB.
- **Calibrating a model judge:** collect Tal's rankings and his free-text corrections (LESSONS.md already has 184
  entries) as ground truth. Have Gemini/Claude score the same videos on the same rubric. Report Spearman correlation and
  pairwise agreement with Tal, plus bias by position and length. Use the judge only if it matches Tal's pairwise
  choice on at least 80% of held-out pairs; otherwise keep it as a defect-finder, never as an approver. Re-fit
  after every 10 new Tal verdicts. Copy TimelineBench's practice: score each judge as z-scores and fit a tie margin on
  the human win-or-tie rate.

## 3. Cloud option (PC off)

Facts that decide it: the footage is 30 x 1-5 GB = about 90 GB per month raw and is private (people's faces on the
street); output is small. Local GPU is a 4 GB RTX 3050 Ti. Heavy parts: transcription/WhisperX/scene detection (GPU-
friendly, CPU-possible), Remotion/ffmpeg render (CPU, fine in a container), Claude agent (already cloud API). Only
the first step needs a GPU; none needs the cloud for correctness.

### Prices (official pages, 2026-12-09)
- Railway https://railway.com/pricing: Hobby $5/mo incl. $5 credit; Pro $20/mo. CPU $0.00000772/vCPU-s (~$20/vCPU-mo),
  RAM $0.00000386/GB-s (~$10/GB-mo), volume $0.15/GB-mo, egress $0.05/GB.
- Supabase https://supabase.com/pricing: Free 1 GB storage, 50 MB max upload, pauses after a week idle; **Pro from $25**: 100 GB
  storage then $0.0213/GB, 250 GB egress then $0.09/GB, max file 500 GB, never paused.
- Cloudflare R2 https://developers.cloudflare.com/r2/pricing/: $0.0185/GB-mo (older accounts $0.015 until 2027-03-15),
  10 GB free, Class A $4.50/M, Class B $0.36/M, **egress free**.
- Trigger.dev https://trigger.dev/pricing: Free $5 credit, Hobby $10, Pro $50. Large 2x (8 vCPU, 16 GB) $0.00068/s,
  Large 1x (4 vCPU, 8 GB) $0.00034/s, no max duration, no GPU listed.
- Modal https://modal.com/pricing: Starter $0 + $30/mo credit; L4 $0.000206/s, T4 $0.00015/s, A10 $0.000275/s, L40S $0.000553/s;
  CPU $0.0000131/core-s, RAM $0.00000222/GiB-s.
- RunPod https://www.runpod.io/pricing: pods RTX 4090 $0.34/h community, $0.89/h secure; L4 $0.44-0.69/h; serverless 4090 $1.34/h;
  network volume $0.07/GB-mo; egress not listed on the page (verify).
- Tailscale https://tailscale.com/pricing: Personal $0 (6 users, unlimited user devices). Funnel/Serve availability not
  confirmed from the page.

### Estimates at 30 videos/month (90 GB raw in, ~3 GB avg, 10 min GPU + 20 min 4-vCPU render per video; Claude cost excluded,
it runs on his subscription or is API-billed separately)
| Option | Parts | Approx monthly |
|---|---|---|
| (a) Local + Tailscale | Tailscale free, PC on | **$0**, but nothing works when PC is off |
| (b) Hybrid | Supabase Pro $25 (queue, auth, status, 100 GB uploads) or R2 for uploads ($2 to $10 for 1 to 6 months retention) + Railway small always-on front door ~$5-8; PC is the worker; optional Modal L4 for transcription: 600 s x $0.000206 x 30 = **$3.7**; optional CPU render on Trigger Large 1x 1,200 s x $0.00034 x 30 = **$12** | **$30-45** (no cloud workers, Supabase Free possible for status only, but 50 MB limit means R2 for footage: **about $7-15**) |
| (c) Fully cloud | (b) plus cloud render ($12) plus cloud transcribe ($4) plus 90-540 GB footage kept in R2 ($2-10) plus Railway $8, Supabase $25 | **$50-70**, plus Claude, plus a re-port of PC-bound scripts (paths, Windows binaries, Frame.io flow, DeepFilterNet/DPDFNet, Tal Studio's file store) |

Items that cannot be cloud-only without moving footage: everything. The footage must leave the PC (R2 or Supabase
Storage) for any cloud worker; with R2 the encryption at rest is Cloudflare's, not Tal's, so use per-job prefixes and
delete after Frame.io upload, consistent with the "nothing kept local" and Frame.io-is-archive rules. Parts that need
a GPU: WhisperX/faster-whisper large (4 GB card would only do int8), DeepFilterNet/DPDFNet at speed, CLIP. Parts that
do not: ffmpeg, Remotion, HyperFrames rendering, caption render, Frame.io upload, QA gate.

### Recommendation: smallest first step
Option (b), but build only the **front door** first, with the PC as the sole worker:
1. **Cloudflare R2** bucket (private) for raw uploads and review renders; presigned PUT URLs; 7-day lifecycle rule.
2. **The Supabase project Tal already has**: two tables, `jobs` (id, kind, status, note, created_at, result_url, cost) and
   `events`. Row-level security, one user. Use Realtime for the Studio status; Free is enough for a queue but it
   pauses after a week idle, so go Pro ($25) only if used less than weekly.
3. **A tiny Railway (or Cloudflare Worker) page** that is a mobile upload/status/approve page; no footage logic.
4. Tal Studio's worker polls Supabase every 30 s, pulls R2, runs the existing pipeline, pushes the 540p preview back to R2, and
   the approve button writes `status: approved`, which triggers `frameio-deliver.mjs`.
5. Add Tailscale anyway for direct Studio access at home/away (free).

What Tal creates: a Cloudflare account + R2 bucket + an API token scoped to that bucket; a Supabase service key and
anon key for the existing project (stored only in `.env`, never printed or pushed); optionally a Railway account.
Stays local: footage originals, indexer DB, QA gate, edit specs, every render, Claude worker, Frame.io secrets.
Honest limit: PC-off still means no render; (b) only makes upload and approval work from the phone and queues the job
until the PC wakes. Add the Modal/RunPod worker only after benchmark data shows the PC is the bottleneck. Note also the
PC-sleep problem: `request_keep_awake` or a Wake-on-LAN via the router.

## Ideas to adopt, in order
1. Edit.json schema validation before render and a frame-provenance table (cutscene).
2. Cost/time line per job in queue.json (cutscene), shown in Studio.
3. Version + Before/After + "send back with a note" as stored data (AgentShot).
4. The small benchmark above and a human-calibrated judge (TimelineBench); never trust the agent's own "done" (93% claim).
5. OTIO export from edit.json for handing cuts to Premiere/Resolve (OTIO, Apache-2.0).
6. Typed operation list with undo and journal for Studio edits (Kinewright).
