# Pipeline, QA gate and backup audit (2026-12-09)

Read-only audit. I read code and ran the parse checks below. Nothing was rendered, uploaded, committed or pushed, and Frame.io was not called. No secret values appear in this file; it gives file paths and pattern names only.

---

## PART A: the pipeline trace

Parse checks (`node --check`, Python `ast.parse`, `bash -n`). **Every file listed in this section parses.** That covers 21 Node scripts, 17 Python scripts and 13 shell scripts.

"Docs" means the number of `skills/tal-video-editor/**/*.md` files that name the script. "Studio" means `system/studio/server.mjs` calls it.

### 1. Intake

| Step | Script | Used today? | In -> out |
|---|---|---|---|
| Tal Studio drop-in | `system/studio/server.mjs` `prepareJob()` | yes (Studio) | `projects/<slug>/src/in_*` -> HDR->SDR mp4 (hable + Apple-fitted LUT, tv range) -> `transcribe-local.mjs` (Groq, retried 3x) -> aligned words |
| Studio requests | `system/studio/queue.json` | yes (git-ignored) | Tal's corrections, trials and "cut" requests; Claude sets `status: done`. Empty at audit time. |
| Frame.io discovery | `scripts/frameio-discover.mjs "<path>" --fetch` | docs 5 | folder metadata + 180p proxies -> `projects/_frameio/cache/` (holds signed URLs, git-ignored) |
| iCloud | `scripts/icloud-ingest.mjs` (memory: Chrome page-text dump, then Python download) | docs 0 | HDR originals -> Groq transcript -> **uploaded to Frame.io** -> local copy deleted |
| Local folder | `scripts/transcribe-local.mjs <folder> --slug` | docs 3, Studio | ids `local-*` + `cache/local-sources.json` |

### 2. Transcribe and align

| Script | Docs | In -> out |
|---|---|---|
| `scripts/frameio-transcribe.mjs [--words] [--provider local] [--force]` | 7 | Groq turbo, cached per asset -> `_frameio/cache/transcripts/` |
| `tools/align-cache.py` | 2 | keeps Groq's text and re-times it with WhisperX forced alignment (Groq rounds Meta-glasses segments to whole seconds, LESSONS 60) |
| `tools/whisperx-align.py` | 2 | final-audio alignment, the timing authority for captions |

### 3. Edit

| Script | Docs / Studio | Role |
|---|---|---|
| `scripts/autotrim.mjs <slug> <id[:from-to]>` | 5 | beat boundaries from speech |
| `scripts/build-edit.mjs <slug> [--reuse] [--final --hq]` | 17 docs, 86 mentions; Studio | `edit.json` -> `<out>_RAW.mp4` (beats rendered `nocap`). **Runs no QA itself.** There are 4 `.bak*` copies beside it. |
| `projects/povlib.py` | 1 | POV walk-up beat builder -> `edit-<version>.json` (Studio's "cut" path) |
| `scripts/phrase-captions.py <slug> [preview]` | 8; Studio | lays phrase captions onto `_RAW` -> `_CAP.mp4` / `_preview.mp4` + `cues.json` |
| `scripts/stamp-logo.py in out --width 170 --y 190` | 4; Studio | SA logo top right + 1 s outro; meant to be the LAST step |
| `scripts/title-captions.mjs <spec>` | 2 | title, labels and captions on an already-cut video; **includes the flash-frame trim check and refuses to render on a hit** (exit 3) |
| `scripts/polaroid-fx.py` | 3 | INST "snap" effect |
| `projects/ai-story-kit/engine.py` | 11 | AI story reels -> HyperFrames `index.html`. It asserts that every photo exists, that no card is dark ("empty black screen") and that shot lengths fit their source. There are 33 `engine.py.bak-*` copies. |

### 4. Render queue (AI-story path)

| Script | Role |
|---|---|
| `ai-story-kit/renderd.sh` | the single runner (2026-12-06). It pops lines from `_renderqueue.txt` (empty now) and calls `renderq2.sh`. It exits after 90 minutes idle. |
| `ai-story-kit/renderq2.sh` | current. It runs `jscheck.mjs`, then the `hyperframes check` lint (**skips the render on a lint error**), then renders at standard quality with 2 tries (`rm -f draft.mp4` first, so an old draft is never used). After that: outro, `blackcheck.sh`, `glitchcheck.py`, loudnorm -14 LUFS / TP -1.5, a phone copy, a frame sheet, and a Groq read-back of the finished audio. |
| `ai-story-kit/renderq.sh` | older version using `npx` and draft quality. **Superseded; delete or mark it as such.** |
| `ai-story-kit/render-watchdog.sh` | kills a hyperframes render that has run with no chrome-headless for 10 minutes |

**Defect:** in `renderq2.sh`, `blackcheck.sh` and `glitchcheck.py` are advisory only. The line `append-outro && blackcheck` does not stop the run: the loudnorm step produces `<name> V1.mp4` whether blackcheck passes or fails, and glitchcheck's output goes through `| tail -4`. A black or glitching render still comes out the far end looking finished.

**Defect:** `renderq2.sh` sources `system/.env` and sends audio to Groq with `curl`. That is fine as a design, but it means the queue cannot run offline, and if the read-back fails nothing notices.

### 5. QA scripts

| Script | Exit code means... | Checks |
|---|---|---|
| `scripts/selfreview.mjs EDIT.json render.mp4` | 1 if any ASR flag or `verify-cut` fails | contact sheet inside each beat, caption dump, ASR-nonsense flags, rendered captions from BUILD-LOG, `verify-cut.mjs` boundaries and post-render audio. It says "DO NOT SEND until the contact sheet has been LOOKED AT", so the visual part is judgement. |
| `scripts/qa-final.mjs [file]` | 1 on a hard fail | 1080x1920, duration over 2 min, open on a black frame, open luma, loudness within ±3.5 of -16 LUFS, beats with zero captions, sideways footage |
| `scripts/qa-look.mjs` | 1 on a fail | subject too small or no person, brightness flicker cut to cut, level jumps at joins, noise floor ridden up, repeated or truncated captions |
| `tools/qa-check.py` | 1 on a fail | black/frozen frames, true peak (hard fail above 0 dBTP, warn above -1), caption/speech sync from audio energy |
| `tools/verify-captions.py --cues` | 1 on a fail | overlap, zero-length cues, captions over silence, text against a re-transcription, growing drift |
| `scripts/caption-sync.py` | **always exits 0** | captions against speech energy in the final file. Advisory only. |
| `scripts/min-shot.mjs` | 1 if any shot is under 1.2 s | flash frames and micro-shots, from scene cuts |
| `scripts/check-beats.mjs <slug>` | 1 | a face on screen for most of each captioned beat |
| `ai-story-kit/blackcheck.sh` | 1 on any 0.2 s black stretch except in the last second | black frames |
| `ai-story-kit/glitchcheck.py` | 1 | picture cuts the plan did not ask for |
| `ai-story-kit/framescan.py`, `cutscan.py`, `audioscan.py` | **no exit code** | flashes, stutter, double jumps, clicks, drop-outs. Print-only. |

### 6. Delivery

| Path | QA before upload? |
|---|---|
| `scripts/finish.mjs <slug>` (documented in DELIVERY.md) | **yes**: runs `selfreview.mjs` and refuses to upload on a non-zero exit |
| `scripts/frameio-deliver.mjs <file>` (CLI) | **no** |
| Tal Studio "Frame.io" button | **no**: build-edit -> phrase-captions -> stamp-logo -> `frameio-deliver.mjs --allow-any-folder`, then the local final is deleted |
| `scripts/auto-deliver.mjs [--watch]` | **no**, and it **uploads every `*.mp4` in every project except `_PREVIEW`**, with no approval check. It is not in Task Scheduler. Its only Task Scheduler neighbour is `Frame.io schedule watch`, which moves files and does not upload them. |
| `ai-story-kit/deliver.sh` | **no** (relies on renderq2's advisory checks) |
| `projects/_povfinal.sh` | **no** (only an ffmpeg decode check) |

---

## PART B: the QA gate

### Does every delivery path go through a QA gate? **No. One path out of 21 does.**

Scripts that actually upload, found by grepping for `deliver(`, `uploadToFolder(`, `frameio-deliver.mjs` and `local_upload`, then removing the scripts that only import helpers:

| # | Uploader | What it uploads | QA first? |
|---|---|---|---|
| 1 | `scripts/finish.mjs` | approved final | **selfreview (gate)**; bypass `--force-deliver` / `--skip-qa` |
| 2 | `scripts/frameio-deliver.mjs` | any file | none |
| 3 | `studio/server.mjs` `frameioJob` | Studio final | none |
| 4 | `scripts/auto-deliver.mjs` | every project mp4 | none, and no approval check |
| 5 | `projects/ai-story-kit/deliver.sh` | AI story `-full.mp4` | none (advisory checks upstream) |
| 6 | `projects/_povfinal.sh` | POV final -> APPROVED FOR TRIALS | decode check only |
| 7 | `projects/_outro1s.sh` | re-outro'd reels | **blackcheck + length check (gating)** |
| 8 | `projects/_trials16-frameio.sh` | 16 podcast clips | size match only |
| 9 | `scripts/upload-variations.mjs` | a folder of cuts | none |
| 10 | `scripts/frameio-upload-carousels.mjs` | carousel PNGs | none (stills) |
| 11 | `scripts/frameio.mjs deliver` | legacy `uploadToFolder()` | none. It also splits parts evenly, which the lib header says is WRONG, and it does no verification. **Retire it.** |
| 12 | `scripts/icloud-ingest.mjs` | raw source footage | n/a (ingest) |
| 13 | `scripts/frameio-archive.mjs` | archive (not to be run unless Tal asks) | n/a |
| 14-16 | `scripts/_upload-drive-only.mjs`, `_upload-plan.mjs`, `_upload-root.mjs` | raw travel footage | n/a (ingest) |
| 17 | `scripts/_premiere-to-frameio.mjs` | Premiere packages | none |
| 18-19 | `scratch/replace.mjs`, `scratch/fio-test-sched.mjs` | one-offs (replace.mjs also **deletes** the old file) | none |
| 20-21 | `scripts/lib/frameio-deliver.mjs` `deliver()`, `scripts/lib/frameio.mjs` `uploadToFolder()` | the two primitives | **the primitives check nothing**, so any of the ~130 scripts that import the lib can upload ungated |

### Automatic checks and judgement calls

- **Automatic (exit code):**
  - selfreview: ASR flags and verify-cut
  - qa-final: resolution, length, black open, loudness, zero-caption beats
  - qa-look
  - qa-check: true peak, black/frozen frames
  - verify-captions
  - min-shot
  - check-beats
  - blackcheck
  - glitchcheck
  - hyperframes lint
  - title-captions trim check
  - engine.py asserts: missing photos, dark cards
- **Print-only:** caption-sync, framescan, cutscan, audioscan, glitchcheck and blackcheck as used inside renderq2.
- **Judgement:**
  - selfreview's contact sheet and the caption dump read as English
  - "opens on a human"
  - translated caption wording ("timing verified, wording unverified")
  - colour and skin tone (LESSONS 57: a contact sheet cannot see a range bug; 277 and 281 were colour errors)
  - "nothing negative"
  - diversity order (COMPILATION-ORDER)
  - every promise paid off on screen

### Bypasses

- `finish.mjs --force-deliver`: uploads despite QA flags. It is logged as `forced: true` and printed loudly.
- `finish.mjs --skip-qa`: skips QA but **still uploads if combined with `--force-deliver`**.
- `frameio-deliver.mjs --allow-any-folder`: lifts the folder lock. Studio, `deliver.sh`, `_povfinal.sh` and `_outro1s.sh` all pass it.
- Calling `frameio-deliver.mjs` or `deliver()` directly is itself a full bypass.
- `frameio-transcribe.mjs --force` and `transcribe-local.mjs --force` bypass the cache only, not QA.

### Proposal: one mandatory gate

**Command:**

```
node system/scripts/qa-gate.mjs <render.mp4> [--edit projects/<slug>/edit.json] [--cues cues.json] [--kind pov|story|podcast]
```

**Output:** it writes `<render>.qa.json` next to the render:

```
{ file, sha256, size, duration, probed_at, gate_version,
  checks: [{ id, tool, pass, severity, details, measured }],
  judgement: { contact_sheet, looked_at_by, wording_read: false },
  pass }
```

It exits 0 only when every hard check passes.

**Enforcement:** `deliver()` in `lib/frameio-deliver.mjs` refuses any `.mp4` / `.mov` unless:
- a `<file>.qa.json` exists,
- its `sha256` matches the file being uploaded,
- `pass` is true,
- and `judgement.looked_at_by` is set.

An `opts.ingest: true` flag is allowed only for the raw-footage uploaders (icloud-ingest, `_upload-*`, archive). This puts the gate in the one place every path goes through, so Studio, auto-deliver, the shell scripts and the scratch scripts all inherit it. Replace `--force-deliver` with `--waive <check-id> --reason "..."`, recorded in the JSON.

| Check | Existing script | Hard / warn | Status |
|---|---|---|---|
| Resolution 1080x1920, 30 fps CFR, H.264 + AAC 48 kHz | qa-final (resolution only) | hard | **fps, CFR, codec and sample rate are missing**: add an ffprobe check |
| Colour range `yuv420p` + `tv` + bt709 tags | none (CLAUDE.md §7 yuvj420p bug) | hard | **missing** |
| Length within the format's limits; not over 2 min unless the format allows it | qa-final | hard | exists |
| Black frames, none over 0.2 s except a last-second fade | blackcheck.sh, qa-final, qa-check | hard | exists; unify thresholds |
| Frozen frames | qa-check (freezedetect) | hard | exists |
| Flash frames / shots under 1.2 s | min-shot.mjs, framescan.py, title-captions trim check | hard (min-shot) | exists; framescan needs an exit code |
| Unplanned jump cuts (glitches) | glitchcheck.py, cutscan.py | hard for story | exists; cutscan needs an exit code |
| Loudness about -14 LUFS integrated (two targets exist today: -16 in qa-final, -14 in renderq2 and qa-check; **pick one**) | qa-final, qa-check | hard ±2 | exists, inconsistent |
| True peak ≤ -1 dBTP, no clipping | qa-check | hard above 0, warn above -1 | exists |
| Level jumps at joins, noise floor ridden up | qa-look | hard | exists |
| Clicks and hard drop-outs | audioscan.py | warn -> hard | **print-only**; add an exit code |
| Caption-to-speech sync | verify-captions.py, caption-sync.py, whisperx-align | hard | exists; caption-sync needs an exit code |
| Caption text matches speech (English sources) | verify-captions, selfreview ASR flags | hard | exists |
| Captions never overlap, one at a time | verify-captions | hard | exists |
| Caption inside the 9:16 safe area (not under the IG UI, not off-frame) | none (only `safe-area.ts` in Remotion; qc.sh prints caption y) | hard | **missing**: check cue boxes from `cues.json` / BUILD-LOG against the safe rectangle |
| Cut on a word: no clipped first or last word, 0.12 s pre and 0.45 s post-roll | verify-cut.mjs (via selfreview), title-captions | hard | exists for build-edit and title-captions; **missing for HyperFrames stories** |
| Unanswered question / dead air over 0.4 s | partly title-captions | warn | **partly missing** |
| Duplicate shots (same source range used twice) | none (LESSONS mentions repeats 39 times; scratch `repeats.py` exists) | hard | **missing**: hash the source id and range from the edit spec, plus a perceptual hash of keyframes |
| Duplicate render (already on Frame.io) | `delivered.json` lookup by sha256 | hard | **missing** (auto-deliver uses path + mtime) |
| Logo present, top right | none | hard | **missing**: template-match `assets/brand/social-accords-logo.png` in the region at x≈W-170, y≈190, sampled at 3 times |
| Outro present and 1 s | `_outro1s.sh` length math | hard | **missing as a standalone check** |
| Speaker on screen while captioned | check-beats.mjs | warn | exists |
| Opens on a human in 1.5 s | qa-final (luma only) | judgement | judgement |
| Subject size, no empty frames | qa-look, engine asserts | hard | exists |
| HyperFrames lint, runtime, contrast | `hyperframes check` in renderq2 | hard for story | exists |
| Disk ≥ 8 GB free before render | Studio `renderJob` | hard (pre-render) | exists in Studio only |
| Contact sheet looked at; wording read | selfreview output | **judgement, must be signed** in `judgement.looked_at_by` | missing as a record |

---

## PART C: backup

- **Remote:** `origin https://github.com/talthetraveler/VIDEO-EDITING.git`. It is PUBLIC according to CLAUDE.md and memory. I did not check this over the network. Memory note `no-github-push-for-now` (updated 2026-12-09) records that Tal chose to keep it public and should not be asked again.
- **Local HEAD:** `6cd5a2e`, 2026-12-01 ("LESSONS: a test edit uses the whole encounter").
- **Last pushed (`origin/main`):** `0f8f1be`, 2026-11-08. **Local is 53 commits ahead, 0 behind.** The push was paused from 2026-11-09 to 2026-12-09.
- **Uncommitted:** `git status --porcelain | wc -l` = **1376** with untracked directories collapsed. Expanded with `--untracked-files=all` it is **35,628**: 53 modified and 35,575 untracked files. **That is what `git add -A` would stage right now.**
- **Hooks:** none installed (`.git/hooks` holds only samples) and `core.hooksPath` is unset.
- **`.git` size:** 150 MB.

### What `git add -A` would stage (simulated with `--untracked-files=all`, nothing staged)

| Group | Files | Size |
|---|---|---|
| Python venvs and runtimes (`system/tools/sd-venv` 20,600, `system/tools/venv-dpdfnet` 6,003, `.tools/kokoro-runtime` 2,050, `.tools/yt-dlp` 1,061) | 29,728 | **536 MB**, including a 24 MB `.pyd` |
| Everything else | 5,893 | **963 MB**, of which **845 MB is 1,015 `.ttf` fonts** (`system/assets-fonts/`) |
| Total | 35,621 | **≈1.5 GB** |

The current `.gitignore` covers `.venv/` and `.venv-*/`. It misses `sd-venv/`, `venv-dpdfnet/`, `.tools/` and fonts.

### CLAUDE.md safety regex over the would-be-staged paths: **85 hits, so DO NOT PUSH as is**

- 35 `AI VIDEO STYLE COOL STORIES EDITED BY AI/daryl-davis/snapshots/final-review/*.png|jpg`: contact sheets and frames
- 22 `AI VIDEO STYLE COOL STORIES EDITED BY AI/daryl-davis/.thumbnails/*.jpg`
- 7 `AI VIDEO STYLE .../*-contact.png/` and `deploytlv-waze-sample-0N.png/` (directories named `.png`)
- 8 in `system/projects/_podcast-moments-2026-11-26` (transcript files)
- 8 in `skills/toolbox/motion-graphics-starter-kit`, 3 in `collage-broll-explainers`, 1 in `stockpile` (example images and GIFs)
- 2 in `system/bin/realesrgan` (sample images)

### Private content the regex does NOT catch

All of these would be staged:

- **People's words under other names** (the repo rule says transcripts are content):
  - 222 `words*.json`
  - 28 `_readback.txt` (Groq read-back of the finished audio)
  - 11 `phrases*.json`
  - 7 `.srt` / `.vtt` (for example `ahava-shabbat-food/premiere/AHAVA_V2.srt`)
  - 322 `cues*.json`, which are caption text; decide on these
- **Media hidden behind a second extension:** 93 files such as `*.wav.pre-glitch` and `_bak/voice.wav.pre-glitch` (12 MB of voice audio) that slip past `*.wav`.
- **Publishing and Frame.io state:**
  - `system/projects/_frameio/delivered.json` (tracked, modified: Frame.io file ids and view URLs)
  - `scheduled-queue.json`
  - `system/projects/_metricool-upload/` (224 files, including a 1.4 MB `frameio-tree.json` and an IG export)
- **Frame.io auth:** `system/projects/_frameio/.authorize_url` is tracked and modified (377 bytes). It holds only `client_id`, `code_challenge`, `state`, `scope`, `redirect_uri` and `response_type`. That is the PKCE challenge, not the verifier or a token, so the risk is low, but it is auth material and should be git-ignored and untracked.
- `system/scratch/` (24 files) hard-codes Frame.io account, folder and field ids.
- 95 `.bak*` files (33 of them `engine.py.bak-*`).

### Secret scan (content of every would-be-staged non-venv text file under 5 MB)

**Scope:** 5,890 files, the 53 modified plus every untracked non-venv file. The venvs (29,728 files of third-party library code) were excluded from the content scan; they must be git-ignored in any case.

**High-signal patterns** (shaped like a real secret value):

| Pattern | Files |
|---|---|
| `sk-…` (OpenAI-style) | 1: `system/projects/icloud-pov2/B4x.json`. **False positive**: the `sk-` sits in the middle of a random id string, not a key. |
| `sk_` (ElevenLabs), `gsk_` (Groq), `AKIA`, `ghp_`/`gh*_`, `xox*-`, `BEGIN … PRIVATE KEY`, literal `Bearer <long token>`, `"access/refresh/id_token": "<value>"`, `api_key/secret/password = "<16+ chars>"`, `X-Amz-Signature` / `Key-Pair-Id` signed URLs | **0** |

**Low-signal word hits** (name-only; all reviewed by file, none hold a value):

| Word | Files | What they are |
|---|---|---|
| `token` | 678 | mostly whisper "token" timing words in JSON |
| `secret` | 71 | |
| `api_key` | 55 | `engine.py` (+ 30 `.bak` copies), `apps/storyengine/*`: all read `os.environ["GROQ_API_KEY"]` / `ANTHROPIC_API_KEY` |
| `Bearer` | 50 | builds `"Bearer " + k` from the environment |
| `.env` / `rclone.conf` / `credentials.json` | 34 | references to the file names, not the files |
| `password` | 2 | `REPOS.md` and `copy-video-style/setup.md`, both prose ("password-protected archive") |

**Secret files present in the would-be-staged set:** none. There is no `.env`, `rclone.conf`, `credentials.json` or `token*.json`. `system/.env` and `system/bin/rclone*/` are already ignored. The only auth-shaped file is `_frameio/.authorize_url` (see above).

**Verdict:** no secret values would be pushed. **The push is still blocked** by media, frames, transcripts and the 1.5 GB of venvs and fonts listed above.

### Recommended backup plan

1. **Keep the GitHub repo public, as Tal decided.** Treat it as the "system" backup only. Its rule stays "nothing private, ever", enforced by a hook rather than by memory.
2. **Put private text in a separate private backup.** This covers transcripts, `words.json`, `_readback.txt`, `.srt`, `delivered.json` and the metricool tracker. Use a private Frame.io folder (`SYSTEM BACKUP/`) or a second private git repo, pushed with the same hook but a different allow-list. Do not mix the two in one repo.
3. **Install the pre-push hook below.** CLAUDE.md's grep only runs if someone remembers to run it; the hook runs on every push.
4. **First push after the pause:**
   1. add the `.gitignore` lines;
   2. `git rm --cached` the tracked files that are now ignored (`.authorize_url`, `delivered.json`, `scheduled-queue.json`);
   3. run `git status --porcelain --untracked-files=all | wc -l`, which should drop to roughly a few hundred;
   4. stage, run the hook by hand, push.
5. **Rotate Frame.io and Groq credentials only if the scan above found a hit in history.** Nothing was pushed in this audit.

#### Draft `.gitignore` additions (NOT applied)

```gitignore
# ---- 2026-12-09 audit: runtimes that escaped `.venv*`
system/tools/sd-venv/
system/tools/venv-*/
**/*-venv/
**/venv/
.tools/
system/tools/pexels-cache/
# ---- 845 MB of fonts (restorable from Google Fonts / assets list)
system/assets-fonts/
*.ttf
*.otf
*.woff
*.woff2
*.zip
# ---- media hiding behind a second extension
*.pre-glitch
*.mp4.*
*.mov.*
*.wav.*
*.mp3.*
*.m4a.*
**/_bak/
*.bak
*.bak-*
# ---- frames and contact sheets anywhere, not only under system/projects
AI VIDEO STYLE COOL STORIES EDITED BY AI/
**/.thumbnails/
**/snapshots/
**/*contact*.png
**/*contact*.jpg
**/*-sample-*.png
# ---- people's words under other names
**/words*.json
**/phrases*.json
**/_readback.txt
**/*.srt
**/*.vtt
**/_capverify/
system/projects/_podcast-moments-*/
# ---- Frame.io / publishing state and auth
system/projects/_frameio/.authorize_url
system/projects/_frameio/delivered.json
system/projects/_frameio/removed.json
system/projects/_frameio/scheduled-queue.json
system/projects/_frameio/approve-picks.json
system/projects/_metricool-upload/
system/scratch/
# ---- QA reports may embed frames/paths of people
**/*.qa.json
```

(Decide on `cues*.json`. They are published caption text for approved videos but raw words for unapproved cuts. The safer default is to add `**/cues*.json`.)

#### Draft pre-push hook (NOT installed)

Save it as `.githooks/pre-push`, then run `git config core.hooksPath .githooks`. Keep the hook in the repo so it is versioned.

```bash
#!/usr/bin/env bash
# Refuses a push that carries media, frames, transcripts, auth state or secrets.
# Public repo: talthetraveler/VIDEO-EDITING. Bypass ONLY with Tal's say-so: git push --no-verify
set -u
ZERO=0000000000000000000000000000000000000000
MEDIA='\.(mp4|mov|m4v|mkv|avi|webm|mp3|wav|flac|m4a|aac|jpg|jpeg|png|webp|gif|heic|ttf|otf|zip|pyd|dll|exe|bin|onnx|pt|safetensors)$|\.(mp4|mov|wav|mp3)\.|\.pre-glitch$'
CONTENT='transcript|/words[^/]*\.json$|/phrases[^/]*\.json$|_readback\.txt$|\.(srt|vtt)$|/_look/|/contact/|/_review/|/snapshots/|/\.thumbnails/|(^|/)\.env($|\.)|rclone\.conf|credentials\.json|token[^/]*\.json$|\.authorize_url$|delivered\.json$|_metricool-upload/|sidequester-kit|PRIVATE-RULES|\.local\.md$'
SECRET='sk-[A-Za-z0-9_-]{20,}|sk_[a-f0-9]{40,}|gsk_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|xox[abpors]-[A-Za-z0-9-]{10,}|BEGIN ([A-Z]+ )?PRIVATE KEY|Bearer [A-Za-z0-9._~+/-]{25,}|"(access|refresh|id)_token" *: *"[^"]{20,}"|(api_?key|client_secret|secret|password)[A-Za-z_]* *[:=] *["'"'"'][A-Za-z0-9_./+=-]{16,}|X-Amz-Signature=|Key-Pair-Id='
MAXKB=2048
fail=0
while read -r lref lsha rref rsha; do
  [ "$lsha" = "$ZERO" ] && continue                       # branch delete
  if [ "$rsha" = "$ZERO" ]; then range="$lsha"; base=$(git hash-object -t tree /dev/null)
  else range="$rsha..$lsha"; base="$rsha"; fi
  files=$(git diff --name-only --diff-filter=ACMR "$base" "$lsha")
  while IFS= read -r f; do
    [ -z "$f" ] && continue
    if echo "$f" | grep -qiE "$MEDIA|$CONTENT"; then echo "BLOCKED (path): $f"; fail=1; continue; fi
    kb=$(( $(git cat-file -s "$lsha:$f" 2>/dev/null || echo 0) / 1024 ))
    [ "$kb" -gt "$MAXKB" ] && { echo "BLOCKED (size ${kb} KB): $f"; fail=1; continue; }
    if git show "$lsha:$f" 2>/dev/null | grep -IqE -- "$SECRET"; then
      echo "BLOCKED (secret pattern, value not shown): $f"; fail=1; fi
  done <<< "$files"
  n=$(git rev-list --count $range 2>/dev/null || echo "?")
  echo "pre-push: checked $(echo "$files" | grep -c .) file(s) in $n commit(s)"
done
[ $fail -ne 0 ] && { echo "pre-push: REFUSED. Unstage/ignore the files above (never print or paste the secret)."; exit 1; }
exit 0
```

(The hook checks file contents with `git show <sha>:<path>`, so it sees what is actually pushed rather than the working tree. It prints file paths only, never the matched value.)

---

## PART D: recurring failure points

Sources: `skills/tal-video-editor/LESSONS.md` (5,483 lines, about 340 entries) and the memory notes `render-one-queue`, `render-disk-and-roottsx`, `nothing-kept-local`, `never-empty-screen` and `cuts-never-wrong`. The counts are keyword hits in LESSONS.

| # | Failure mode (hits) | Caught automatically now? |
|---|---|---|
| 1 | **Colour, range or HDR** (136): yuvj420p full range, washed-out HDR->SDR (277), red-orange skin from a LUT fitted to the wrong source (281), grade boosted everything (63) | **Partly.** build-edit forces tv range and Studio tone-maps, but **no gate probes `pix_fmt` or `color_range` on the final**, and skin tone is judgement only (LESSONS 57: a contact sheet cannot see it) |
| 2 | **Black or empty screen** (66) | **Yes for AI stories at build time** (engine asserts missing photos and dark cards) and **at render** (blackcheck). Advisory inside renderq2; gating only in `_outro1s.sh` and qa-final's opening check. **No gate on the Studio or POV path.** |
| 3 | **Loudness and level jumps** (64): "the audio was so bad" | **Measured** by qa-final, qa-look and qa-check, but none of them runs on the Studio, POV or story delivery paths. Two different targets exist (-16 and -14). |
| 4 | **Flash frames, glitches, stray frames** (54) | **Yes in title-captions** (refuses to render) and **min-shot and glitchcheck** (exit 1), but they are only run by hand or advisory in renderq2. framescan and cutscan are print-only. |
| 5 | **Resolution** (49): a 540x960 `--hq` stitch shipped | qa-final checks it, but only when someone runs qa-final. |
| 6 | **A gate that passed without checking** (LESSONS 26, 53, 59) and instruments that condemned good work (39) | **Partly.** selfreview now says when it found nothing to check. There is no control test in CI. |
| 7 | **Logo missing or wrong** (45; LESSONS 157, 158, the 2026-10-27 lesson) | **No.** stamp-logo runs in Studio and `_povfinal.sh`, but nothing verifies the logo is in the render. |
| 8 | **Duplicates or repeats** (39): same shot twice, repeated caption | qa-look catches repeated captions; **duplicate shots are not checked.** |
| 9 | **Caption drift and sync** (23) | verify-captions and whisperx-align gate it; caption-sync is advisory. selfreview prints captions for reading. Translated wording stays judgement. |
| 10 | **Cut-off words** (20): "never cut anyone off" | verify-cut via selfreview (finish.mjs only) and title-captions. **Not checked for HyperFrames stories, Studio renders or `_povfinal`.** |
| 11 | **Disk full / ENOSPC** (14): corrupt renders, Root.tsx truncated | **Partly.** Studio refuses below 8 GB, proj-render sweeps `%TEMP%/remotion-*`, and auto-deliver skips files with no moov atom. renderd and renderq2 do not check free space. Nothing-kept-local deletes are enforced in Studio and `deliver.sh` only after a verified upload. |
| 12 | **CPU overload and hung renders** (9; render-one-queue) | **Yes, mostly.** There is a single `renderd.sh` runner, it waits on chrome-headless, render-watchdog kills hangs after 10 minutes, and there are timeouts of 900 s on check and 3600 s on render. The rule "agents never render" is policy, not enforced: nothing stops a second `renderq2.sh`. |
| 13 | **Stale or old version sent or uploaded** (7; LESSONS 284: fixed copy never re-sent; hanukkah fell back to an old draft) | **Partly.** renderq2 does `rm -f draft.mp4` and Studio keeps one review per video. **auto-deliver would upload every mp4 in a project folder**, so it is a live risk if anyone runs it. |
| 14 | **Uploading before approval** (LESSONS 33, 50, 77) | **No technical gate.** finish.mjs, Studio, auto-deliver and every shell uploader do not check for an approval record. Only `frameio.mjs deliver` refuses filenames that look like reviews, and it is the legacy path. |

### The three changes that would catch most of this

1. Move the gate into `deliver()`, requiring a passing `<file>.qa.json` whose sha256 matches the file.
2. Make blackcheck, glitchcheck, audioscan, framescan, cutscan and caption-sync exit non-zero, and make `renderq2.sh` stop on failure instead of piping to `tail`.
3. Add the missing probes: fps/CFR/codec, `pix_fmt` / `color_range`, logo template match, safe-area boxes, duplicate shots, and a single loudness target.
