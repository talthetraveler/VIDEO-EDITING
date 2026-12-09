# Research: HyperFrames, Remotion, AIEV (v1), footage understanding, SFX

Date: 2026-12-09. Read-only research. Nothing was installed, no paid API was called, AIEV was never run.
Companion file (AIEVv2, the adopt/borrow decision, model routing, faster-whisper vs WhisperX):
`system/AUDIT-2026-12-09/research-aiev-v2-models.md`.

What I actually did: read REPOS.md (HyperFrames row 14, the Remotion rows, Ghost Editor notes), fetched the
pages cited below, ran `npm view` (read-only registry lookups), ran the already-installed HyperFrames CLI
`--help` with telemetry off, grepped its `dist/`, and cloned AIEV with `--depth 1` into
`C:/Users/taldo/claude-review/AIEV` and read the code. Web pages were summarised by a fetch model; figures
marked "page" were read from the page, "unverified" were not.

Known facts I did not repeat from REPOS.md: CLI `hyperframes@0.9.106` at `A:\tools\hyperframes-cli`
(doctor passes, 1080x1920 yuv420p tv render works, set TEMP/TMP to `A:\tools\hf-tmp`); Remotion 4.0.520 in
`system/`; the HDR trap (convert iPhone HLG first); the yuvj420p full-range trap.

---

## 1. HyperFrames (github.com/heygen-com/hyperframes)

Sources: https://github.com/heygen-com/hyperframes , https://hyperframes.heygen.com/changelog ,
`npm view hyperframes`, the installed CLI's `--help`.

**Versions.** npm latest is **0.10.28 (2026-12-09)**. Timeline from npm: 0.8.0 2026-08-18, 0.8.181 2026-10-20,
0.9.0 2026-11-02, 0.9.106 (ours) 2026-11-29, 0.10.0 2026-11-30. It ships almost daily (718 published
versions). Licence Apache-2.0. Node >= 22.19.

**Packages** (all 0.10.28): `hyperframes` (CLI), `@hyperframes/core`, `engine` (Puppeteer + FFmpeg capture),
`producer` (capture via Chrome BeginFrame + encode + audio mix), `studio` (browser editor UI), `player`
(`<hyperframes-player>` web component), `shader-transitions` (WebGL), `sdk` ("headless, framework-neutral
composition editing engine"), `share`, `aws-lambda`, `gcp-cloud-run`.

**Changelog highlights 0.10.x (page covers 0.10.11-0.10.28 only; 0.9.x not on the page):**
- 0.10.11-0.10.13: `hyperframes auto` / `auto next` adds effects and captions across a talking-head clip,
  **transcribing on HeyGen's speech model (cloud: audio leaves the machine)**.
- 0.10.12: Windows env flag enabling BeginFrame capture; Linux NVDEC decode.
- 0.10.17: Studio preview "sealed" by default; Auto places an effect roughly every 4 s.
- 0.10.18: **captions follow their clip through trims, speed changes and cuts**; new registry blocks
  `avatar-match-cut`, `converge-to-mark`, `mark-to-wordmark`.
- 0.10.24: GPU render over 4096 px falls back to libx264 instead of failing.
No breaking changes are listed.

**What the CLI already has that we are not using** (from our 0.9.106 `--help`):
- `catalog` / `add`: the registry, about **450 blocks and components** (README) installed as editable source:
  transitions (incl. shader ones like `flash-through-white`), overlays (`instagram-follow`), titles, kinetic
  type, captions, charts (`data-chart`), **maps** (e.g. `korea-map` with OSM/CARTO credits), 3D, camera moves.
- `transcribe` (word-level, or import an existing transcript) and `models install parakeet` (on-device ASR).
- `tts` with local **Kokoro-82M**.
- `remove-background` (we use it already for Paperima).
- `beats` (beat detection into `beats/<audio>.json`), `audio` (onsets, hits, loudness, silence in film time),
  `normalize-audio` (LUFS match).
- `check` (lint + runtime validate + layout inspect as one gate), `validate` (JS errors, missing assets,
  contrast), `inspect`, `snapshot` (PNG keyframes for visual verification), `keyframes` (onion-shot diagnostics).
- `measure` (clock, cuts, events, motion, crops, eases, look of any video) and `diff` (score a render against an
  original frame by frame): a measurement tool for references, which matches our "measure the reference" rule.
- `grade-compare` (candidate grades on one reference frame) and `compare` (variants on one sheet).
- `history` (undo/restore of recorded project changes), `timeline`, `compositions`.
- `present` (deck mode), `share` (review link: uploads), `cloud` (HeyGen cloud render), `lambda`, `cloudrun`.
- Render flags: `--quality draft|looks|delivery` (looks = CRF 16 default), `--format mp4|webm|mov(ProRes 4444
  alpha)|png-sequence|gif|hls`, `--workers auto` (one Chrome each, ~256 MB), `--docker` (deterministic),
  `--gpu` (GPU encode), `--browser-gpu` (auto-probe, SwiftShader fallback), `--resolution portrait-4k` (renders
  at higher DPR, no recomposition), `--crf`, `--max-bitrate`, `--experimental-fast-capture` (macOS only by
  default).

For explainers specifically, the unused wins are: registry charts, maps, kinetic-type and shader transitions;
`beats` for beat-synced cuts; `check` + `snapshot` as an automated pre-render gate; local Kokoro TTS for scratch
VO; `measure`/`diff` to quantify a reference's motion.

**GPU.** Encode can use the GPU (`--gpu`, NVENC); capture is Chrome. On a 4 GB RTX 3050 Ti, NVENC encode is
fine; WebGL capture through `--browser-gpu` should work but is unmeasured here.

**Telemetry.** The CLI's `dist/` contains PostHog telemetry with opt-outs `HYPERFRAMES_NO_TELEMETRY` and
`DO_NOT_TRACK` (found by grep, not on the README). Set `HYPERFRAMES_NO_TELEMETRY=1` in every runner.

**MCP.** No local MCP server is documented. There is a hosted "connector" (beta) for Claude/ChatGPT/Grok
(https://hyperframes.studio/tools/mcp-server-for-video); this session also has a HeyGen/HyperFrames remote MCP
attached (`render_video`, `compose`, `get_hyperframes_render`...). Both render in HeyGen's cloud, so footage
would leave the machine.

**Upgrade advice.** 0.9.106 -> 0.10.x is worth it for caption-follow-through-cuts and the registry growth, but
pin per project (the story kit pins its own version for a reason). Test one existing ai-story-kit render
before moving the pin.

## 2. hyperframes.studio

Source: https://hyperframes.studio . It is **HeyGen's product site for HyperFrames Studio**: a browser editor
plus a desktop app (Mac/Windows/Linux) with a built-in agent; it can also run Claude Code, Codex or Grok.
- Pricing (page): **Free** "up to 20,000 credits", AI voiceovers, captions, music, 3 AI video clips a month,
  unlimited exports on your computer. **Pro $25/month** (25,000 credits/month): the HyperFrames agent,
  "Reverse any video", models such as Seedance and GPT Image.
- Sign-in is implied (Sign in / Start free); not stated outright.
- Desktop app renders locally. **The page does not say where uploaded footage is processed**; agent,
  transcription (Auto uses HeyGen's speech model) and generative models are cloud. Treat it as: footage leaves
  the machine unless proven otherwise.
- `hyperframes open` / `catch-up` in our CLI already talk to the desktop app.

Verdict: a useful reference for UX (what a "drop footage, get edit" app looks like) but not a foundation:
closed hosted agent, credits, unclear data handling, and it would bypass our LESSONS, QA gate and Frame.io flow.

## 3. Remotion and agents

Sources: https://www.remotion.dev/docs/agents , https://www.remotion.dev/docs/agents/webmcp.md ,
https://www.remotion.dev/docs/license/pricing , https://github.com/remotion-dev/remotion/releases .

- **Agent skills:** `npx remotion skills add` adds the official skills (`/remotion-best-practices`,
  `/remotion-create`); recommended loop is Studio running + an agent in a second terminal. Docs are agent
  readable: append `.md` to any docs URL or send `Accept: text/markdown`.
- **MCP:** (a) **WebMCP** (since v4.0.518; more tools through v4.0.544): Studio exposes tools to inspect and
  steer it: list/select compositions, get canvas HTML and outlines, seek/play, select/duplicate sequences,
  render jobs, **transcribe**, **remove background**, install packages, read the error overlay, audio levels.
  Page: "only ChatGPT Codex supports WebMCP" among major harnesses, so Claude Code cannot use it yet.
  (b) "Skills over MCP" loads the skills from an MCP server.
- **Patterns for LLM-driven composition:** the agents page itself only shows a prompt. In practice (and as
  AIEV does) the robust pattern is: the LLM writes a JSON props/manifest, a fixed composition renders it, props
  are zod-validated. Since **v4.0.544 props are validated against the composition `schema` at render time**,
  which makes that pattern enforceable. This is what `build-edit.mjs` + `edit-<version>.json` already is.
- **Lambda vs local:** Lambda (`renderMediaOnLambda`, new `renderMediaOnLambdaAndStream`, `chunks`, Terraform
  deploy) needs an AWS account and uploads every asset; for one creator with 4K POV footage, local render is
  cheaper and keeps footage private. Not recommended.
- **Licence (page, quoted):** the Free License is for "individuals and companies of up to 3 people". Anyone
  else needs a Company License: **Remotion for Creators $25 per month per seat**, or **Automators $0.01 per
  render, in increments of 1000 ($10), minimum $100/month**; Enterprise from $500/month. Since v4.0.548 still
  renders are included under the Company License. **Rule for Tal:** free while the company (Tal + Social
  Accords staff, counting everyone in the company, not only editors) is 3 people or fewer. If it grows past 3,
  a fully automated "drop footage, get video" service is an *Automator* use case (min $100/month), or one
  Creator seat if only Tal triggers renders by hand. Unverified: whether contractors count.
- **Versions:** npm latest **4.0.549 (2026-12-07)**; we run 4.0.520. Worth having: motion blur on transitions
  (4.0.545), effects `magnify()/lightning()`, Studio OpenTimelineIO import/export and audio meters, props schema
  validation, `<Video pauseWhenBuffering>`. **Breaking-ish:** CLI rejects removed `--quality`, implicit `--no-*`
  negation removed (4.0.548-549), unknown flags warn now and will be rejected in 5.0; Player audio keep-alive
  flag replaced by `audioContextMode`; codemods synchronous; premount controls removed from default schemas.
  Releases 4.0.521-4.0.541 were not readable (page truncated): read them before upgrading. Remotion 5.0 is
  referenced but not released. Recommendation: upgrade to the latest 4.0.x on a branch, grep our scripts for
  `--quality` / `--no-` flags, re-render one known edit and compare with `selfreview.mjs`.

## 4. AIEV v1 (github.com/notivn/AIEV): security and code review only

Clone: `C:/Users/taldo/claude-review/AIEV`, commit `e40fe03` (2026-10-09). Never installed or run.

**Activity (GitHub API, anonymous):** created 2026-07-30, 167 stars, 91 forks, 11 open issues, 3 contributors
(giapducthang 123 commits, `claude` 8, one other 1). Last main commit 2026-10-09 (release v1.1.8). Effectively
**superseded by AIEVv2** (created 2026-10-26).

**Architecture.**
- `apps/web`: Next.js 16 dashboard, port 6868, **binds 0.0.0.0** (LAN, for phone uploads by QR).
- `apps/server`: Express 5 on 6869 (`app.listen` without host = all interfaces), SQLite (better-sqlite3),
  render queue with concurrency 1-4, SSE progress, Claude Agent SDK 0.3.295.
- `engines/remotion`: one data-driven `Assemble` composition reading a manifest (scenes, captions, highlights,
  SFX, music, transitions, watermark), plus `Poster`/`Thumbnail` stills.
- **Split:** HyperFrames builds *scenes* (HTML + GSAP: kinetic type, karaoke captions, motion graphics,
  shaders), each rendered to MP4; **Remotion assembles** scenes + footage + audio + SFX + transitions into the
  final, with an automatic logo watermark. "Claude is the director" via CLI and files; the web UI only shows and
  manages.
- **How Claude directs:** `agent.ts` calls `query()` with `cwd = repo`, `permissionMode: "acceptEdits"`,
  `allowedTools: Read, Write, Edit, Glob, Grep, Bash, TodoWrite, Skill`, `settingSources: ["project","user"]`,
  the `claude_code` system-prompt preset, and prepends `CLAUDE.md` to the first message. Up to 3 auto-resumes
  without progress, 10 s apart. Brief "switches" are enforced server-side (an endpoint returns 409 when its
  switch is off) because "a long SKILL.md still wins over the prompt": the same lesson we keep relearning.
- 17 skills in `.claude/skills` (hyperframes, gsap, remotion-assemble, video-pipeline, auto-cut, color-grading,
  key-layout, background-music, ...), editable from the UI.
- Languages: TypeScript, Python (faster-whisper large-v3, VieNeu TTS worker), PowerShell/bash launchers.

**Dependencies.** Root: `hyperframes ^0.7.81` (lock 0.7.111), Remotion 4.0.500. 739 lock entries. Packages with
install scripts: `@google/genai`, `esbuild` (x3), `fsevents`, `onnxruntime-node`, `protobufjs`. No root
postinstall. Nothing obviously abandoned; versions are mainstream and recent.

**Network hosts in code:** generativelanguage.googleapis.com (Gemini images, vision), api.anthropic.com,
api.openai.com, api.soniox.com, simple-icons.org, wikidata.org, commons.wikimedia.org, Google Fonts,
cdn.jsdelivr.net, Cloudflare tunnel (trycloudflare.com or a configured domain), github.com (self-update).
**No telemetry found** in AIEV's own code; HyperFrames underneath has PostHog telemetry (opt out by env).

**Credentials.** `.env` plaintext (Gemini, OpenAI, Soniox, optional Anthropic key or Claude Code OAuth token);
`AIEV_API_TOKEN` auto-generated. `.claude/settings.json` denies reading `.env`, `~/.claude/**`, `~/.ssh/**`.

**Security findings (v1):**
1. **Bare `Bash` in `allowedTools` + `acceptEdits`**: every shell command is auto-approved, so the
   `settings.json` allowlist does not bound Bash at all. Transcripts, article URLs and file names are fed to the
   agent, so prompt injection to `curl ... -d @.env` is plausible. (v2 adds a PreToolUse policy hook for this.)
2. **`settingSources: ["project","user"]`**: on Tal's machine it would load his entire `~/.claude` (all skills,
   hooks, the user CLAUDE.md), colliding with the tal-video-editor routing.
3. **Loopback trust**: any local process gets the API token from `/api/health`; documented as by design.
4. **LAN exposure** of both ports; optional public Cloudflare tunnel with **no login** (README warns).
5. **Self-update from the dashboard**: `git fetch --tags` + `merge --ff-only` + `npm install` spawned detached:
   remote code execution by design whenever the maintainer tags a release.
6. `doctor.mjs --fix` installs FFmpeg, Chrome, cloudflared through winget and Claude Code with `npm -g`.
7. **Bundled SFX: 86 files, "licensing unknown - not for commercial video"** (README). Brand logos are
   trademarks.

**Windows:** first-class (start.bat/.ps1, path.join rule, NVENC detection via nvidia-smi). Vietnamese-first UI,
skills and caption fixes.

**Verdict v1: skip** (superseded by v2, and the agent is unbounded). Borrow ideas only; see the v2 file for the
full adopt/borrow decision.

**Mapping onto our parts (applies to v2 as well):**
| AIEV piece | Ours | Take? |
|---|---|---|
| Next.js dashboard + SSE | Tal Studio (`system/studio/server.mjs`, 357 lines, no deps) | Borrow SSE progress + per-project page; keep ours dependency-free |
| SQLite render queue, concurrency, same-project lock | coordinator's 2 queue lanes (memory "One render queue") | Borrow: persistent job table + "two jobs of one project never together" |
| `agent.ts` (Agent SDK query + auto-resume) | Claude Code sessions by hand | Borrow the pattern for a headless worker |
| Server-enforced brief switches | CLAUDE.md rules | Borrow: enforce in scripts, not prompts |
| HyperFrames scenes -> MP4 | `ai-story-kit/engine.py` | Already have; add registry blocks |
| Remotion `Assemble` from manifest | `build-edit.mjs` + `edit-<v>.json` | Already have (ours is richer: speech-boundary trims, colour range fix) |
| QC (safe area, LUFS, black frames) | `selfreview.mjs`, `qa-check.py`, whisperx-align | Ours is stronger |
| Phone upload via QR/tunnel | Frame.io as the inbox | Skip (Frame.io already is the inbox) |
| Auto-logo watermark | `stamp-logo.py` | Already have |

## 5. Footage understanding

**Local, measured on this machine (`pip show`):** faster-whisper 1.2.1, whisperx 3.8.6, pyannote-audio 4.0.7,
ctranslate2 4.8.2, torch 2.8.0 **CPU build** (`torch.cuda.is_available()` = False), scenedetect 0.7.1,
transformers 4.57.6, onnxruntime 1.30.0 (CPU). CTranslate2 sees 1 CUDA device (float16 / int8_float16
supported); `cudnn64_9.dll` ships inside ctranslate2 but **no `cublas64_12.dll` was found** (no CUDA toolkit
folder, not on PATH; my search was partial), so faster-whisper on the GPU will probably fail to load until the
cuBLAS 12 DLLs are added (an install: not done). No Ollama / llama.cpp. HF token: present (yes/no only).
Details in the companion file, section 4.

| Need | Local option | Fits 4 GB? | Notes |
|---|---|---|---|
| Transcript + word times | WhisperX (have), faster-whisper (have), HyperFrames `transcribe` / parakeet | CPU today | whisperx-align.py is already the timing authority |
| Who speaks | pyannote community-1 via WhisperX (have, token present) | CPU (torch is CPU) | slow but fine on clip-length audio |
| Shot cuts | PySceneDetect 0.7.1 (have) | CPU | content detector on proxies |
| Shot tagging / search | CLIP (have, Node), SigLIP 2 via transformers | CPU OK at 384 px | z-scores per tag (CLAUDE.md §7); a hint, not truth |
| Captioning a frame / "what is happening" | Florence-2 base/large (0.23/0.77 B), SmolVLM2 (256M-2.2B, video-capable), Moondream 2, Qwen2.5/Qwen3-VL 2-3B in 4-bit | yes in 4-bit (approx. 2-3.5 GB; **unverified here**) | needs a CUDA torch or llama.cpp/Ollama install first; quality on blurry 3:4 POV is unproven |
| Faces / framing | MediaPipe (in Ghost Editor/claude-shorts venvs) | CPU | already used for reframe |

**Paid / cloud (not called):**
- **Gemini native video** (https://aistudio.google.com/docs/video-understanding): 1 fps default (custom
  `fps` 0-24), low media resolution 66 tokens/frame (~100 tokens/s with audio at 32 tokens/s), high 258
  tokens/frame; up to 3 h per request at low res on 1M-context models; Files API max file 2 GB free / 20 GB
  paid. Cost about **$0.001-0.004 per minute of footage** on Flash-Lite / Flash (worked out in the companion
  file). Adds: scene descriptions, "find the moment where...", reaction/emotion cues, OCR of signs, which are
  exactly where CLIP is weak.
- **Twelve Labs** (https://www.twelvelabs.io/pricing): Free 3 GB storage, Plus $29/month 50 GB, Pro $99/month
  200 GB; per-minute index/Pegasus/Marengo rates are on a separate list-price page (unverified). Adds a hosted
  semantic video index and search. Overlaps our `library.db`.
- **OpenAI**: transcription `gpt-4o-transcribe` / `-diarize` ~$0.006/min, `gpt-4o-mini-transcribe` ~$0.003/min
  (page). Vision via GPT-5.x on extracted stills.

**Privacy.** Tal's footage is strangers' faces and voices. Any cloud model means a third party processes it.
Gemini **free tier data is used to improve Google products; paid tier is not** (pricing page): never send
footage on a free key. Note that the pipeline already sends audio to Groq (`frameio-transcribe.mjs`, Groq turbo)
and footage lives on Frame.io, so the line has already moved; decide it explicitly with Tal, per provider.
Send 360p, audio-stripped proxies, never 4K originals.

## 6. Sound effects and music (licensed, offline or free)

**Already on disk:**
- `A:/CLAUDE WORK/reels/shorts/music/drive-sound-design/`: 183 music tracks (986 MiB) from the shared "Sound
  Design" Drive folder; Tal OK'd use 2026-11-10; licence not established (memory note). **No SFX** in it: the
  7.7 GB SFX zip is gone from Drive.
- `A:/tools/repos/ghost-editor/library/sfx` (79 files, mostly `cc0-*`, with `manifest.json`) and `.../music`
  (24 tracks): restored with `--licensed-only` (Mixkit + CC0), per REPOS.md. **This is the best ready
  licensed SFX set on the machine.**
- "Most Viral 100 Songs" Drive folder (95 tracks): commercial songs; usable only through Instagram's own audio
  library at posting time, not burned into a file (Content ID / mute risk).
- ElevenLabs-generated SFX (current practice).
- Not usable commercially: AIEV's 86 bundled SFX (licence unknown, per its own README).

**Free and properly licensed sources to add (download one at a time, record source + licence per file):**
- **Sonniss GDC bundles** (https://sonniss.com/gdc-bundle-license/): royalty-free, commercial, no attribution,
  sync to video allowed; no redistribution as a library; **forbids training AI on them**. Tens of GB: pull
  selected folders to A:, not the laptop.
- **Mixkit** SFX and music (https://mixkit.co/license/): free licence per item type; the fetched page did not
  include the terms, verify before relying on it.
- **Kenney** audio packs (CC0), **Freesound** filtered to CC0 only (CC-BY needs credit), **Pixabay** sound
  effects/music (Pixabay Content License; check Content ID notes per track). Unverified in this pass.
- **Openverse** (what the `media-use` skill uses for `--type sfx` with no account).
- Avoid: BBC Sound Effects (RemArc licence is non-commercial), YouTube Audio Library outside YouTube.

---

## Recommended architecture

**Foundation: a Claude Code headless worker on our own stack, driven from Tal Studio.** Not Cowork, not
HyperFrames Studio, not AIEV.

- Tal Studio (already his "one place") gets an **Inbox**: drop footage or a Frame.io link + one line of
  instructions -> a job row in a persistent queue (SQLite via `node:sqlite`, which is already used).
- A worker takes the job and runs `claude -p` (bare mode with an API key, or the logged-in CLI) in the repo
  with `--output-format stream-json`, `--max-budget-usd`, a tool allowlist and a **PreToolUse policy hook**
  (AIEVv2's `agentPolicy.ts` is a good model). The prompt is "load tal-video-editor and do this job";
  CLAUDE.md, LESSONS, formats and the 76 toolbox skills apply unchanged. Progress streams back to the Studio
  page; `total_cost_usd` is logged per job.
- Why not the Agent SDK directly: same engine, but `claude -p` keeps the CLI's skills, subagents (with
  per-agent `model:`), hooks and memory with zero glue; move to the TypeScript SDK only if the Studio needs
  tool-approval callbacks. Why not Cowork/HyperFrames Studio: hosted, cannot see our pipeline, LESSONS or
  Frame.io gate. Why not a new custom UI: Tal Studio exists and Tal already uses it.
- WhatsApp-style "Tab" experience: the Studio inbox first; a messaging bridge later, only through an official
  API and with Tal's go-ahead (it sends messages on his behalf).

**Split of responsibilities:**
- **Remotion / build-edit.mjs = the timeline and the footage**: cuts on speech boundaries, POV reframing, colour
  range, captions over real faces, audio (denoise, ducking, SFX placement), final encode, logo. Deterministic,
  driven by `edit-<version>.json`, gated by `selfreview.mjs`.
- **HyperFrames = designed inserts**: explainer cards, maps, charts, kinetic titles, shader transitions,
  AI-story scenes (`ai-story-kit`). Rendered as standalone clips (MOV ProRes 4444 with alpha for overlays, MP4
  for full-screen inserts) and placed by `build-edit.mjs` as layers. Use the registry (`hyperframes add`)
  instead of hand-writing every block.
- Claude (Opus) directs: picks moments, order, and which inserts; cheaper models do the bulk reading (companion
  file, section 3).

**Five highest-impact components to build first:**
1. **Job inbox + persistent queue in Tal Studio** (footage/Frame.io link + instruction -> job -> preview link
   back), with per-job cost and log. Reuses `queue.json` semantics, adds SQLite and SSE.
2. **Headless worker** (`claude -p` + policy hook + budget cap + resume), one job at a time on the existing
   render lanes, respecting "nothing kept local" and the disk check.
3. **HyperFrames insert bridge**: `edit.json` gets an `inserts[]` track (`{block, props, at, dur, layer}`); a
   script scaffolds from the registry, runs `hyperframes check`, renders MOV/alpha with telemetry off and a
   pinned version, and `build-edit.mjs` composites it. This is the "motion graphics / explainers" gap.
4. **Sound layer**: a local SFX catalogue (Ghost Editor CC0/Mixkit set + selected Sonniss) with tags and
   licence per file, auto placement on cuts/inserts (whoosh on transition, hit on title) using
   `hyperframes beats`/`audio` for timing, music ducking already in build-edit.
5. **Footage index v2**: PySceneDetect shots + WhisperX words/speakers (local) + SigLIP tags, with an optional
   Gemini Flash-Lite pass on 360p audio-less proxies (paid key only, Tal's decision) for scene descriptions,
   cached in `library.db` so it never runs twice.
