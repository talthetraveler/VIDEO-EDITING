# ig-DgaoGGrx6Z1 — "Israel's getting more than 200,000 NVIDIA AI chips" (@deploytlv / Deploy TLV, 1 Dec 2026)

Measured 2026-12-05 for Tal's "AI explainer videos with voice" request. **What was actually done:** downloaded (720x1280,
30 fps, no cookies), 2 fps contact sheet (`sheet.jpg`) looked at in full, 12 full-res detail frames (`g1-g3.jpg`),
30 fps frame strips of the word build (`s2.jpg`), the number card (`s1.jpg`), a hard cut (`s4.jpg`) and the logo outro
(`s3.jpg`); Groq whisper-large-v3 words (`words.json`); demucs htdemucs vocal/music split, music-stem spectrogram
(`spec_music.png`) and onset list (`audio.txt`); colours sampled from decoded frames. Not done: no listening by ear (I cannot
hear), so "AI narrator" is an inference, not a measurement.

## Numbers
| | |
|---|---|
| length | 44.7 s (speech 0.0-42.9, logo outro 43.0-44.7) |
| likes / comments | 10,646 / 267 (view count not in info.json) |
| cuts | 43 shots after merging blur frames = **58 cuts/min**, median shot **0.98 s** (0.13-2.27 s) |
| speech | 119 words, **165 wpm**, 5 gaps > 0.35 s (max 0.88 s, the sentence breaks) |
| loudness | -14.1 LUFS (IG-normalised) |
| voice | one even male narrator (median F0 112-132 Hz per sentence); very likely the ElevenLabs voice Deploy used in 4 of 6 earlier reels (ai-story-reel.md 0c). Two real Jensen Huang bites: 12.7-14.7 "I would have the highest bid, and I did" (orange lower third) and 22.0-24.6 "It was one of the best strategic decisions I'd ever made" (quote marks in the caption) |

## Structure (beat by beat)
1. 0.0 HOOK = the number: Jensen walking on stage + "ISRAEL'S getting MORE than" -> 1.2 ORANGE CARD "200,000" (blur-in) -> 2.1 Jensen "NVIDIA" -> 3.1 server room "CHIPS." (black box).
2. 3.9 CREAM CARD question "So WHY / ISRAEL?" (the open loop, 1 s).
3. 5.1-12.5 backstory: Jensen keynote "It GOES BACK", aerial of Mellanox Yokneam HQ "2019" (serif italic), NVIDIA building "when NVIDIA'S", Jensen close "JENSEN HUANG", cream card "got into a BIDDING (war)", Mellanox building "for an ISRAELI / CHIP COMPANY / MELLANOX." (black box).
4. 12.7 REAL BITE Jensen at a Hebrew-branded conference + orange name chip "JENSEN HUANG · NVIDIA CEO".
5. 15.0 PROOF: the real Globes/Calcalist article "Nvidia buys Mellanox for $6.9b" full-frame, caption box "He PAID ALMOST" -> 16.0 ORANGE CARD "$7 BILLION" + small sub-line "NVIDIA'S BIGGEST DEAL AT THE TIME".
6. 17.0-19.9 people walking out of the Israeli office (real employee footage) "and ABOUT 2,000 PEOPLE in ISRAEL came WITH IT".
7. 20.2-24.6 "Four YEARS later" (serif italic) -> keynote "he SAID," -> REAL BITE Jensen on green background "the BEST STRATEGIC DECISIONS I'd EVER MADE."
8. 24.8 "TODAY that TEAM'S" over Israeli office tower -> 26.0 ORANGE CARD "about 6,000" -> Jensen holding a chip "and FOUR of the SIX" -> rack/robot shots "CHIPS in NVIDIA'S NEW AI SYSTEM" -> NVIDIA building sign "came out of ISRAEL" (box).
9. 31.4 "Last QUARTER," (serif) over server racks -> "NVIDIA ALONE" -> CREAM CARD "drove AS MUCH AS HALF" + "source: Bloomberg" -> aerial Israel "of ISRAEL'S ECONOMIC GROWTH."
10. 36.3 Jensen "JENSEN even CALLED" -> CREAM QUOTE CARD "“ISRAEL has become NVIDIA'S second home" + orange "— Jensen Huang, Dec 2025" -> Globes article screenshot (Kiryat Tivon campus render).
11. 39.4 PAYOFF "And NOW" over campus aerial -> "200,000 by NVIDIA" (box) -> CREAM CARD "CHIPS," + logo grid "BUILDING IT IN ISRAEL" (Crusoe, Nebius, SDS, Highrise AI).
12. 41.7 ironic closer over Jensen: "Not / for / for ONE BID." (serif italic) — callback to the bidding war.
13. 43.0 ORANGE LOGO OUTRO 1.7 s (typed).

## Look (measured)
- **Watermark** "DEPLOY." top-left, pixel/mono display font, white with an orange full stop, x 5.5%, y 15% of height, about 2.5% of height tall. On every shot.
- **Captions (the main device here):** centred at **y ≈ 47%** (mid-frame, not lower third) on B-roll; at **y ≈ 69%** on a talking face. Neo-grotesk, very tight tracking (Helvetica Now Display / Neue Haas Grotesk Display Bold look), **two tiers**: function words small mixed case (cap height ≈ 3.4% of frame) on line 1, the key word(s) in **CAPS about 1.8x larger** (cap height ≈ 6%) on line 2. Lines re-centre as words arrive.
- **Word build:** each word appears on its spoken onset (checked: "So" lands at 3.9 s, word start 3.86 s) with a **3-frame blur+fade in** (≈ 6 px blur, ≈ 40% opacity -> sharp). No scale, no bounce. The whole block cuts away with the shot.
- **Serif italic for time phrases:** "2019", "Four YEARS", "Last QUARTER", "for ONE BID." in a light high-contrast serif italic (Instrument Serif / Editorial New italic look), white. Rule: dates and durations get the serif, everything else the grotesk.
- **Black box behind the caption** when the B-roll is busy (CHIPS., MELLANOX., TODAY, came out of ISRAEL, 200,000): near-black **#1A1514 at about 90%**, tight padding (~0.3 em), square corners.
- **Number cards:** solid **orange #F8620F** (sampled #F86010 99%) with the number in near-black **#111** grotesk Bold, cap height ≈ 10% of frame, centred at 47%; optional small caps sub-line under it in **cream**. **Blur-in 3 frames**, no scale. Hold 0.9-1.2 s.
- **Question / quote cards:** solid **cream #EAE4DA** (sampled #E8E0D8), black text, the same two-tier build; quote attribution in orange; a tiny "source: Bloomberg" line under figures.
- **Name chip:** orange #F8620F rectangle, black caps "JENSEN HUANG · NVIDIA CEO", under the caption at y ≈ 76%.
- **Proof:** real article pages (Globes, Calcalist) shown full-width as the shot, with the caption box over them.
- **Transitions:** hard cuts only (s4.jpg: CHIPS. -> cream card, no frames between).
- **Grade:** none visible beyond the sources' own; footage is real (keynotes, drone aerials of Yokneam/Kiryat Tivon, NVIDIA press B-roll, conference clips, Israeli news photos). No AI pictures.

## Sound (demucs music stem, `spec_music.png`)
- Bed: a sustained synth drone/pad around 700-1000 Hz (+ a faint 1.3 kHz line) under the whole voice, about **17 dB under the narrator** between hits (stem -35 dBFS vs vocals -18 dBFS).
- **Sub-bass drops (20-150 Hz) hit exactly on the number/date cards and hold 2-3.3 s:** 1.2 s (200,000), 6.0 s (2019), 15.8 s ($7 BILLION, held through "2,000 people"), 25.8 s (6,000), 38.0-42.5 s (quote -> 200,000 payoff). During a drop the music stem rises to -15 dBFS, i.e. level with the voice.
- Short ticks (thin vertical lines to ~5 kHz) at 1.4, 4.1, 7.0 s — small UI ticks on card entries.
- Outro 43.0-44.7: dense high transients = **typewriter ticks**, one per typed letter of the logo.
- Not beat-cut: 11 of 48 cuts within 60 ms of a detected beat (≈ chance).

## Ending / CTA
The last spoken line is a joke callback ("Not bad for one bid"). Outro: orange full frame, "DEPLOY." typed one letter every 2 frames (the full stop sits there first), then "PEOPLE BUILDING WITH AI, ON AIR." typed in tiny mono with a block cursor at 1 letter per frame, then a black "@DEPLOYTLV" chip pops on. 1.7 s, no voice. CTA only in the description ("Where should the next 200,000 go? 👇").

## What makes it work
The number IS the hook and gets its own full-colour card with a bass drop, so the three big numbers (200,000 / $7B / 6,000) land like beats. The open-loop question card ("So why Israel?") at 4 s. Real proof on screen for every claim (article, Jensen's own voice, Bloomberg source line). One-second shots with the caption built word by word keep the eye moving without any transition effect. The close is a callback joke, not a moral.

## Files
`ref.mp4` (5.5 MB), `ref.info.json`, `words.json/.txt`, `cuts.txt`, `sheet.jpg`, `g1-g3.jpg`, `s1-s4.jpg`, `spec_music.png`, `audio.txt`.
Full working folder (stems, spectra): `A:/CLAUDE WORK/explainer-refs/DgaoGGrx6Z1/`.
