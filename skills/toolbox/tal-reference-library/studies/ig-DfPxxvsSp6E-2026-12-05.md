# ig-DfPxxvsSp6E — "This man didn't like his Mercedes" / BRABUS (@businessbulls.in "Business Bulls | AI", 2 Nov 2026) — MEASURED 2026-12-05

Tal sent it labelled **"AI EXPLAINED"** as one more reference for the voiced AI explainer reels (`formats/ai-explainer.md`).
His standard: "deeply analyze ... exactly how they were edited, the colors, the sounds, the B-rolls, how they found them ...
the captions, the colors, the fonts, everything."

Files here: `ref.mp4` (720x1280, 30 fps CFR, VP9 + AAC, 5.8 MB, IG download), `info.json`, `words.json` / `words.txt`
(Groq whisper-large-v3, word timings), `shots-1.jpg` / `shots-2.jpg` (one frame per detected shot, PySceneDetect adaptive,
46 rows), `scenes-adaptive.csv`, `cuts-1..4.jpg` (8 frames around each detected cut: f-3..f+4), `strip-*.jpg` (every frame,
30 fps, absolute frame numbers: `hook` f0-50, `carstart` f58-76, `streak` f75-140, `carend` f142-171, `capbuild` f219-290,
`p911` f356-379, `sold2` f417-458, `brabuscard` f840-891, `euro` f1059-1100, `year96` f1242-1291, `end` f1776-1858),
`caption-crops.jpg` (2x crops of hook box, caption, big word, year card), `edge-crops.jpg` (chromatic aberration),
`spec-music-stem.png` (demucs music stem, picture changes in cyan). Work files (all 1,859 frames at 108x192, stems, full-res
PNGs): `A:/CLAUDE WORK/explainer-refs/DfPxxvsSp6E/`.

**What was actually done:** looked at every frame of 11 passages (≈ 560 frames, listed above) and 8 frames around every one
of the 45 detected cuts; one frame of every shot; full-res frames for colour/size sampling; two scene detectors (content -t 22
= 37 shots, adaptive = 46) **and** a frame-difference pass over all 1,859 frames, reconciled by hand (the detectors missed the
whole 2.7 s car carousel and a dissolve); runtime classified frame by frame (strip / white card / full frame); Groq word
timings; demucs voice/music split, ebur128 per stem, beat track, onset and band-energy checks at every transition. I cannot
hear: the sound is measured, not listened to. Font is identified by eye, not by a font file.

## Numbers
| | |
|---|---|
| Account | **Business Bulls | AI** `@businessbulls.in` (Indian business-stories page, "AI" in its display name). info.json: 3 likes / 36 comments — the like count is not credible (yt-dlp like_count has been unreliable on IG, memory `instagram-harvest`); no view count |
| Post text | 4 short paragraphs retelling the story (1977, BRABUS, "200-car Sixt order", "307 km/h", "nearly 100 countries"), `@brabus` tagged, one hashtag `#Businessbulls`. No CTA in the text — the CTA is the animated follow button at the end |
| Length | 61.97 s, 30 fps (1,859 frames). Voice 0.00-60.42 s; outro 59.97-61.97 (overlaps the last word) |
| Voice | one deep male narrator, **F0 median 89 Hz** (p10 73, p90 124) — far deeper than Deploy/Obsession (163-168 Hz); 184 words = **183 wpm**; only ONE gap over 0.25 s in the whole reel (0.26 s after "Brabus." at 7.2 s). Gapless, even, "documentary" read, mispronounces "Buschmann" as "Bushman" → almost certainly AI TTS (ElevenLabs-class deep narrator) |
| Shots | **61 picture changes by hand = 59/min, median 0.80 s, mean 1.02 s** (±3: two archive-strip changes are soft). The hook inflates it: after the hook (5.1 s on) **47 shots = 50/min, median 1.13 s, longest 3.03 s** |
| Runtime by layout | **letterbox strip on black 46 %** (28.6 s), full-frame 9:16 43 % (26.7 s), white cards 11 % (6.6 s) |
| Loudness | file -14.2 LUFS, LRA 1.4 LU, TP -0.2 dBFS (IG-normalised, LESSONS 58). Voice stem -15.3 LUFS, music stem **-21.7 LUFS = only ~6.4 LU under the voice** (RMS 4.5 dB under) — a loud bed |
| Music | trap / "luxury" beat, **86 BPM** (half-time feel, 0.70 s beat), 808 sub with pitch glides (37 % of music energy < 120 Hz), claps/snare with reverb every 1.4 s, key centre D#/G#. Cuts are **not** on the beat (6 of the 40 strongest music transients within 3 frames of a cut ≈ chance) |

## Structure (beat by beat)
1. **Hook 0-5.07 s — one headline card over a picture montage.** The spoken line = the on-screen line: "This man didn't like
   his Mercedes. So he built a $250 million luxury car empire!" Pictures: **four photos of the young founder, exactly 12
   frames each** (B&W in a crowd, on a Mercedes bonnet with a BRABUS plate, leaning on a car, older in a car), blur-dissolve to
   his present-day press portrait (f48-66) → **the "empire" as a product carousel 2.2-4.9 s**: nine official studio shots of
   BRABUS cars on white (black C-class, the same car in green / red / purple, grey, two G-wagons, GLE, SL), **9 frames each**
   (0.30 s), each change marked by ONE vertical-streak frame and a shutter tick → white flicker out (f148-152).
2. **Name 5.1-7.3:** glitch-flash transition → "Meet Bodo Buschmann," on his portrait → dissolve (6 f double exposure) to a
   low-angle BRABUS showroom shot, caption "the man behind" → **"BRABUS." alone** on the name.
3. **Backstory 7.5-17.2:** father's "AUTO BUSCHMANN MERCEDES" dealership (archive photo, strip) → two 1980s Mercedes-Benz
   ad/film clips (strips) → B&W Bodo photo (full) → Porsche 911 driving (full) → glitch-flash → green 911 in a garage
   ("His father didn't want a Porsche at the dealership") → Bodo photo with **one-word caps captions "So / Bodo / SOLD / IT"**
   → 1970s S-Class (strip) "and bought a Mercedes S-Class instead."
4. **The problem → the idea 17.2-27.5 (all strips):** old Mercedes rear, driving POV, countryside drive, steering wheel,
   speedometer, engine ("faster and more powerful."), two men talking at a car (archive) "other Mercedes owners", BRABUS
   autosport storefront photo "business opportunity."
5. **Founding 27.5-29.6:** white card, **year typed digit by digit "In / 1977"**, then one word per card "he" → "founded",
   then the **BRABUS wordmark + B emblem blur in** on the white card.
6. **The partner 29.6-36.6:** Bodo photo "with his university friend" → **one photo of Klaus Brackmann used for 6 s** as
   re-crops with a blur-in each time ("Klaus Brackmann." / white card "combining" / "But Klaus eventually" / "sold his share" /
   "to Bodo" / "For" / **big "€100"**). Payoff word gets the big size.
7. **The business 36.6-41.6:** glitch-flash → BRABUS autosport + Auto Buschmann archive strips "Brabus began / upgrading /
   Mercedes cars" → glitch-flash → modern full-frame BRABUS press shots: bonnet up on a coast road, engine, red-lit interior,
   quilted leather, a Rocket at a show ("with bigger engines, custom interiors, and bold designs.").
8. **Records 41.6-55.4:** white card typed "In / 1996" → strips of the EV12 test run "330 km/h,", "V12" badge macro, the car
   in a museum with the bonnet open "fastest street-legal saloon", "A year later, its T V12" estate front, rear, V12 engine
   bay, interior POV "reaching 320 km/h."
9. **Payoff 55.4-60.4:** glitch-flash → modern BRABUS brand-film shots full frame (chrome grille "BRABUS Classic", a mechanic
   at an engine "his own Mercedes", Maybach grille with plate BOT·B1, an S-Class by Scandinavian houses in tall grass)
   "What started with one man modifying his own Mercedes grew into a global luxury automotive brand." No moral, no twist.
10. **Outro 59.97-61.97 (2.0 s):** see Motion.

## Pictures — kinds and likely sources
- **Archive photos of the founder (~20 % of shots):** family/press photos from BRABUS heritage material and the 2018 obituary
  coverage. They look **AI-upscaled/restored** (smooth faces, crisp eyes on soft bodies — Remini-type), warm yellow-brown
  faded grade; the B&W one stays B&W. Medium confidence on the upscaling. Present-day portrait = BRABUS press photo.
- **Archive film (strips):** 1970s-80s Mercedes-Benz commercials and TV/archive clips (S-Class, interiors, gauges, the EV12
  record run) — the kind found on YouTube (Mercedes-Benz Classic archive, old TV). Shown as 4:3-ish strips so no reframing.
- **Official BRABUS press material:** the studio cars on white (brabus.com model pages / press kit — same car in four colours =
  configurator renders), show and showroom photos, the brand film shots at the end (plate BOT·B1 = Bottrop, BRABUS's home).
  The post tags `@brabus`; nothing is credited on screen.
- **Stock / YouTube car footage:** Porsche 911 driving, green 911 in a garage, driving POVs.
- **Designed cards:** white year/word cards and the BRABUS logo card (logo from the brand). No maps, no diagrams, no counters,
  no article screenshots, **no proof screens**.
- **AI-generated images/video: none found** (despite "AI" in the account name — the AI is the voice and probably the photo
  restoration).

## Captions
- **Font:** a tight neo-grotesk **Bold**: double-storey a, straight-tailed y, flagged 1, flat-topped 7, "$" with a full stroke,
  very tight tracking. Looks like **Helvetica Now Display Bold / Neue Haas Grotesk Display Bold**; closest free choice **Inter
  Tight Bold** (or Inter Display 700 at -2 % tracking). The hook box, the captions and the year cards all use it.
- **Two systems:**
  1. **Hook headline box (0-5.07 s only):** pure white box #FFFFFD, square corners, x 43-676 of 720 (**0.88 W**), y 831-920
     (**0.65-0.72 H**), two centred lines of black #030203 text ≈ 32 px at 720 (≈ 0.044 W, ≈ 48 px at 1080), punctuation kept,
     ends with "!". Above it a **lime-yellow pill #F3FA52** (≈ 228x48 px at 720, fully rounded, y ≈ 0.61-0.645 H) with
     "MEET THE FOUNDER" in black bold caps ≈ 0.021 W — the account's series tag. Static: on from frame 0, off at f153 with the
     glitch transition. No animation.
  2. **Running captions (5.1 s to the end):** white #FEFDFD, **sentence case with punctuation**, ≈ 30 px at 720 = **0.042 W
     (≈ 45 px at 1080)** — small; **centred at exactly y 0.50 H**, i.e. across the middle of the strip; soft dark drop shadow
     (~2 px down, ~4 px blur), no outline, no box. **A whole phrase appears at once on its first word's onset (±3 frames) and
     hard-swaps to the next** — no per-word build, no animation. 1-5 words, ≈ 3 on average. Captions run on across picture
     cuts and through the glitch transitions (grey on the white flash frames).
- **Emphasis by switching mode, not colour (there is no accent colour in captions):**
  - the decisive action goes **one word at a time, key words in CAPS**: "So" / "Bodo" / "SOLD" / "IT" (14.27-15.27 s);
  - the brand name alone with its full stop: "BRABUS." (6.9 s);
  - the payoff number **big: "€100" at ≈ 0.10 W (2.4x)**; numbers written as numerals with units ("330 km/h,", "€100").
- **Year cards replace the caption:** white card, black Bold, "In" on top, the year under it **typed one digit every 6-7
  frames** (1 → 19 → 199 → 1996 in step with the spoken year), year left-anchored, "In" centred over the final year;
  ≈ 0.075 W per line, tight leading. Then single words on the same card ("he" → "founded"), black, centred.
- **A real caption error in the reference:** at 35.6-35.8 s the caption shows "combining" (repeated from 32 s) where the
  narrator says "just" ("for just 100 euros"). Our caption QA would catch it; worth remembering that this account ships
  errors.

## Motion / VFX (30 fps, frame counts from the strips)
- **Letterbox strip as the main layout (46 % of runtime):** landscape archive film/photos at full width, **≈ 525 px of 1280
  tall (0.41 H, ≈ 1.37:1, close to 4:3)**, centred at y 0.50, on pure black, top/bottom edges slightly feathered. People
  photos and modern brand shots go full-frame 9:16 instead. Strip entry: **scale ~0.9 → 1.0 with ~1-2° rotation settling over
  3-4 frames** (f225-228, f458-461, f1287-1290); most strip-to-strip changes are hard cuts.
- **Blur dissolve** is the default soft join: outgoing blurs over 2-4 frames, incoming de-blurs over 3-4 frames (f44-53,
  f287-293, f425-429, f1062-1064). Also used to re-enter the SAME photo at a new crop (Klaus x4).
- **Glitch-flash transition, ≈ 11-12 frames, used 6 times at chapter changes** (4.97, 11.93, 31.30, 36.63, 38.73, 55.40 s):
  white frame with a smeared teal band at the top (2 f) → one VHS-scramble frame of the outgoing shot → white/light grey (2 f)
  → white with a teal smeared band at the bottom (2 f) → coral/pink wash with the incoming shot ghosted → white → incoming
  tinted teal → incoming magenta → clean. A stock "flash / light-leak glitch" transition preset (CapCut-pack style).
- **Product carousel with streak frames (2.2-4.9 s):** 9 studio shots x 9 frames; on each change ONE frame of a vertical
  motion-streak smear on black (the next car stretched vertically) + a shutter-click SFX; one ghost frame (f104, the car at
  ~50 % opacity); out through 5 frames of white flicker with a fading car ghost.
- **Liquid smear exit** on the 911 (f425-426: the car smears/displaces for 2 frames before the blur-in of the next photo).
- **Cross-dissolve** 6 frames (portrait → showroom, f195-200), double exposure.
- **Logo reveal on the white card:** word fades out over 4 f → BRABUS wordmark blurs in over 3 f → emblem fades in above over
  ~3 f; hold ~0.4 s; hard cut.
- **Paper flicker on white cards:** the background alternates pure white #FFFFFF and light grey #F2F2F2 every 2-4 frames —
  the white cards are never perfectly still.
- **Whole-frame finish on full-frame shots: edge chromatic aberration** (rainbow RGB fringe 4-6 px at the frame edges and
  corners, centre clean) **+ soft edge blur** — a lens-distortion preset. See `edge-crops.jpg`.
- **Persistent corner logo:** white bull-mark "b" + "BUSINESS BULLS" in caps, top right (x ≈ 0.64-0.95 W, y ≈ 0.047 H), on
  every frame; on white it shows as an embossed ghost (white with a faint grey shadow).
- **Outro (f1799-1858):** the corner logo **flies to the centre and grows** with motion blur (≈ 8 f) while the last shot dims
  to ~35-40 % → a white Instagram "follow" chip (IG gradient icon, "Business Bulls", button) wipes in from the left (4 f) →
  a cursor dot travels in (f1815-1838) → **click at ≈ 61.27 s**: button flashes IG gradient, then reads "Following" (dark) →
  chip wipes out (f1856-1858). 2.0 s, overlapping the final spoken word.
- No push-ins/Ken Burns on photos to speak of, no shakes, no counters, no maps, no highlighter.

## Colour
- No single grade. Archive = warm, faded, yellow-brown (strong yellow cast on the 1980s photos), soft; modern BRABUS shots =
  cool steel/teal, crisp, contrasty; studio cars on neutral white. The unifying layer is the black frame around strips, the
  white cards, the edge chromatic aberration and the white corner logo.
- Palette of the designed parts: white #FFFFFF / #F2F2F2, black #030203, lime pill #F3FA52 (hook only), IG gradient (outro).

## Sound
- **Shape:** near-silent intro 0-4.6 s (music stem -45 to -33 dB: a low pad + ticks) → **the beat drops at ≈ 4.9-5.1 s**,
  exactly on the glitch transition into "Meet Bodo Buschmann" (808 sub + clap) → one constant loud bed (-21 to -25 dB per 2 s)
  to 60 s → beat stops ≈ 60.0 s for the outro.
- **One micro dead-stop:** 46.75-47.0 s (music -42 dB for 0.25 s) right on "fastest street-legal saloon" — the record line.
- The 808 drops out briefly at bar ends (every ~2.8 s) — part of the track, not editing; two glitch transitions (11.93,
  31.30) land on an 808 re-entry, which reads as "the transition hits".
- **SFX (measured, medium-high confidence):** a **shutter/click tick on each of the 10 streak frames** of the carousel
  (2.27-4.77 s, every 0.30 s; HF energy +15-20 dB over the surrounding frames); **mouse-click pair at 61.24 / 61.36 s** on
  the follow button; a probable **whoosh/noise burst** on 3 of the 6 glitch transitions (36.6, 38.8, 55.4 s: > 4 kHz +25 dB
  for ~0.2 s; medium confidence, it competes with the claps); a probable whoosh on the logo fly (≈ 60 s, low confidence).
  Nothing on caption changes, no booms on numbers.
- Music sits only ~6 LU under the voice — louder than any of the 13 already measured except FOUNDED (6 dB).

## Compared with the 13 already measured (`formats/ai-explainer.md`)
- **Closest look: C (FOUNDED, cinematic fast)** — letterbox strips on black, small white one-line captions at y 0.50, pure
  white word cards, flash transitions, a filmic warm/cool mix, ~50-60 cuts/min. **With look E's (Obsession) story skeleton**:
  "Meet <name>", a person's rise told chronologically, white year cards, one-photo-many-crops. It is a person/company origin
  story, not a mechanism explainer: no analogy, no question card, no proof screens, no diagram.
- **Same account as `ig-DgfgxCjNsPx-2026-12-05`** (James Dumoulin, 3 Dec 2026, measured in parallel today): this reel
  (2 Nov) confirms the Business Bulls house template — white headline box + lime "MEET THE FOUNDER" pill over fast photo cuts,
  white-flash glitch transitions, Inter-class captions at y 0.50 with phrase hard-swaps, 2-line "In / <year>" cards, trap beat
  dropping in at ~5 s only 5-6 LU under a deep AI narrator, logo-to-centre + IG follow-click outro. What THIS reel adds to
  that template: the product carousel with streak frames + shutter ticks, the year typed digit by digit on a flickering white
  card + logo blur-in, the one-word CAPS mode, the 2.4x payoff number, edge chromatic aberration (Dumoulin has a halftone
  texture instead), and strips as 46 % of the runtime.
- **NEW versus all 13:**
  1. **Hook headline box + series pill held for the whole hook** (white box, black Bold, lime "MEET THE FOUNDER" tag) over a
     12-frame photo montage — a title-card hook nobody else used.
  2. **Studio-shot product carousel** (9 shots x 9 frames, 1-frame vertical streak + shutter tick per change) to show "the
     empire" in 2.7 s.
  3. **Glitch-flash transition (11-12 f, white/teal/pink/VHS) as the chapter marker**, 6 times.
  4. **Year typed digit by digit** on a flickering white card, then one-word cards, then a logo blur-in on the same card.
  5. **Caption emphasis by mode switch** (one word per caption in CAPS for the decisive action; payoff number 2.4x) with NO
     accent colour.
  6. **Edge chromatic aberration finish** on every full-frame shot.
  7. **Animated Instagram follow-button outro** (logo flies to centre, chip, cursor, click SFX, "Following").
  8. Strips are 46 % of the runtime here — the primary layout, not a finishing extra.

## The 3 most copyable devices
1. **Strip-or-full rule:** landscape archive = full-width strip (0.41 H) on black with the caption across its middle; people
   and hero product shots = full frame. Cheap, fixes every aspect-ratio problem, and reads "documentary".
2. **The chapter kit:** white year card typed digit by digit → one-word cards → brand logo blur-in; plus a single flash
   transition (ours should be a gold/white flash, not their teal/pink) only at chapter changes, with the beat drop on the first.
3. **Hook = headline card + tag over a 4-photo montage (12 f each), then "the empire" carousel with streak frames and shutter
   ticks** — a then/now proof of the hook number in five seconds, before the name lands on the beat drop.

## Could not measure
- Exact font (no font file; identified by eye). Exact SFX identity (heard nothing; band-energy only). Whether the archive
  photos were AI-restored (looks like it, unproven). The true like/view count. The music track's name.

## Copyright
Describe and measure only. The reel uses BRABUS press images and brand film, Mercedes-Benz archive commercials and stock car
footage without on-screen credit. We take structure, timing and devices — never their transition preset, their lime pill,
their logo or their music.
