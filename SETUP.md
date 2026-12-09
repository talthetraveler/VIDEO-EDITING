# SETUP.md - rebuild Tal's video-editing system on a fresh Windows PC

Written 2026-12-09 for a person or another AI. Every version, commit and path below was read from the working laptop that day.
**This file lists key NAMES and where to get them. It never contains a secret value, and neither does the repo.**

Fast path: run `SETUP EVERYTHING.cmd` (or `python system/setup/setup_everything.py`), fill `system/.env`, log in to the three
things in section 7, double-click `OPEN TAL STUDIO.cmd`. `python system/setup/setup_everything.py --check` reports the state of
everything in this file and installs nothing.

---

## 1. What this is

- Tal Dooreck Aloni (`@talthetraveler`) makes 9:16 street-conversation videos ("Israel beyond headlines"). This repo is the AI video editor that cuts them: one skill (`skills/tal-video-editor`), the scripts that cut, caption, render, check and upload (`system/`), and **Tal Studio**, a local web editor on http://localhost:4400.
- Pipeline: footage (Frame.io / iCloud / phone) -> transcribe (Groq) -> align words (WhisperX) -> cut (`autotrim.mjs`, `build-edit.mjs`) -> captions (`phrase-captions.py`) -> logo/outro -> QA gate (`qa-gate.mjs`) -> preview -> Tal approves -> Frame.io.
- Output: vertical 1080x1920, 30 fps constant, H.264 + AAC, limited range yuv420p.
- Operating manual an AI reads first: `CLAUDE.md`. Then `skills/tal-video-editor/SKILL.md`, `LESSONS.md`, `REPOS.md`.
- Everything is Windows-first (PowerShell, `winget`, junctions). Git Bash works for the shell snippets.

**Read this before cloning (a real trap):** about 110 scripts and `system/studio/server.mjs` hard-code the path
`C:/Users/taldo/Downloads/videos to edit`. Easiest: create that exact Windows user and folder. Otherwise clone anywhere and rewrite the
path once (PowerShell, from the clone; list first, then replace):

```powershell
Get-ChildItem system -Recurse -Include *.mjs,*.py,*.sh,*.cmd,*.json -File -ErrorAction SilentlyContinue |
  Select-String -SimpleMatch 'C:/Users/taldo/Downloads/videos to edit' -List | Select-Object -ExpandProperty Path    # review this list
# then, per file: (Get-Content $f -Raw).Replace('C:/Users/taldo/Downloads/videos to edit','<NEW PATH WITH FORWARD SLASHES>') | Set-Content $f -NoNewline
```

The `--check` report has a line "Repo is at the path the scripts expect" that tells you which case you are in. `A:/` paths (section 6) are
optional: without an A: drive the repo's own fallbacks under `system/vendor/` are used by the setup script.

### Folder map

```
FOOTAGE IN/      raw clips, one folder per shoot. READ-ONLY source. NOT in git. (junction to A: on Tal's laptop)
VIDEOS OUT/      finished cuts. NOT in git. (junction to A:)  Approved finals live on Frame.io, not here.
assets/          his reels, music, brand kit (logo, outro, fonts), references, analysis. NOT in git (heavy, personal).
skills/
  tal-video-editor/   THE one skill: SKILL.md, LESSONS.md, REPOS.md, formats/*.md, plans/
  toolbox/            ~76 helper skills and clones of other people's repos. Not loadable skills on purpose.
  brag, ig-*, copy-video-style, lemo-opuscar   the few extra loadable skills
system/
  scripts/        ~330 node/python/sh scripts: the pipeline (build-edit, autotrim, selfreview, qa-gate, finish, frameio-*)
  tools/          python tools (align, verify-captions, qa-check, audio-ai, gpu_paths, insv ...)
  studio/         Tal Studio v2: server.mjs, worker.mjs, jobstore.mjs, routing.json, settings.json, public/
  setup/          setup_everything.py, requirements-*.txt, pinned-repos.json   <- this guide's machinery
  projects/       one folder per video job; _frameio/ holds the Frame.io login (git-ignored files)
  bin/            yt-dlp.exe, deep-filter.exe, rclone/, realesrgan/  (downloaded by setup, not in git)
  vendor/         third-party clones (section 5)
  node_modules/   Remotion etc. (npm install)
  .venv-audio/    own Python env for the heavy audio AI (GPU torch)
  .env            YOUR keys (git-ignored). Template: .env.example
.claude/skills    a junction to skills/ (do not "repair" it)
```

---

## 2. Accounts and keys

Keys live in `system/.env` (copy `system/.env.example`, fill the values). Names below are exactly what the code reads.

| Service | Used for | Env name / where the login lives | How to get it | Cost | Needed? |
|---|---|---|---|---|---|
| **Groq** | Bulk transcription (whisper-large-v3-turbo) via `frameio-transcribe.mjs`, `transcribe-local.mjs`, `study-reference.mjs`; also the LLM behind a few helper tools | `GROQ_API_KEY` | console.groq.com/keys, sign up, create key | Free tier is enough; pay-as-you-go otherwise (about $0.04 per audio hour) | **Required** |
| **Hugging Face** | Speaker diarization (pyannote via `diarize.py`), gated models, WhisperX | `HF_TOKEN` (and `HUGGINGFACE_TOKEN`, same token under a second name) | huggingface.co/settings/tokens -> new "read" token. **Then, signed in with the same account, open each model page and press "Agree and access":** `pyannote/speaker-diarization-3.1`, `pyannote/segmentation-3.0`, `pyannote/speaker-diarization-community-1` | Free | **Required** for diarization |
| **ElevenLabs** | "TAL VOICE" voiceovers: `tal-voice.py`, `revoice.py`, `generate-voiceover.ts`. Voice id `3s5Mlp2AkrifV1ZooVYY` (not secret). Winning settings ("take E"): model v2, stability 0.22, style 0.6, speed 1.12, natural pauses | `ELEVENLABS_API_KEY` | elevenlabs.io -> profile -> API keys. The cloned voice must exist on THIS account: voice ids are per account, so on a new account re-clone Tal's voice (Instant Voice Clone) and replace the id in `system/tools/tal-voice.py` | **Paid** (voice cloning needs Starter or higher) | Required for voiceover reels |
| **Google Gemini** (AI Studio) | Reference analysis (`ref-analyze.py`), `review-video.py`, Ghost Editor B-roll + vision QA, Studio scene descriptions (not built yet) | `GEMINI_API_KEY` | aistudio.google.com/apikey. **Free tier requests may be used by Google to train models: use it for PUBLIC reference videos only, never Tal's private footage** | Free tier OK for public references; paid for private use | Optional |
| **Frame.io** (Adobe V4) | Footage source and the archive of APPROVED finals (`frameio-discover/transcribe/deliver`, Studio upload) | Login state in `system/projects/_frameio/`: `spa-config.json` (app id) + `token-state.json` (made by the login). Both git-ignored. No `.env` key | Adobe Developer Console -> new project -> add API **Frame.io API (V4)** -> credential type **OAuth Single-Page App**, redirect URI `https://localhost:8080/callback`. Put its Client ID in `spa-config.json` (shape: `credential_type`, `client_id`, `redirect_uri`). Then `node system/scripts/frameio-login-spa.mjs` (opens the browser; callback uses the self-signed cert in `_frameio/certs/`: regenerate with openssl if missing). **Never** use the Server-to-Server or Native-App credential types: S2S is not allowed for Frame.io V4 user files, and Native-App's custom URI scheme is refused by Chrome | Included with Tal's Frame.io plan | **Required** to fetch footage / upload finals |
| **Google Drive** (rclone) | Pulling shared Drive folders: music, SFX, B-roll (`rclone copyid`) | rclone remote named `gdrive` in `system/bin/rclone/rclone.conf` (git-ignored) | `system/bin/rclone/rclone.exe config` -> new remote, name `gdrive`, storage `drive`, scope read-only is enough, sign in in the browser. Drive's per-file download quota can return "Quota exceeded": wait 24 h | Free | Optional |
| **Metricool** | Scheduling trial reels / posts | A **Claude connector** on Tal's Claude account (Settings -> Connectors). No key exists on the machine. Studio queues requests in `system/studio/queue.json`; a Claude session with the connector executes them | Metricool account + connect it in claude.ai | Metricool plan | Optional (posting) |
| **Claude Code login** (Studio worker) | The Studio's background worker runs `claude.exe` to plan, build, QA and revise | `claude.exe` login, or `CLAUDE_CODE_OAUTH_TOKEN` in `.env` | Install the Claude desktop app (claude.ai/download). In PowerShell run `& "<path to claude.exe>" auth login` (can expire) **or** `... setup-token`, sign in, paste the printed long-lived token (about a year) into `.env` as `CLAUDE_CODE_OAUTH_TOKEN=`. The Studio banner shows the exact command. `ANTHROPIC_API_KEY` is the pay-per-use alternative | Claude subscription (or API usage) | **Required** for Studio auto modes |
| **Supabase** | Trial-reel intake database / hosted media for scheduling (`_sb-upload.mjs`, `_trials-prepare.mjs`, `metricool-intake.mjs`) | `SUPABASE_URL`, `SUPABASE_ANON_KEY` | supabase.com -> project -> Settings -> API (project URL + `anon` public key) | Free tier | Optional |
| **Agnes AI** | AI still shots (`agnes.py`, `ai-shot.py`). Its video model was unreliable | `AGNES_API_KEY` | Agnes AI account -> API key | Free key | Optional |
| **OpenAI** | Planned second-opinion transcription. `settings.json` has it `enabled:false` | `OPENAI_API_KEY` | platform.openai.com/api-keys | Pay per use | **Off**, leave empty |
| **Cloudflare** | Possible future public tunnel (`cloudflared` is installed, nothing depends on it) | Own login via `cloudflared tunnel login`; nothing in `.env` | cloudflare.com account | Free | Optional / future |
| **Tailscale** | Reach Tal Studio from the iPhone: `tailscale serve --bg 4400`, then open the `https://<laptop>.ts.net/?t=<token>` link once (the token is created by Studio) | Own login in the Tailscale app on laptop and phone | tailscale.com download, sign in on both | Free personal | Optional (phone) |
| **OpenArt** | AI stills/videos through Claude's OpenArt connector (Gemini Flash image model) | A Claude connector, not a key | claude.ai Connectors | Credits | Optional, only when Tal says go |

Other connectors on Tal's Claude account (Notion, Gmail, Calendar, Drive, Supermetrics, Vercel, Figma, Linear, HyperFrames cloud) follow the account, not the PC; nothing here depends on them.
Local MCP servers are in `.mcp.json` (mimic, obsidian-vault, audacity). Audacity itself is **not** installed, so that server does nothing.

---

## 3. Programs

Install order matters little; the setup script tests each and installs what it can. "Verify" is the exact command to confirm.

| Program | Version on Tal's laptop | Install | Verify |
|---|---|---|---|
| Node.js | 24.19.0 | `winget install OpenJS.NodeJS` (Node 20+ works) | `node -v` |
| Python | 3.12.10 | `winget install Python.Python.3.12` (tick "Add to PATH"); never use the Microsoft-Store `python3` alias | `python --version` |
| ffmpeg + ffprobe | 9.0.1 (Gyan full build) | `winget install -e --id Gyan.FFmpeg` and reopen the terminal. The full build is required (drawtext, filters); Remotion's bundled one is minimal. ffmpeg 9 removed `-vsync`: use `-fps_mode` | `ffmpeg -hide_banner -filters` contains `drawtext` |
| Git + Git LFS | 2.53.0 | `winget install Git.Git` | `git --version`, `git lfs version` |
| GitHub CLI | 2.98.0 | `winget install GitHub.cli`, then `gh auth login` | `gh --version` |
| Claude desktop app (gives `claude.exe`) | current | claude.ai/download, sign in | `& "$env:LOCALAPPDATA\Claude-Data\...\claude.exe" auth status --json` (the Studio finds it) |
| yt-dlp | 2026.11.23 standalone | setup downloads `system/bin/yt-dlp.exe` from github.com/yt-dlp/yt-dlp releases. Update it often | `system\bin\yt-dlp.exe --version` |
| DeepFilterNet `deep-filter` | 0.5.6 | setup downloads `system/bin/deep-filter.exe` from github.com/Rikorose/DeepFilterNet releases (v0.5.6). Fallback denoiser; the default is DPDFNet (`system/tools/venv-dpdfnet`, `scripts/dpdfnet-clean.py`, 12 dB) | `system\bin\deep-filter.exe --version` |
| rclone | 1.76.0 | rclone.org downloads -> unzip `rclone.exe` into `system/bin/rclone/` | `system\bin\rclone\rclone.exe version` |
| cloudflared | 2026.10.0 | `winget install Cloudflare.cloudflared` (optional) | `cloudflared --version` |
| Blender (portable) | 5.3.0 | Download the Windows **portable zip** from blender.org and unzip to `A:\tools\blender-5.3.0-windows-x64` (the winget installer needs admin). Optional: 3D/map shots. Headless about 1.4 s per frame at half res | `A:\tools\blender-5.3.0-windows-x64\blender.exe --version` |
| HyperFrames CLI | 0.9.106 (pinned) | setup creates `A:\tools\hyperframes-cli` (or `system\vendor\a-tools\hyperframes-cli`) with `npm install hyperframes@^0.9.106`. Several other versions exist in caches; do not use bare `npx hyperframes` (it wants 0.10.x and needs network). Set `TEMP`/`TMP` to a roomy drive when rendering | `A:\tools\hyperframes-cli\node_modules\.bin\hyperframes.cmd --version` |
| Remotion + chrome-headless-shell | 4.0.520 | `cd system && npm install` (about 1.6 GB). Never `npx remotion bundle` casually: every bundle copies `public/` into `%TEMP%` | `cd system && npx remotion --version` |
| Real-ESRGAN ncnn-vulkan | bundled | `system/bin/realesrgan` (not in git; download from the Real-ESRGAN releases if wanted). Not used by any job today | optional |
| whisper.cpp + ggml models | 5 models, 2.7 GB | `~/.cache/video-studio/whisper.cpp/`; legacy, superseded by Groq + faster-whisper | optional |
| NVIDIA driver | 596.71 (RTX 3050 Ti Laptop, 4 GB) | nvidia.com drivers | `nvidia-smi -L` |
| Tesseract | not installed | optional, Ghost Editor caption check only | - |

Disk: plan for 60 GB free before the first render; Remotion bundles and HyperFrames frame caches are large. Check free disk before every render.

---

## 4. Python packages

Main Python 3.12 (user site). **Exact versions installed on 2026-12-09** are pinned in `system/setup/requirements-core.txt`
(`python -m pip install --user -r system/setup/requirements-core.txt`). The older `requirements-tools.txt` (2026-10-16 pins) is still
installed first by the setup script and is a subset.

| Job | Packages (version) |
|---|---|
| Transcribe | faster-whisper 1.2.1, ctranslate2 4.8.2, whisperx 3.8.6, transformers 4.57.6 |
| Diarize / who speaks | pyannote-audio 4.0.7 (+ pyannote-core 6.0.1, -database 6.1.1, -metrics 4.1, -pipeline 4.0.0, pyannoteai-sdk 0.4.0) |
| Deep learning base | torch 2.8.0 (**CPU build, `2.8.0+cpu`**), torchaudio 2.8.0, torchvision 0.23.0, torchcodec 0.7.0, torchmetrics 1.9.0, torch-audiomentations 0.12.0, torch_pitch_shift 1.2.5, onnxruntime 1.30.0, av 18.1.0 |
| GPU transcription (Windows) | nvidia-cublas-cu12 12.9.2.10, nvidia-cuda-nvrtc-cu12 12.9.86, nvidia-cudnn-cu12 9.29.0.40 (`pip install --user nvidia-cublas-cu12 nvidia-cudnn-cu12==9.*`). `system/tools/gpu_paths.py` adds their DLL folders to PATH: **import it first**, or CUDA dies with "cublas64_12.dll is not found" and it silently falls back to CPU (5-10x slower) |
| Audio | demucs 4.1.0, librosa 1.0.0, soundfile 0.14.0, scipy 1.18.1, numpy 2.5.3, edge-tts 7.2.8, ffsubsync 0.5.1 |
| Picture | opencv-python 5.0.0.93 (OpenCV 5 broke some third-party code: patches in `skills/toolbox/patches/`), pillow 12.3.0, scenedetect 0.7.1, deface 1.5.0, matplotlib 3.11.1, pandas 3.0.5 |
| Text / captions | python-bidi 0.6.11, arabic-reshaper 3.0.1 (Hebrew and Arabic captions), openpyxl 3.1.5 |
| Web | google-genai 2.23.0 (Gemini), requests 2.34.2, tqdm 4.70.1 |

Why torch is CPU: on Windows the plain PyPI wheel is CPU-only. GPU transcription still works through CTranslate2 + the NVIDIA wheels
above, which do not need a CUDA torch. A CUDA torch (2.6.0+cu124) lives only in `system/.venv-audio`, which `setup_everything.py` builds
(PyTorch cu124 index when an NVIDIA GPU is present, CPU index otherwise) and then fills with Resemble Enhance, Demucs and ClearerVoice.
WhisperX alignment therefore runs on CPU; it is the slowest repeated step.

Other own-venv tools (built by their own steps, not by this script): `system/tools/venv-dpdfnet` (DPDFNet 0.6.0, the default speech denoise,
wired in `build-edit.mjs`), `system/tools/sd-venv` (local Stable Diffusion, slow, superseded), and the venvs inside the cloned repos in section 5.

---

## 5. Third-party GitHub tools

The repos are **not stored in this repo** (other people's code: their licences, and nested `.git` folders would break backups). The setup
script clones each one that is missing, checks out the **exact commit tested on 2026-12-09**, applies our patch from
`skills/toolbox/patches/` where one exists, and never runs `pip`/`npm` inside them (their own install steps are in `skills/tal-video-editor/REPOS.md`).
The machine-readable list is `system/setup/pinned-repos.json`; `--check` only reports. Default clones = the useful set; add `--all-repos`
for the optional ones too. Status words come from `REPOS.md` and `system/AUDIT-2026-12-09/tools.md`.

Install locations: `vendor` = `system/vendor/`, `tab` = `system/vendor/tab-handoff/`, `toolbox` = `skills/toolbox/`,
`A:tools` = `A:\tools\repos\`, `A:work` = `A:\CLAUDE WORK\repos\` (without an A: drive the script uses `system/vendor/a-tools/repos` and `system/vendor/a-work-repos`).

### Do NOT install

| Repo | Why |
|---|---|
| `Autom8AI/Open-Higgsfield-AI` | **Security.** The UI says "Muapi" but the code calls `api.kie.ai`, and its dev server forwards your sign-in to a stranger's Netlify site. No licence. Never run. |
| `wide-trace/open-higgsfield` | **Security.** No licence; uploads become public URLs; produced no output. |
| `thunderifang/rpocket-team-tube-assistant` | **Security / looks like malware.** Fake download badges, password-protected archive, "run as administrator". Never download or follow its link. Same pattern as `obi19999/smart-video-reframe`. |
| `idwts/Crayotter` | **Licence.** PolyForm Noncommercial: borrow the idea, never the code. |
| `gfratmct/viral-clips-extractor` | **Security.** Ends by uploading clips to TikTok; needs keys pasted in source. |
| `123angmish/ai-virality-predictor` | **Broken.** Trained on synthetic data; its score is meaningless. Never report it or reject a cut on it. |
| `harry0703/MoneyPrinterTurbo` stock-footage mode, `naqashafzal/AI-Content-Studio` upload | Stock b-roll puts strangers' faces in; the upload path must never be connected without Tal's yes. |

### Installed and useful (cloned by default)

| Repo | Commit tested | Licence | Location | Status |
|---|---|---|---|---|
| [Autocrop-vertical](https://github.com/kamilstanuch/Autocrop-vertical) | `e026639` | none in repo | vendor | WORKS after a 3-line patch (NOT in this repo: see REPOS.md). 16:9 to 9:16, one crop per scene. Own .venv. |
| [OpenMontage](https://github.com/calesthio/OpenMontage) | `08e2151` | AGPL-3.0 | vendor | WORKS: 42/117 tools live with zero keys (silence cut, trim, face track). Own .venv. |
| [claude-copy-style](https://github.com/jasonc00person/claude-copy-style) | `82e9a04` | MIT | vendor | WORKS. Loadable as skills/copy-video-style. |
| [beat-synced-edit](https://github.com/ZiadAbdelkarim/beat-synced-edit) | `48c09c9` | MIT | tab | WORKS (with our patch skills/toolbox/patches/beat-synced-edit.patch): cuts B-roll to the beat. |
| [claude-watch](https://github.com/taoufik123-collab/claude-watch) | `7711231` | MIT | tab | WORKS with limits (patch claude-watch.patch). Use refscan.mjs for cut rates. |
| [claude-youtube-editor](https://github.com/hassancs91/claude-youtube-editor) | `a6ac742` | MIT | tab | WORKS with limits: word-synced SFX mixer. Use our own SFX library, not its. |
| [p5.brush](https://github.com/acamposuribe/p5.brush) | `d56350a` | MIT | tab | WORKS: hand-drawn marks. Call scaleBrushes() once. |
| [watch-video](https://github.com/TomGranot/watch-video) | `9492ba3` | MIT | tab | WORKS with patch skills/toolbox/patches/watch-video.patch: look at every frame of a short window. |
| [add-zooms](https://github.com/louisedesadeleer/add-zooms) | `34db910` | MIT | toolbox | Works with limits: punch-in zoom on emphasised words. |
| [ai-video-editor-cooked](https://github.com/nextwork-projects/ai-video-editor-cooked) | `6dd1e1a` | MIT | toolbox | Works with limits: MEASURES a reference. Own .home venv + models; never use its posting path. |
| [ai-youtube-shorts-generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) | `3d11f2e` | MIT | toolbox | Works with limits (Groq). Apply skills/toolbox/patches/ai-youtube-shorts-generator-opencv5.patch. |
| [clipify](https://github.com/louisedesadeleer/clipify) | `5f6b75e` | MIT | toolbox | Works with limits: funny-moment pick + subject-tracked reframe (method). |
| [find-broll](https://github.com/louisedesadeleer/b-roll-finder) | `36b8a56` | MIT | toolbox | Works with limits: word-placed B-roll method. |
| [herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | `10511e5` | MIT | toolbox | Works with limits: 406 HyperFrames cards (all landscape). Then PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm ci. |
| [video-use](https://github.com/browser-use/video-use) | `9575612` | MIT | toolbox | WORKS. Loadable by path; local whisper.cpp adapter built. |
| [claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | `a369fad` | MIT | A:tools | Works with limits. Output is full-range yuvj420p: convert before posting. |
| [ghost-editor](https://github.com/kurbaitaev/ghost-editor) | `a775c8a` | MIT | A:tools | Works with limits (patch ghost-editor.patch). POV montage / copy-a-reel. Needs GEMINI_API_KEY for B-roll + vision QA. |
| [map-animation-skills](https://github.com/iart-ai/map-animation-skills) | `c8ef846` | MIT | A:tools | WORKS: d3-geo + Remotion route maps. |
| [motion-graphics](https://github.com/Barty-Bart/motion-graphics) | `3d83d98` | MIT | A:tools | Works with limits: spring-morph cutaways, alpha ProRes. |
| [threejs-skills](https://github.com/CloudAI-X/threejs-skills) | `0e18186` | MIT | A:tools | WORKS: 3D title cards, globes. |
| [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | `439b98a` | mixed per path (see LICENSE + LICENSES/; check before reuse) | A:work | WORKS: code-drawn inserts, 100 styles, v2.0.0. Own venvs/. |

### Installed, optional (cloned only with `--all-repos`): reference, redundant, or limited

| Repo | Commit tested | Licence | Location | Status |
|---|---|---|---|---|
| [Audacity-MCP](https://github.com/xDarkzx/Audacity-MCP) | `ef7612e` | Apache-2.0 | vendor | CAN'T RUN: Audacity itself is not installed. |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | `f20e0d6` | MIT | vendor | WORKS with no key on local clips; stock footage needs a key. Own .venv. |
| [OpenChatCut](https://github.com/0xsline/OpenChatCut) | `0bd0c62` | AGPL-3.0 | vendor | REFERENCE-ONLY. Cloned, never wired; Tal Studio replaced it. |
| [danvega-skills](https://github.com/danvega/skills) | `dc3ffaf` | MIT | vendor | NOT runnable (calls a private tool). Two rules kept. |
| [mohitagw15856-pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | `4351eda` | MIT | vendor | Prompt-only. clip-factory method is the best of its kind. |
| [mutonby-openshorts](https://github.com/mutonby/openshorts) | `be28b3b` | MIT | vendor | Moment picker works via Groq; times unreliable; never use its CLI (uploads to hosted service). |
| [social-media-skills-skills](https://github.com/social-media-skills/skills) | `f28cef2` | MIT | vendor | Prompt-only reference. |
| [video-use](https://github.com/browser-use/video-use) | `9575612` | MIT | vendor | WORKS. Exact duplicate of toolbox/video-use; keep one. |
| [BeatSync-Engine](https://github.com/Merserk/BeatSync-Engine) | `06679c1` | AGPL-3.0 | tab | REDUNDANT, AGPL; second opinion only. |
| [IN2OUT](https://github.com/sang-w00/IN2OUT) | `4503579` | Creative Commons | tab | BROKEN: weights gone; non-commercial licence. |
| [NullMotion](https://github.com/blixvip/NullMotion) | `1cd03c6` | MIT | tab | Works with limits (patch NullMotion.patch). Motion-ad study. |
| [VideoClipFinder](https://github.com/cryptobirr/VideoClipFinder) | `85c56be` | none in repo | tab | BROKEN. |
| [VideoColorGrading](https://github.com/seunghyuns98/VideoColorGrading) | `9d58052` | Apache-2.0 | tab | CAN'T RUN here (memory). Use grade_match.py. |
| [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | `92aee2f` | MIT | tab | Prompt list, reference only. |
| [beats-into-shapes](https://github.com/CoCoSol007/beats-into-shapes) | `61d888b` | GPL | tab | Reference only (a game). |
| [claude-video](https://github.com/bradautomates/claude-video) | `03ceb42` | MIT | tab | REDUNDANT. |
| [claude-video-vision](https://github.com/jordanrendric/claude-video-vision) | `4a4f990` | MIT | tab | REDUNDANT. Do not register as MCP (silently downloads a 3.1 GB model). |
| [effectcraft](https://github.com/storytold/effectcraft) | `ec7ced1` | Apache-2.0 | tab | CAN'T RUN: Rust alpha app, no compiler. |
| [image-extender](https://github.com/boona13/image-extender) | `4a8d674` | MIT | tab | Needs a paid OpenRouter key. |
| [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | `f171360` | mixed per path (see LICENSE + LICENSES/; check before reuse) | tab | REDUNDANT old 66-style copy. The A:/CLAUDE WORK copy is the current one. |
| [mcp-video-analyzer](https://github.com/guimatheus92/mcp-video-analyzer) | `e37c864` | MIT | tab | BROKEN: OCR returned nothing useful. Do not keep. |
| [orbis-reframe](https://github.com/Schabo/orbis-reframe) | `611d14e` | GPL | tab | CAN'T RUN: Linux/Wayland only. |
| [theo-thumbnail-checker](https://github.com/chrcit/theo-thumbnail-checker) | `0dd71a6` | none in repo | tab | Reference only. |
| [video-describer](https://github.com/solarssk/video-describer) | `d99e017` | MIT | tab | Needs a paid provider; writes next to the source. Never point at FOOTAGE IN. |
| [cut-video](https://github.com/louisedesadeleer/cut-video) | `a5a87a6` | MIT | toolbox | REDUNDANT (autotrim.mjs wins). |
| [hypit](https://github.com/hypit-ai/hypit) | `0d36de9` | Apache-2.0 | toolbox | Works with limits (local path). pnpm symlink loops: never recurse over skills/. |
| [video-edit-skill](https://github.com/tenfoldmarc/video-edit-skill) | `3f01f2e` | none in repo | toolbox | Works with limits; fails silently on iPhone HLG unless retagged BT.709. No licence file. |
| [youtube-clipper](https://github.com/op7418/Youtube-clipper-skill) | `f31f077` | MIT | toolbox | REDUNDANT. |
| [Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill) | `5db5896` | none in repo | A:tools | Reference only; NO licence file. |
| [MotionClone](https://github.com/LPengYang/MotionClone) | `8b3d937` | none in repo | A:tools | CAN'T RUN (needs CUDA 11.8 torch 2.0.1, 4 GB VRAM too small). |
| [Three.js-Claude-Skill-Package](https://github.com/Impertio-Studio/Three.js-Claude-Skill-Package) | `6c190f0` | MIT | A:tools | REDUNDANT (r160, outdated). |
| [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | `f60a4a0` | CC0 (list) | A:tools | Reference index. |
| [claude-ffmpeg-skill](https://github.com/ychoi-kr/claude-ffmpeg-skill) | `b88cb5c` | MIT | A:tools | REDUNDANT (kajisho5/ffmpeg-skill is better). |
| [kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | `2b79c81` | MIT | A:tools | Reference recipes. |
| [motion-skills](https://github.com/iart-ai/motion-skills) | `e8ba1f4` | MIT | A:tools | Reference index. |
| [whisper](https://github.com/openai/whisper) | `8609812` | MIT | A:tools | REDUNDANT. whisper.exe --help crashes on cp1252 unless PYTHONUTF8=1. |
| [AI-Content-Studio](https://github.com/naqashafzal/AI-Content-Studio) | `e19652c` | none (license.json is a key file) | A:work | Needs Gemini keys + Google sign-in. NEVER connect its YouTube upload. |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | `4318f3a` | MIT | A:work | REDUNDANT duplicate of vendor/MoneyPrinterTurbo. |
| [agnes-video-generator](https://github.com/lcy362/agnes-video-generator) | `05d1b2e` | MIT | A:work | Works with limits; Agnes video queue was full. ai-shot.py is the working wrapper. |
| [video-wizard](https://github.com/el-frontend/video-wizard) | `cab50b8` | MIT | A:work | Reference only (caption presets). |

Full commit hashes are in `system/setup/pinned-repos.json`. Patches of ours that are not in `skills/toolbox/patches/` (Autocrop-vertical's 3 lines, p5.brush and ghost-editor `capColor`, beat-synced-edit extras) are described in `REPOS.md`; reapply by hand if a fresh clone behaves differently from the table.

Other installs that are not git clones: `skills/toolbox/ffmpeg-skill` (kajisho5/ffmpeg-skill, MIT, 42 scripts, call with `python`), the 13 `ig-*` skills (Jakeschincariol/instagram-agent-skill, MIT), `brag` / `brag-slim` (`npx skills add https://github.com/latent-spaces/brag --skill brag`), `lemo-opuscar` skill wrapper. See `REPOS.md` for each install command.

---

## 6. Drives and junctions

Tal's C: drive is small, so the heavy parts live on **A:** (external or second disk). The code only needs the paths below to exist; a PC
with one big disk can skip A: entirely.

| Where | What | How it is wired |
|---|---|---|
| `A:\videos-to-edit-offload\FOOTAGE IN`, `...\VIDEOS OUT` | Raw footage and review renders | NTFS **junctions** from the repo root: `mklink /J "FOOTAGE IN" "A:\videos-to-edit-offload\FOOTAGE IN"` (no admin needed). The setup script creates them when A: exists and the folders are missing |
| `A:\videos-to-edit-offload\system\projects\<slug>` | Per-video project folders (about 45) moved off C: | one junction per slug from `system\projects\<slug>`. Recreate any with `mklink /J "system\projects\<slug>" "A:\videos-to-edit-offload\system\projects\<slug>"`. **Studio's caches (thumbnails, jobs, state, costs) stay in `system/studio/`; there is no separate `studio-data` junction on the laptop today** (the Studio reads `STUDIO_DATA` if you set it) |
| `.claude\skills` -> `skills\` | Lets the Claude loader see the skills while Tal sees one folder | `mklink /J ".claude\skills" "skills"`; setup creates it when missing |
| `A:\tools\` | blender-5.3.0-windows-x64, hyperframes-cli, repos\ (section 5), shorts-venv, whisper-venv, whisper-models, npm-cache, pip-cache, hf-home, hf-tmp (a render frame cache), test folders | plain folders |
| `A:\CLAUDE WORK\repos\` | lemo-opuscar (+ its `venvs\`), agnes-video-generator, MoneyPrinterTurbo, AI-Content-Studio, video-wizard | plain folders |
| `A:\FROM LAPTOP`, `A:\COPY 12`, `A:\CLAUDE WORK\<shoot>` | Footage copies and per-shoot work | not recreatable from the repo: footage comes from Frame.io |

Set `HF_HOME=A:\tools\hf-home`, and `TEMP`/`TMP=A:\tools\hf-tmp` for HyperFrames renders, so model downloads and frame caches do not land on C:.
**Never** run `du`, recursive `Get-ChildItem` or recursive delete over `skills/` (pnpm symlink loops) or `system/` in Git Bash.

---

## 7. First run

1. Install the programs in section 3 that the script cannot (Node, Python, Git, the Claude desktop app). Clone the repo to the path in section 1.
2. Double-click **`SETUP EVERYTHING.cmd`** (same as `python system/setup/setup_everything.py`). It installs what is missing: npm packages, Python packages, GPU wheels, DeepFilterNet, yt-dlp, the audio-AI env, the HyperFrames CLI, junctions, and the pinned third-party repos; then runs smoke tests. First run takes a long time (several GB). Re-running is safe.
3. Copy `system/.env.example` to `system/.env`, add the keys from section 2. Accept the pyannote terms on Hugging Face.
4. Log in: **Frame.io** (`node system/scripts/frameio-login-spa.mjs`), **Claude worker** (`claude.exe auth login` or `setup-token` -> `CLAUDE_CODE_OAUTH_TOKEN`), optionally `rclone config` (remote `gdrive`) and `gh auth login`.
5. Double-click **`OPEN TAL STUDIO.cmd`** -> http://localhost:4400. The banner at the top says if the Claude login is missing.
6. Confirm: `python system/setup/setup_everything.py --check`. Every line should be OK except the optional ones, which say so.
   Smoke tests inside it: Tal Studio answers `/api/status` on spare port 4477 (scratch data folder, then stopped), and the QA gate runs on a 2 s synthetic clip in a temp folder.
7. Then open Claude Code in the repo folder and say "edit this". `CLAUDE.md` loads automatically.

Not done by the script on purpose: no logins, no keys, no cloning of footage, no `git push`.

---

## 8. Deliberately NOT in the repo (and why)

| Not here | Why |
|---|---|
| **Keys and logins**: `system/.env`, `system/projects/_frameio/token-state.json`, `spa-config.json`, `certs/`, `system/bin/rclone/rclone.conf`, Studio `settings.json` access token | Secrets. Anything pushed is compromised even if deleted a minute later. The repo is public by Tal's choice. |
| **Footage** (`FOOTAGE IN/`), finished and review renders (`VIDEOS OUT/`, all `.mp4/.mov/.mp3/.wav`) | Private, huge, and replaceable (camera + Frame.io hold it). Approved finals live on Frame.io. |
| **References** (`assets/references/`, reels and their frames) | Other creators' content, analysed not redistributed; 7 GB. The measurements are written into `skills/tal-video-editor/formats/*.md` and the reference catalogue. |
| **Transcripts, contact sheets, frames, `_look/`, `_review/`** | They contain strangers' faces and words. The pre-push check in `CLAUDE.md` blocks them. |
| **Models and big binaries** (whisper/ggml, torch, HF caches, DPDFNet, venvs, `node_modules`, Blender, `bin/*.exe`) | Downloaded from their makers by the setup script. |
| **Third-party repos** | Section 5: cloned at a pinned commit, never redistributed. |
| **Tal's brand kit and music** (`assets/brand`, viral-songs Drive) | Personal / licence not cleared for public reposting. Ask Tal for the brand folder; music comes from his Drive. |
| **Claude's memory notes** (`~/.claude/projects/.../memory/`) | Personal context; they sit outside the repo. `CLAUDE.md` plus `LESSONS.md` carry the rules. |

If a file you need is missing on a fresh PC, it is one of the above: ask Tal for it or fetch it from Frame.io / the Drive.
