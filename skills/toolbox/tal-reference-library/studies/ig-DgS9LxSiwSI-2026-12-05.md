# ig-DgS9LxSiwSI — "Palmer Luckey's Hawaiian shirts" (@usvchq "USVC", 28 Nov 2026) — MEASURED 2026-12-05

Tal sent it as a reference for AI explainer / AI-voice story reels ("deeply analyze ... every small little detail ...
the captions, the colors, the fonts, everything ... every sound effect").
**Important: this one has NO narrator and NO AI voice.** It is one real person (Palmer Luckey) telling his own anecdote
from a stage talk, and the edit turns his sentence into an illustrated story. It belongs in the explainer family because
of the B-roll language (fake retro computer screens, archive, period portraits), not because of the voice.

Files here: `ref.mp4` (720x1280, 30 fps, VP9, 8.2 MB, IG download), `info.json`, `words.json` / `words.txt` (Groq
whisper-large-v3), `sheet.jpg` (2 fps), `cuts.txt` (ffmpeg scene>0.25, over-fires on motion), `scenes-adaptive.csv`,
`strip-hook-30fps.jpg` (frames 0-77), `strip-calendar-30fps.jpg`, `strip-caption-swap.jpg`, `frame-photocard-texture.png`
(full-res, shows the scanline texture, RGB split and bottom gradient), `frames-broll.jpg`, `spec-music-stem.png`.
Work files (10 fps strips of the whole reel, demucs stems, full-res frames): `A:/CLAUDE WORK/explainer-refs/DgS9LxSiwSI/gh/`.

**What was actually done:** looked at every 3rd frame of the whole reel (10 fps strips) and every frame of 6 passages;
two scene detectors (PySceneDetect adaptive = 34 cuts, content -t 27 = 29) then a hand count from the strips (detectors
miss the 2-5-frame photo flashes); sampled caption/texture pixels on full-res frames; rendered candidate fonts beside the
caption; word timings; demucs voice/music split, ebur128, beat tracking, onset list, music-stem spectrogram with the cuts
drawn on. I cannot hear: sound is measured, not listened to.

## Numbers
| | |
|---|---|
| Account | USVC `@usvchq` (a venture fund's page). 31,650 likes, 276 comments (info.json; no view count) |
| Post text | "Billions later, Palmer Luckey still wears his dad's Hawaiian shirts." |
| Length | 41.28 s, 30 fps, 720x1280 |
| Voice | Palmer himself, real (F0 median 157 Hz, 2.5 st sd). 183 words = **266 wpm**; longest gap between words **0.34 s** in 41 s of a live talk = every pause was cut out (jump cuts hidden under B-roll and punch-ins), possibly also sped up (not provable) |
| Shots | **51 by hand = 73 cuts/min**, median 0.70 s, 20 shots of 0.25 s or less (the photo flashes). Detector-only: 35 shots, 49/min |
| Longest shot | 3.87 s — the speaker, tight, on the punchline "and everyone gave me a hard time and said, wow Palmer, money's changed you" (33.5-37.4) |
| A-roll share | ~45 % of the runtime is the speaker on stage; ~55 % illustration |
| Loudness | -14.1 LUFS, LRA 2.7 LU, TP +0.1 dBFS (IG-normalised, LESSONS 58). Voice stem -14.5 LUFS, music stem -25.1 LUFS = **music ~10.6 LU under the voice, flat, never ducked** |
| Music | one continuous electronic bed, ~129 BPM, steady sub-bass + 8th-note hats + sustained synth; highs open up at 36.5 s ("And so I decided...") — the only section change. Cuts are NOT on the beat (15 % within 50 ms of a beat vs 23 % by chance) |

## Structure (beat by beat)
1. **Hook 0-2.3 s, a premise + a visual flood:** "People often know I wear a lot of Hawaiian shirts." 0.57 s on the speaker,
   then **8 different photos of him in 8 different Hawaiian shirts in 1.0 s** (5/5/3/5/2/5/5 frames). The montage is the
   proof of the claim and the scroll-stopper.
2. **The wrong guess 2.3-4.4:** "A lot of people think I chose it because I'm a fashionista or something" — a Windows-98
   Notepad pops onto a photo of him and the words type themselves; on "It's not that" the word *fashionista* gets
   selected (blue) as if about to be deleted.
3. **The real reason 4.4-13.7:** "my dad was a car salesman my whole life" — a 90s studio portrait of the dad (push-in),
   a motion-blurred car whip, VHS car-lot footage, a red sports car at a brick dealership; "six days a week ... wear a
   suit" — the dad in a suit in the showroom; "on his one day off" — a Windows "Date and Time Properties" calendar (May
   1999) where the selected day steps 10 → 16 like someone clicking through the week.
4. **Hand-me-downs 13.5-24.8:** archive video of teenage Palmer in red Hawaiian shirts, a photo that resolves from blur,
   a 6-shot conference montage on "through my teenage years", the teen photo with his handheld console mod.
5. **Oculus 24.5-29.9:** archive clip at his desk, the Rift prototype photo, "so I still was wearing Hawaiian shirts" =
   a white page with a framed photo card that flips through 7 pictures of him (3-6 frames each).
6. **The sale 29.6-31.8:** an Internet Explorer window on the XP Bliss desktop showing Wikipedia "Facebook acquisition of
   Oculus VR", punch-in, "approximately $2 billion" selected blue.
7. **The punchline 31.9-37.1:** back on the speaker and STAY there (3.9 s, the longest shot) — the joke is his face.
8. **Resolution 37.2-41.3:** "I decided I was going to keep wearing Hawaiian shirts" over a 2014-era Google News results
   page for "palmer luckey" (punch-in, scroll, mouse cursor) full of him in Hawaiian shirts; ends on the speaker:
   "to remember where I come from." **No end card, no CTA, no logo sting** — it just stops on the last word.

## Pictures — what each is and where it likely came from
- **A-roll (real):** a conference talk on a stage, yellow-green shirt, handheld mic, dark maroon backdrop, blue stage
  front with an "A" logo and Chinese characters (an event in Taiwan, going by the backdrop). Old, soft source, upscaled:
  orange halo/ringing along edges (sharpen/AI-upscale artefact). **Reframed constantly:** wide, tight, and an eased
  zoom-out from tight to wide over 10 frames at the start of a segment (11.73 s, frames 352-362).
- **Real photos of him** (~20 shots): press portraits, conference stills (Web-Summit-style backdrops), the Rift-on-head
  photo, the handheld-console photo. No credits on screen.
- **Archive video** (real): teenage Palmer walking through a door, talking in a red shirt, at his desk (early Oculus).
  Grainy, 4:3-era, cropped to fill.
- **Period portraits of the dad — probably AI-generated** (two: 90s studio portrait on a mottled brown backdrop; in a
  brown suit in a car showroom). No public photos of his father are known and both have the clean "90s portrait"
  AI look. Not provable; treat as medium confidence.
- **Stock/archival 80s-90s footage** of car lots and a dealership (warm, VHS-soft, a red convertible).
- **Mock retro computer screens (built, not screen-recorded):** Win98 Notepad with typed text, WinXP Date/Time dialog,
  IE + Wikipedia on the Bliss wallpaper, an old Google News layout. They animate **on twos/threes** (the calendar zoom
  steps every 2-3 frames; the selection dot jumps a day every ~3 frames), which reads as old-computer, not motion design.
- **Photo-card carousel on white:** one framed photo (~78 % W, centred at ~0.50 H) on a pale-grey page, swapping picture
  every 3-6 frames.

## Captions (measured on full-res frames)
- **Font:** a Helvetica-class neo-grotesque **Bold** with **tight tracking (~-4 %)** — matched against Arial Bold, Inter
  Bold and Segoe UI Bold; **Arial Bold / Helvetica Neue Bold with -4 % letter-spacing is the match** (comparison render in
  the A: work folder). Not Inter (Inter's a/r differ).
- **Size: small.** Ascender-to-baseline 32 px on 1280 → font ≈ 44 px at 720 = **0.061 W (≈66 px at 1080)**. Width of a
  3-word chunk 0.33-0.50 W.
- **Case:** lower case, sentence capitals kept where a sentence starts ("People often know", "It's not that", "As a
  result", "And so"), proper nouns capitalised ("Hawaiian", "Oculus", "Palmer"). **No punctuation at all.**
- **Colour:** #FEFDFB (near-white, a hair warm). **No outline, no box, no shadow** that can be measured — it relies on
  the dark bottom gradient and the dark A-roll background.
- **Position:** centred, **top of caps at y=774/1280, centre 0.617-0.621 H, baseline ≈ 0.63 H** — on every shot, A-roll
  and B-roll alike (it does not move to dodge faces).
- **Chunks:** 1-4 words, mostly 2-3 ("he would work" / "six days a week" / "wear a suit" / "Hawaiian shirts"). One
  chunk on screen at a time.
- **In/out:** **hard cut, no animation** — chunk swaps on a single frame, on the first word's onset (frame 242 = 8.067 s,
  "six" starts 8.08 s). Captions run straight across picture cuts (the chunk does not restart on a cut).
- **Emphasis:** none in the captions. Emphasis is done by the *screens* (the blue text selection on "fashionista" and
  "$2 billion").
- **Captions switch OFF whenever a text-carrying screen is up** (Notepad, calendar, Wikipedia, Google News): the screen
  IS the caption. ~9 s of the 41 s have no caption (frames 57-128, 307-351, 891-956, 1122-1211).

## Finish / colour / overlays
- **Global CRT-style texture:** a fine **vertical stripe pattern with a 4 px period at 720 (≈6 px at 1080)**, ±3/255,
  over every frame (aperture-grille look), plus a weak horizontal component. Clearly visible on flat areas.
- **RGB split / chromatic aberration** ~2-3 px on hard edges (cyan fringe on the left edge of the photo card, red on the
  right).
- **Bottom gradient ("black floor"):** from ~0.66 H to the bottom, luminance falls linearly to ~22 % (measured on the
  white page: 175 → 38 / 255). On every B-roll shot.
- **Logo:** "USVC" in a bold grotesk, white, top-left (x≈32-140, y≈85-118 of 720x1280), on every shot, in a blend mode
  (overlay/soft-light): it reads white on light pictures and nearly vanishes (dark maroon) on the dark A-roll.
- **Grade:** warm, saturated, slightly crushed archive look; the A-roll has an orange edge glow; no consistent LUT across
  sources beyond the texture + gradient + logo that unify them.

## Motion / VFX (frame counts at 30 fps)
- **Photo-flash montage:** 2-5 frames per photo, 7-8 photos in a row, hard cuts (hook; again 6 shots of 3-6 frames at
  18.7 s; again 7 cards at 28.3 s).
- **Pop-up window:** Notepad scales up from a small box over ~5 frames (frames 57-62), then a **punch-in cut** to a tighter
  frame (frame 75) while it types.
- **Synced typing:** each word typed on its spoken word, underscore cursor; then a **drag-selection** grows across the
  word *fashionista* letter by letter (~8 frames).
- **Stepped (on-twos) zoom-out** on the calendar dialog (2-3 frames per step, ~8 steps), then a hard punch-in, then a
  selection dot stepping across the days.
- **Blur-to-sharp reveal:** a photo enters blurred and sharpens over 6 frames (14.8 s, frames 444-449).
- **Eased zoom-out on the A-roll** (tight → wide over 10 frames) and **hard punch-ins** (jump reframes) to hide removed
  pauses.
- **Motion-blur whip shot** (a blurred car, 6 frames) used as a transition into the car footage.
- **Slow push-ins** on the stills (Ken Burns, ~5 % over a shot).
- **Browser punch-in + scroll** with a visible mouse cursor (Google News, Wikipedia).
- No flashes, no glitches, no whoosh transitions, no shakes.

## Sound
- Voice: his real stage audio, cleaned and level (LRA 2.7). No room/applause left.
- Music: as above, one bed, ~10.6 LU under the voice, constant; a lift at 36.5 s for the resolution.
- **SFX: none found.** No typing clicks under the Notepad (2.5-4.3 s, no click train in the music-stem spectrum), no
  mouse clicks under the calendar, no whooshes under the photo flashes. Low-confidence exception: soft low-frequency
  blobs at ~4.3 s and ~9.7-10.0 s could be soft whooshes or demucs voice residue.

## The 3 most copyable devices
1. **Fake period computer screens as B-roll** — Notepad typing the misconception, a date-picker stepping through the
   week, Wikipedia/Google-News pages with the key phrase selected blue. They turn a talking head into a story and carry
   the text themselves (captions off while they are up).
2. **The photo-flash proof montage** — 7-8 photos of the same claim at 2-5 frames each, in the first 2 seconds (and
   again as a white-page photo-card carousel).
3. **One finish over every source** — 4 px CRT stripes + RGB split + bottom black gradient + an overlay-blended corner
   logo make phone photos, archive video, AI portraits and screen mocks feel like one film.
