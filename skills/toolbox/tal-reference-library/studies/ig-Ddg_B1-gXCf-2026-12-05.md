# ig Ddg_B1-gXCf — Montana Tucker, talking to camera + B-roll (MEASURED 2026-12-05)

https://www.instagram.com/reel/Ddg_B1-gXCf/ · @montanatucker · posted 2026-09-20 ·
165.1 s · 1080x1920 · 30 fps · 35,703 likes · 1,035 comments · **views: not in
info.json (yt-dlp gives none for IG), not measured.**
Topic: a rebuttal to Macklemore's stadium speech (Ed Sheeran tour). Tal sent it
2026-12-05 as the reference for his **"TALKING TO CAMERA + B-ROLL"** style.
**Confirmed:** it is that style. She talks into a selfie camera, and her own
sync sound carries the whole film. B-roll covers her on almost every phrase.

Files (heavy ones on A:, not in the repo):
- `A:/CLAUDE WORK/tcb-refs/Ddg_B1-gXCf/Ddg_B1-gXCf.mp4` (46.9 MB, the real file with audio)
- `.../sheets/half_00..08.jpg`: a frame every 0.5 s, 331 frames, ALL looked at
- `.../sheets/aa_pairs.jpg`: before/after for every A-roll jump cut
- `.../sheets/frames30*.jpg`: 30 fps strips of the transitions
- `.../sheets/side_spec.png`, `mid_spec.png`, `sfx_windows.png`: the sound
- here: `shotlist.txt` (117 shots by eye, each with the words over it),
  `transcript.txt`, `words.json` (Groq turbo, word timings), `info.json`

What was actually done: I looked at every 0.5 s frame, at 30 fps strips around
11 transitions and at 10 full-res frames, read the word-timed transcript, and
measured the audio. **I did not listen to it**, so the sound findings come from
spectrograms and levels.

## Numbers

| | |
|---|---|
| shots (by eye) | **117** (the detector fired 188 times: shaky Oct-7 phone footage and cards fading in) |
| cuts/min | **42** overall; **51** with the 4 quote clips taken out |
| median shot | **0.97 s**; 54 % of non-quote shots under 1 s |
| longest | 13.5 s, 8.7 s, 7.8 s (HIS stadium quotes); 4.7 s (concert screen); 3.7 s (her) |
| screen time | her A-roll **32 %** · full-bleed B-roll 37 % · his quote clips 19 % · cards over her blurred A-roll 6 % · 16:9 band over blurred fill 5 % |
| A-roll visits | 29, median **1.4 s**, max 4.8 s; 10 jump cuts/punch-ins inside them |
| B-roll runs | 28 between A-roll visits, median **2.8 s and 3 shots** |
| speech | her 432 words in 133 s = **195 wpm**; the voice never stops (0 gaps of 0.3 s or more under −32 dB) |
| loudness | −14.2 LUFS, LRA 4.9, true peak **+0.4 dBFS** (it clips: don't copy that). The −14 is probably IG normalisation (LESSONS 58) |

## Structure (the arc of a rebuttal)

```
0-7     HOOK      "Imagine doing this [costume photo lands on 'this', 1.17 s] and then years later
                   telling Jewish people what they are and are not allowed to find antisemitic."
7-16.8  RECEIPTS  "This is Macklemore" -> fake beard / wig / nose (one picture per noun) -> 2014 tweet card
16.8-30 HIS WORDS stadium clip, HIS audio, 13.5 s uncut, the source's serif subtitles
30-54   REBUTTAL  "you do not get to tell..." · Pink "the QUEEN" (IG post + article, punched in to the
                   highlighted quote) · blackface analogy over B&W archive film
54-62   HIS WORDS 2 (7.8 s) -> concession "Palestinians should not be forgotten" over her OWN Gaza aid footage
62-70   CREDIBILITY "I have personally gone into Gaza myself": 4 clips of her there
70-90   THE LIST  "who did you forget?": Nova / homes / women / children / hostages / Gaza / Hamas,
                   one clip per item (~1 s each) -> finger-to-lips punch-in "Not one mention"
90-99   HIS WORDS 3 (8.7 s)
99-121  NUANCE    "you can support... demand aid... demand peace" -> heroes/villains war footage ->
                   CALLBACK: 2 s of his own line again ("being against genocide") -> genocide/law montage
121-126 NEWS PEG  3 headline cards, ~1 s each: Al Jazeera, BBC, NYT
126-148 IDENTITY  "I am an artist / I am Jewish / granddaughter of Holocaust survivors" (her own archive),
                   then an "I can X without Y" anaphora, B-roll swapping sides on each half
148-165 THESIS    "Why are we being told we have to choose?" -> "nobody's humanity disappears."
                   ENDS ON HER FACE. No CTA, no end card, no logo. The music fades out over the last ~4 s.
```

## Shot devices (5 kinds)

1. **A-roll**: a selfie phone at arm's length, chest-up, a light-blue wall
   (#86C6E5) and a navy top (#0F2B68). It is ungraded: YAVG 125, SATAVG 26,
   full 0-255, nothing done to the colour. **Jump cuts alternate the framing
   about 1.0x / 1.15x**, and one is an accent punch-in on a gesture
   (finger to lips at "Not one mention", 82.4 s). She is on screen at every
   turn of the argument.
2. **Card over her blurred self** ("receipts"): screenshots of tweets, an IG post,
   an article and headlines. On the cut frame her A-roll blurs heavily, at
   full brightness. The card fades and scales in over ~4 frames, covers about
   90-95 % of the width and sits at centre height. Headline cards push in slowly.
   The article is **punched in, in steps** (wide -> mid -> the yellow-highlighted
   quote) while a mouse cursor sweeps the highlight. Her voice keeps going under
   all of it.
3. **Full-bleed B-roll**: photos and video, swapped on nearly every word inside a
   clause. Third-party bugs, handles and burned subtitles are left on (MEE, an
   @handle, an IDF tag, a location pin, her old reels' yellow captions).
   Faces are blurred in the Oct-7 footage.
4. **16:9 band over a blurred, enlarged copy of itself** for horizontal clips
   (about 0.19-0.80 of the frame height). Used for the rally shots and her
   family photos.
5. **Quote clip**: the opponent's own audio, uncut 2-13.5 s, with the source's
   serif subtitles (Georgia-like, white, 2 lines, y ≈ 0.80). **Her captions
   switch OFF.** It is replayed as a 2 s callback at 110.6 s.

**On the word:** B-roll in-points land within 3 frames of a word start 66 % of
the time, but a random-time control scores 60 %. At 195 wpm timing alone proves
nothing (same finding as voiceover-broll.md). The contact sheets are the
evidence: the caption on the B-roll's first frame names what is shown in
about 2 of 3 cuts ("Fake beard" -> the beard, "The histories" -> archive
minstrel film, "Families murdered inside their homes" -> bodycam inside a home,
"I am Jewish" -> her in an Israel-flag outfit). The other third is **clause-level
carpet**: "is one / serious / accusations / under / international law" = 5
different war clips on 5 words of one clause.

**Where it was found:** her own archive (Gaza aid trips with her old burned
captions, stage performances, family photos, awards, Social Accords boardwalk
signs); news and agency footage (Oct-7 bodycam, the Hamas hostage handovers,
Middle East Eye); creators' concert phone clips (left with their @handle);
screenshots (X, Instagram, Jewish Journal, Al Jazeera, BBC, NYT); archive
minstrel film; press photos of Macklemore. Every receipt is real. None is made up.

## Captions (measured on full-res frames)

| | |
|---|---|
| font | neo-grotesque bold, **closest Helvetica Neue Bold** (Arial Bold as the free stand-in), slightly tight tracking |
| colour | fill #FCFCFC (white). No gold, no colour emphasis |
| edge | **soft black drop shadow** down and right, blurred. **No outline, no box** |
| case | **sentence case with punctuation**, curly quotes when quoting. Emphasis = ONE word in caps ("The QUEEN", the only one in the 0.5 s sampling) |
| size | ascender height ~70 px of 1920 (0.036 H) ≈ **95 px font at 1080 wide (0.088 W)** |
| position | centred horizontally, **centre y ≈ 0.57** (baseline ≈ 0.59), the same on A-roll, cards and B-roll |
| amount | **1-3 words, mean ~2, one line**, never two lines |
| animation | **none**: a hard swap every ~0.5-0.8 s, exactly on the speech |
| off | during the opponent's quote clips (the source's serif subtitles take over) |

The closest built look is `"captionStyle": "classic"` / `"nas"`: white, sentence case,
shadow, no stroke. Set `capY ≈ 0.57` and `captionKeys: []`.

## Sound (from spectrograms, not by ear)

- **Music bed**: a soft tonal pad (held notes ~0.8-1 kHz) under the whole film,
  side channel −35 dB RMS vs mid −17 dB, so **~18 dB under the voice**. It
  **drops 9-14 dB under the opponent's quote clips** (side −44 to −51 there).
  It fades out over ~160-164 s. The track was not identified.
- **Low impact "boom" hits (probable SFX)**: broadband low-end bursts under
  200 Hz, ~0.3-1 s, at **~0.7 s (hook), 8.0 s ("Fake beard"), 32.7 s ("Jewish
  people", cut to the rally band), 80.1 s ("dragged into Gaza"), 100.9 s
  ("humanitarian aid"), 158.3 s ("And as artists", the final section)**. Each
  sits on a section turn or a hard cut into B-roll. There are no whooshes or
  risers: nothing broadband rises before a cut.
- **The source clips' own sound is let through** under her voice on the war
  footage (74.3-76 s, the Oct-7 bodycam; 114.4-115.5 s, explosions), heard as
  sustained low-end bursts. That is part of the bed, not a stock SFX.

## Transitions, graphics, logo

- Hard cuts everywhere. The exceptions: the card blur-in (4 frames), the stepped
  punch-ins on the article, and one zoom-blur push into quote clip 3 (89.8-90.2 s).
- **No made graphics**: no counters, no kinetic type, no title, no lower thirds,
  no logo, no watermark of hers, no end screen.
