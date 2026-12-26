# ig-DghtN6QtY6d — "Zach King: rejected from film school → Disney" (@theobsession "Obsession", 4 Dec 2026) — MEASURED 2026-12-05

Tal sent it as a reference for AI explainer / AI-voice story reels ("deeply analyze ... every small little detail ...
the captions, the colors, the fonts, everything ... every sound effect"). Same account and house template as
`ig-DfwmvCkydzn-2026-12-05` (Grandma Droniak) and `ig-DeoY3BsSaH--2026-12-05` (Togi) — read those for the account's
baseline. **This newer reel (4 Dec) differs in the captions:** two-size stacked words, blur-in per word, placed in the
picture's empty space — not the single hard-on line at 0.50 H of the October/November reels.

Files here: `ref.mp4` (720x1280, 24 fps, VP9, 13.2 MB, IG download), `info.json`, `words.json` / `words.txt` (Groq
whisper-large-v3), `sheet.jpg` (2 fps), `cuts.txt` (ffmpeg scene>0.25, over-fires on screen scrolls), `scenes-adaptive.csv`,
`strip-hook-arrow-24fps.jpg` (frames 0-21), `strip-word-blurin-24fps.jpg` (143-160), `strip-gradient-word.jpg`,
`strip-article-highlighter.jpg` (1584-1613), `caption-crops.jpg` (2x crops), `frames-a.jpg` / `frames-b.jpg`,
`spec-music-stem.png` (music stem, cuts drawn in cyan). Work files (12 fps strips of the whole reel, full-res frames,
demucs stems, font comparison): `A:/CLAUDE WORK/explainer-refs/DghtN6QtY6d/gh/`.

**What was actually done:** looked at every 2nd frame of the whole reel (12 fps strips) and every frame of 6 passages;
two scene detectors (adaptive 63 cuts, content -t 27 = 53) and a hand count; sampled card and caption colours on full-res
frames; word timings; demucs split, ebur128, beat tracking, onset list, music spectrogram, pitch track. I cannot hear:
sound is measured, not listened to.

## Numbers
| | |
|---|---|
| Account | Obsession `@theobsession` (creator-economy stories). 1,074 likes, 10 comments, 1 day old when pulled (info.json; no view count) |
| Post text | 3-paragraph summary + "Comment 'OBSESSION' and we'll send you the latest creator stories..." (the CTA lives only in the post text) |
| Length | 73.96 s file = **71.46 s of picture + 2.5 s of black silence** at the end; 24 fps, 720x1280 |
| Voice | one male narrator, F0 median 165 Hz, 2.4 st sd — the same voice as the account's other reels (163/168 Hz), so the house voice; almost certainly AI (ElevenLabs-class) or a VO cut gapless: 222 words = **186 wpm**, longest gap 0.42 s, 7 gaps over 0.25 s (sentence ends only) |
| Shots | **65 by hand = 54 cuts/min**, median 0.92 s, mean 1.10 s; only 1 shot ≤ 0.25 s (no flash montages) |
| Longest | 3.08 s (YouTube channel grid scrolling, 28.7-31.75); the continuous YouTube screen recording is 4.9 s (26.83-31.75) |
| Mix of pictures | Zach's own illusion clips/photos ~45 %, screens/screenshots ~24 %, AI stills/video ~15 %, flat caption cards ~6 %, logo cards ~5 %, stock ~3 % |
| Loudness | -14.1 LUFS, LRA 2.2 LU, TP -3.1 dBFS (IG-normalised). Voice stem -14.9 LUFS, music stem -22.8 LUFS (**~8 LU under overall; only ~2-4 dB under the voice 10-32 s**, ~14 dB under 34-62 s) |
| Music | piano/pluck-led "inspirational" bed, **117.5 BPM**; cuts are NOT on the beat (17 % within 1.5 frames vs 24 % chance) — cuts follow the words |

## Structure (beat by beat)
1. **Hook 0-10.3 s, then-vs-now in two sentences:** "He mowed lawns to buy a $300 camera and got rejected from film
   school. / Now he has more than 185 million followers, a Guinness World Record, and a deal with Disney." Every noun gets
   its picture: Zach on stage with a hand-drawn arrow → the actual Canon XL2 listing → an interview bite shot → a film-
   school classroom (AI) → three of his illusion clips (door, pirate ship, Guinness certificate) → Disney castle fireworks.
   Music is sparse plucks under the whole hook.
2. **Name card 10.3-11.6:** house-of-cards clip, then "Meet / **Zach King.**" on a warm portrait. The full music (bass +
   drums) **drops in at 9.65 s**, under the last hook words, so the name lands on the full beat.
3. **Origin 11.5-18.7:** "When Zach was seven, his parents gave him a video camera ... editing little videos for his
   family, and it turned into an obsession." — **all AI images** of a boy (warm cinematic stills, some shown as a 16:9
   picture across a black frame = "memory" strips), then Zach himself on "obsession." (the account's own name, gradient word).
4. **Obstacle 18.7-26.5:** applied → rejected (Zach with the Vine logo) → white card "so he taught" → red card "himself."
   → AI lawn-mowing man (the hook caption "He mowed lawns" slides back in = callback), AI popcorn-stand worker, then the
   Canon listing again ("to buy a $300 camera").
5. **First venture 26.5-35.2:** Final Cut King — his real YouTube channel page (dark mode) then its video grid scrolling;
   his dance-VFX clip; white card "He even sold" → red card "tutorials" → AI hands counting cash → AI student with cash
   "for college." Music **stops dead at 32.7-34.0** under "He even sold tutorials" (the only full break).
6. **First viral 35.5-42.7:** white date card "In / 2011," → Jedi Kittens clips → the teenage Zach → the real YouTube
   watch page of Jedi Kittens ("a million views in under three days").
7. **Platform rise 42.9-52.0:** white card "In / 2013," → green **Vine** logo card → four illusion clips ("one illusion
   every day for 30 days", "By 2014, he was doing it full-time") → his diVine profile with "4M+" followers.
8. **Mega-viral 52.3-61.5:** YouTube logo morph card → TikTok logo build card → the broomstick illusion; the TikTok post
   panel slides in beside it as proof ("passed 2.2 billion views"); "one of the most watched videos in TikTok history."
9. **Now 61.8-68.2:** navy Disney+ logo card → Jedi kitten and Cardboard Wars clips → a news-article card "Disney Signs
   Creator Zach King to Produce 10 Exclusive 'Illusion Shorts'" with a red highlighter sweep.
10. **Payoff 68.4-71.1, callback to the hook:** "The film school that rejected him never got to see the magic." over a
    film-camera rig, then his umbrella/leaf-blower flying illusion. Cut to black, 2.5 s of silence, no end card, no logo.

## Pictures — kinds and likely sources
- **Zach's own content (~45 %)**: illusion clips (door, pirate ship, cardboard robot, moon, broomstick, umbrella, dance
  VFX, Jedi Kittens, Cardboard Wars), stage photo, interview clip, portraits. From his YouTube/TikTok/IG; no credits shown.
- **Screens (~24 %)**: the Canon XL2 listing (clean white page, red price box — rebuilt or a tidied screenshot), YouTube
  channel + grid (real dark-mode screen recording, smooth scroll), YouTube watch page, diVine profile with the follower
  count boxed, TikTok post with comments (a phone-UI panel), the article card (rebuilt: no browser chrome, condensed
  bold headline, small grey body text).
- **AI images/video (~15 %)**: the whole childhood (boy looking up, hands on a camcorder, boy at an editing desk, red-lit
  monitor, family on a beach), a film-school classroom with lens flare, an older man mowing a lawn, a popcorn-stand
  worker and a girl with popcorn (generic — not Zach), hands counting cash, a student with cash. Same warm teal-orange
  grade, shallow focus, 35 mm look, some with slow drift. **Literal word-matching:** each picture = the noun just said,
  even when the AI person is clearly not him.
- **Flat cards (~6 %)**: white #FDFDFD with near-black #080809 text; red-orange **#F74A1E** (247,74,30; the account's
  #F6451C, faint grain) with white text. Used for connective phrases and dates ("so he taught" / "himself.", "He even
  sold" / "tutorials", "In 2011,", "In 2013,") — white sets up, red lands the word.
- **Logo cards (~5 %)**: Vine on #01AC86, YouTube old→new logo morph on white, TikTok logo assembling from two bars with
  its cyan/red offset, Disney+ on navy (#010D4D sampled, slightly darker at the bottom).
- **Stock (~3 %)**: Disney castle with fireworks (possibly AI), a dark film-camera rig.

## Captions (the main change from the account's earlier reels)
- **Font:** a geometric-humanist grotesk, **Bold**, double-storey a, single-storey g with an open hook, slanted t cut,
  tight spacing. Family: **Plus Jakarta Sans / General Sans / Satoshi**. Nearest file on this machine: Be Vietnam Pro Bold
  (`system/vendor/MoneyPrinterTurbo/resource/fonts/BeVietnamPro-Bold.ttf`) with ~-2 % tracking; Plus Jakarta Sans 700
  from Google Fonts is the better build choice (the copies under `system/vendor/insv-lab` are glyph-subset woff2 and
  render blank). Not identified for certain.
- **Two sizes, stacked:** the line(s) before the key word small, the key word(s) big underneath, centre-aligned, tight
  leading: "He mowed / **lawns**", "Meet / **Zach King.**", "**185 million** / followers," (number big), "a mall /
  **popcorn stand**", "fighting with / **lightsabers.**", "By / **2014,**". Big ≈ 1.6-1.8x small. Some phrases are one
  size on one line ("most watched videos", "posted one illusion", "for 30 days.") and a few stack ONE WORD PER LINE in a
  narrow column beside a face ("When / Zach / was / 7,").
- **Size:** single-line chunk ascender 31 px of 1280 → font ≈ 43 px at 720 = **0.06 W (≈65 px at 1080)**; big words
  ≈ 0.10 W. Small overall.
- **Case / punctuation:** sentence case, **punctuation kept** ("Zach King.", "followers,", "2011,").
- **Colour:** white #FDFBFA on footage, #080809 on white cards. Soft, low drop shadow only (no outline, no box).
  **Emphasis colour, sparingly:** "obsession." in an animated warm gradient (left part translucent, centre white, right
  orange #DC783C, the gradient sweeps across over ~10 frames); "lightsabers." in pale yellow. Two words in the reel.
- **Position: placed per shot in the empty part of the picture**, not fixed: default around 0.45-0.52 H centre, moved
  left of a face (hook, x≈0.35 W), into a right-side column (age 7), down to 0.66 H under a face ("Meet Zach King.").
- **Animation:** words appear **one at a time, ~0.1 s before the spoken word** (hook: "mowed" frame 2 vs 0.18 s, "lawns"
  frame 8 vs 0.42 s), each with a **blur + fade + small rise in, ~5-6 frames** (strip-word-blurin). The block grows in
  place. The whole phrase clears on the next phrase. The callback "He mowed lawns" **slides in from the left edge over 10
  frames** (frames 540-550).
- **Captions are OFF on every proof screen and logo card** (listing, YouTube pages, diVine, TikTok panel, article,
  logos) and on a couple of clips — **~23 s of 71.5 s (~32 %) has no caption**; the screen carries the line.
- **The hook arrow:** a hand-drawn white line (loop + arrowhead) draws itself on from Zach's chest up toward his face
  over ~6 frames (frames 6-12) while "He mowed lawns" builds beside it.

## Motion / VFX (24 fps)
- **Hard cuts only between shots.** No whooshes, flashes, glitches, shakes or light leaks.
- **Screens move:** stepped zoom on the listing (slow grow, then a second punch at frame 42), a smooth scroll down the
  YouTube grid, the channel avatar sliding in from the right, a push-in on the watch page.
- **Panel slide-in:** the TikTok post UI slides in from the right over ~6 frames while the broomstick clip is pushed left
  (split screen 56.5-58.9 s), then the clip returns full frame.
- **Article build:** body text first, headline 4 frames later, photo 2 frames after that (bottom-up assembly in ~6
  frames), then a **red highlighter sweeps left→right across "10 Exclusive 'Illusion Shorts'" over ~20 frames**.
- **Logo animations:** YouTube old wordmark morphs into the current one; the TikTok note assembles from two bars with its
  RGB offset — animated logo cards, 0.7-1.2 s each.
- **Letterboxed memory strips:** AI childhood pictures shown as a full-width 16:9 picture across a pure black frame
  (picture ~0.33 H tall, centred), three times in the origin section.
- **Slow push/drift** on AI stills; Zach's clips run at their own motion.
- **No counters** in this reel (the October reels had them): "185 million" is plain text, "4M+" is boxed on the diVine
  screen.
- Ends on a hard cut to black (frame 1716), 2.5 s black + silence.

## Colour
- Warm teal-orange "cinematic" finish on everything, including Zach's phone clips; AI stills generated to match.
- No global texture or grain on cards (white card is a flat #FDFDFD, std 0.0); red card has faint noise (std 1.8).
- Palette: white, red-orange #F74A1E, near-black text, warm amber footage; platform colours only inside logo cards.

## Sound
- **Music shapes the story in sections** (music stem RMS per second): sparse plucks 0-9.6 s (-38 dB) → **drop at 9.65 s**
  (-22 dB, bass + kick) under "Meet Zach King" → full 10-32 s → **dead stop 32.7-34.0** before "He even sold tutorials"
  → back at a lower level (-33 to -36 dB) 34-62 s → **sub-bass swell at 63.4 s** under "Now Disney is bringing..." →
  fade 69-71.3 → silence.
- **SFX: no designed SFX layer found** (no whoosh-on-cut, no pops on caption words, no ticks). Two probable diegetic
  sounds left from the source clips: broadband noise 34.0-35.0 s over the cash-counting shots (bill riffle, medium
  confidence) and 39.6-42.6 s over the lightsaber/Jedi Kittens shots (saber hum from the original clip, medium
  confidence).

## The 3 most copyable devices
1. **Two-size word captions placed in the picture's empty space**, blur-in per word ~5 frames, key word big underneath
   the small lead-in, punctuation kept — and switched off whenever a proof screen is up.
2. **Proof screens for every claim** — the actual product listing, channel page, watch page, profile follower count,
   TikTok post panel sliding in, an article card with a red highlighter sweep; logo cards as chapter markers between eras.
3. **White-then-red connective cards + dated white cards** ("so he taught" → "himself.", "In 2011,") as the beats
   between eras, with the hook's own caption sliding back in as a callback ("He mowed lawns") and an ending line that
   answers the hook.
