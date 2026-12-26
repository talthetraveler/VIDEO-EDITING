# ig-DgGWaDZRkwD — "This Liberian student sold his grandmother's soap..." / Richelieu Dennis, Sundial Brands (@founded "FOUNDED", 23 Nov 2026) — MEASURED 2026-12-05 — **TAL'S LEVEL TARGET**

Tal: *"This is the level of AI explainer videos we should be doing."* So this file is the bar, and section 4 is the gap
between it and what we shipped today (MD Motivator V2, Hanukkah V3).

**Files here:** `info.json`, `words.json` / `words.txt` (Groq whisper-large-v3 word timings), `shots.json` / `shots.txt`
(the hand-built 88-shot list: start, end, frames, source kind, what), `loud.txt`, `spec_music.png` (demucs music stem,
cuts in cyan), `sheet_2fps_1-4.jpg` (every 0.5 s), `strip-*.jpg` (EVERY frame of 7 passages, absolute frame numbers at
24 fps), `full_*.jpg` (full-res frames: caption on a photo, red card, the tilted headline counter), `z_*.jpg` (4x caption
crops, word entry), `compare_hook.jpg` + `compare_whole.jpg` (the reel vs our two videos at the same times),
`ours_*_sheet1.jpg`. **The video is NOT here** (19.1 MB > 15 MB): `A:/CLAUDE WORK/explainer-refs/DgGWaDZRkwD/ref.mp4`,
with stems (`stems/htdemucs/audio44/`), every-frame strips (`all/s_01..20.jpg`) and full-res frames (`hi/`).

**What was actually done:** looked at EVERY frame (1,878 frames, 20 tiled strips of 96, read one by one), the 2 fps sheet,
~25 full-res frames and 4x crops (caption fonts, colours, word entry, red card, headline counter). Two scene detectors
(PySceneDetect content 67 shots, ffmpeg scene>0.25 115 peaks incl. motion blur) reconciled BY EYE against the strips into
88 shots. Groq words. demucs voice/music split, level per 2 s, sub (20-120 Hz) and air (>4 kHz) hit detection, beat track.
Pixel sampling for colours, vignette, grain, grade (p1/p99 luma, saturation, R-B warmth). **I cannot hear**: sound is
measured, not listened to; SFX types are inferred from spectra. Fonts identified by eye, not from font files.

## Numbers
| | |
|---|---|
| Account | **FOUNDED** `@founded` (founder stories; same account as `DfFZ1E8ufOG` Aaru, look C). info.json: 1,080 likes, 18 comments (no views; yt-dlp like counts on IG have been unreliable). It is the CRAFT that Tal named, not the numbers |
| Post text | 9 short paragraphs retelling the story (no hashtags, no question, no CTA) |
| Length | **78.25 s**, 24 fps CFR (1,878 frames), 720x1280 VP9 + AAC. Voice 0.00-77.9 s; music stops on the last word; ~0.35 s tail. **No outro, no logo, no end card** |
| Voice | one male narrator, F0 median 111 Hz, **246 words = 188 wpm, no pause over 0.2 s** (voice stem). Even and gapless: AI TTS class |
| Loudness | -14.1 LUFS, LRA 3.7, -1.2 dBTP (IG-normalised, LESSONS 58). Ours: MD V2 -14.7 / LRA 2.8, Hanukkah V3 -14.4 / LRA 2.5 |
| Pace | **88 shots = 66.7 cuts/min, median 0.92 s, mean 0.89 s**; shortest 2 frames (a red flash), longest 58 f (the end hold). Ours: MD V2 ~28 shots in 83.9 s (20/min, ~2.9 s mean, one Maury bite 8.5 s); Hanukkah V3 ~25 in 69 s (22/min, ~2.7 s) |
| Picture sources (share of runtime) | AI video 21% (17 shots) · **red cards 19% (17)** · stock video 17% (14) · articles 10% (6) · real photos of the subject 9% (11) · the brand's own ad/product footage 7.5% (7) · real interview video 6.5% (5) · logo cards 4.4% (5) · feature-film war clips 2.8% (3) · white name cards 1.9% (2) · 1991 VHS archive 1.7% (1) |
| Grade (non-card shots, 2 fps) | p1 luma 8, **p99 178** (highlights rolled off), saturation 0.50, warmth R-B **+26**. Ours: MD p99 203 / sat 0.30 / +11; Hanukkah p99 216 / 0.30 / +17 |

## 1. Story, beat by beat (times = the word)
| s | beat | picture |
|---|---|---|
| 0.0-4.6 | **HOOK, humble origin:** "This Liberian student sold his grandmother's soap in Ziploc bags on a Harlem street corner." | **4 different real portraits of him in 20 frames** (6/4/6/4 f) under "This Liberian", a 5th, then AI soap in a hand, him on a podcast, AI Harlem corner |
| 4.6-9.5 | **the ending told first:** "In 2017, Unilever paid a reported $1.6 billion for it." | red card "In 2017," (1.25 s) -> Unilever logo on paper -> the real article, full page -> hard punch-in 2.3x on the headline, "$1.6 billion" underlined red -> red card "for it." |
| 9.5-10.8 | **name reveal:** "Meet Richelieu Dennis." | the hook portrait again, then a new portrait |
| 10.8-23.8 | backstory in one-second pictures: 1991, Babson College, Massachusetts, came from Liberia on a scholarship, plan: citrus farm; **"But civil war..."** going home is no longer an option | VHS 1991 NYC street, young-him photo, 2-frame red flash, graduation, Babson arch pan, Boston drone, a man from behind, Liberia aerial, red card, podcast clip, AI farm + citrus tree, 3 feature-film war shots, a 1.9 s red card that re-captions three phrases |
| 23.8-34.5 | the start: New York with his mother Mary and roommate Nyema Tubman; soaps mixed in the bathtub of a cramped Queens apartment, sold from a table on 125th Street | AI Statue of Liberty, **ONE real group photo, then two crop-ins of the same photo (Mary, then Nyema), each with an impact**, AI basin, AI bathtub, Queens facade, red "and sell them", WHITE "from a table", the Harlem corner again |
| 34.5-42.6 | heritage: the recipes belong to his grandmother Sophie Tucker, shea butter and African black soap, village market, Sierra Leone, 1912 | AI clay pots, red card, **white card "Sophie Tucker,"** (no photo of her exists), shea nuts, butter bowl, the soap again, market drone, beach drone, red "back in 1912." |
| 42.6-48.5 | obstacle 1: no bank will lend to an African immigrant, not even for a delivery truck, every dollar goes back in | AI period bank, interview clip, red card, AI truck, counting dollars, office |
| 48.5-51.9 | the name: "They call it Sundial Brands, and its star line is SheaMoisture." | red card, Sundial logo drifting on paper, two real SheaMoisture products |
| 51.9-58.5 | **obstacle 2, the wall:** products for black women pushed into a separate ethnic aisle; 16 years for a big chain to say yes | interview clip ("hit a wall"), 4 shots of the brand's own aisle ad, a real 2018 article with "Ethnic" underlined, red "It takes 16 years", Macy's storefront tilt. **Music near-silent** |
| 58.5-64.2 | **THE TURN:** "In 2007, Macy's and Target stocked Sundial ... sales quadrupled" | red "In 2007," (music back FULL), Macy's logo, Target logo, textured-hair shelf, red card, a Forbes article whose headline number **counts up $204M -> $850M on twos** |
| 64.2-70.5 | payoff: Unilever buys the company; Dennis and his mother walk away with around $850 million | red "In 2017,", Unilever logo again, pen signing, the brand's video of him and his mother, red card, money close-up with **the caption counting $0 -> $850 million.** |
| 70.5-78.3 | **callback ending, no moral:** "In 1912, his grandmother sold her soap at a village market. A century later, it was worth $1.6 billion." | AI flag over a bridge, red card, **the hook's soap shot, the hook's market, red "A century later,", the hook's article ($1.6 billion underlined) held 2.4 s** |

Hook in the first 2 s: a face (four of them), a contrast (student / grandmother's soap), and by 9 s the $1.6B ending with
proof on screen. Same skeleton as ai-explainer.md section 0 (number + question, mechanism, proof, turn, callback), but the
question is implicit: "how does soap in Ziploc bags become $1.6 billion?". **Caption quirk:** "Meet Rich Leo Dennis." - the
caption spells Richelieu phonetically (an ASR leftover or a deliberate pronunciation aid); we never do that (CLAUDE.md
rule 5).

## 2. Captions (the design system)
- **One line, centred, y 0.50** (text block 621-655 px of 1280), on EVERY shot including red cards; **off over logos and
  articles** (the article/logo carries the words).
- **Two fonts in one line, by word role:** content words in a heavy, tightly tracked grotesk (closest: Helvetica Now
  Display Bold / Neue Haas Display Bold; free: **Inter Tight ExtraBold, -3 % tracking**); function words ("this", "in",
  "his", "on a", "and", "for a", "the") **and every year / number / date** ("In 2017,", "It's 1991.", "$850") in a
  condensed high-contrast **serif italic** (closest free: **Instrument Serif Italic**), same size. Case as spoken
  (sentence case), punctuation kept.
- **Size small:** cap height ≈ 24 px on 720 = font ≈ 34 px on 720 = **≈ 51 px on 1080 (0.047 W)**; "on a scholarship."
  is 268 px wide (37 % of the width). Ours (Arno) is a block that fills ~840 px with a 95 px cap line and a gold Anton word.
- **Colour:** white #F8F8F5 (sampled 245-249); a soft dark drop shadow ~3 px (the red under a line darkens 221 -> 207),
  no outline, no box. Black #000 text on white cards (same two fonts).
- **Entry:** each word appears **hard, in place, on its spoken onset** (0-2 frames after the Groq start; f1095 -> f1096
  "truck." is one frame, no fade, no blur, no scale). The line re-centres as it grows. A phrase is 1-4 words, then the line
  clears and the next phrase starts. No word highlight, no colour emphasis: emphasis is the bold/italic contrast itself.

## 3. Devices, frame-counted (24 fps)
1. **Red cards = connective tissue.** 17 cards, 19 % of runtime, 2 f (a flash mid-sentence, f310-311 "graduate") to
   46 f (f524-569, three phrases re-captioned on one card). Solid **#DB080E** centre, vignette to ~#AF060B in the corners,
   a static fine texture (std 3.6, frame-to-frame 0.15 = not moving grain). The running caption IS the card's text.
   **Every year sits on one** ("In 2017," x2, "back in 1912.", "In 2007,"); also connectors ("for it.", "They call it",
   "and over the", "with around", "A century later,"). One appears every ~4.6 s.
2. **White cards** #FDFDFD flat (no vignette) with the black caption, for a NAME with no picture ("Sophie Tucker,") and one
   connector ("from a table"), 14-22 f.
3. **Logo cards on paper:** off-white #E6E2D6 centre, heavy vignette to ~#99988B, paper grain (std 15). Unilever scales in
   ~0.6 -> 1.0 over 4 f (first time) / 8 f (second, ease-out); Sundial drifts sideways ~2 px/f; Macy's and Target 12 f each,
   hard cuts. Captions off.
4. **Article proof:** the real page full frame (32 f, slow drift) -> **hard punch-in ~2.3x** onto the headline with a red
   underline (#C8302A-ish) under the number; the page lies on a slightly tilted plane with **depth-of-field blur at the
   edges**, a vignette and a halftone paper texture. The 2018 "Ethnic" article slides left and its underline **draws in
   4 frames** (f1327-1330). The Forbes article (f1498) punches in at f1520 and **the number in the headline rolls
   $204M -> $236M -> $323M -> $439M -> $571M -> $705M -> $822M -> $850M**, a new value every 2 frames, done by f1532.
   *That rewrites a real headline (the source said $200 Million). We do not do that - a fabricated record. Our version:
   the counter in the caption or on our own card, the article untouched.*
5. **Caption counter** (f1662-1684): "$0 -> $20 -> $70 -> $143 -> $230 -> $329 -> $435 -> $544 -> $655 -> $754 -> $833 ->
   $850 million." in the serif italic, **on twos, 22 frames, eased in-out** (steps +20 +50 +73 +87 +99 +106 +109 +111 +99
   +79 +17), "million." lands in the bold sans with the final value; over a slow money close-up with rack focus.
6. **One photo, three shots:** the real group photo wide (20 f) -> crop to Mary (38 f, slow push) -> crop to Nyema (24 f),
   each crop on its name with an impact (sub +29/+32 dB, air +31/+28 dB over the bed).
7. **Hook portrait montage:** 4 real portraits of the subject, 4-6 frames each, under one 2-word caption.
8. **Movement:** nearly every shot moves - AI and stock are VIDEO (truck drives, drone descends, Babson arch pans, office
   tracks, Macy's tilts), stills get slow pushes or drifts; the end article drifts ~1 px/f. **No transitions at all:** no
   whips, no flashes, no light leaks; hard cuts only (the 2-frame red card is the only "flash").
9. **Reuse as rhyme:** soap shot x3, market x2, Harlem corner x2, article x2, Unilever x2, hook portrait x2. The ending is
   built from the hook's pictures.
10. **Full-bleed 9:16 always.** No letterbox, no blurred bands, no logo bug, no credits on screen, no title, no lower thirds.
11. **One grade over everything:** warm, saturated, highlights rolled off (p99 178), deep but not crushed blacks - AI,
   stock, VHS, press photos and the brand's ad all look like one film.

## 4. Sound
- **Bed:** a ~72/144 BPM beat with sub, music stem 14.0 dB under the voice overall. Per 2 s: **hook 0-12 s full**
  (11-15 dB under the voice) -> **backstory 12-36 s thinned** 6-10 dB (18-22 dB under) -> builds 36-48 s -> **riser
  47-48.5 s** -> **near-silence 50-52 s (24 dB under) and low to 58.5 s** under "SheaMoisture ... hit a wall ... 16 years ...
  say yes" -> **back FULL at 59.0 s on "In 2007, Macy's and Target"** (the turn) -> full to the end -> **last sub boom
  76.63 s on "worth $1.6"**, dead stop after "billion".
- **Hits (sub 20-90 Hz over the local bed):** 0.79, 2.35, 4.81 (the "In 2017" red card), 19.33, 21.95 (red "going home"),
  **24.83 (group photo, +27), 25.70 (Mary crop, +29), 27.33 (Nyema crop, +32)**, 30.82 (+26, "apartment"), 33.45 (+32,
  "125th Street"), 37.63 (shea, +21), 42.66 ("No bank", +17), 64.46 (the "In 2017" payoff card), **76.63 (final, +20)**.
  Broadband (air) hits with them at 25.72, 27.34 (impacts), 52.66 ("wall"), 56.02 (the "16 years" card). About one hit per
  6.5 s - **NOT on every cut**: on person intros, dates, the wall and the end.
- No typing, no whooshes, no ticks under the counters (none visible in the spectra).

## 5. Side by side with what we shipped today
Looked at the same way: 2 fps sheets of MD Motivator V2 (phone, 83.9 s) and Hanukkah V3 (phone, 69.0 s), scene scores,
ebur128, grade stats; `compare_hook.jpg` puts the first 10 s of all three in rows. MD V3 (red cards, caption counters,
MUSIC_CUES in story.py) was still rendering - not compared.

| | FOUNDED (target) | MD Motivator V2 | Hanukkah V3 |
|---|---|---|---|
| shots in the first 10 s | **9** + 4-portrait montage | 4 | 4 |
| cuts/min, median shot | **67, 0.92 s** | ~20, ~2.5 s | ~22, ~2.5 s |
| frame | full-bleed 9:16 every shot | 16:9 sources in a band, dark top strip, blurred bottom | same band mode on most footage |
| caption | small (≈51 px) two-font line, y 0.50, word on onset | Arno block: big serif caps + gold Anton word, ~25 % of the frame height, y ~0.64 | same |
| cards | 17 red + 2 white, 21 % | none | one white quote card |
| proof | 3 real articles, punch-in, underline, number roll | IG profile screenshot (rolling count) | flags + maps |
| grade | one warm filmic grade (p99 178, sat 0.50) | none (p99 203, sat 0.30) | none (p99 216, sat 0.30) |
| music | shaped: thin backstory, riser, drop under the wall, return on the turn | flat bed (shaping built after V2) | flat bed |
| SFX | ~12 sub/impact hits on intros, dates, wall, end | per-event library hits | flag pops, map sounds |
| on-screen chrome | none | SA logo top right, credits, 1 s gold outro | same |
| ending | the hook's pictures + the hook's article | the hook kid + outro | a white quote card + outro |

## 6. Ranked gaps — what this reel does that ours don't (built = exists in ai-story-kit today)
1. **A picture per noun, mostly moving: 67 cuts/min, median 0.92 s, 38 % of the runtime AI or stock VIDEO.** Ours ~20/min with
   bites up to 8.5 s. *Engine: BUILT (any shot length). MISSING: sourcing volume - a noun-by-noun shot list from words.json
   and cheap AI video (OpenArt, cheapest good model) for scene nouns.*
2. **Full-bleed 9:16 on every shot**, never a band. *Crop filters exist (`V9`, per-clip crop); MISSING: reframe-to-9:16 as
   the default for landscape sources (face-tracked crop), and generating scene shots vertical.*
3. **Two-font word-on-onset caption line**: function words + every number/date in Instrument Serif Italic, content words
   in Inter Tight ExtraBold -3 %, ≈51 px, white, soft shadow, y 0.50, hard-on per word, line re-centres, 1-4 words.
   *BUILT: `CAPLOOK = "obsession"` (word-on-onset, y 0.50). MISSING: per-word font switch (stop-word list + numbers ->
   serif italic) and the smaller size - one new CAPLOOK "founded".*
4. **Red cards as the spine** (#DB080E + corner vignette, no moving grain), 19 % of runtime, ~1 per 4.6 s, every year on
   one, the running caption as their text; white cards for names with no photo; a 2-frame red flash mid-sentence.
   *BUILT: `wcard:red` (#F6451C) / `wcard:white`, caption-carries-on mode. MISSING: the #DB080E+vignette preset, an auto
   rule "a date phrase gets a red card", a 2-frame flash card.*
5. **Article proof with punch-in**: full page -> 2.3x punch onto the headline, red underline under the number (drawn in
   4 f), page tilted with edge depth-of-field + vignette + halftone; the same article closes the video. *BUILT:
   `fx/clipping.py` (tilted clipping, `hl`, `underline`), engine `article` flag. MISSING: perspective tilt + DoF on a real
   screenshot and the punch-in move. (Never alter the headline's number.)*
6. **One grade over every source** (warm, +sat, highlights rolled off to p99 ~178). *MISSING entirely: no grade/LUT step
   in the engine; needs a per-clip ffmpeg grade in prep.*
7. **Music shaped to the story**: thinned backstory, riser, drop under the obstacle, full return on the turn, last boom,
   dead stop. *BUILT: `musicshape.py` (gap/drop/cut/return/thin/sub/boom) - V2/V3 shipped flat. MISSING: a `riser` cue.*
8. **Impacts on person intros, dates, the wall and the end, ~1 per 6.5 s, not on every cut.** *BUILT: SFX library +
   `MUSIC_AUTO` sub-drops on cards. MISSING: the rule "impact on each person-intro crop and each date card".*
9. **One photo -> wide + crop to each person on their name**, and a **hook montage of 4 portraits in 20 frames**.
   *PARTLY: `z` zoom flag and per-shot crops; MISSING: a face-crop helper (face boxes -> crop shots).*
10. **Bookend by reuse**: the ending re-uses the hook's soap, market and article; callback line, no moral, no CTA.
   *BUILT: a script/edit choice, nothing to code.*
11. Caption counter eased in-out (not linear) in the serif italic. *BUILT: `count:cap` (linear, 22 f). MISSING: ease + font.*
12. Logo cards on vignetted paper with a 4-8 f scale-in. *PARTLY (logo tiles); MISSING: the paper preset.*
13. No on-screen chrome at all. *Ours keeps the SA logo and the 1 s gold outro by Tal's standing rules - not a gap to
   close without asking him.*

## 7. Copyright
Describe and measure only. The reel uses feature-film war footage, the brand's own ad, stock and AI video, press photos and
article screenshots; we take timing, structure and devices, never their clips, fonts' lockups or music.
