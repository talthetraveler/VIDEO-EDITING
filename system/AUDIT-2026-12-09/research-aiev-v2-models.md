# Research: AIEVv2, the foundation decision, multi-model routing, faster-whisper vs WhisperX

Date: 2026-12-09. Scope extension from Tal (via coordinator). Code review only: AIEVv2 was cloned with
`git clone --depth 1` into `C:/Users/taldo/claude-review/AIEVv2` (commit `b11efbd`, 2026-10-31) and never
installed or run. No paid API was called. No secret values were read or printed.
Companion: `system/AUDIT-2026-12-09/research-hyperframes-remotion-aiev.md` (HyperFrames, Remotion, AIEV v1,
SFX, the recommended architecture).

---

## 1. AIEVv2 (github.com/notivn/AIEVv2)

**Activity** (GitHub REST API, anonymous): created 2026-10-26; releases v2.0.0 (2026-10-28), v2.0.1,
v2.0.2 (2026-10-31). **14 commits on main**, contributors: giapducthang (11) + dependabot (3): one maintainer.
Last main commit 2026-10-31; `pushed_at` 2026-12-09 (branch/PR activity, not main). 150 stars, 69 forks,
6 open issues. Licence: MIT at the root, **but it vendors AGPL-3.0 code** (see gateways).

**Architecture** (same three tiers as v1):
- Dashboard: Next.js 16 on 6868 (binds 0.0.0.0), now with a **timeline editor**: preview with
  `@remotion/player` 4.0.538 (the real composition, no render), reorder/trim/split scenes, edit karaoke words,
  subtitles, highlight cards, SFX, music; track locks; version history; **export FCP7 XML (xmeml v5) for
  Premiere / DaVinci** (`timeline.ts`, 1,619 lines); a side chat that hands instructions to the agent
  (`POST /api/projects/:id/editor/handoff`).
- Job model: Express backend (6869), SQLite job table, render queue (1-4 concurrent, never two jobs of the same
  project), SSE progress, jobs: sceneRender, assemble, autoCut, autoTrim, imageGen, textToVideo, translateVideo.
  New `brief.finishMode: "draft"|"final"` (default draft: the agent stops at a draft for review).
- How Claude directs: Agent SDK `query()` (`@anthropic-ai/claude-agent-sdk ^0.3.304`), `cwd = repo`,
  `permissionMode: acceptEdits`, allowedTools incl. bare `Bash`, `settingSources: ["project","user"]`,
  **`disallowedTools: WebFetch, WebSearch`**, and a **PreToolUse hook** (`agentPolicy.ts`, 434 lines) that
  blocks network tools (wget, ssh, nc, Invoke-WebRequest, certutil, bitsadmin...), package managers (pip, uv,
  winget, choco, yarn, pnpm...), `setx/reg/schtasks`, limits `npm` to run/test/ls and `npx` to
  hyperframes/remotion/tsc/tsx, allows only two URL prefixes (HyperFrames raw GitHub, Google Fonts metadata),
  blocks loopback APIs that change keys/tunnel/update, and refuses edits to `.claude/settings*`, `.mcp.json`,
  `.git/hooks`. Secrets are stripped from the agent's environment (`agentEnv()` + 
  `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1`). The file itself says it is text filtering, "not an OS sandbox".
- HyperFrames/Remotion split: unchanged from v1. HyperFrames (now `^0.8.197`) renders each scene (kinetic type,
  karaoke captions, motion graphics) to MP4; Remotion `Assemble` (4.0.538, pinned exactly) lays scenes +
  footage + `layers[]` + colour adjust + audio + SFX + transitions, and stamps the style logo.

**How it calls each provider:**
| Provider | Used for | How |
|---|---|---|
| Anthropic | the director agent, chat, AI skill generation | Agent SDK, using the **Claude Code login (subscription OAuth)** or `ANTHROPIC_API_KEY` / `CLAUDE_CODE_OAUTH_TOKEN` |
| Google Gemini (API key) | image generation, vision for reframing, STT, translation, TTS | REST `generativelanguage.googleapis.com/v1/models/<m>:generateContent` |
| Gemini **web account** | image generation | `gemini-webapi` (AGPL) worker with browser cookies + auto-refresh |
| ChatGPT **web account** | image generation | vendored `chatgpt2api` (AGPL) on 127.0.0.1:6871 |
| OpenAI API | optional text/image provider | api.openai.com |
| Soniox | STT with diarization | api.soniox.com |
| Local | faster-whisper STT, VieNeu TTS (voice cloning) | Python subprocess / long-lived worker |

**Gemini integration: not video understanding.** It never uploads video. It uses Gemini for (1) images
(backgrounds/illustrations, text never drawn by the model), (2) **vision on single 640 px JPEG frames** to find
the subject for 16:9 -> 9:16 reframing (`reframe.ts` `detectSubject`, sampled over a range), (3) STT with
`gemini-2.5-flash` on 16 kHz mono audio chunks with optional speaker labels (**no word timestamps**: the code
logs this), (4) translation and TTS.

**faster-whisper GPU:** hard-coded `WhisperModel("large-v3", device="cuda", compute_type="float16")`, falling
back to CPU `int8` when CUDA fails (the code notes a real case where the CUDA model loaded and then died at
transcription). VRAM: faster-whisper's own benchmark gives **large-v2 fp16 4,525 MB, int8 2,926 MB**
(https://github.com/SYSTRAN/faster-whisper; large-v3 has the same size). **It does not fit a 4 GB RTX 3050 Ti in
float16**; it would fit as `int8` / `int8_float16`, which this code does not offer on CUDA. On this laptop it
would also lack `cublas64_12.dll` (section 4), so it would fall to CPU large-v3 int8: slow (roughly real time or
slower). No diarization locally.

**Caching and resume:** Agent SDK session resume (`sdkSessionId`), auto-resume after interruption with a
progress check and a cap, longer for `goal='final'`; job state in SQLite; per-project `meta.json`,
`transcript.json`, `props.resolved.json`. No content-hash cache of expensive analysis (our `library.db` and
`align-cache.py` are stronger here).

**Security review:**
- Better than v1: `.npmrc` `strict-allow-scripts=true` with a pinned `allowScripts` list (esbuild x3,
  better-sqlite3 only; lock has 659 packages, install scripts only esbuild/fsevents), Node engines pinned,
  Remotion pinned, dependabot, the agent policy hook, secrets scrubbed from the agent env, web tools disallowed.
- Still: loopback trust (token from `/api/health`), LAN binding, optional public tunnel without login,
  dashboard self-update (git fetch tags + ff-merge + npm install), `doctor --fix` installs via winget/pip.
- **`settingSources` includes `user`**: on this laptop it would pull in Tal's whole `~/.claude`.
- **Red flag 1, ChatGPT gateway** (`gateways/chatgpt`, chatgpt2api 3.2.3, AGPL): drives ChatGPT consumer
  accounts as an API using `curl_cffi` browser impersonation, a **Cloudflare Turnstile solver**
  (`utils/turnstile.py`) and proof-of-work tokens (`utils/pow.py`), with account import and proxy management,
  plus outbound hosts chatgpt.com, auth.openai.com, canvas.best, glidea.github.io and a GitHub update check.
  That is bot-detection circumvention against OpenAI's terms; it can get accounts banned. **Never enable.**
- **Red flag 2, Gemini web gateway**: `gemini-webapi` with browser cookies: unofficial, against Google's terms.
- **Red flag 3, `gateways/gemini-watermark-remover`**: removes Gemini's visible watermark from generated
  images. Not something Tal's channel should do.
- These gateways are optional (off unless installed from the Settings page), but they ship in the repo.
- Telemetry: none found in AIEV's own code; HyperFrames' PostHog telemetry applies (`HYPERFRAMES_NO_TELEMETRY=1`).
- Keys: plaintext `.env`, edited from the Connections page.

**Windows:** first-class (start.bat/.ps1, PowerShell-aware policy, NVENC detection). Vietnamese-first.

**What changed v1 -> v2:** timeline editor + Remotion Player preview + XML export; draft/final finish modes and
editor handoff; `layers[]` and colour adjust; 50 edit styles (was 20); Text-to-video, Auto cut, Translate video
(subtitles and/or dub); STT provider choice (local / Gemini / Soniox, the latter two with diarization); the
agent policy hook and env scrubbing; npm install-script allowlist; dependabot; the ChatGPT/Gemini web gateways
and the watermark remover; bundled SFX files removed (only `library.json` remains); HyperFrames 0.7 -> 0.8,
Remotion 4.0.500 -> 4.0.538; in-app Guide panel.

## 2. The decision: adopt, borrow, or hybrid

Scores 1 (bad) to 5 (good) for each criterion, for Tal's system as it is today: 139 reference folders
(127 MEASURED in the catalogue), 50 format files counted in `formats/` (coordinator said 51), 76 toolbox skills,
LESSONS.md (340 headings), Frame.io delivery + `selfreview.mjs` / `qa-check.py` / WhisperX gate.

| Criterion | (a) Adopt AIEVv2, port ours in | (b) Borrow its architecture, build on ours | (c) Hybrid (run AIEVv2 beside ours for some jobs) |
|---|---|---|---|
| 139 references / 50 formats | 2: its brief model (brand kit + "edit style" + one skill) has no slot for per-format rules; everything gets rewritten as its skills | 5: unchanged | 3: references stay ours, but two systems interpret them |
| 76 toolbox skills | 2: `settingSources user` would load them all into its agent, colliding with its 17 skills | 5 | 2: collision risk on every AIEV job |
| LESSONS.md (speech-boundary cuts, colour range, captions, HDR) | 1: its cutter and captions would relearn our 49+ defects; its Remotion output path has not been tested against the full-range trap | 5 | 2 |
| Frame.io delivery + QA gate | 2: writes to `outputs/`; its QC is safe-area/LUFS/black frames, no WhisperX caption gate | 5 | 3: would need a bridge |
| Windows | 4 | 4 | 3 (two stacks, two Node trees, more disk) |
| Maintenance risk | 1: one maintainer, 14 commits, Vietnamese-first, self-updating, AGPL gateways and ToS-breaking code in-tree | 4: we own it; risk is our own time | 2: both costs |
| Gains (editor, XML export, queue UI) | 5 | 4 (we port the ideas, not the code) | 5 |
| **Total (of 35)** | **17** | **32** | **20** |

**Recommendation: (b), borrow the architecture, build on our stack.** Concretely, take these ideas (MIT code,
read and rewrite, do not vendor the gateways):
1. Agent-as-director with a **PreToolUse policy hook** + secret-stripped env + disallowed web tools
   (`agentPolicy.ts` is the best single file in the repo).
2. **Persistent job queue** in SQLite with "never two jobs of one project at once", SSE progress, auto-resume
   with a no-progress cap.
3. **Server-enforced switches** (an endpoint refuses when the brief says off) instead of prompt-only rules.
4. **Draft-first finishMode + editor handoff** (matches our review-gated workflow).
5. **Remotion Player preview of the edit JSON** in Tal Studio, so a caption/title change is seen before a
   render, and **FCP7 XML export** of an edit for Premiere/Resolve.
6. Remotion `layers[]` with a validated geometry model, for HyperFrames inserts.
Do not take: its cutter, captions, STT, image gateways, watermark remover, self-update, LAN/tunnel exposure.

## 3. Multi-model routing

Prices are from the official pages fetched today (per 1M tokens unless noted). The fetch model summarised the
pages; re-check before budgeting.

**Claude** (https://platform.claude.com/docs/en/about-claude/pricing): Opus 5.5 $4 in / $20 out; Sonnet 5.5 $2 /
$10; Haiku 5.5 $0.10 / $0.50 (prompts up to 100k; $0.50 / $2.50 above); Haiku 4.5 $1 / $5; Fable 5.2 $8 / $40.
Cache hits 0.05x on Opus/Sonnet 5.5; Batch API -50%. Claude 4.7+ tokenizer makes ~30% more tokens.
**Gemini** (https://aistudio.google.com/docs/pricing): `gemini-2.5-flash-lite` $0.10 text/image/video, $0.30
audio, $0.40 out; `gemini-3.1-flash-lite` $0.25 / $0.50 audio / $1.50 out; `gemini-3.5-flash-lite` $0.30 /
$2.50 out; `gemini-3-flash-preview` $0.50 / $1.00 audio / $3.00 out; `gemini-3.6/3.8-flash` $0.75 / $3.75 out
through 2026-12-31, doubling 2027-01-01; `gemini-3.1-pro-preview` $2 / $12 (<=200k). **Gemini 2.5 Flash and 2.5
Pro prices were not on the fetched page (unverified, possibly retired).** Free tier: data used to improve
products; paid: not.
**OpenAI** (https://developers.openai.com/api/docs/pricing): whisper ~$0.006/min, `gpt-4o-transcribe`
~$0.006/min ($2.50 / $10 per 1M), `gpt-4o-mini-transcribe` ~$0.003/min, `gpt-4o-transcribe-diarize` ~$0.006/min;
vision: gpt-5.4-mini $0.75 / $4.50, gpt-5-mini $0.25 / $2.00, gpt-4.1-mini $0.40 / $1.60.

**Gemini video understanding** (https://aistudio.google.com/docs/video-understanding): 1 fps default (set
`fps` 0-24); low media resolution 66 tokens/frame, high 258; audio 32 tokens/s; up to 3 h per request at low
res (1 h at high) on 1M-context models; Files API max file **2 GB free / 20 GB paid**; inline under ~20 MB;
mp4/mov/webm etc.; YouTube URLs (public only) free in preview. File retention (48 h in my memory) was **not on
the fetched page: unverified**.
Cost per minute of footage at low res, 1 fps, input only (video 3,960 + audio 1,920 tokens/min):
- 2.5 Flash-Lite: ~$0.0010/min (~$0.06/h)
- 3.1 Flash-Lite: ~$0.0020/min (~$0.12/h)
- 3 Flash preview: ~$0.0039/min (~$0.23/h)
- Strip the audio (we already have transcripts): roughly halves it. Output tokens extra (e.g. 1k tokens/min on
  3.1 Flash-Lite = +$0.0015/min).
A 400-clip shoot (~4-5 h) is about $0.50-1.50 on Flash-Lite. **Proxies are enough**: at low media resolution
every frame becomes 66 tokens whatever the source size, so a 360p (or 480p for faces/signs), 1 fps, audio-less
proxy loses nothing and uploads in seconds. Use high resolution only for reading text.

**Who does what:**
| Task | Model | Why |
|---|---|---|
| Story, moment choice, order, hook, final caption English | Opus 5.5 (main session) | the judgment Tal pays for; LESSONS shows cheap models fail here |
| Reading 300+ transcripts, tagging moments, first-pass shortlists | Haiku 5.5 subagent ($0.10/$0.50) | bulk reading; Opus re-checks the shortlist |
| Caption QA, spec edits, scripts/pipeline code | Sonnet 5.5 | good enough, half Opus |
| Visual tagging of shots ("who is on screen, what happens") | local SigLIP + PySceneDetect first; Gemini Flash-Lite on proxies when CLIP fails | CLIP is a hint (CLAUDE.md §7); Gemini adds real descriptions for pennies |
| Frame QA of renders (stills) | Claude reading stills (already the gate) | keep |
| Transcription | local WhisperX/faster-whisper; Groq turbo (already used) | free/cheap; gpt-4o-transcribe only as a second opinion on Hebrew/Arabic |
| Word timing authority | local WhisperX forced alignment | no paid model gives word times this accurate (Gemini gives none) |
| Diarization | local pyannote community-1 (token present) | free; gpt-4o-transcribe-diarize if CPU too slow |
| Translation of captions | Claude | context-aware; whisper translate is English-only and weak on turbo |
| Images for missing shots | OpenArt / local SD (existing rules) | unchanged |

**Delegating inside Claude Code** (https://code.claude.com/docs/en/sub-agents , /headless):
- Subagent frontmatter `model: haiku | sonnet | opus | fable | <full id> | inherit`, plus `effort`, `tools`,
  `maxTurns`, `permissionMode`, `skills`. Precedence: per-call model > frontmatter > `CLAUDE_CODE_SUBAGENT_MODEL`
  > parent. Our `.claude/agents/*.md` (transcriber, moment-finder, caption-qc, quality-control) can each pin a
  model today.
- Headless: `claude -p "<task>" --model haiku --output-format json` returns `total_cost_usd` and a per-model
  breakdown (client-side estimate); `--max-budget-usd` caps a run; `--bare` skips hooks/skills (needs an API key).
- Measure: log `total_cost_usd` per job in the Studio queue; subagent transcripts are at
  `~/.claude/projects/<project>/<session>/subagents/agent-*.jsonl`; `/tasks` shows each subagent's model.
  Unverified: whether a subscription login may drive a third-party Agent SDK app (AIEV does this); safest is
  the CLI itself or an API key.

## 4. faster-whisper vs WhisperX on this machine

Measured with `pip show` and `python -c` (nothing installed):
| Package | Version |
|---|---|
| faster-whisper | 1.2.1 |
| whisperx | 3.8.6 |
| pyannote-audio | 4.0.7 |
| ctranslate2 | 4.8.2 |
| torch | 2.8.0, **CPU build: `torch.cuda.is_available()` = False** |
GPU: RTX 3050 Ti Laptop, 4,096 MiB, driver 596.71. CTranslate2 sees 1 CUDA device (float16, int8_float16
supported). `cudnn64_9.dll` is inside the ctranslate2 package; **`cublas64_12.dll` was not found** (no
`NVIDIA GPU Computing Toolkit\CUDA` folder; not on PATH; a wider search was stopped after 2 min). faster-whisper
documents that Windows GPU use needs cuBLAS 12 + cuDNN 9 DLLs on PATH (e.g. Purfview's archive). So today:
**everything runs on CPU**, as `whisperx-align.py` already assumes.
**Hugging Face token: yes** (a token file in the HF cache, and an HF-named entry in `system/.env`). Value not read.
pyannote's gated models also need their terms accepted on the HF account (not checked).

| | faster-whisper | WhisperX |
|---|---|---|
| Engine | CTranslate2 Whisper | faster-whisper inside + wav2vec2 forced alignment + pyannote |
| Word timestamps | from attention (DTW); drift on long audio, end times swallow silence (CLAUDE.md §7) | phoneme-level forced alignment: the timing authority here |
| Diarization | none | pyannote `speaker-diarization-community-1` (default in 3.8.6); CPU here |
| Hebrew alignment | n/a | built-in `imvladikon/wav2vec2-xls-r-300m-hebrew` |
| Arabic alignment | n/a | built-in `jonatasgrosman/wav2vec2-large-xlsr-53-arabic` |
| Translation | Whisper `task=translate`: to English only, weak on large-v3-turbo | same model; better: transcribe in source language, translate with Claude |
| GPU on 4 GB | large-v3 needs ~4.5 GB fp16: no; int8 / int8_float16 (~3 GB): yes, once cuBLAS DLLs exist; turbo smaller | ASR same; alignment + pyannote need CUDA torch (currently CPU) |
| Speed now | CPU int8 | CPU, plus alignment pass |

Multilingual quality (general knowledge, not measured here): large-v3 is solid on Hebrew and Modern Standard
Arabic; dialectal Arabic and code-switching (Hebrew/Arabic/English in one sentence, common in Tal's street
footage) are where it slips, and the alignment models are per language, so a mixed clip aligns only the
detected language well. Keep: transcribe with large-v3 (not turbo) for Hebrew/Arabic, align with WhisperX,
caption-qc reads every line as English.

**Recommendation:** keep WhisperX as the authority. If speed matters, the one cheap win is enabling GPU for
the faster-whisper ASR step (`int8_float16`, cuBLAS 12 DLLs added on A:) while alignment/diarization stay on
CPU; that needs Tal's OK because it is an install.
