# Tool audit, 2026-12-09 (read-only)

Scope: system/vendor, skills/toolbox, A:/tools, A:/CLAUDE WORK/repos, system/scripts, system/tools, core binaries. Method: version/help/import/syntax checks only. No renders, no installs, no network, no key values read. Earlier REPOS.md measurements are cited, not redone, except where a file or tool changed.

## (a) One-screen summary

Inventory rows: **121** (groups of near-identical items are one row; row counts below, not folder counts).

| verdict | rows |
|---|---|
| WORKS | 30 |
| WORKS-WITH-LIMITS | 35 |
| BROKEN | 4 |
| NEEDS-PAID-KEY | 5 |
| CAN'T-RUN-HERE | 7 |
| REFERENCE-ONLY | 25 |
| REDUNDANT | 11 |
| SECURITY | 4 |


Scripts: 318 entries in system/scripts (242 .mjs, 45 .py, 12 .sh, 2 .ts, 2 .ps1, 1 .vbs, 10 .bak files, subdirs lib/ and dub/). **0 syntax failures** (node --check on every .mjs incl. lib/dub/studio, compile() on every .py in scripts/ + tools/ + studio, bash -n on every .sh; .ts/.ps1/.vbs not checked). Toolbox: 211 .py + 131 .mjs, 0 failures.

**Top problems, in order of impact on Tal's edits**
1. **Skill routing regressed.** `~/.claude/skills` holds 157 skills, not "gsd only": `hyperframes`, `general-video`, `media-use`, `hyperframes-creative`, `hyperframes-studio` (the parked entry points that claim "edit this video / existing footage") plus ~80 gstack skills are loadable again. CLAUDE.md section 5c is now wrong. Fix = move them back to `~/.claude/skills-disabled` (5 min).
2. **WhisperX and everything in main Python is CPU-only** (torch 2.8.0+cpu). The RTX 3050 Ti only works inside `system/.venv-audio` (torch 2.6.0+cu124, cuda=True verified). Alignment, the slowest repeated step, never uses the GPU.
3. **Four HyperFrames versions in play** (0.8.133 story kit, 0.9.40 copy-style, 0.9.106 A: CLI, bare `npx hyperframes` wants uncached 0.10.28). Offline bare calls fail.
4. **`system/public/` is empty**, so the documented library pipeline (`npm run index/group/moments/search/reel`) has no library.db and cannot run until a shoot is re-ingested. CLAUDE.md section 8 still presents it as live.
5. **Dead weight and duplicates**: about 12 GB of vendor/venv/clones that nothing calls (see d). Two MoneyPrinterTurbo clones, two video-use clones, two lemo-opuscar clones.
6. **Security items** (see below): `viral-clips-extractor` (TikTok uploader), `Open-Higgsfield-AI` / `open-higgsfield`, tracked `.pkce_verifier` in the PUBLIC repo, destructive cleanup scripts.
7. **Audacity MCP is registered but Audacity is not installed**; every `audacity` MCP call in a session will fail.
8. 125 of 304 scripts in system/scripts are referenced nowhere (83 of them `_`-prefixed one-offs); 10 .bak files.

**Environment**: Windows 11, Node 24.19.0, Python 3.12.10, ffmpeg 9.0.1, Remotion 4.0.520, GPU RTX 3050 Ti 4 GB (driver 596.71), C: 21 GB free (96% full), A: 823 GB free. Keys present (names only): GROQ, HF x2, ELEVENLABS, AGNES, SUPABASE x2. Absent: GEMINI, OPENAI, PEXELS/PIXABAY, ASSEMBLYAI, ZERNIO, METRICOOL, ATLAS.

## (b) Preferred tool per editing job (router input)

Legend: PREFERRED = what the router should call. BACKUP = works, use when preferred fails or for a second opinion. REDUNDANT = do not route to.

| job | PREFERRED | BACKUPS | REDUNDANT / do not route |
|---|---|---|---|
| **transcribe (bulk)** | Groq whisper-large-v3-turbo via `frameio-transcribe.mjs --words` (key set) | `transcribe-local.mjs` (faster-whisper small/medium, used by Studio) ; whisper.cpp medium | `A:/tools/whisper-venv` openai-whisper (adds nothing; crashes on --help without PYTHONUTF8); extracting-transcripts (AssemblyAI, no key) |
| **align (word timing authority)** | `system/tools/whisperx-align.py` (WhisperX 3.8.6, CPU) via `align-cache.py` | `caption-sync.py` | AutoSubSync/ffsubsync: corroboration only, never condemn (REPOS.md) |
| **diarize / who speaks** | `scripts/diarize.py` (pyannote 4.0.7, needs HF_TOKEN) | none | ClearerVoice SS (separates simultaneous speech only) |
| **cut / trim (his footage)** | `autotrim.mjs` -> `build-edit.mjs` (speech-boundary padding 0.12 / 0.45) | OpenMontage silence cutter; `check-boundary.mjs`; `video-use` for transcript-EDL experiments | cut-video, cut-silences, cut-mistakes, herk cutters, video-edit-skill, Concat auto-cuts, ai-youtube-shorts-generator cuts (rough) |
| **find moments in long source** | Claude + clip-factory method on Groq transcript, verified against word timings | ai-youtube-shorts-generator (Groq), mutonby-openshorts picker (second opinion) | viral-clips-extractor (SECURITY), ai-virality-predictor (synthetic), Opus-style virality scores |
| **captions** | `phrase-captions.py` + `render-caption.py` (house styles incl. classic, gothic, one-word) | Ghost Editor editorial (gold patch); `fit-caption.py` | Remotion `Captions.tsx` blobs; video-wizard presets; claude-shorts Bold (yuvj) ; tscaps (not installed) |
| **caption QA** | `verify-captions.py` + `qa-check.py` + `selfreview.mjs` | `caption-crosscheck.mjs` (PASS = evidence, anything else = not checked); `caption-audit.mjs` | mcp-video-analyzer OCR (0 results on real title) |
| **title / logo / outro** | `make-title.py`, `stamp-logo.py`, `make-outro.mjs` | `make-title-box.py` | - |
| **denoise / speech clean** | DPDFNet via `dpdfnet-clean.py` (12 dB default) | `deep-filter.exe -a 10`; `audio-ai.py` Resemble denoise-only / ClearerVoice by ear | Resemble full-enhance (regenerates words), DeepFilterNet whole-clip -a 25, RNNoise (deleted "Okay, so"), Audacity MCP (app missing) |
| **reframe (horizontal -> 9:16)** | Autocrop-vertical (TRACK scenes only) | OpenMontage auto_reframe (aspect only); claude-shorts compute_reframe | smart-video-reframe (MALWARE, not on disk), clipify for walking subjects only |
| **reframe (360 .insv)** | `insv-reframe.py` (X3/X4) | Concat for the flat edit afterwards | orbis-reframe, Gyroflow (not supported for X series), JimWas |
| **face / subject framing** | `face-eyes.py` (CenterFace) ; OpenMontage `face_tracker` (one face per frame: cluster x on two-shots) | `face-box.py`, `find-faces.mjs` | Haar cascades (framed a hand) |
| **face blur** | `blur-face.py` / `blur-check.py` + `deface` 1.5.0 detector keeping ONE face | `face-box.py` | `deface` as-is (blurs everyone) |
| **b-roll** | real footage via `find-coverage.mjs` / `reference-shots.mjs`; online via yt-dlp + Openverse `find_images.py`; method = find-broll | Agnes stills `gen.py`; Pexels (needs key) | MoneyPrinterTurbo stock search (needs key, puts strangers' faces on real names), stockpile (Gemini key), image-extender, vox-director |
| **motion graphics / cards** | HyperFrames CLI (pin one version) + `effect.mjs` (glass/screen/shoulder) | Remotion effects; herk cards (landscape only); lemo-opuscar for drawn inserts; motion-graphics (Barty) cutaways; p5.brush marks; mapgen/geomap + map-animation for routes; threejs-skills | Motion-graphics-skill (no licence), vox-ai-motion-graphics-generator (paid), Blender for anything not 3D |
| **music / beat cut** | `beat-synced-edit` (patched, 23/23 on beat) | BeatSync-Engine (stretches portrait) | beats-into-shapes (game), music-to-video |
| **SFX** | `make-sfx.py`, `make-transition-fx.py`, tal-video-editor/assets/sfx, claude-youtube-editor `mix_sfx.py` at -13 dB | motion-graphics-starter-kit mg_*.wav (6 dB lower) | claude-youtube-editor stock SFX library (licence not cleared) |
| **color / grade** | build-edit LUT path + `grade-audit.mjs`, `match-apple-sdr.py`, `fit-hdr-lut.py` | ffmpeg-skill recipes | VideoColorGrading (cannot run), claude-ffmpeg-skill |
| **QA gate (final)** | `selfreview.mjs` -> `finish.mjs` -> `qa-check.py`; `scan-empty.py` / `blackcheck` | watch-video every-frame window; claude-watch hook pass | claude-video-vision |
| **delivery (Frame.io)** | `frameio-deliver.mjs`, `finish.mjs`, `frameio-inventory.mjs` | `frameio-archive.mjs` (only on request) | `_fio-*` / `_frameio-*` one-offs |
| **reference study** | `refscan.mjs`, `study-reference.mjs`, `make-contact-sheet.mjs`, `reference-shots.mjs` | copy-video-style (style card), ai-video-editor-cooked (measures), watch-video | mimic-style MCP, ai-virality-predictor |
| **AI generation (stills)** | OpenArt (Gemini Flash) per memory; Agnes `gen.py` | local SD (`sdgen.py`, slow) | Seedance/Veo prompting skills (no keys), ltx/Wan/WanGP (4 GB VRAM) |
| **AI generation (video)** | none dependable (Agnes 2.5-flash never returned a clip; OpenArt video is Tal-gated) | - | MotionClone, WanGP, LTX-2, Open-Higgsfield (SECURITY) |
| **360 stabilisation** | insv.py gyro (built here) | - | Gyroflow (no X series), IN2OUT (weights gone) |
| **voice / VO** | ElevenLabs take E (`generate-voiceover.ts`, `revoice.py`) | Kokoro (lemo, offline), Edge TTS (online, free) | Piper only as scratch |
| **studio / human review** | Tal Studio `system/studio/server.mjs` (build-edit, phrase-captions, stamp-logo, transcribe-local, align-cache, frameio-deliver) | review-server.mjs (4100) | OpenChatCut, Concat GUI |

## Full inventory with verdicts

### 1 core

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| ffmpeg/ffprobe 9.0.1 (Gyan full, PATH) | winget | all media | **WORKS** | --version ok. 9.0 removed -vsync: bit Autocrop, claude-watch, NullMotion (all patched, see REPOS.md) |
| Remotion 4.0.520 + chrome-headless-shell | system/node_modules (1.6 GB) | captions, motion, effects | **WORKS** | `remotion --version` ok. Library pipeline (npm run index/group/moments/search/reel) needs system/public/footage/<shoot>/library.db and system/public is EMPTY: see (c) |
| Node 24.19.0 | PATH | runtime | **WORKS** |  |
| Python 3.12.10 + user-site pkgs | AppData/Roaming/Python (2.2 GB) | runtime | **WORKS** | torch 2.8.0+cpu (NO CUDA in main python), numpy 2.5.3, opencv 5.0.0.93, librosa 1.0.0, scenedetect 0.7.1, demucs 4.1.0, ffsubsync 0.5.1, deface 1.5.0, edge-tts 7.2.8. mediapipe/ultralytics are NOT in main python (they live in the Autocrop and shorts venvs) |
| whisper.cpp + 5 ggml models (base, base.en, small, small.en, medium) | ~/.cache/video-studio (2.7 GB) | transcribe (legacy) | **WORKS-WITH-LIMITS** | main.exe --help ok. CPU only; superseded by Groq turbo (bulk) and faster-whisper/WhisperX (words) |
| faster-whisper 1.2.1 (ctranslate2 4.8.2) | main python | transcribe | **WORKS** | import ok, CPU |
| WhisperX 3.8.6 | main python | word alignment / transcribe | **WORKS-WITH-LIMITS** | import ok. Runs on CPU only because main torch is 2.8.0+cpu; CUDA torch (2.6.0+cu124, cuda=True verified) exists only in system/.venv-audio |
| pyannote.audio 4.0.7 | main python | diarization | **WORKS-WITH-LIMITS** | installed; needs HF_TOKEN (present in .env, value not read). Not exercised in this audit |
| Groq whisper-large-v3-turbo (GROQ_API_KEY set) | cloud | transcribe (bulk, first choice) | **WORKS-WITH-LIMITS** | key present; not called (no-network rule). Also hosts the LLM used by 3 other tools |
| yt-dlp.exe 2026.11.23 | system/bin | reference download | **WORKS** | --version ok. A python yt-dlp 2026.8.30 dev is also installed (older, harmless) |
| rclone 1.76.0 (+rclone.conf, not read) | system/bin/rclone | Drive fetch | **WORKS** | version ok |
| deep-filter 0.5.6 (DeepFilterNet) | system/bin | denoise (legacy -a 10) | **WORKS-WITH-LIMITS** | --version ok. CLAUDE.md now says DPDFNet is the default since 2026-11-23; keep as fallback |
| DPDFNet venv (dpdfnet 0.6.0 + onnxruntime) | system/tools/venv-dpdfnet (453 MB) | denoise (default, 12 dB) | **WORKS** | package present; wired in build-edit via scripts/dpdfnet-clean.py. Not re-run |
| Real-ESRGAN ncnn-vulkan | system/bin/realesrgan | upscale | **WORKS-WITH-LIMITS** | binary + models present, not run (4 GB VRAM Vulkan; no job in the router uses it) |
| Blender 5.3.0 portable | A:/tools/blender-5.3.0-windows-x64 (954 MB) | 3D / map shots | **WORKS** | --version ok (headless ~1.4 s/frame half-res per REPOS.md) |
| HyperFrames CLI 0.9.106 (A: install) | A:/tools/hyperframes-cli (98 MB) | motion graphics / story reels | **WORKS** | --version ok. Set TEMP/TMP=A:/tools/hf-tmp or the frame cache lands on C: |
| `npx hyperframes` bare (global) | npm cache | motion graphics | **WORKS-WITH-LIMITS** | bare `npx hyperframes` wants 0.10.28 which is NOT cached (needs network). Cached versions: 0.8.33, 0.8.34, 0.8.133, 0.8.142, 0.8.181, 0.8.197, 0.9.40, 0.10.2. Scripts that pin @0.8.133 work offline. FOUR different versions are in active use: see (c) |
| GPU: RTX 3050 Ti Laptop, 4 GB VRAM, driver 596.71 | hardware |  | **CAN'T-RUN-HERE** | rules out LTX-2, Wan, Hunyuan, WanGP, MotionClone, VideoColorGrading (REPOS.md). torch.cuda False in main python |
| Missing on PATH: tesseract, docker, uv, make, cargo, claude CLI | - |  | **CAN'T-RUN-HERE** | tesseract missing = Ghost Editor caption check skipped; docker missing = tscaps/PO-token helper out; no cargo = effectcraft out |
| ElevenLabs / Agnes / Supabase / HF keys in system/.env | system/.env (values NOT read) | VO, AI shots, studio db | **WORKS** | 7 names set: GROQ_API_KEY, HF_TOKEN, HUGGINGFACE_TOKEN, ELEVENLABS_API_KEY, AGNES_API_KEY, SUPABASE_URL, SUPABASE_ANON_KEY. No GEMINI, OPENAI, PEXELS, PIXABAY, ASSEMBLYAI, ZERNIO, METRICOOL key |



### 2 system/tools

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| qa-check.py | system/tools | QA (black/frozen/loudness/sync) | **WORKS** | --help ok. Part of the mandatory QA gate |
| verify-captions.py | system/tools | QA captions | **WORKS** | --help ok. Timing only; translation wording is never machine-verified |
| whisperx-align.py | system/tools | align (timing authority) | **WORKS** | --help ok with PYTHONUTF8=1; CPU |
| align-cache.py | system/tools | align (studio) | **WORKS** | used by studio server; syntax ok |
| audio-ai.py (Resemble Enhance, Demucs, ClearerVoice, pyannote) | system/.venv-audio (6.9 GB) | speech rescue by ear | **WORKS-WITH-LIMITS** | venv torch 2.6.0+cu124 cuda=True verified. Full enhance REGENERATES the voice (dropped words in REPOS test); use only by ear |
| matchcut-rank.py (+matchcut-embed, sd-venv CLIP) | system/tools | match-cut finder | **WORKS-WITH-LIMITS** | validated once (true pair #1 of 72, thin margin). Candidate finder only; not re-run |
| insv.py / insv-reframe.py | system/tools | 360 -> 9:16 reframe | **WORKS-WITH-LIMITS** | X3 + X4 measured 2026-11-02. No .insv on the laptop now, so not re-run; 16:9 default cuts heads |
| mapgen.py / geomap.py (+ maps/) | system/tools | animated route maps | **WORKS** | syntax ok; geomap referenced by 37 scripts |
| sdgen.py / sdbatch.py (+ sd-venv 4.7 GB) | system/tools | local Stable Diffusion stills | **WORKS-WITH-LIMITS** | 4 GB VRAM / CPU torch: slow, low res. Superseded by OpenArt/Agnes stills per memory |
| agnes.py, agnes_batch.py, scripts/ai-shot.py | system/tools | AI shots/stills (Agnes free key) | **WORKS-WITH-LIMITS** | key set; images worked 2026-11-23; video `agnes-video-2.5-flash` returned 503 video_queue_full for an hour on 2026-11-15, never produced a clip |
| concat-mcp.py + Concat 0.2.8 app | system/tools; %LOCALAPPDATA%/Programs/Concat | headless cut/title export | **WORKS** | concat.exe present; known-answer test passed 2026-10-31. Not re-run |
| pexels.py (+pexels-cache 69 MB) | system/tools | stock b-roll | **NEEDS-PAID-KEY** | no PEXELS key in .env (free, needs Tal account) |
| revoice.py, fix-words.py, caption-offset.py, punct-segments.py, realign-beats.py, level-detect.py, review-video.py, wieselcaps.py, fit-hdr-lut.py, invert-lut.py | system/tools | assorted one-job helpers | **WORKS** | all py-compile clean. Several have 0-1 doc references (see section e) |



### 3 system/vendor

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| video-use (browser-use) clone 9575612 | system/vendor/video-use (360 MB) | transcript cut + EDL | **REDUNDANT** | EXACT duplicate of skills/toolbox/video-use (same commit, same SKILL.md): keep one. The loadable path is toolbox/video-use |
| Autocrop-vertical e026639 (+3-line patch) | system/vendor/Autocrop-vertical (1.2 GB, own .venv) | 16:9 -> 9:16 reframe | **WORKS-WITH-LIMITS** | venv imports ultralytics 8.4.164, scenedetect, cv2 4.14 ok. Fixed crop per scene, letterboxes wide scenes; patch must be re-applied after any pull. His footage is already portrait |
| OpenMontage 08e2151 | system/vendor/OpenMontage (1.6 GB, own .venv) | silence cut, trim, reframe, compose, subtitle, face-track | **WORKS-WITH-LIMITS** | 42/117 tools live with zero keys per REPOS.md (not re-counted). face_tracker pinned mediapipe 0.10.21. Overlaps build-edit/autotrim |
| MoneyPrinterTurbo f20e0d6 | system/vendor/MoneyPrinterTurbo (1.0 GB) | script -> stock b-roll video | **WORKS-WITH-LIMITS** | works with no key on local clips (3 min for 8.5 s). A SECOND clone+venv exists on A: (see below) |
| mutonby-openshorts be28b3b | system/vendor/mutonby-openshorts (2.1 GB, .venv) | podcast moment picker | **WORKS-WITH-LIMITS** | picker works via Groq qwen3.8-27b; 8/15 hook times outside clip; ranks for outrage. NEVER use its CLI/skill (uploads to hosted API) |
| OpenChatCut 0bd0c62 | system/vendor/OpenChatCut (2.4 GB) | agent-native NLE | **REFERENCE-ONLY** | cloned 2026-09-10, never wired (REPOS.md). Largest unused vendor clone; Tal Studio replaced the need |
| Audacity-MCP ef7612e (144 tools) | system/vendor/Audacity-MCP (335 MB) | audio edit via Audacity | **CAN'T-RUN-HERE** | Audacity app is not installed; server cannot do anything. The `audacity` MCP tools in this session are dead until Audacity 3.7.x is installed with mod-script-pipe |
| claude-copy-style 82e9a04 | system/vendor/claude-copy-style | style-card from a reference | **WORKS** | loadable as skills/copy-video-style; `check` all green 2026-11-28 |
| mohitagw15856 pm-claude-skills (clip-factory method) | system/vendor (135 MB) | podcast moment method | **REFERENCE-ONLY** | prompt-only; best METHOD of the four per REPOS.md |
| social-media-skills-skills | system/vendor (4 MB) | clipping landscape | **REFERENCE-ONLY** | prompt-only |
| danvega-skills | system/vendor | x/twitter clips | **REFERENCE-ONLY** | not runnable: calls private `vedit` |
| cv410 | system/vendor (121 MB) | OpenCV 4.10 contrib wheel dir (cv2 + dist-info) | **REFERENCE-ONLY** | no README or caller found. Probably a pinned fallback for the OpenCV-5 break; unreferenced in REPOS.md/CLAUDE.md |
| insv-lab (7 research repos) | system/vendor (26 MB) | 360 research | **REFERENCE-ONLY** | GyroView etc.; source of our own insv.py. Reference only |
| _smoke | system/vendor (45 MB) | scratch: Mosab podcast mp3 + transcripts | **REFERENCE-ONLY** | scratch; delete candidate |



### 3b vendor/tab-handoff (23 repos)

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| beat-synced-edit 48c09c9 + our patch | 566 MB, own .venv | cut B-roll to the beat | **WORKS** | beat_map.py --help ok. 23/23 cuts within a frame after patch; not tested on a real 360 export. THE beat cutter |
| BeatSync-Engine 06679c1 | 931 MB | beat cutter #2 | **REDUNDANT** | does what beat-synced-edit does but stretches portrait clips, 212 MB per 20 s, AGPL. Biggest tab-handoff user; second opinion only |
| claude-youtube-editor a6ac742 | 765 MB | word-synced SFX mixer | **WORKS-WITH-LIMITS** | mix_sfx.py landed +5 ms. Its SFX library is mostly ElevenLabs-generated, licence not cleared: point catalog at tal-video-editor/assets/sfx. clean_voice.py defaults to PAID route |
| p5.brush d56350a | 28 MB | hand-drawn marks overlay | **WORKS** | scaleBrushes() multiplies each call: call ONCE |
| watch-video 9492ba3 + patch | 27 MB | look at every frame of a short window | **WORKS** | patched (threw away cuts); fully local, no STT |
| claude-watch 7711231 + patch | sibling dir (0 MB listed) | /watch pass over a reel | **WORKS-WITH-LIMITS** | NOT live as a skill; its cuts/min is wrong past its frame cap (33.9 vs true 42.3): use refscan.mjs for cut rates |
| claude-video 03ceb42 | 1 MB | frames+transcript | **REDUNDANT** | second choice to claude-watch; no hook pass |
| claude-video-vision 4a4f990 | 165 MB | frames+transcript MCP | **REDUNDANT** | not recommended: whole-second timestamps; silently downloaded 3.1 GB model. Do not register |
| NullMotion 1cd03c6 + patch | 77 MB | motion-ad study | **WORKS-WITH-LIMITS** | no map/counter/travel template |
| mcp-video-analyzer e37c864 | 4 MB | OCR/frames | **BROKEN** | OCR returned 0 results on the real title; gibberish unfiltered. Do not keep (node_modules removed) |
| video-describer d99e017 | 1 MB | frame description | **WORKS-WITH-LIMITS** | needs paid provider; defaults to Polish; writes .txt NEXT TO THE SOURCE: never point at FOOTAGE IN |
| lemo-opuscar f171360 (old 66-style copy) | 461 MB | code-drawn inserts | **REDUNDANT** | superseded by A:/CLAUDE WORK/repos/lemo-opuscar (100 styles, 2.0.0). REPOS.md says the old copy was left in place on purpose; now pure dead weight |
| effectcraft ec7ced1 | 47 MB | VFX | **CAN'T-RUN-HERE** | alpha Rust app; no compiler, build >3 GB |
| orbis-reframe 611d14e | 62 MB | Insta360 X5 reframe | **CAN'T-RUN-HERE** | Linux/Wayland only; CMAKE_CXX_COMPILER not set |
| VideoColorGrading 9d58052 | 54 MB | learned colour grade | **CAN'T-RUN-HERE** | OSError paging file too small loading first weights; weights deleted. grade_match.py is the working route |
| IN2OUT 4503579 | 15 MB | 360 research | **BROKEN** | trained weights gone (Drive link 404), non-commercial licence; patch only loads base model |
| VideoClipFinder 85c56be | 0 MB | clip finder | **BROKEN** | cannot do its job: 2 routes, /health hard-coded |
| beats-into-shapes 61d888b | 163 MB | Godot game | **REFERENCE-ONLY** | wrong kind of thing; no audio analysis |
| image-extender 4a8d674 | 3 MB | outpaint | **NEEDS-PAID-KEY** | needs OPENROUTER_API_KEY (paid) |
| open-higgsfield b16a0ef | 1 MB | paid Higgsfield front end | **SECURITY** | no licence; uploads become public URLs; produced 0 output. Delete candidate |
| Open-Higgsfield-AI d32d022 | 41 MB | Muapi-looking front end | **SECURITY** | NEVER RUN: screen says Muapi, code calls api.kie.ai; dev server forwards sign-in to a stranger's Netlify; no licence |
| theo-thumbnail-checker 0dd71a6 | 0 MB | thumbnail change alert | **REFERENCE-ONLY** | irrelevant (alerts on changed file, cannot rate one) |
| awesome-opus5-5-videos 92aee2f | 2 MB | prompt list | **REFERENCE-ONLY** | 3 prompts worth keeping |



### 4 A:/tools

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| ghost-editor a775c8a + patch (fcntl->msvcrt, capColor) | A:/tools/repos/ghost-editor (178 MB) | POV montage / copy-a-reel | **WORKS-WITH-LIMITS** | doctor 13 ok (2026-11-29). Needs GEMINI_API_KEY for B-roll + vision QA (none here), tesseract absent. Needs env: PYTHONUTF8, WHISPER, TEMP=A:\tools\hf-tmp. Editorial captions in Tal gold #FACC27 via our patch |
| claude-shorts a369fad | A:/tools/repos/claude-shorts (475 MB) + shorts-venv (678 MB) | long -> scored shorts | **WORKS-WITH-LIMITS** | venv imports mediapipe 0.10.21 ok. Output is yuvj420p full range: convert before posting. Overlaps 01-longform-to-short |
| whisper-venv (openai-whisper 20250625) + repo + 139 MB models | A:/tools/whisper-venv, repos/whisper | transcribe | **REDUNDANT** | adds nothing over faster-whisper/WhisperX (REPOS.md). `whisper.exe --help` CRASHES with UnicodeEncodeError (cp1252) unless PYTHONUTF8=1 |
| motion-graphics (Barty-Bart) 3d83d98 + _tests/mg_broll engine | A:/tools/repos/motion-graphics (54 MB) | spring-morph UI cutaways, alpha ProRes | **WORKS-WITH-LIMITS** | 4 s title rendered in 50.9 s (2 patches in our copy). Bundled SFX need credits |
| map-animation-skills c8ef846 (d3-geo + Remotion maps) | A:/tools/repos (10 MB) | route maps | **WORKS** | only genuinely new capability from the 15-repo batch; knowledge + recipes; its MCP needs a paid key |
| threejs-skills 0e18186 | A:/tools/repos | 3D title cards, globes | **WORKS** | 1080x1920 three.js frame in 2.6 s headless |
| Three.js-Claude-Skill-Package 6c190f0 | A:/tools/repos (2 MB) | three.js | **REDUNDANT** | r160, outdated; threejs-skills is better |
| claude-ffmpeg-skill b88cb5c | A:/tools/repos | ffmpeg recipes | **REDUNDANT** | its 9:16 preset pads (letterbox) and sets no colour range; kajisho5/ffmpeg-skill does more |
| kinetic-typography-skills, motion-skills (index), Motion-graphics-skill (no licence), awesome-claude-video-skills (index) | A:/tools/repos (~120 MB) | reference | **REFERENCE-ONLY** | text recipes only / indexes; Motion-graphics-skill has NO licence, private use only |
| MotionClone 8b3d937 | A:/tools/repos (80 MB) | video generation | **CAN'T-RUN-HERE** | SD1.5+AnimateDiff pins CUDA 11.8 torch 2.0.1; 4 GB VRAM; no weights pulled |
| _tests, hf-home 464 MB, hf-tmp 901 MB, npm-cache 281 MB, pip-cache 292 MB, test-ffmpegskill, three-test | A:/tools | scratch/caches | **REFERENCE-ONLY** | regenerable; hf-tmp (901 MB) is a render frame cache |



### 5 A:/CLAUDE WORK/repos

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| lemo-opuscar 439b98a (v2.0.0 line, 100 styles) + own venvs/libs | A:/CLAUDE WORK/repos/lemo-opuscar (2.7 GB) | code-drawn film inserts | **WORKS** | loadable as /lemo-opuscar; test 2026-12-05 passed. REPOS.md records 8ca0dd8, local HEAD is 439b98a (2026-11-26): drift in the register, not re-verified. Codex CLI absent so image styles cannot start |
| MoneyPrinterTurbo 4318f3a + venvs/MoneyPrinterTurbo 871 MB | A:/CLAUDE WORK/repos (339 MB + 871 MB) | stock b-roll assembler | **REDUNDANT** | DUPLICATE of system/vendor/MoneyPrinterTurbo (different commit, older); 1.2 GB for a tool that needs keys he lacks |
| AI-Content-Studio e19652c + venv 1.56 GB | A:/CLAUDE WORK/repos | script/voice/thumbnail/YouTube upload | **NEEDS-PAID-KEY** | needs Gemini keys + Google sign-in; NEVER connect the upload |
| agnes-video-generator 05d1b2e + venv | A:/CLAUDE WORK/repos (124+292 MB) | AI video via Agnes | **WORKS-WITH-LIMITS** | free key set, but Agnes video queue was full when tried; our ai-shot.py is the working wrapper |
| video-wizard cab50b8 | A:/CLAUDE WORK/repos (701 MB) | subtitle presets (mrbeast...) | **REFERENCE-ONLY** | web app never started; caption templates only |
| ai-virality-predictor 89a56f1 + vp-venv 576 MB | A:/CLAUDE WORK/repos | virality score | **BROKEN** | synthetic training data; score is meaningless (twice measured). Do not report its number, never reject a cut on it |
| install_all.sh, vp_test.py | A:/CLAUDE WORK/repos | one-offs | **REFERENCE-ONLY** |  |



### 6 skills/toolbox (76 folders)

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| 01-longform-to-short | skills/toolbox/01-longform-to-short | craft: long->short | **REFERENCE-ONLY** | craft doc, not executable |
| 02-multicam-and-coverage | skills/toolbox/02-multicam-and-coverage | craft: coverage | **REFERENCE-ONLY** | craft doc, not executable |
| 03-audio-post | skills/toolbox/03-audio-post | craft: audio | **REFERENCE-ONLY** | craft doc, not executable |
| 04-captions-and-typography | skills/toolbox/04-captions-and-typography | craft: captions | **REFERENCE-ONLY** | craft doc, not executable |
| 05-motion-graphics | skills/toolbox/05-motion-graphics | craft: motion | **REFERENCE-ONLY** | craft doc, not executable |
| 06-story-structure | skills/toolbox/06-story-structure | craft: story | **REFERENCE-ONLY** | craft doc, not executable |
| 07-cinematic-reference | skills/toolbox/07-cinematic-reference | craft: reference study | **REFERENCE-ONLY** | craft doc, not executable |
| 08-creator-formats | skills/toolbox/08-creator-formats | craft: formats | **REFERENCE-ONLY** | craft doc, not executable |
| video-use (browser-use) 9575612 | skills/toolbox/video-use (360 MB) | transcript cut + EDL | **WORKS** | loadable by path; local whisper.cpp adapter built. Duplicate of system/vendor/video-use |
| ffmpeg-skill (kajisho5) 42 scripts | skills/toolbox/ffmpeg-skill (1.3 MB) | ffmpeg jobs | **WORKS** | call with `python`. Preferred ffmpeg recipe library |
| add-zooms | toolbox | punch-in zoom on emphasised words | **WORKS-WITH-LIMITS** | transcript-driven zoompan; never rerun this audit |
| clipify | toolbox | funny-moment pick + subject-tracked reframe | **WORKS-WITH-LIMITS** | no ranker; method only |
| cut-video / cut-silences / cut-mistakes | toolbox | dead-air + retake removal | **REDUNDANT** | lose to autotrim.mjs + build-edit (no speech-boundary padding; 1-6 s drift on retakes) |
| find-broll (b-roll-finder) | toolbox | word-placed B-roll method | **WORKS-WITH-LIMITS** | method used by story reels; ranking needs Gemini key for stockpile-style judging |
| youtube-clipper | toolbox | long -> clips | **REDUNDANT** | 01-longform-to-short + ai-youtube-shorts-generator cover it |
| ai-youtube-shorts-generator 3d11f2e + opencv5 patch | toolbox (2.8 MB) | rank moments in a long video | **WORKS-WITH-LIMITS** | local mode worked on a real 287 s clip via Groq; cuts rough; pick = starting point only |
| viral-clips-extractor 8d122ac | toolbox | clip extractor | **SECURITY** | ends by UPLOADING clips to TikTok with #fyp #ai #random, needs dlib/pytube/OpenAI key pasted in source; never run. Delete candidate |
| ai-video-editor-cooked 6dd1e1a (own .home) | toolbox (2.4 GB) | measure a reference into style.json | **WORKS-WITH-LIMITS** | doctor all ok 2026-11-15; reach for it to MEASURE, never to cut conversations; its posting path (Zernio) must never run; not loadable on purpose |
| herk-edit-kit 10511e5 (node_modules 364 MB) | toolbox (1.2 GB) | 406 HyperFrames cards, cutters | **WORKS-WITH-LIMITS** | cards all 1920x1080 (none vertical); cutters lose to autotrim; pins HyperFrames 0.7.109 |
| hypit 0d36de9 (pnpm) | toolbox (268 MB) | word-anchored captions/graphics | **WORKS-WITH-LIMITS** | local path works (6 min for 13.8 s); pnpm symlink loops: NEVER recurse du/Get-ChildItem/delete over skills/ |
| video-edit-skill 3f01f2e (.venv) | toolbox (291 MB) | words behind the head | **WORKS-WITH-LIMITS** | fails silently on iPhone HLG unless retagged BT.709 |
| tal-video-editor (in skills/, not toolbox) | skills/tal-video-editor | THE router | **WORKS** | 75 md files; REPOS.md/LESSONS.md/ROUTING.md/SKILL.md present |
| ai-editor (proj-* ops) | toolbox | normal loop: draft -> render -> confirm -> learn | **WORKS-WITH-LIMITS** | scripts proj-new/proj-render/proj-op/proj-confirm syntax ok; the router now prefers build-edit.mjs + Studio; not exercised |
| content-engine | toolbox | recut/dub/post/analyse loop | **WORKS-WITH-LIMITS** | Metricool has no API key on this machine; posting goes through queue.json + Tal |
| caption-qc, multilingual-dialogue-qc | toolbox | caption QA | **WORKS** | docs + verify-captions.py |
| embedded-captions, captions-overlay, remotion-captions | toolbox | caption model/doctrine | **WORKS-WITH-LIMITS** | doctrine docs; captions are actually rendered by render-caption.py + phrase-captions.py |
| remotion-* (best-practices, create, docs, interactivity, maps, markup, motion-graphics, multimedia, render, studio, upgrade) | toolbox | Remotion API reference | **REFERENCE-ONLY** | 11 docs, source of truth for Remotion code (CLAUDE.md 9) |
| hyperframes-video-beats, edit-video, video-storytelling, vertical-video-editing, style-library, motion-doctrine, cut-the-curve, director | toolbox | HyperFrames craft docs | **REFERENCE-ONLY** | doc-only; older copies of the global hyperframes-* skills in places |
| tal-reference-library, tal-scriptwriting, video-editor, thumbnail-designer, gpt-image-prompt, carousel-creator, create-viral-content, vyral-content-skills, instagram-agent (README only), youtube-downloader, stockpile, copy-video-style (dup), map-animation, kinetic-typography, paper-cut, collage-broll-explainers, motion-graphics-starter-kit, ai-ad-prompt-guide, seedance2-prompting, video-prompting, deerflow-video-generation, vox-director, vox-ai-motion-graphics-generator, patches | toolbox | scripting / prompt / reference docs | **REFERENCE-ONLY** | text only. Reachable by path only. Three duplicates or stubs: toolbox/copy-video-style (loadable copy is skills/copy-video-style), toolbox/instagram-agent (README only, superseded by skills/ig-*) |
| vox-director 6a85a7c | toolbox (30 MB) | paper-collage via Atlas Cloud | **NEEDS-PAID-KEY** | ATLASCLOUD_API_KEY (paid, absent); stamps "Made with Atlas Cloud"; hard-coded /usr/bin/curl; breaks the real-faces rule |
| stockpile | toolbox | b-roll fetch plan | **NEEDS-PAID-KEY** | needs GEMINI_API_KEY |



### 7 loadable skills

| tool | where / size | role | verdict | notes |
|---|---|---|---|---|
| skills/ tal-video-editor, copy-video-style, lemo-opuscar, brag, brag-slim, 13 ig-* | skills/ (junction .claude/skills -> skills) | routing | **WORKS** | junction intact. 18 loadable by design |
| ~/.claude/skills: 157 folders (67 gsd-*, ~90 gstack/superpowers/hyperframes) | C:/Users/taldo/.claude/skills |  | **SECURITY** | REGRESSION vs CLAUDE.md 5c ("holds nothing but gsd-*"): general-video, hyperframes (entry point, "Mandatory entry point ... existing footage"), hyperframes-creative, hyperframes-studio, media-use, brag, brag-slim and ~80 gstack skills are loadable again. These compete with tal-video-editor on "make/edit a video" |



## (c) Broken or risky things worth fixing

| # | what | exact evidence | likely fix | effort |
|---|---|---|---|---|
| 1 | Competing video skills re-enabled in `~/.claude/skills` | folder list contains `general-video`, `hyperframes`, `hyperframes-creative`, `hyperframes-studio`, `media-use`, `brag`, `brag-slim` and ~80 gstack skills; CLAUDE.md 5c says only gsd-* live there; the harness skill list shows them loadable now | move the 5 hyperframes/media entry points (and the gstack set if Tal does not use it) to `~/.claude/skills-disabled/`, keep `hyperframes-core/-animation/-audio/-cli/-keyframes/-registry`; update CLAUDE.md 5c | 5 min |
| 2 | Main Python is CPU torch | `torch 2.8.0+cpu`, `cuda False`; `.venv-audio` has `2.6.0+cu124`, `cuda True` | run whisperx-align / dpdfnet in a CUDA venv (point `align-cache.py` at `.venv-audio` python after `pip show whisperx` there, or build one more venv on A:); needs an install, so not done here | 30-60 min |
| 3 | HyperFrames version sprawl | `npx hyperframes` -> "npx canceled ... hyperframes@0.10.28"; cached: 0.8.133/0.8.142/0.8.181/0.8.197/0.9.40/0.10.2; A: CLI 0.9.106 | choose one pin, put it in one wrapper (`hf.cmd`) used by ai-story-kit, copy-style, brag | 30 min |
| 4 | Library pipeline cannot run | `system/public/` is empty (0 MB); `npm run index/group/moments/search/reel` read `public/footage/<shoot>/library.db` | mark section 8 of CLAUDE.md "needs re-ingest" or re-ingest one shoot; the studio/build-edit path does not depend on it | 10 min doc / hours re-ingest |
| 5 | Audacity MCP dead | vendor/Audacity-MCP present, no Audacity.exe; MCP server `audacity` still exposes ~140 tools | install Audacity 3.7.x + mod-script-pipe, or drop from `.mcp.json` | 10 min |
| 6 | `whisper.exe` (A: venv) crash | `UnicodeEncodeError: 'charmap' codec can't encode character '\u3002'` on `--help` | export `PYTHONUTF8=1` in a wrapper (ig-* tools need the same) | 2 min |
| 7 | Register drift | REPOS.md lists lemo-opuscar `8ca0dd8`, local HEAD `439b98a`; vendor/tab-handoff/lemo-opuscar still `f171360` | update REPOS.md after re-running its 1.5 s counter test | 15 min |
| 8 | `caption-sync.py --help` runs the whole analysis (no arg guard) | printed the per-film table | add argparse guard | 5 min |
| 9 | Git index state not made by this audit | `git status` now shows staged deletions `D system/projects/_frameio/.authorize_url, delivered.json, removed.json` (were `M` at start); files still on disk, now ignored | confirm intent; do not commit blindly | 2 min |
| 10 | Duplicate clones | MoneyPrinterTurbo x2, video-use x2, lemo-opuscar x2, copy-video-style x2 | delete the redundant copy after Tal agrees (see d) | 10 min |

### Security flags (carried and new)
- `skills/toolbox/viral-clips-extractor`: ends by uploading to TikTok; contains pasted-key pattern. Never run. Delete candidate.
- `vendor/tab-handoff/Open-Higgsfield-AI`, `open-higgsfield`: no licence; dev server forwards sign-in to a stranger's Netlify / uploads become public URLs. Delete candidates.
- **`system/projects/_frameio/.pkce_verifier` is TRACKED in git (PUBLIC repo `talthetraveler/VIDEO-EDITING`)**, also `spa-config.json`, `credentials.example.json`, `UNDO-registry.txt`, `delivered.json.bak`. Contents not read here. A PKCE verifier is single-use and from 2026-10-12, so likely dead, but it should be untracked and the Frame.io auth rotated if still valid. The pre-push check in CLAUDE.md only matches media/transcripts/.env, not this file.
- `rpocket-team-tube-assistant`, `smart-video-reframe`: confirmed absent from disk (refused/deleted per REPOS.md).
- Never-run posters: `frameio-schedule-watch.vbs`, Zernio path in ai-video-editor-cooked (`post.py`), MoneyPrinterTurbo `upload_post_*` (false in config.toml), AI-Content-Studio YouTube upload, openshorts hosted-API CLI.
- Destructive scripts that are unreferenced: `local-video-cleanup-remove.ps1`, `disposable-storage-cleanup.ps1`, `frameio-delete-archive.mjs`, `_del-dups2.mjs`, `_frameio-delete-old.mjs`, `_move-*`. Given the 2026-10-12 PowerShell -Include/-Depth wipe, park them.

## (d) Large disk users, safe candidates to move to A: (REPORT ONLY, nothing moved)

C: has 21 GB free (96% full). Sizes measured with robocopy /L (symlink/junction-safe).

| item | size | why safe | caveat |
|---|---|---|---|
| `system/projects/` (810 dirs) | **32.3 GB** (pov-pool 8.1, _frameio 7.1, ezel-v2 4.6, icloud-pov2 3.6, ai-story-susan-retik 2.2, pov-yemen 1.5, ...) | project work files; CLAUDE.md "nothing kept local" says Frame.io is the archive. Move whole folders per project, or rely on delivered.json proof first | scripts use `system/projects/<slug>` relative paths: a directory junction C: -> A: keeps them working. `_frameio/` holds auth state and `delivered.json`: do NOT move that one |
| `system/.venv-audio` | 6.9 GB | Resemble/Demucs/ClearerVoice, used rarely | venvs hard-code paths: rebuild on A:, not move |
| `system/tools/sd-venv` | 4.8 GB | local SD, superseded by OpenArt/Agnes | same; or delete |
| `system/.venv-dub` | 3.0 GB | dubbing venv | rebuild on A: |
| `~/.cache/huggingface` | 9.1 GB | model cache | set `HF_HOME=A:/tools/hf-home` (already has 464 MB) and move |
| `~/AppData/Local/pip/Cache` 5.9 GB, `npm-cache` 5.5 GB | 11.4 GB | pure caches | `pip cache purge` / set cache dir to A: (A:/tools has pip-cache and npm-cache already) |
| `~/.cache/video-studio` | 2.7 GB | whisper.cpp + models | path is hard-coded by @remotion/install-whisper-cpp; junction |
| `~/.cache/torch` | 1.2 GB | torch hub weights | `TORCH_HOME` |
| `system/vendor/OpenChatCut` | 2.4 GB | never wired | delete or move |
| `system/vendor/tab-handoff/BeatSync-Engine` | 0.9 GB | second-choice cutter | delete |
| `system/vendor/tab-handoff/lemo-opuscar` (old) | 0.46 GB | superseded by A: clone | delete |
| `system/vendor/mutonby-openshorts` | 2.1 GB (venv 1.9) | second-opinion picker | move/rebuild |
| `system/vendor/MoneyPrinterTurbo` | 1.0 GB | duplicate of A: copy | keep one |
| `skills/toolbox/ai-video-editor-cooked` | 2.4 GB | measure-only tool, not loadable | move with junction (own .home is relocatable via AI_EDITOR_HOME) |
| `skills/toolbox/herk-edit-kit` | 1.2 GB | cards are landscape only | delete or move |
| `system/vendor/video-use` | 0.36 GB | duplicate of toolbox/video-use | delete |
| `system/vendor/OpenMontage` 1.6, `Autocrop-vertical` 1.2, `Audacity-MCP` 0.3 | 3.1 GB | OpenMontage and Autocrop are used rarely; Audacity-MCP is unusable | rebuild venvs on A: |
| `.git` | 0.14 GB | fine | leave |

Quick wins without moving anything live: caches (~16 GB pip+npm+torch), OpenChatCut, BeatSync-Engine, old lemo copy, duplicate video-use/MoneyPrinter = **about 18 GB** (pip 5.9 + npm 5.5 + torch 1.2 + OpenChatCut 2.4 + BeatSync 0.9 + old lemo 0.46 + video-use dup 0.36 + MoneyPrinter dup 1.0). A: already hosts 3.8 TB used, 823 GB free.

## (e) Scripts

- system/scripts: **318 entries** = 242 .mjs, 45 .py, 12 .sh, 2 .ts, 2 .ps1, 1 .vbs, 1 .json, 10 .bak variants, 2 subdirs (lib/, dub/). 304 real scripts after excluding .bak/.json/dirs.
- **Syntax failures: 0** (every .mjs, .py, .sh in scripts/, scripts/lib, scripts/dub, tools/, studio/). .ts/.ps1/.vbs not parsed. Note: py compile writes __pycache__/*.pyc into existing __pycache__ folders (scripts, scripts/dub, tools); no source file was touched.
- Referenced from skills/tal-video-editor/*.md formats, CLAUDE.md, studio/server.mjs, studio/look.py, package.json: **65**. Most-used: frameio-deliver, build-edit, phrase-captions, render-caption, stamp-logo, selfreview, make-title, reference-shots, finish, frameio-transcribe, proj-render, fetch-hq, caption-sync, face-eyes, make-outro, frameio-discover, min-shot, transcribe-local, autotrim, video-manifest.
- Referenced only in LESSONS/REPOS history or by other scripts (not by router/studio): **85** (e.g. review-server, batch-server, ingest, intake, dub, diarize, schedule-trials, metricool-intake, speech-runs, make-hooks, recreate). Alive, but not part of the documented happy path.
- A further 29 scripts are referenced only from toolbox skills, agents, memory notes or project scripts (65 + 85 + 125 + 29 = 304).
- **Orphans (no reference in docs, scripts, skills, agents, memory, studio): 125**. 83 are `_`-prefixed Frame.io tree/move/rename one-offs; 42 are named tools: audit-beats.sh, batch-inventory, batch-review-page, build-instagram-assets, build-queue.sh, build-social-accords, build-table-call-variations, bulk-ingest.sh, caption-only, carousel-audit, check-spans, check-table-dialogue.py, disposable-storage-cleanup.ps1, fetch-hq-queue.sh, final-pass.sh, finish-all.sh, finish-table-variations.py, frameio-auth/-fetch-ids/-find/-ls/-lsfolders/-move-posted/-search, grade-audit, index-table-question, local-storage-audit, local-video-cleanup-* (5), make-previews.sh, make-sheets.sh, measure-refs, proxy-social-accords-assets, qa-table-exports.py, rebuild-fixed.sh, retranscribe-boosted, table-review-sheets, tracker-excel.py, upload-variations, wrap-up.sh.
- 113 scripts start with `_` (one-offs), of which 83 have no reference at all. Suggest moving the `_*` set to `system/scripts/_archive/` (no behavior change: nothing calls them) in the same turn as a git push.
- **.bak clutter: 10 in system/scripts + 1 in system/tools = 11**: _upload-drive-only.mjs.bak-list, build-edit.mjs.bak, .bak-2026-12-05-nas, .bak-capfix, .bak-timing, check-beats.mjs.bak, phrase-captions.py.bak-2026-12-05-nas, render-caption.py.bak-2026-12-05-nas, render-caption.py.bak-pre-gothic, review-server.mjs.bak, tools/geomap.py.bak-2026-11-24. build-edit.mjs.bak* are 4 stale copies of a 128 KB file: git history already holds them.
- Smoke tests: `selfreview.mjs`, `autotrim.mjs`, `finish.mjs`, `fetch-hq.mjs`, `frameio-deliver.mjs` print usage; `qa-check.py`, `verify-captions.py`, `whisperx-align.py` print argparse help; `stamp-logo.py` and `phrase-captions.py` need positional args (expected IndexError/FileNotFound on --help, not a defect). Not exercised (would call network or render): Frame.io auth validity, Groq, ElevenLabs, Agnes, build-edit, Studio server on :4400.
- **Studio dependency chain verified present on disk**: build-edit.mjs, phrase-captions.py, render-caption.py, make-title.py, stamp-logo.py, transcribe-local.mjs, frameio-deliver.mjs, tools/align-cache.py, tools/fit-hdr-lut.py, studio/look.py. Fonts: all referenced C:/Windows/Fonts and assets-fonts paths exist; external dirs referenced by scripts (A:/COPY 12, A:/CLAUDE WORK/{guide,transcribe,REELS FOR TAL,TRAVEL REELS TO REVIEW}, C:/Users/taldo/Downloads/table asking a. Question) exist.

### Things not re-tested because REPOS.md already has the measurement
AutoSubSync, MoneyPrinterTurbo end-to-end, OpenMontage 42/117, beat-synced-edit 23/23, lemo-opuscar counter, Autocrop control clip, Concat known-answer, Resemble/ClearerVoice table, hypit/video-edit-skill/herk renders, ghost-editor and claude-shorts runs, matchcut-rank validation.
