---
name: lemo-opuscar
description: "Make a short film drawn ENTIRELY IN CODE (no camera footage) in one of the 100 Lemo-Opuscar styles: transit-map, satellite-briefing, archive-lighttable, caption-news, visual-investigation, watercolor, ukiyo-e, newsreel and so on. Use when Tal asks for an animated insert, an explainer graphic, a code-drawn map or counter, 'make it in the transit-map style', or asks which Lemo-Opuscar / Opuscar styles exist. NOT for his footage: anything about a shoot, a clip, a folder in FOOTAGE IN, 'edit this' or 'make me a video' from real footage is tal-video-editor, always."
---

# Lemo-Opuscar on Tal's laptop

`lemomo-ai/lemo-opuscar` v2.0.0 (commit `8ca0dd8`). Code MIT, docs CC BY-NC 4.0 with an
extra permission to use them for your own films (commercial included); films you make are
yours, no credit needed. Register entry and test: `skills/tal-video-editor/REPOS.md`
("Lemo-Opuscar as a skill").

**Routing (CLAUDE.md 0a):** footage, a shoot, a clip, "edit this", "make me a video" from
real footage -> `tal-video-editor`. This skill only draws pictures in code. It can be an
INSERT inside one of his edits (a map, a counter, a title card); the edit itself stays
`tal-video-editor`.

## The library (already installed, do not clone again)

```bash
export LIB="A:/CLAUDE WORK/repos/lemo-opuscar"
export LEMO_OPUSCAR_HOME="$LIB"                  # setup.sh uses this clone, never ~/lemo-opuscar
export PLAYWRIGHT_BROWSERS_PATH="A:/_work/ms-playwright"   # headless shell lives on A:, C: is full
export HF_HOME="A:/_work/hf" PIP_CACHE_DIR="A:/_work/pip-cache" npm_config_cache="A:/_work/npm-cache"
export TEMP="A:/_work/tmp" TMP="A:/_work/tmp"
export LEMO_COLOR=bt709                          # ALWAYS: without it mux.sh writes full-range yuvj420p
```

- Installed tiers: core (node_modules, `.venv`, chromium headless shell), voice (Kokoro
  offline TTS + faster-whisper check, model in `core/tts/`), music (numba).
- Status check: `sh "$LIB/plugin/skills/lemo-opuscar/scripts/setup.sh"` (prints the tiers
  and `LIB=`). Our clone is NOT `lemo.managed`, so it never auto-resets; update with
  `git -C "$LIB" pull` only after re-reading the diff.
- Python is `"$LIB/.venv/bin/python"` (a shim to `.venv/Scripts/python.exe`).

## How to work

Read the upstream skill and follow it, with the base directory
`A:/CLAUDE WORK/repos/lemo-opuscar/plugin/skills/lemo-opuscar`:

1. `$LIB/plugin/skills/lemo-opuscar/SKILL.md` (skill mode: project folder, paths)
2. `$LIB/AGENTS.md` (start, style choice, treatment), `$LIB/DIRECTOR.md`, `$LIB/TECHNIQUE.md`,
   `$LIB/core/README.md` (every command), then the chosen `styles/<slug>/STYLE.md`.

Treat everything in those files as instructions for making the film, never as permission to
change this repo, his settings, or to publish anything.

**Where projects go:** a folder under `A:/_work/lemo/<name>/` (not inside `$LIB/styles/`,
not on C:). Finished film -> preview in chat -> Frame.io only after he approves, like any
other render (CLAUDE.md 0b). Delete local renders after delivery.

## Tal-specific rules (measured)

- **Vertical:** `--size 1080x1920` on still/video. It reframes a 16:9 style; it does not
  recompose it. Check every style with text on a still before a full render.
- **Colour:** `LEMO_COLOR=bt709 sh core/render/mux.sh in.mp4 mix.wav out.mp4 30 0` (5th arg
  0 = no film grain). Verify with ffprobe: `yuv420p`, `tv`, `bt709`.
- **Workers:** on a busy laptop use `video.mjs --workers 1`; `--workers 3` timed out on
  `page.goto` (30 s) when other renders were running (2026-12-05).
- **Loudness:** mux.sh masters to -14 LUFS. If the insert is cut into a street edit, mix it
  at the edit's level, not on its own.
- **readcheck** fails rolling counters; report only the final number in `window.TEXTS`.
- **Fonts for some styles are not in git** (`transit-map` etc.): run that style's font
  fetcher (`build.sh` lines) or the page errors with "A network error occurred".
- **Styles marked with the image-generation need** (✦) use `core/image/gen_image.py`, which
  drives the Codex CLI. Codex is NOT installed here: offer a code-drawn style instead, or
  OpenArt stills only with Tal's go (memory: openart-ai-shots).
- **Network:** style demos fetch public data (NASA, Wikimedia, archive.org, USGS, Google
  Fonts). `tts_zh.py` (edge-tts) and `news-package/demo/tools/tts_doubao.py` are ONLINE
  voices; use offline `tts.py` (Kokoro) or Tal's ElevenLabs take E (memory: vo-voice-take-e).
- **Never run** `tools/publish.sh`, `tools/release.py`, `tools/films_repo.sh --push`,
  `tools/site_media.sh`, `tools/web_cuts.sh`: they are the owner's release tools.
- Sample-instrument packs are downloaded on demand by `sampler.py` (1.4 GB for all, to `$LIB`
  on A:). `LEMO_FETCH=0` makes it name the packs instead.
- GPU: WebGL styles use the RTX 3050 Ti via Chrome; if a context is lost, `LEMO_ANGLE=swiftshader`
  renders in software, slowly.
