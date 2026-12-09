# Cloud plan: Tal's editing system with the PC off

Date 2026-12-09. Planning only: no accounts created, no installs, no paid calls, no git, no image built. Prices come from the
vendors' own pages fetched today (Fly, Render, Modal, R2) or from `research-agent-editors-cloud.md` section 3 (Railway, Supabase,
Trigger.dev, RunPod, fetched the same day). Anything I could not confirm is marked VERIFY. Claude Code facts are from
code.claude.com/docs (authentication, legal-and-compliance, headless), fetched today.

## 0. Five findings that shape everything

1. **No step strictly needs a GPU.** Bulk transcription is Groq's hosted whisper-large-v3-turbo (`frameio-transcribe.mjs`,
   `transcribe-local.mjs`). WhisperX alignment already runs on CPU (main Python is torch +cpu), DPDFNet is ONNX on CPU, pyannote is
   CPU-capable. The GPU line in the earlier research was about speed, not need. Phase 3 is therefore "cloud CPU alignment";
   a Modal GPU stays optional.
2. **Do not split "Claude worker" and "render worker".** The Claude steps (plan, build, qa, revise) shell out to build-edit,
   phrase-captions, stamp-logo and the QA gate; in `worker.mjs` they share one process and one render mutex with the Studio.
   In the cloud the natural unit is **one ephemeral job container** holding Claude Code, ffmpeg, Chrome, Python and the repo.
   It runs a whole job on a scratch disk, uploads the preview to R2 and exits. No always-on worker.
3. **Footage is already off the PC.** The source is Frame.io (`frameio-discover` pulls proxies, `fetch-hq.mjs` pulls only the 4K spans
   actually used) and iCloud. A cloud job can pull from Frame.io directly with the same token, so there is no 90 GB/month re-upload
   from home. Only footage Tal drops in by hand needs R2.
4. **The hard parts are not compute.** They are (a) how Claude authenticates and is billed on a server, (b) 95 scripts with a hard-coded
   `C:/Users/taldo/...` root plus Windows-only fonts (Arial, Segoe UI Black, Segoe UI Emoji, Century Gothic), (c) Frame.io's refresh
   token, (d) budget guards.
5. **The cost is Claude, not hosting.** Hosting is about $3 to $55 a month. Claude, API-billed, is about $6 a video (section 3).

## 1. Step inventory

Port effort: S = under a day, M = 1 to 3 days, L = a week or more. "Path debt" means the hard-coded
`C:/Users/taldo/Downloads/videos to edit/...` root: 95 files in scripts/, scripts/lib, tools/ and studio/ carry it. Fix once with a
`VIDEO_ROOT` env var and a tiny `paths.mjs` / `paths.py`, then a mechanical replace. A: paths appear in 35 files but in none of the core
pipeline scripts I checked (build-edit, phrase-captions, render-caption, stamp-logo, make-title, frameio-deliver, transcribe-local,
qa-final, selfreview).

| # | Step | Script / tool | Linux container? | GPU? | Dependencies and Windows debt | Port |
|---|---|---|---|---|---|---|
| 1 | Intake: Studio drop-in, HDR to SDR | studio/server.mjs `prepareJob()`, ffmpeg hable + LUT | Yes | No | `statfsSync("C:/")`, `where`, taskkill, `spawn("python")`; `.cube` LUTs in projects/ (small, ship with the repo or R2) | M |
| 2 | Intake: Frame.io discovery, proxies | frameio-discover.mjs, lib/frameio.mjs | Yes (plain fetch) | No | Frame.io token files `_frameio/spa-config.json`, `token-state.json` (section 6) | S + auth work |
| 3 | Intake: iCloud pull | icloud-ingest.mjs (Tal's logged-in Chrome + Python) | **No, keep on PC** | No | Manual by design | PC-only task |
| 4 | Proxies, 540p previews | ffmpeg | Yes | No | path debt only | S |
| 5 | Transcription | frameio-transcribe.mjs, transcribe-local.mjs (Groq) | Yes | No (hosted) | GROQ_API_KEY; speech audio goes to Groq (already true) | S |
| 6 | Word alignment | tools/align-cache.py, whisperx-align.py (WhisperX 3.8.6) | Yes, CPU | Optional | torch CPU wheel; model cache about 2 GB, bake into image or R2 | M |
| 7 | Diarization | scripts/diarize.py (pyannote 4.0.7) | Yes, CPU | Optional | HF_TOKEN; gated model licence accepted on Tal's HF account | S |
| 8 | Footage index | tools/footage-index.py; `npm run index` library | Python part yes | CPU is fine | `system/public/` is empty, the library.db pipeline is dormant (tools.md); Studio skips index if the tool is absent | S |
| 9 | Gemini analysis | none live (no GEMINI key; only ghost-editor and stockpile use it) | n/a | No | If wanted later it is an API call | n/a |
| 10 | Claude classify / plan / build / qa / revise | studio/worker.mjs: `claude -p`, `--settings worker-settings.json`, policy-hook.mjs | Yes | No | `findClaude()` scans `%LOCALAPPDATA%/Claude-Data` and calls `where`; `killTree` uses taskkill; allow-list has `PowerShell(...)` rules; the tal-video-editor skill and CLAUDE.md must be in the image | M |
| 11 | Edit build and render | build-edit.mjs (ffmpeg, LUT, DPDFNet, loudnorm) | Yes | No | fonts (arialbd), Windows priority code, ffmpeg 9.x flag changes | M |
| 12 | HyperFrames inserts | HyperFrames CLI (four versions in use, tools.md) + headless Chrome | Yes | No (software GL, slower) | TEMP/TMP to the scratch disk (frame cache about 0.9 GB+), pin one version, Chrome libs | M |
| 13 | Remotion captions / effects | Remotion 4.0.520, chrome-headless-shell | Yes | No | `--no-sandbox` in containers; never bundle `public/` (the 5 GB temp-dir lesson in CLAUDE.md section 7) | S |
| 14 | Captions | phrase-captions.py + render-caption.py (Pillow) | Yes | No | **Fonts**: Segoe UI Black (classic), Century Gothic Bold (gothic), Arial, Segoe UI Emoji are Microsoft fonts; 17 path refs in render-caption.py; caption width is "measured to fit", so substitutes must be re-verified | M (needs a decision) |
| 15 | Titles and logo | make-title.py, stamp-logo.py, assets/brand (6 MB), outro mp4 | Yes | No | brand assets into the image or R2; same fonts issue | S |
| 16 | QA gate | selfreview.mjs, qa-final.mjs, qa-check.py, verify-captions.py, min-shot.mjs, caption-sync.py | Yes | No | ffmpeg + Python | S |
| 17 | HQ re-cut | fetch-hq.mjs, `build-edit --final --hq` | Yes | No | downloads 4K spans from Frame.io to scratch, up to a few GB | S |
| 18 | Frame.io delivery | frameio-deliver.mjs, finish.mjs | Yes | No | same token as step 2, one writer only | S + auth work |
| 19 | Metricool | metricool-intake.mjs; no API key exists | n/a | No | requests land in queue.json and Tal posts by hand; with a key it is one HTTPS call | S later |
| 20 | ElevenLabs VO | generate-voiceover.ts, revoice.py | Yes | No | API key only | S |
| 21 | Studio UI and job store | server.mjs (974 lines), jobstore.mjs (JSON file per job), routing.json, queue.json | Server yes, state is local files | No | binds 127.0.0.1 behind Tailscale Serve; jobs are files in `studio/jobs/` | L if ported whole; S if replaced by a thin front door (chosen) |
| 22 | Rare tools: Blender, lemo-opuscar, insv, SD, Real-ESRGAN, ghost-editor | A:/tools, A:/CLAUDE WORK | mostly possible but not in the image | some | leave as **PC-only job kinds**: the job row says `needs: "pc"` | n/a |

Totals: 14 steps portable at S or M, 3 PC-only, 1 large (the Studio server itself), solved by not porting it.

## 2. Target architecture ("PC off, everything still works")

```
 Tal (phone / laptop browser)
        |  HTTPS, login = Tal's email only
        v
 [Front end: static Tal Studio web app]  Cloudflare Pages (VERIFY free) or Railway Hobby
        |  supabase-js (RLS, 1 user)                     |  presigned PUT / GET (15 min)
        v                                                v
 [Supabase Postgres + Auth + Realtime]            [Cloudflare R2, PRIVATE bucket]
   jobs, events, notes, costs, settings              jobs/<id>/raw  preview  final
   queue = table, claim with                         7-day lifecycle rule
   FOR UPDATE SKIP LOCKED
        |  DB webhook -> Edge Function "dispatch"
        v
 [Dispatcher]  Supabase Edge Function (no server to run)
        |  Fly Machines API: create machine from image, destroy on exit
        v
 [JOB CONTAINER, ephemeral]  Fly Machine, 4 vCPU / 8 GB, scratch volume 60-100 GB
   image = system/cloud/Dockerfile.render.draft
   claim job -> pull footage (Frame.io proxies / R2) -> transcribe (Groq) -> align (CPU WhisperX)
   -> `claude -p` plan / build / qa / revise (Anthropic API key) -> build-edit, HyperFrames,
   captions, logo -> QA gate -> 540p preview to R2 -> status "review" -> exit
        |  Tal taps Approve in the front end
        v
 job kind "deliver": HQ re-cut -> frameio-deliver.mjs -> verify -> delete the R2 prefix

 [PC worker, OPTIONAL]  same entrypoint, WORKER_KIND=pc; claims needs:"pc" jobs (iCloud, Blender, insv, A: inputs)
                        and any waiting job if it is online. PC off = only PC-tagged jobs wait.
 [GPU worker, OPTIONAL] Modal function align_gpu(), only if the Phase 3 gate fails.
 Secrets: Fly secrets (job container), Edge Function secrets (dispatcher), Postgres Vault (Frame.io refresh token), PC system/.env.
```

### Component choices and why

- **Front end.** `studio/public/index.html` is already a single page that talks to `/api/...` on `server.mjs`. Keep the page, replace the
  transport with supabase-js (jobs, notes, events) and presigned R2 URLs signed by an Edge Function. Host the static files on
  Cloudflare Pages (free tier, VERIFY: pricing page not fetched today). Railway Hobby ($5 including $5 credit, research file) is the
  alternative if a Node server is wanted.
- **Auth, Tal only.** Supabase Auth with email one-time code or Google, **public sign-ups disabled**, every RLS policy checks
  `auth.uid() = <Tal's uid>`. R2 is never public; the browser only ever holds 15-minute signed URLs. Optional second lock: Cloudflare Access in
  front of the Pages site (VERIFY terms).
- **Storage.** R2 Standard: $0.0185 per GB-month, 10 GB-month free, Class A $4.50 per million, Class B $0.36 per million, **egress free**,
  no minimum storage duration (fetched today). Per-job prefix, lifecycle delete after 7 days.
- **Queue.** Supabase Postgres. `jobs` rows with `status` (waiting, running, review, approved, delivering, done, failed, needs_approval),
  `kind`, `needs` (cloud or pc), `claimed_by`, `heartbeat_at`, `cost_usd`, `budget_usd`. Workers claim with `FOR UPDATE SKIP LOCKED`; a job whose
  heartbeat is older than 5 minutes returns to `waiting`. This is the JSON-per-job model of `jobstore.mjs` moved to rows; its lane and
  mutex logic is replaced by "one machine per job".
- **Claude worker: allowed and practical?** Practical, yes: `claude -p` is the documented non-interactive mode, with `--output-format json`
  (includes `total_cost_usd`), `--max-turns`, `--max-budget-usd`, `--resume <session>`, `--permission-mode dontAsk`, `--permission-prompts none`, and
  a non-zero exit on failure. `worker.mjs` already uses these. `claude setup-token` prints a one-year OAuth token for
  `CLAUDE_CODE_OAUTH_TOKEN` and needs a Pro, Max, Ultra, Team or Enterprise plan (authentication page). `worker.mjs` already reads that variable
  from `system/.env`.
  **Allowed: a grey area, so default to an API key.** The legal page says OAuth is "designed to support ordinary use", that advertised limits
  "assume ordinary, individual usage of Claude Code and the Agent SDK", that "developers building products or services ... including those
  using the Agent SDK, should use API key authentication through Claude Console", and that Anthropic "may" enforce "without prior
  notice". The headless page says the Agent SDK is the same engine as `claude -p`, so the SDK is not a way around this; it is only the
  better choice if Tal wants callbacks and typed messages instead of parsing CLI JSON. Tal editing his own videos is not reselling to end
  users, but an always-on server on a personal subscription token is not clearly "ordinary individual usage".
  Decision: **the cloud container uses `ANTHROPIC_API_KEY` from a Console org with a monthly spend limit**; `-p` always uses that key when present
  (headless/authentication pages); the PC worker may keep Tal's subscription login as today. If Tal wants the flat-rate route on a server he should ask Anthropic in writing first.
  Note `--bare` ignores OAuth tokens and skips CLAUDE.md and skills, so do not pass it: the worker needs the skill and CLAUDE.md.
- **CPU job host (hour-long ffmpeg + headless Chrome).**
  - **Fly.io Machines (recommended).** Per-second billing only while a machine exists; an API creates and destroys a machine per job; no job time limit;
    volumes $0.15/GB-month; stopped rootfs $0.15/GB-month; egress $0.02/GB in North America and Europe, inbound free. Prices fetched today:
    shared-cpu-2x 2 GB $13.39/month, performance-1x 2 GB $33, performance-2x 4 GB $66, extra RAM $6/GB-month. 4 vCPU / 8 GB is about
    performance-2x plus 4 GB RAM, about $90/month if it ran all month, i.e. about $0.125 per hour. The performance-4x / 8x rows did not load: VERIFY.
    GPUs on Fly: not confirmed on the page.
  - **Render.** Pricing page (fetched today): 2 CPU 4 GB $85/month, 4 CPU 8 GB $175/month, 4 CPU 16 GB $225; plan fee Hobby $0 / Pro $25;
    disk $0.25/GB; proration to the second; cron jobs $0.00016 to $0.02315 per minute by size. Background workers are always-on. One-off job max
    run time not stated: VERIFY. About twice Fly for the same shape.
  - **Railway.** $0.00000772 per vCPU-second and $0.00000386 per GB-second (research file). 4 vCPU / 8 GB for 1.5 h is about $0.50 of usage, but a
    normal service is always-on, about $160/month at that size; scale-to-zero for a polling worker is unconfirmed. Good for a small always-on
    front door, not for the job worker.
  - **Trigger.dev.** Large 1x (4 vCPU, 8 GB) $0.00034/s, about $1.22/hour, no max duration, Hobby $10/month (research file). The managed option if Tal
    does not want to write the Fly dispatcher, roughly ten times the Fly hourly cost.
- **GPU worker (optional).** Modal (fetched today): L4 $0.000206/s (about $0.74/h), T4 $0.00015/s, A10 $0.000275/s, CPU $0.0000131 per core-second,
  RAM $0.00000222 per GiB-second, Starter $30/month free compute. A 10-minute alignment on an L4 is about $0.12. RunPod serverless 4090 $1.34/h (research file).
- **Secrets.** Never in the image or the repo. Fly: `fly secrets set` (env at machine start). Dispatcher: Edge Function secrets. Frame.io refresh token:
  one Vault-encrypted row. PC keeps `system/.env`. Two R2 tokens: a bucket-scoped read/write one for the job container, a presign-only one for the Edge Function.
- **PC as an optional worker.** Same entrypoint (`system/cloud/job-runner.mjs`, to be written) with `WORKER_KIND=pc`; it claims `needs='pc'` jobs first, then
  any `waiting` job. If the PC is off nothing breaks.

## 3. Cost model

Assumptions, stated so Tal can change them: about 3 GB raw footage per video (research file); only proxies plus used 4K spans are pulled; 20 minutes of speech per
video to Groq; job container wall time 1.5 h (it is held while Claude thinks); R2 retention 7 days; Claude billed from `routing.json` typicalUsd:
plan 2.5 + build 1.6 + qa 0.7 + classify 0.01 = $4.81 Professional, plus one revision at $1.00 = **$5.81 per video**. Economy (x0.5) is about $2.9;
Premium (x1.6 plus a $1.2 Opus QA) is about $9 to $11. Those typicalUsd numbers are Tal's own estimates ("re-check before budgeting"); the real figure comes from
`total_cost_usd` logged per step.

| Line | 10 videos/mo | 30 videos/mo | 100 videos/mo | Source |
|---|---|---|---|---|
| Fly job container, 1.5 h x $0.125/h | $1.9 | $5.6 | $18.8 | Fly pricing page |
| Per-job scratch volume (80 GB, 1 day), or none if rootfs is big enough (VERIFY) | $0.4 | $1.2 | $4.0 | $0.15/GB-month |
| R2 storage (3 GB x N x 7/30 days, first 10 GB free) | $0 | $0.2 | $1.1 | R2 pricing page; egress free |
| R2 operations | about $0 | about $0 | about $0 | inside the free tier |
| Supabase | $0 (Free) | $0 to $25 | $25 (Pro) | research file: Free pauses after a week idle; Pro from $25 |
| Front end (Pages) | $0 | $0 | $0 | VERIFY |
| Groq transcription at $0.000667/min x 20 min | $0.13 | $0.40 | $1.33 | routing.json `localRates` |
| Fly egress, upper bound (4 GB per video x $0.02) | $0.8 | $2.4 | $8 | Fly pricing page |
| Optional Modal L4 alignment (10 min each) | $1.2 | $3.7 | $12 | Modal pricing page |
| **Hosting total, no GPU** | **about $3 to $4** | **about $9 (Free) to $34 (Pro)** | **about $53 (Pro) to $28 (Free, not advised)** | |
| **Claude, API-billed (listed separately)** | **$58** (Economy $29) | **$174** (Economy $87) | **$581** (Economy $290) | routing.json x modes |
| Claude, subscription alternative | flat plan price | flat plan price | likely beyond "ordinary individual usage" | claude.com/pricing, not fetched today |

ElevenLabs, OpenArt, Agnes and Metricool stay on Tal's existing plans and are outside this table. Hosting is under about 20 percent of the total at every
volume. The levers are Claude mode, `--max-budget-usd`, and not re-running plan on revisions (routing.json already routes triage to Haiku, revise to Sonnet,
and escalates to Opus only for structural notes).

## 4. Privacy

| Data | Where it goes | True today? | Control |
|---|---|---|---|
| Raw footage (faces of strangers) | Frame.io (already); for drop-ins also R2 | Frame.io yes, R2 new | R2 bucket **private**, no public r2.dev or custom domain; per-job prefix; signed URLs of 15 minutes; 7-day lifecycle; delete the job prefix on delivery; choose the bucket's jurisdiction at creation (it cannot be changed later; VERIFY whether EU is wanted) |
| Speech audio | Groq hosted whisper | Yes | no change; check Groq's retention terms before raising volume (VERIFY) |
| Transcript text and stills | Anthropic API | Yes (PC worker) | Anthropic API terms apply; zero-retention is not something Tal can enable on a Console account (VERIFY) |
| Video files on the job container | Fly scratch disk | New | machine destroyed at exit, volume destroyed per job, no snapshots; the final step lists leftover volumes and fails loudly |
| Audio/transcripts on a GPU provider | Modal | Only if Phase 3 gate fails | send audio only with neutral names; function logs off; prefer the CPU path |
| Secrets | Fly / Supabase secret stores | New | never logged; reuse `worker.mjs` `SECRET_ENV_RE` scrub and `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` |
| The PUBLIC repo `talthetraveler/VIDEO-EDITING` | GitHub | Yes | the Dockerfile and job-runner hold no secrets and no fonts; `system/cloud/fonts/` and env files are gitignored; run the CLAUDE.md pre-push grep every time. tools.md found a tracked `.pkce_verifier` in that repo: untrack it and rotate the Frame.io auth before any cloud token is set up |
| Browser session | Supabase | New | sign-ups disabled, one allowed uid in RLS, short JWT expiry, no footage in the page, signed URLs only |

Honest limit: R2 and Fly encrypt at rest but the keys are theirs. If that is not acceptable, client-side encrypt drop-ins before upload (rclone crypt);
this breaks "job container pulls directly" and costs about a day.

## 5. Phased migration (every phase still produces videos)

### Phase 1: cloud front door + queue + R2, PC is the worker (about 3 to 5 days)
Goal: Tal uploads, watches status and approves from his phone with the PC off; jobs wait until the PC is on.
- **Tal creates:** (1) a Cloudflare account, an R2 bucket (for example `tal-studio-private`), two API tokens (bucket read/write for workers, presign-only for the Edge Function), a Pages project;
  (2) a **new** Supabase project (the existing keys in `system/.env` belong to another use), its URL, anon key and service-role key. Secrets go into `system/.env` or the platform's secret box, never into chat.
- **Files to add or change:** `system/cloud/schema.sql` (jobs, events, notes, costs, RLS, `allowed_users`); `system/cloud/edge/sign-url.ts`; `system/cloud/web/` (copy of `studio/public/index.html` with a small `api.js` replacing the fetch layer);
  `system/studio/pc-bridge.mjs` (claims a row, mirrors it into the existing jobstore, runs the existing runners, writes status and preview URL back); `.gitignore` entries.
- **End-to-end test:** (a) on a phone using mobile data, sign in and drop a 30-second clip: an object appears under `jobs/<id>/raw/`; (b) the PC bridge claims it, runs `prepareJob`, a 540p preview lands in R2, the row flips to `review`;
  (c) tap Approve on the phone: first with `STUDIO_DRY_DELIVER=1` (already in server.mjs), then a tiny real file to a Frame.io test folder; (d) negative tests: a second Google account reads no row and no object,
  an expired signed URL gives 403, and killing the bridge mid-job returns the job to `waiting` by heartbeat.

### Phase 2: cloud CPU job container for the portable render steps (about 1 to 2 weeks)
Goal: re-render and QA with the PC off. Start with a **render-only job kind**: given an `edit-<ver>.json` whose sources are in R2 or Frame.io, run build-edit, phrase-captions, stamp-logo, qa-final, upload the preview.
This alone lets Tal change a title or caption (the Studio's EDITABLE keys, no Claude needed) from the phone with the PC off. Claude steps follow in Phase 4.
- **Tal creates:** a Fly.io account with a payment method and a monthly spend alert, an org deploy token (Fly builds the image remotely with `fly deploy`, so no local Docker is needed); decides the fonts question (section 7); provides the Frame.io credentials to the Postgres row (section 6).
- **Files:** `system/scripts/paths.mjs` + `paths.py` (one `VIDEO_ROOT`, default = today's Windows root so the PC keeps working) and replace the 95 hard-coded roots, checking with `node --check` and the smoke list in pipeline.md;
  `render-caption.py`, `phrase-captions.py`, `make-title.py`: `FONT_DIR` lookup instead of `C:/Windows/Fonts`; `build-edit.mjs`: guard the Windows-only priority code; `system/cloud/job-runner.mjs` (claim loop, heartbeat, scratch cleanup, budget guard, max runtime);
  `system/cloud/Dockerfile.render.draft` becomes `Dockerfile`; `system/cloud/dispatch/` Edge Function; `fly.toml`.
- **End-to-end test (golden file):** take one already-approved cut and its `edit-<ver>.json`; render on Windows and in the container; compare ffprobe properties (1080x1920, 30 fps CFR, yuv420p tv, AAC), per-beat durations within one frame, `qa-final.mjs` and `verify-captions.py` both passing, caption cue JSON identical,
  and mean SSIM between the two renders (threshold set after the first measured run, not assumed), plus a contact sheet looked at by eye. Font check: render one caption of each house style on both and compare widths; any style that differs by more than 2 px is blocked.

### Phase 3: transcription and alignment in the cloud (about 2 to 4 days, mostly measurement)
Goal: the intake side (Groq transcribe, WhisperX align, diarize, proxies) runs in the container for footage that arrives from Frame.io or the phone.
- **Tal creates:** nothing new on the CPU path (GROQ_API_KEY and HF_TOKEN exist). Only if the gate fails: a Modal account (Starter, $30/month credit) and a Modal token.
- **Files:** `system/cloud/jobs/prepare.mjs` (transcribe-local, align-cache, diarize in order, cache to `jobs/<id>/cache/` so nothing is done twice, honouring "cache everything"); optional `system/cloud/modal/align_gpu.py`.
- **Gate:** time CPU WhisperX alignment on a real 10-minute clip in the container. If it runs in under about 2x realtime and total job wall time stays under 90 minutes, no GPU is added.
- **End-to-end test:** transcribe and align the same clip on the PC and in the cloud; word counts equal; mean absolute word-start difference under 50 ms (threshold set from the PC's own run-to-run variation, measured first); `verify-captions.py` passes on the cloud-aligned cues;
  a second run makes zero Groq calls (request counter in the job log).

### Phase 4: everything else, including the Claude steps (about 1 to 2 weeks)
Goal: the whole brief, preview, approve, deliver loop with the PC off.
- **Tal creates:** an Anthropic Console account, an API key, and a **monthly spend limit set in the Console** (the hard stop); the key goes into `fly secrets` only.
- **Files:** split `worker.mjs` into `director-core.mjs` (prompts, claudeStep, budget logic, unchanged) and two small adapters (Windows: findClaude and taskkill as now; Linux: `claude` on PATH and process-group kill);
  `worker-settings.linux.json` (no PowerShell rules, Edit and Write scoped to the job directory); re-verify `policy-hook.mjs` on Linux paths and make it also deny `curl`, `wget`, `rclone`, `git` and writes outside the job directory, because the container has real network and secrets in its environment (the CLI child already gets a scrubbed env);
  `server.mjs` queue.json requests become `jobs` rows (cut, correction, trial, deliver). iCloud and the rare tools stay PC-only kinds.
- **End-to-end test:** one real brief with the PC physically off: footage dropped from the phone; status passes classify, plan, build, render, qa, review within the 90-minute window; QA gate green; a note typed on the phone triggers triage, revise, re-render; Approve delivers to the Frame.io test folder and the R2 prefix is empty afterward.
  Failure test: destroy the machine mid-render; the job returns to `waiting` and the second run skips steps whose output exists (the existing `isDone` rule). Budget test: set the job budget to $0.05 and confirm it stops at `needs_approval` without calling Claude.

## 6. Frame.io token refresh in the cloud
`lib/frameio.mjs` obtains an Adobe IMS access token (cached in `.token.json`, refreshed 60 s before expiry) from a refresh token (`token-state.json`, SPA + PKCE flow). I did not read the token files, and Adobe's rotation policy is not confirmed here: do one controlled refresh to learn whether the refresh token rotates (VERIFY).
If it rotates, two machines refreshing in parallel will log each other out. Rules: (1) one Vault-encrypted Postgres row holds the refresh token; (2) a function `get_frameio_token()` returns a cached access token or refreshes under `SELECT ... FOR UPDATE` and writes the new refresh token in the same transaction; job containers call it with the service key and never hold the refresh token;
(3) the PC worker uses the same function, so `system/projects/_frameio/` stops being the source of truth; (4) a failure sets a visible "Frame.io needs re-login" flag. The browser re-login stays a manual Tal step because of the PKCE redirect (memory: never retry the S2S or native-app routes).

## 7. Risks

| Risk | Detail | Mitigation |
|---|---|---|
| Claude Code headless terms for an always-on server | OAuth is for "ordinary use"; Agent SDK developers "should use API key authentication"; enforcement "without prior notice"; a `setup-token` token cannot do Remote Control or claude.ai connectors | API key for the cloud container; subscription only on the PC; ask Anthropic in writing before running 24/7 on a token; Tal is the sole user, which keeps it clear of the resale and intermediation rules |
| Claude cost runaway | a looping agent at about $6 a video becomes tens of dollars fast | `--max-budget-usd` and `--max-turns` per step (already in worker.mjs); Console monthly spend limit as the hard stop; `budget_usd` on the job row; the dispatcher refuses to start a machine when month-to-date `costs` exceeds the cap; "needs approval" state already exists |
| Compute cost runaway | a hung ffmpeg or Chrome keeps a machine running | hard `max_runtime` of 2 h with self-destruct through the Machines API; a nightly Edge Function destroys machines older than 3 h and volumes not attached to a running job; Fly spend alert |
| Storage runaway | forgotten footage in R2 | 7-day lifecycle on the whole bucket; daily bucket-size report; delete-after-delivery in the deliver job |
| Frame.io token rotation | section 6 | single-writer Postgres function |
| Drive quotas | Drive full downloads hit "Quota exceeded", the connector caps at 10 MB (memory) | keep Drive out of the cloud path; Frame.io is the archive; Drive stays a PC, by-hand rclone task |
| Fonts: licence and width drift | Segoe UI Black, Century Gothic, Arial, Segoe UI Emoji are Microsoft fonts; copying them to a cloud image may breach their licences; substitutes change caption widths | Tal chooses: (a) inject the font files from a private R2 object at job start (still a copy of licensed fonts), or (b) move the house styles to open fonts (Inter and Anton are already in the house look) and re-approve one video per style. Never commit fonts to the PUBLIC repo |
| Windows-only behaviour | 95 hard-coded roots; ffmpeg 9.x removed `-vsync`, which already broke three tools; four HyperFrames versions | `VIDEO_ROOT` shim; pin one ffmpeg build and one HyperFrames version in the image; golden-file test in Phase 2 |
| Container sandboxing | the Claude child has real network and more blast radius than on the PC; policy-hook.mjs was written for Windows paths | re-test the hook on Linux; run as a non-root user with only the job directory writable; egress allow-list (Anthropic, Groq, Frame.io, R2, Supabase) if the platform supports it (VERIFY) |
| Scratch disk limit | the Fly rootfs size cap is not confirmed | attach a per-job volume or pull only proxies and used 4K spans (VERIFY) |
| Chrome OOM | Remotion and HyperFrames with ffmpeg on 4 GB | 8 GB machine, render concurrency 2, one render per machine |
| Conflict with "nothing kept local" | CLAUDE.md says Frame.io is the archive | the cloud keeps less: R2 is a 7-day scratch and Frame.io stays the archive |

## 8. Recommendation

- **Phase 1 now.** About $0 a month (Supabase Free, R2 inside its 10 GB free tier, Pages free); $25 if Tal prefers Supabase Pro (no auto-pause, backups). About 3 to 5 days of work. Tal creates a Cloudflare account (R2 bucket, two tokens, Pages) and a new Supabase project. It gives phone upload, status and approval with the PC off; nothing already working is touched.
- **Phase 2 next on Fly.io**, after the `VIDEO_ROOT` shim and the font decision. Fly suits hour-long ffmpeg and Chrome jobs because it bills per second only while a machine exists and can create and destroy one per job.
- **Skip the GPU** unless the Phase 3 measurement says otherwise.
- **Biggest blocker to fully cloud:** Claude. Unattended on a server it means API billing (about $6 a video, about $170 a month at 30 videos), because subscription use for always-on automation is outside "ordinary, individual usage" on Anthropic's legal page. Next: the Microsoft fonts and the 95 hard-coded paths, which are work rather than risk.
