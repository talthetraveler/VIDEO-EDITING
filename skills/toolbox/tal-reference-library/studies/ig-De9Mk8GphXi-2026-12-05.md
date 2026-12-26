# ig-De9Mk8GphXi — "Nike sued this guy over his brand name and won" / Corteiz (@danalystt "Danalyst", 26 Oct 2026) — MEASURED 2026-12-05

Tal sent it labelled **"ai explainer"** as one more reference for the voiced AI explainer reels (`formats/ai-explainer.md`).
His standard: "deeply analyze ... exactly how they were edited, the colors, the sounds, the B-rolls, how they found them ...
the captions, the colors, the fonts, everything. Every single small detail."

**Files here:** `ref.mp4` (720x1280, 30 fps CFR, VP9 + AAC, 11.2 MB, IG download), `info.json`, `words.json` / `words.txt`
(Groq whisper-large-v3 word timings), `shots_1.jpg` / `shots_2.jpg` (one frame per detected shot, 59 rows, PySceneDetect
adaptive), `scenes-adaptive.csv`, `cuts.json` + `shots.txt` (the hand-reconciled 63-shot list with duration and a motion
number), `fullA.jpg` / `fullB.jpg` (22 full-res frames), `crop_meet.png`, `crop_58.png`, `crop_grain_photo.png` (2x), 
`anim_crops.jpg` (word entry frame by frame), `strip-*.jpg` (EVERY frame, absolute frame numbers at 30 fps: `hook` f0-105,
`money-meet` f192-301, `london` f321-450, `redcard` f465-542, `instagram` f732-809, `nikewins` f1410-1589, `projection`
f1692-1799, `end` f1869-2015), `spec_music.png` (demucs music stem, cuts in cyan), `spec_zoom.png` (linear, 3 passages),
`loud.txt`. Work folder (frames, stems, raw scripts): `A:/CLAUDE WORK/explainer-refs/De9Mk8GphXi/`.

**What was actually done:** looked at every frame of 8 passages (≈ 870 frames, listed above), one frame of every shot, 22
full-res frames for colour/size sampling, 2x crops of the title, a caption, the grain and the word entry. Two scene
detectors (content 58, adaptive 59) **plus** a frame-difference pass over all 2,016 frames, reconciled by hand (the
detectors missed the 0.37 s and 1.40 s photo changes in the hook; the phone-video crowd shots produced false peaks that
are not cuts). ORB feature matching for push/pull on 19 still shots. Groq words. demucs voice/music split, ebur128 per stem,
beat track, band-energy (sub/air) checks at every cut against 300 random times. **I cannot hear**: sound is measured, not
listened to, and the music track is not identified. Fonts identified by eye, not from a font file.

## Numbers
| | |
|---|---|
| Account | **Danalyst** `@danalystt` (business-story page; orange "D" logo chip). info.json: **33,134 likes, 50 comments** (no view count) — by far the most-liked reel in this explainer set (others 2.5K-11.2K). yt-dlp like counts have been unreliable on IG before (memory `instagram-harvest`), but this one is plausible |
| Post text | 3 short lines: the hook restated ("Nike sued him over his brand name... and won. Two years later, Nike put his logo on Niketown London."), one line of method ("a private Instagram, GPS-coordinate drops and zero paid celebrities"), then **a this-or-that question for the comments**: "Would you have kept the name, or rebranded after losing to Nike?" No hashtags, no follow CTA |
| Length | 67.22 s, 30 fps (2,016 frames). Voice 0.02-66.72 s; music stops dead with the last word; 0.5 s of silence; **no outro, no end card** |
| Voice | one male narrator, F0 median 113 Hz (p10 83, p90 166) — between Business Bulls (89) and Deploy/Obsession (163-168). **223 words = 201 wpm**, only ONE gap over 0.25 s (0.30 s after "Alcatraz," 16.2 s). Gapless, even, punchy → almost certainly AI TTS (ElevenLabs-class). The transcript misspells names ("Obena", "Cortez", "Montclair", "Central Sea") but **every on-screen caption spells them right** (CORTEIZ, MONCLER, CENTRAL CEE, Ogbenna) → captions are hand-corrected text, not raw ASR |
| Shots | **63 picture changes = 56/min, median 0.97 s, mean 1.07 s, longest 3.33 s (the last)**. 44 of 62 cuts sit within 0.1 s of a word onset (median cut = 0.04 s BEFORE the word); in practice every new phrase gets a new picture |
| Runtime by layout | full-frame 9:16 ≈ 73 %, **letterbox strip on black ≈ 18 %** (8 shots, 12.3 s), flat colour cards ≈ 9 % (2 red, 3 black, 1 cream logo card) |
| Loudness | file -14.3 LUFS, LRA 1.7 LU, TP -0.2 dBFS (IG-normalised, LESSONS 58). Voice stem -14.8 LUFS, music stem -24.8 LUFS = **music ~10 LU under the voice** (RMS 9.2 dB under) |
| Music | dark UK-drill/trap instrumental: sliding **808 bass** notes, rolling hi-hats, soft pad (chroma G/D/A). librosa reads 95.7 BPM; the hat grid suggests the usual drill ~143 BPM (= 1.5x). Cuts are NOT on the beat. Track not identified |

## Structure (beat by beat, with the picture under each line)
1. **Cold-open hook 0-8.6 s = the whole story compressed (flash-forward).** "Nike sued this guy over his brand name and won.
   Two years later, Nike came knocking to collaborate with him. Now his brand pulls in 58 million dollars a year."
   Pictures cut every 0.3-1.1 s: Niketown London by day (0.37 s, "NIKE") → **his face at 0.37 s** ("SUED THIS GUY") → a
   second portrait ("OVER HIS") → B&W portrait on a yellow paper ground ("BRAND NAME") → gavel on a lamp-lit desk ("AND WON.")
   → **the payoff picture itself: the real Nike x Corteiz projection on Niketown at night** ("TWO YEARS LATER,") →
   **punch-in on the same photo** on "Nike came" → campaign photo of the collab tracksuits → Corteiz Mart pop-up crowd with
   NYPD cars, which **collapses into a letterbox strip** for "$58 MILLION A YEAR." Hook in the first 2 s: a brand vs a
   person ("Nike sued this guy") + his face by 0.4 s.
2. **Name reveal 8.57-10.93 (the music drops here).** Portrait looking up, slow push + 1.5° turn; serif-italic title
   "Meet" (small) / "Clint Ogbenna" (big) types in word by word at the top; "FOUNDER OF" (tiny letter-spaced caps) + the
   Corteiz Alcatraz logo fade in at the bottom as the narrator says "the founder of Corteiz".
3. **Chronological backstory 10.93-23.5.** "LONDON, 2017." over a glowing Big Ben + starry sky → hands on red fabric
   (moving video) → "Can't rush greatness" print tee → the Corteiz logo on a cream vignette card ("AND A LOGO OF A PRISON."
   in dark text) → **Alcatraz at sunset in a strip ("ALCATRAZ.")** → red card "BUT HE HAS NO MONEY" → lamp-lit desk with
   T-shirts and scissors ("FOR SAMPLES.") → him with a trophy ("SO HE FLIPS") → Off-White Jordan 1 product shot → same shoe
   in a strip "FOR $1,000." → hand with a phone in the dark ("PUTS IT IN CRYPTO") → him in a car → phone again ("OUT 8 WEEKS LATER.").
4. **The method / the anti-hype mechanism 23.5-46.0.** Black card "BUT HE DOESN'T CHASE HYPE." → night skyline "HE HIDES." →
   **screenshot of the private IG profile in a feathered strip** → balaclava'd crew in Corteiz puffers ("YOU HAVE TO BE
   ACCEPTED / JUST TO SEE THE CLOTHES.") → the drone show forming the Alcatraz logo over a city ("DROPS COME AS GPS
   COORDINATES.") → **handheld phone videos of the real crowds** ("AND THE STREET FILLS UP.", "FOR 99p.", "EXACT CHANGE ONLY",
   "OVER 2,000 PEOPLE SHOW UP.") → the jacket-swap drop (truck, red Canada Goose, Moncler, masked crew: "FOR ONE OF 50
   CORTEIZ JACKETS.") → festival crowd "HE NEVER PAYS A CELEBRITY." → **Drake with Clint, Central Cee with Clint** (one photo
   per name).
5. **The conflict 46.0-54.7.** Black card "BUT IN 2021" → the same gavel (reused) "NIKE TAKES HIM TO COURT" → Niketown by day
   (reused from the hook) "OVER THE NAME." → **Forrest Gump film still with the Nike Cortez box** ("TOO CLOSE") → Cortez macro
   ("TO THE NIKE CORTEZ.") → red card "NIKE WINS." → his portrait, push-in, "CLINT IS ORDERED TO PAY THEM" → gavel in a strip,
   **"£1,850." alone in big serif** (the joke: the fine is tiny).
6. **The false ending 54.7-56.7:** Alcatraz + ferry in daylight, "SO THAT'S THE END OF CORTEIZ, RIGHT?" — the prison logo
   comes back as the "dead end" picture (visual callback).
7. **The turn + payoff 56.7-67.2 (music thins out, comes back for the last line).** Black card "TWO YEARS LATER," → **the
   hook's projection photo again, then the same punch-in** ("NIKE PROJECTS HIS LOGO / ON NIKETOWN LONDON.") → the collab
   Air Max 95 campaign + product shots → Corteiz billboard in a strip ("WITH CORTEIZ.") → dark Air Max close-up "THE BRAND
   NIKE WENT AFTER" → final strip of boxes and sneakers "MADE $58 MILLION IN ONE YEAR." held 3.3 s. **Last line = the hook's
   number, now landing as irony.** No moral, no spoken CTA, no end card.

**Bookends:** the payoff picture (Niketown projection + its punch-in) appears at 2.6 s AND at 57.5 s; the $58M line opens
and closes the video; the gavel appears 3 times, Niketown-by-day twice, Alcatraz twice (logo story → "end of Corteiz?").

## Shot list (63; where each picture likely came from)
Times in s. "push" = slow digital zoom on a still (measured +1.1 to +4.0 %/s, a few pull-outs -1.6 to -3 %/s).
| # | time | picture | likely source |
|---|---|---|---|
| 1 | 0.00-0.37 | Niketown Oxford Circus by day, crowd | street/press photo (Google Images / Wikimedia) |
| 2-4 | 0.37-2.03 | three portraits of Clint (blue varsity; blue shades; B&W on yellow-green paper) | editorial shoots / his IG; #4 desaturated with a coloured backdrop |
| 5 | 2.03-2.63 | gavel on a desk, lamp glow, papers | very likely AI still (also used at 47.2 and in a strip at 52.6) |
| 6-7 | 2.63-4.50 | Nike swoosh x Corteiz logo projected on Niketown at night, model in orange kneeling; then a ~1.6x punch-in | the real Nike x Corteiz campaign photo (brand/press) |
| 8 | 4.50-5.63 | two people in the collab tracksuits on a roof | campaign photo |
| 9-10 | 5.63-8.57 | "Corteiz Mart & Deli" pop-up, crowd, NYPD cars → same photo as a strip | NYC drop photo (news/IG) |
| 11 | 8.57-10.93 | Clint in an orange Supreme jacket, looking up | editorial photo; push + 1.5° rotate |
| 12 | 10.93-12.60 | Big Ben, starry sky, glow | AI still with slight motion (rotates 1.1°) |
| 13 | 12.60-13.43 | hands smoothing red fabric (moving) | stock / brand BTS video |
| 14 | 13.43-14.07 | "Can't rush greatness" Alcatraz print tee | product photo |
| 15 | 14.07-15.70 | Corteiz "Rules the world" logo, cream card | logo file on a designed card |
| 16 | 15.70-16.40 | Alcatraz at sunset (strip) | stock |
| 17 | 16.40-17.23 | red card #DA2E1F | designed |
| 18 | 17.23-17.97 | desk, lamp, folded tees, scissors, rainy window | AI still |
| 19 | 17.97-18.87 | Clint with a trophy, flash photo | event photo |
| 20-21 | 18.87-20.87 | Off-White Jordan 1 on white → same in a strip "FOR $1,000." | product photo |
| 22, 24 | 20.87-21.70, 22.60-23.53 | hand holding a glowing phone in a dark room | stock or AI video |
| 23 | 21.70-22.60 | Clint in a car, striped beanie | his IG |
| 25 | 23.53-24.60 | black card | designed |
| 26 | 24.60-25.37 | night city from above | stock |
| 27 | 25.37-26.70 | screenshot of the private crtz.rtw IG profile, feathered edges, in a strip | screenshot |
| 28-29 | 26.70-28.97 | masked crew in Corteiz puffers in a van; feet in Air Max 95 on steps | brand campaign photos |
| 30 | 28.97-29.93 | drone show drawing the Alcatraz logo, man kneeling | brand campaign photo |
| 31 | 29.93-30.90 | city at night | stock |
| 32-37 | 30.90-37.30 | handheld crowd phone videos, a selfie at the queue, the pop-up crowd again, "FOR 99p." in a strip | fans' / news phone videos from the real drops |
| 38-43 | 37.30-42.90 | jacket-swap drop: truck, red Canada Goose, Moncler, masked crew | phone video stills / brand photos |
| 44 | 42.90-44.27 | festival stage crowd | event video |
| 45-46 | 44.27-45.97 | Drake + Clint; Central Cee + Clint | event photos (paparazzi / IG) |
| 47 | 45.97-47.17 | black card "BUT IN 2021" | designed |
| 48-49 | 47.17-48.97 | gavel (reuse); Niketown by day (reuse) | — |
| 50 | 48.97-49.93 | Forrest Gump with the Nike Cortez box | **feature-film still** |
| 51 | 49.93-50.70 | Nike Cortez macro | Nike product shot |
| 52 | 50.70-51.50 | red card "NIKE WINS." | designed |
| 53 | 51.50-52.60 | Clint in a jersey, push-in | editorial photo |
| 54 | 52.60-54.70 | gavel in a strip, "£1,850." | reuse |
| 55 | 54.70-56.67 | Alcatraz + ferry, daylight | stock |
| 56 | 56.67-57.47 | black card "TWO YEARS LATER," | designed |
| 57-58 | 57.47-59.90 | Niketown projection (reuse) + punch-in | campaign photo |
| 59-60 | 59.90-61.60 | two people on steps in the collab Air Max 95; the shoe on its box | campaign / product photos |
| 61 | 61.60-62.47 | Corteiz billboard (strip) | street photo |
| 62 | 62.47-63.87 | black/yellow Air Max close, slow turn | product photo/video |
| 63 | 63.87-67.20 | boxes and sneakers, strip, "MADE $58 MILLION IN ONE YEAR." | product/BTS photo |

**How the pictures were found:** almost all REAL — the subject's editorial portraits, Corteiz's own campaign photos (drone
show, masked crew, Air Max 95, Niketown projection), fans' phone videos of the drops, paparazzi photos with Drake and Central
Cee, a screenshot of the brand's IG, Nike product shots, one feature-film still. **AI only fills the abstract beats** with
no real photo: the courtroom gavel, Big Ben "London, 2017", the lamp-lit workbench "for samples", maybe the phone-in-the-
dark. Stock for places (Alcatraz x2, night skylines). ~75 % of shots are stills with a slow push; real moving video only in
the crowd/drop section (32-44).

## Captions (the main device)
- **Two fonts in one line.** Words in a **heavy grotesk, ALL CAPS** (closest free: Inter Bold/ExtraBold or Helvetica Now
  Display Bold; tracking ~0), and **every number, year, price and the name title in a high-contrast condensed SERIF ITALIC,
  mixed case** (closest free: **Instrument Serif Italic**; Playfair Display Italic is wider). Serif items: "$58", "2017.",
  "$1,000.", "8", "99p.", "2,000", "50", "2021", "£1,850.", "95", "Meet / Clint Ogbenna". The serif glyph is ~1.9x the caps'
  cap height on the same baseline ("$58 MILLION"); "£1,850." alone is 93 px tall on 1280 (≈ 0.35 of the width).
- **Size:** caps cap-height ≈ 20 px on 720 (≈ 30 px on 1080, i.e. font ≈ 42 px on 1080 = **0.039 of width**). Same size
  for every caption; long lines are allowed to reach 0.83 of the width ("HE TELLS FANS: SWAP YOUR CANADA GOOSE,") and never
  wrap.
- **Colour:** pure white #F6F6F6-#FFFFFF with a soft dark drop shadow, no box, no outline, no accent colour. On the one light
  card (cream logo card) the caption flips to **dark brown #2B1F14**. The title and the serif words take the grade's warmth
  (sampled #EBDCCB on the "Meet Clint" frame, #DEC2B6 on Big Ben) → text sits UNDER the grain/grade layer.
- **Position:** **y 0.41 on photos** (centre of the line), moved down to 0.55-0.64 when a face sits there (first two shots,
  "CENTRAL CEE WEARS IT.", "CLINT IS ORDERED"), **y 0.50 on black/red cards and in strips**, 0.60 under the logo on the cream
  card. Centred as a whole phrase.
- **Build:** the phrase (1 clause, 1-7 words, **avg 5.6 words**, punctuation kept: commas, full stops, the colon, "RIGHT?")
  is laid out centred at its full width; **each word appears IN PLACE on its own spoken onset** (so early on the line looks
  left-heavy: "HE STARTS ..."); the line clears at the end of the clause, usually with a cut. In the hook (first 2.6 s) it is
  one word at a time replacing ("SUED / THIS / GUY / OVER / HIS / BRAND / NAME"), then builds from "AND WON." on.
- **Entry animation:** opacity ≈ 30 % → 70 % → 100 % with a light blur (~3 px) that clears, **2-3 frames for caps words, 3-4
  frames for serif words** (f276-279 "Ogbenna", f343-345 "2017.", f1578-1581 "£1,850."). No scale, no slide, no pop, no
  word sound. Exit: hard cut.
- **Name title:** "Meet" (≈ 44 px on 1280) over "Clint Ogbenna" (≈ 60 px cap, 0.78 of the width) at the top (y 0.14-0.27),
  serif italic, warm cream, word by word with the same blur-fade; "FOUNDER OF" tiny letter-spaced caps + the brand logo
  fade in at the bottom (y ≈ 0.85) as a lower-third.
- Captions are OFF nowhere except the title moment (the title IS the caption there) and a ~0.5 s skyline shot.

## Layout, grade, texture, logo
- **Letterbox strip:** 16:9-ish band at y 0.34-0.66 on pure black #020202, used for numbers and places (8 times: "$58
  MILLION", "ALCATRAZ.", "$1,000.", the IG screenshot, "99p.", "£1,850.", "WITH CORTEIZ.", the last line). **The first one is
  a transition: the full-frame Corteiz Mart photo collapses into the strip in ONE frame (f200 → f201) and stays.** The IG
  screenshot strip has feathered/blurred side edges.
- **Cards:** red **#DA2E1F** (218,46,31) flat, no vignette; black **#0A0A0A** with a faint lift in the centre (41 vs 10 at the
  corners = a soft centre glow); cream logo card with a strong vignette (≈ #E9CDBF centre → #B39E93 corners). Captions on
  cards at y 0.50. Card shots last 0.8-1.6 s.
- **Grade:** everything warm/orange-amber, slightly crushed, filmic; night shots lamp-amber; even the blue-sky Alcatraz is
  pushed warm in the highlights. Vignette on most photos.
- **Texture:** a **diagonal halftone / crosshatch screen, pitch ≈ 5-6 px on 720 (≈ 8 px on 1080), at 45°**, visible over the
  photos and the text (see `crop_grain_photo.png`), plus fine grain. Barely visible on the flat red card.
- **Motion on stills:** slow push-in 1-4 %/s (median ≈ 2.2 %/s), a few pull-outs, two with a 1-1.5° turn. **Punch-in cut**
  on the same photo, ~1.6x, twice (3.40 s and 58.77 s, both the Niketown projection), with a whoosh/air swell.
- **Logo:** always on, top-left: an orange **#F56F09** rounded square (32 px on 720, x 34-65, y 128-159 → y 0.11) with a white
  "D" glyph + a black chip with white letter-spaced "DANALYST"; total ≈ 0.175 of the width. On every frame incl. cards.
- **No** transitions other than hard cuts, the one strip collapse and the two punch-ins. No flashes, no glitches, no whips.

## Sound
- **Shape** (`spec_music.png`, 808 = sub 20-120 Hz on the music stem):
  - 0-8.5 s hook: hats + pad only, **no 808** (two short 808 hits at 5.65 and 6.7).
  - **8.57 s: the drop on "Meet Clint"** — the 808 enters with the cut to his portrait (largest air-band transient in the reel, +34.5 dB).
  - 8.6-26.4: full beat, 808 slides every 1-2 s.
  - **26.4-30.6: breakdown, 808 out** under "His Instagram goes private / you have to be accepted / drops come as GPS
    coordinates" (the secrecy section), **a riser 29.8-30.6**, **808 back at 30.67** on "and the street fills up" (crowd video).
  - 30.7-57.7: full beat.
  - **57.7-63.2: 808 out again, music ~10 dB thinner** under the turn "Two years later, Nike projects his logo on Niketown
    London and drops an Air Max 95 with Corteiz."
  - **63.2: 808 back** under "made $58 million"; **music stops dead at 66.6 s with the last word**, then 0.5 s silence.
- **SFX:** a thin full-band tick on most cuts (air-band rise at cuts median +16 dB vs +6 dB at 300 random times; 12 cuts
  above the random p90), clearest on every cut of the payoff run 57.5-62.5 where the 808 is out — a camera-shutter/click-type
  hit. A broadband **whoosh swell 3.2-3.8 s** into the first punch-in. No booms on numbers, no dings, no typing sounds.
- **Ducking:** none audible in the measurements — the bed sits a steady ~10 LU under a gapless voice.

## Pace
56 cuts/min overall, median 0.97 s; the hook runs 0.3-1.1 s shots; the backstory ~0.6-1.7 s; the crowd section 0.4-1.3 s;
the final strip holds 3.3 s. Words per shot ≈ 3.5. Change rate never drops: a new word appears every ~0.3 s inside a shot.

## Against formats/ai-explainer.md (looks A-F)
**Closest: a C + E hybrid, i.e. the Business Bulls template (`DfPxxvsSp6E`), with Deploy A's serif-italic numbers.**
Shared with Business Bulls/FOUNDED (C): letterbox strips on black for numbers/places, flat word cards, warm filmic grade,
halftone texture, persistent corner logo, ~56 changes/min, ~200 wpm gapless AI narrator. Shared with Obsession (E): person
skeleton (meet X → backstory → method → conflict → twist), red cards, words appearing in place on their onset. Shared with
Deploy A: serif italic for years and money. **Different from all of them:** the cold-open flash-forward hook that uses the
payoff picture; the false ending ("So that's the end of Corteiz, right?"); the two-font line; no end card at all; the
highest like count of the set (33K).

**Three most copyable devices**
1. **Two-font caption line:** grotesk caps for words, serif-italic (Instrument Serif) for every number/year/price/name, ~1.9x,
   same baseline, each word blur-fading in place on its onset over 2-4 frames, y 0.41 on photos / 0.50 on cards and strips.
   Our SA gold could tint only the serif numerals.
2. **Flash-forward hook + bookend:** tell the ending in 8 s using the real payoff picture, restart with "Meet X" on the music
   drop, bring the same picture (same punch-in) and the same number back as the last line, with a false ending just before.
3. **Strip-for-numbers + music breakdowns:** collapse a photo into a 16:9 strip on black for each money/place line;
   808 out for the secret/method section and again under the turn, back in for the payoff line, dead stop on the last word.

**Already built:** red/black word cards (`wcard:red`, `wcard:#0A0A0A`; ours is #F6451C, theirs #DA2E1F), in-place word
captions with blur-in (`CAPLOOK = "obsession"`, `CAPBLUR`), dark text on a light card (obsession), music shape (`musicshape.py`:
`thin`/`drop` + `return`, `boom` on the name, riser from the SFX library), logo stamp, `title:`, deploy halftone (LOOK deploy).

**NEW / cannot do yet:**
- **Inline font switch inside one caption line** (serif-italic numerals at ~1.9x among sans caps, shared baseline,
  auto-detected numbers). Obsession puts a key word on its own line at 1.35x; nothing mixes two faces on one line.
- **Letterbox strip mode** (still on the gap list) **and the 1-frame full→strip collapse** of the same photo.
- **Per-shot caption placement** (0.41 default, moved off faces) — on the build list as "placed captions" (Zach King), not built.
- **Punch-in on the same still on a word** (~1.6x hard step) with a whoosh — probably a crop away in the engine, but no
  flag exists that I found.
- **Auto cut-tick SFX** on every picture change (a quiet shutter/click), and a feathered-edge screenshot strip.
- The name-title lockup ("Meet" / big serif italic name / "FOUNDER OF" + logo lower-third) as one preset.

## What I could not measure
The music's identity and whether the ticks are a shutter sample or a click (no ears; inferred from spectra). Exact fonts
(by eye only). Whether shots 5, 12, 18, 22 are AI (strong visual signs, not proven). Exact strip edges on every strip (measured
on three). View count (not in info.json). Narrator identity (sounds like TTS only by its numbers: gapless, even, 201 wpm).

## Copyright
Describe and measure only. The reel uses a feature-film still (Forrest Gump), Nike product shots, brand campaign photos and
fans' videos. We take structure, timing and devices; never their logo chip, their exact colours or their music.
