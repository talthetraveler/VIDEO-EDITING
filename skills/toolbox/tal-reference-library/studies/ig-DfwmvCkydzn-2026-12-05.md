# ig-DfwmvCkydzn — "Grandma Droniak" creator story (@theobsession "Obsession", 15 Nov 2026) — MEASURED 2026-12-05

Tal sent it as a reference for our AI-voice explainer / story reels ("deeply analyze ... every single small detail").
Files here: `ref.mp4` (720x1280, 24 fps, 11.6 MB, IG download), `info.json`, `words.json` / `words.txt` (Groq
whisper-large-v3, word timings), `sheet.jpg` (one frame per detected segment, 82), `cuts.txt`, `strip-post-card.jpg`
(24 fps strip of the "shrink into a post" move). Working files (2 fps frames, 24 fps strips, demucs stems, spectrum):
`A:/CLAUDE WORK/explainer-refs/DfwmvCkydzn/`.

**What was actually done:** downloaded with audio; scene-detected twice (PySceneDetect content -t 22 and -t 14, plus
ffmpeg scene score); looked at a frame of every segment and at 24 fps strips of 5 passages; sampled colours from
full-res frames; transcribed with word timings; split voice/music with demucs and measured both stems (level, tempo,
percussive/harmonic energy, pitch). I cannot hear audio: everything about sound is measured, not listened to.

## Numbers
| | |
|---|---|
| Account | Obsession `@theobsession` (creator-economy news page). 23,270 likes, 567 comments (info.json; no view count) |
| Length | 65.9 s, 24 fps, 720x1280 |
| Words | 210, **191 wpm**, first word at 0.00, last ends 66.08 — **no voice gap over 0.25 s anywhere** (vocal stem RMS) |
| Shots | ~57 picture changes by hand count (**~51 cuts/min**, median ~1.0 s); conservative detector 48 (43/min, median 1.25 s) |
| Longest shot | 4.4 s (the two funeral-rule notes on red, 17.9-22.3) |
| Flat colour cards | red ~10.4 s + white ~5.7 s = **~24 % of the runtime** |
| Loudness | -14.1 LUFS, LRA 1.6 LU, TP -2.1 dBFS (IG-normalised, LESSONS 58) |

## Script (beat by beat)
1. **Hook 0-2.7 s, a stack of three facts that don't belong together:** "She's 96, has 20 million followers, and pays her
   $12,000 a month care home bill with internet money." Age + audience + money. The picture: four photos of her in the
   first second (6 / 4 / 6 / 10 frames), then her TikTok profile card with the follower count counting up.
2. Name: "Meet Lillian Droniak, better known online as Grandma Droniak."
3. Origin: "She started posting videos back in 2020. When asked why, in her own words, I'm bored."
4. Viral moment 1: three rules for her funeral, Bertha ("The whole internet asked the same question. What did Bertha do?").
5. Viral moment 2: first date in 25 years ("She filmed herself getting ready and millions watched").
6. **"But her biggest viral moment..."** the eviction threat, the torn letter, the $12,000 callback, Paris Hilton, the
   settlement with its punchline condition ("as long as she didn't supply alcohol to other residents").
7. Today: brand deals, grandson edits, income covers the fees "plus more".
8. **End = callback to the hook number:** "At 96, she isn't slowing down." Fade to black in ~3 frames. No end card, no logo,
   no spoken CTA (the CTA is in the post text: comment "OBSESSION").

Narrator: male, F0 median 163 Hz (p10 142 / p90 205) — the same voice as DeoY3BsSaH- (168 Hz), so it is the account's
house voice. Continuous delivery with no pauses and no audible-level breaths between sentences = an AI voice (ElevenLabs-
style) with gaps cut out, or generated that tight. Conversational-news register, sentence-case script, numbers spoken
exactly ("$12,000", "25 years").

## Pictures — what each kind is and where it likely came from
- **Her own TikTok/IG clips (~45 %)** — selfie videos in her flat ("EYES UP HERE", "Moisturized Baddie" shirts), the
  supermarket, the deck dance. Source: @grandma_droniak. Often punched in hard (150 %+) and jump-reframed inside one clip
  (25.2-26.4: three reframes on "Then she went on her first date").
- **Press-style portraits (~8 %)** — her in leopard print on a chair, pink studio backdrop, kitchen, Times Square with
  photographers behind. Look like magazine/news shoots (no credit visible). Could be AI recreations; not provable.
- **Platform screenshots on white (~10 %)** — her TikTok profile card (follower counter animates up), a commenter's "What
  did Bertha do!?!?" with a **red underline drawn under it**, Paris Hilton's comment. Rebuilt or screenshotted from the apps.
- **Cinematic "illustration" B-roll (~20 %)** — hands counting dollars, a suburban house at dusk (used twice, 4.2 and
  61.0), a pen signing ("a settlement"), whiskey poured over ice ("supply alcohol"), a night patio party ("late visitors"),
  a woman at a laptop ("the same question"), a funeral crowd, a laptop with an edit timeline, a young man shaking an old
  woman's hand ("her grandson"). All warm, shallow focus, slow push, no watermark, same finish. They read as **AI video
  (Veo/Kling-style) or premium stock**; the "grandson" is almost certainly not her real grandson. **Literal word-matching:
  every abstract line gets a literal picture of the noun said.**
- **Celebrity press photo** — Paris Hilton red-carpet still (agency photo, e.g. Getty; no credit shown).
- **Flat colour cards (~24 %)** — solid red-orange **#F6451C** (sampled; fine grain/noise on it) with the caption in white,
  or pure white #FFFFFF with black caption / a screenshot. Used on connective words ("with internet money.", "better known
  online", "she met online.", "her retirement home.", "to live", "plus more.") — the card IS the caption, a breath between
  pictures. One red card carries two numbered paper notes (funeral rules 1 and 2) with a soft vignette.

## Captions (the signature)
- **Font:** a tight geometric/neo-grotesque sans, SemiBold. Double-storey a, straight-tailed y, slanted t cut. Nearest
  match we own: **Inter Display (opsz 32) weight 600 with ~-2 % tracking**; the real face may be SF Pro / Google Sans /
  Instagram Sans — not identified for certain (font comparison image in the A: work folder).
- **Size: small.** Cap+descender height 35 px on 720 = font ~36 px = **0.05 W (≈54 px at 1080)**. One line only, never wraps.
- **Case:** sentence case WITH punctuation as spoken ("She's 96,", "Meet Lillian Droniak,", "plus more.").
- **Colour:** #FFFFFF on footage and red cards; #000000 on white cards. **Soft dark drop shadow** (≈2 px down, ≈3-4 px blur,
  ~50 % black), no outline, no box. On busy light footage it is barely legible — they accept that.
- **Position:** centred horizontally, **vertical centre at 0.50 H** on every shot.
- **Build:** words appear **one by one exactly on the spoken word** (0-1 frame lead), hard on, no fade/scale/colour change.
  The phrase is laid out for its full width first and each word appears **in its final place** (the first word does not
  re-centre as more arrive). Phrase = 1-4 words; then it clears and the next phrase starts.
- **Numbers become counters in place of the caption:** "her $12,000" shows "her $788 ... $12,000" ticking up; "$12,000"
  later counts from ~$8,770. Counters tick **on twos** (new value every 2 frames, 12 fps feel), linear, ~0.8-1.3 s.
- No captions on some graphic shots (map-like/screenshot moments let the screenshot speak).

## Motion / VFX
- **Hard cuts only.** No whooshes, no flashes, no glitches, no transitions except: the end fade (~3 frames to black).
- **Shrink-into-a-post (29.4-31.1, strip saved):** her full-frame selfie clip scales down over ~14 frames onto a white page
  as a rounded-corner phone-post card, while a heart counter at its bottom-left counts 7.x M → 10.2 M — animated on twos.
- Profile card pops in by scaling up over ~2 frames; follower count counts up.
- Slow push-ins on B-roll; hard punch-ins/jump reframes on her lo-fi clips.
- Red marker underline under a username / a comment (hand-drawn look).

## Colour
- Footage is pushed **warm and saturated with a filmic tone curve**: mean saturation 0.56, R-B warmth +0.29, blacks lifted
  (2nd percentile 0.06 ≈ 15/255), whites rolled off (98th percentile 0.78 ≈ 200/255) = a soft, slightly matte, contrasty
  orange-teal look applied to everything, even her phone selfies. No vignette (corner/centre luminance 0.97), light grain.
- Palette: red-orange #F6451C, white #FFFFFF, black text, warm amber footage.

## Sound
- **Music under the whole thing, never ducked and never dropped:** music stem -22.8 dB RMS vs voice -17.4 dB = only
  **5.4 dB under the voice** (loud for a narration). Tempo ~108 BPM, steady drums, heavy low end (33 % of energy below
  120 Hz) — a beat-driven hip-hop/lo-fi-style bed (genre by measurement, not by ear).
- Structure follows the story: harmonic layer lifts at ~26 s (the first-date section), **drums drop out 44-52 s** (the
  settlement) and return at 54 s, music cut hard at the end with the fade.
- SFX: none found as a consistent layer — only 7 of the 40 strongest music-stem transients sit on a cut, the rest are
  the beat. No whoosh-on-cut, no counter ticks detectable.

## The 3 most copyable devices
1. **Red/white caption cards as breathing beats** — ~1 s solid #F6451C (white text) or #FFFFFF (black text) on the
   connective phrase between two pictures; a quarter of the runtime.
2. **Numbers as counters in the caption slot** — every money/follower number ticks up on twos to the spoken value.
3. **Literal B-roll for every noun + platform screenshots** — the post card shrinking out of her clip with a live heart
   count, profile card with a follower counter, the comment with a red underline.
