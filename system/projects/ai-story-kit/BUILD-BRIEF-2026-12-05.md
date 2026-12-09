# BUILD BRIEF - AI story / AI explainer videos at Tal's level (2026-12-05)

Every builder reads this whole file first. Tal: "you should be making the most high quality AI explainer videos ... make sure they're the best."

## Read before anything
- `skills/tal-video-editor/formats/ai-explainer.md` (top CURRENT RECIPE, sections 0, 1, 4b BUILT, 6) and
  `formats/ai-story-reel.md` (top CURRENT RECIPE). `formats/IMPLEMENTATION-AUDIT.md` if it exists (what is built, exact syntax).
- The bottom of `skills/tal-video-editor/LESSONS.md` (every entry dated 2026-12-05 is a rule from Tal or a review).
- `system/projects/REVIEW-2026-12-05.md` - an independent review of our last three videos: do NOT repeat any defect in it.
- Working examples (story.py specs): `system/projects/ai-story-md-motivator/v1/story.py` (person-explainer, cold open on his voice,
  wcards, counters, MUSIC_CUES), `ai-story-hanukkah/v1/story.py` (real news footage, flags, art, quote card),
  `ai-story-thaha-sarah/v1/story.py` (cut-out pop-in hook `_pop/make_pop.sh`, Malayalam bites).
- If a reference study `assets/references/ig-DgGWaDZRkwD-2026-12-05/NOTES.md` exists, it is "Tal's level target": apply its gap list.

## The bar (measured on the references; the review found ours short on every one)
1. **Pace 40-60 cuts/min**, median shot ~1 s. No shot over ~3 s unless a face is doing the work. A long on-camera bite gets
   B-roll cut over its middle (the speaker on camera first and last).
2. **Hook in 2 s**: the most surprising true picture + a number or a contradiction. The most surprising beat of the story goes
   IN the hook, and the body never repeats it.
3. **Proof on screen for every claim**: real footage first, a real article/document/UI screen (`fx/clipping.py`,
   `fx/socialcard.py`, `fx/retroscreen.py`), every number its own counter (`count:cap|...`) or card. AI stills only where no real
   picture can exist (realistic, no faces; `scratchpad`-style Agnes prompts: film still, no text) - mark them "AI IMAGE".
4. **Real voices**: the person says the key line on camera (exact in/out from word timings, 0.12 s before the first word,
   ~0.45 s after the last, and CHECK the next word so a bite never runs into an interviewer). Foreign-language bites: captions are
   the publisher's English translation, timed evenly over the speech (whisper word times on non-English audio are garbage).
5. **Sound shape on every video**: `MUSIC_CUES` + `MUSIC_AUTO = True` (musicshape.py): silence or a cut before the turn, a boom on
   the name reveal, sub-drops under counters, return on the payoff. Voice >= 10 dB over the bed in speech.
6. **Captions**: `CAPLOOK = "arno"` (Tal's house: white serif line + gold Anton key word, MIDDLE of frame; only the hook's pop-in
   shots get `captop`) unless the story calls for `"obsession"` + `CAPBLUR = True` (word-on-the-word, Deploy-like). Key word = the
   word that carries the beat; never a faith or a people alone as the big word (exception: the Arno pop-in pair). Never a white
   caption over a white card (`nocap`). Faces never under a caption (`caplow`/`captop`, check stills).
7. **Flags**: every country named gets its flag sticker (`cuts:cut_xx`; make stickers like `ai-story-hanukkah/v1/photos/cut_bh*.png`
   from flagcdn.com PNGs). Key names get the big gold word. No Palestinian or political flags.
8. **Clean frame**: avoid blur bars where possible (crop above burned-in captions, or choose clips without them); band mode only for
   true landscape/low-res sources; no third-party logos (crop or delogo); name chips (`WHO`) under ~30 characters.
9. **Story**: Tal's scriptwriting rules (`skills/toolbox/tal-scriptwriting/SKILL.md` section 4 hard rules): ~150-170 narrated words,
   60-80 s total, no fact twice, no filler ("you won't believe", "something crazy"), ending pays off the hook, nothing negative
   about Israel, no politics, warm. Fact ledger `script.md`: every line with its source; uncertain facts are attributed ("he says")
   or cut.
10. `NO_GLOW = True`, `LOOK = "deploy"`, `GOLD = "#E0B056"`, voice George `JBFqnCBsd6RMkjVDRZzb` at SPEED 1.1, music via
    `pickmusic.py` from the Drive library (pick by mood; say why).

## How to build (never render the full film - the main session renders one at a time)
- New folder: `bash system/projects/ai-story-kit/new.sh ai-story-<slug> v1`. Footage/research in `A:/CLAUDE WORK/<slug>/`
  (C: is limited). TEMP=TMP=A:/_work/tmp. `export PYTHONUTF8=1; set -a; . system/.env; set +a` (never print keys).
- In `system/projects/ai-story-<slug>/v1`: write story.py + script.md, then `python ../../ai-story-kit/voice.py`,
  `prep.py`, `engine.py`, `musicshape.py`, `node ../../ai-story-kit/jscheck.mjs index.html`. Check words.json has no empty segment.
- CHECK BEFORE HANDING OVER: a still of EVERY clip crop (look: faces, logos, burned captions, watermarks); every source file's
  video duration covers its range (one download had 6 s of picture and 15 s of audio); the engine summary line (aim 40+ cuts/min);
  musicshape's voice-over-music line (>= 10 dB). You may run ONE short `HOOK_ONLY=8` test render of the hook
  (`HF_VIDEO_COVERAGE_THRESHOLD=0 npx --yes hyperframes@0.8.133 render -q draft -o _hook.mp4`) and look at its frames - only if no
  other render is running (check `tasklist | grep -i chrome-headless` count); never the full film.
- Do NOT edit engine.py, musicshape.py, fx/*.py or any other story's folder. No git push. No posting.
- Hand back: what the story is, the hook, length + cuts/min from the engine line, every caveat (rights, single sources,
  uncertain facts), and the exact render command line for the main session.

## UPDATE (later 2026-12-05): TAL'S LEVEL TARGET measured (assets/references/ig-DgGWaDZRkwD-2026-12-05/NOTES.md - read it)
@founded, 78 s: **67 cuts/min, median shot 0.92 s, full-bleed 9:16 on every shot, hard cuts.** A picture for almost every noun,
mostly MOVING footage (stock/AI video/news/the subject's own clips) - plan ~80-90 shots for 75 s. Narrator 188 wpm, no pause over
0.2 s (keep SEQ gaps small). Captions: one small line at y 0.50, word on its onset (closest built: CAPLOOK "obsession" + CAPBLUR;
use it for explainers unless the story is an Arno-style story). Red cards (wcard red) as the spine for turns and every year/date.
Article proof with a punch-in and a red underline. Impacts on each person's introduction, on dates and on the end (MUSIC_CUES
boom). Music: thin under backstory, near drop-out under the obstacle, full return on the turn, stop dead on the last word.
The ending reuses the hook's own pictures. Never alter a real document's numbers (the reference faked a Forbes figure - we put
counters in the caption or on our own card).

## UPDATE 2 (Tal, evening 2026-12-05) - OVERRIDES the caption/card lines above
- Captions: `CAPLOOK = "rolefont"` (FOUNDED's line), not arno / obsession / Deploy boxes. `CAPBLUR = True` optional.
- Cards: Social Accords YELLOW `wcard:#FACC27[:Text]` - never `wcard:red` / `deep` / orange ("Deploy colours are orange, Social Accords is yellow").
- Copy FOUNDED (assets/references/ig-DgGWaDZRkwD-2026-12-05/NOTES.md) in every detail: captions, music shape, graphics, grade, impacts.
  4 portraits of the subject on the name (shares -0.22 each). `GRADE = True`, `IMPACTS = True`, `SNAPCUTS = True`, `PACE = (45, 60)`.

## UPDATE 3 (2026-12-06) - READ THIS BEFORE BUILDING. Tal: "before you show them to me, make sure you fix them up because there's glitches"
Series: Tal's new series idea "The Story You Never Knew" - every episode opens on something billions of people recognise (a brand,
an app, a vaccine, a film) and reveals the human story behind it. Celebrate Jewish contributions and humanity; never political.
- A: (external drive) is UNPLUGGED. Put footage/research in C:/Users/taldo/claude-work/<slug>/ (C: has ~35 GB free; keep each
  story under ~2 GB). YouTube blocks yt-dlp with a bot check (don't try to get around it); archive.org, Dailymotion (API search +
  yt-dlp: FRANCE 24, DW, AFP, euronews), Wikimedia Commons, Library of Congress, C-SPAN, PBS, and the subject's own sites work.
  The Drive music library is on A:: reuse an already-levelled bed from another story's sfx/ (say which and why) if you can't pick.
- The engine changed today (read the 2026-12-06 entries at the bottom of skills/tal-video-editor/LESSONS.md). Captions: rolefont puts
  every on-camera bite (refs b_*) in the low slot automatically; add `caplow` to every other face/close-up shot; phrases butt;
  cards never sit empty. No halftone, leaks, whooshes or counter ticks in this look. SNAPCUTS shifts only bite in-points.
- GLITCH GATE before you hand back (each of these was a real glitch Tal saw tonight):
  1. `_eng.log` has no "WARNING overrun" (a clip playing past its file end freezes).
  2. `python ../../ai-story-kit/inpoints.py` in the v1 folder: no source cut inside or within 2 frames of any played range
     (a cut inside a source clip = a 1-3 frame flash of the wrong picture). Real camera motion is fine - LOOK at a strip.
  3. Every src clip: ffprobe color_transfer is NOT arib-std-b67/smpte2084 (HDR crashes the render) - tone-map to bt709 if so.
  4. No caption over a face (check stills at the caption line), no two captions overlapping in index.html (> 0.02 s).
  5. A `count:` counter never restarts under a caption. Counter text fits 1000 px.
  6. Look at frame 0 of EVERY clip in-point: no dissolve from a previous scene, no burned subtitle/logo/watermark popping in.
  7. Bites: no clipped first/last syllable, nobody else's voice at the edges, lip sync = data-media-start matches.
- NEVER render or run hyperframes. Hand back the build + the gate results; the main session renders and checks every frame.
