# DgfgxCjNsPx — @businessbulls.in "Business Bulls | AI": James Dumoulin / School of Hard Knocks (AI founder explainer)

Sent by Tal 2026-12-05, labelled "AI EXPLAINER". Measured 2026-12-05 by a reference agent.
Source: https://www.instagram.com/reel/DgfgxCjNsPx/ — posted 3 Dec 2026, **3 likes, 0 comments** (info.json; the account
is small — Tal sent it for the craft, not the numbers). 720x1280, 30 fps, 69.1 s, -14.2 LUFS / LRA 1.6 LU / TP -0.2 dBFS
(IG-normalised). The mp4 is 15.2 MB, so it stays on A: `A:/CLAUDE WORK/explainer-refs/DgfgxCjNsPx/ref.mp4`.

**What was actually looked at:** 139 frames at 2 fps (sheet1/sheet2), 8 full-res frames (hi_a, hi_b), seven 30 fps strips
(hook, white-flash, black word card, PiP montage + glitch, end card, caption swap), Groq word timings, demucs + HPSS +
music-stem spectrogram, colour sampling, caption bounding boxes, PySceneDetect content + adaptive.

## 1. What it is — Look E (Obsession person-explainer) with Look C (FOUNDED) cards
A founder success story told by an AI narrator over the subject's OWN posted clips (~60% of the picture), the celebrities
he interviewed, literal stock B-roll per noun, and black/white word cards. Same skeleton as Obsession/FOUNDED:
number hook -> "Meet X" -> backstory -> struggle -> the change -> big break -> proof numbers -> soft moral.
**It ends on a moral** ("proving that sometimes the smartest move is asking better questions") — the thing ai-explainer.md
says never to do; Deploy's ironic last line is better.

## 2. Script, narrator, structure
- 218 words in 67.1 s = **195 wpm**, no voice gap over 0.25 s anywhere (only 0.32 s after "SXSW.") — pauses edited out.
  Male, F0 median **97 Hz** (p10 75 / p90 135), deep even read; the account name says AI. Music only **5.1 dB under**
  the voice — loud bed.
- **Hook (0-4.5 s):** "This 24-year-old built a $37 million empire by asking billionaires for advice." The headline is on
  screen verbatim from frame 0 (no animation) in a white box, black ALL-CAPS, with a lime pill **"MEET THE FOUNDER"**
  above it; under it a **9-frame-per-shot photo montage** of the subject (3 photos in the first 18 frames), then a gold
  play button, Shaq, McConaughey, a billionaire — the payoff faces up front. Regular captions are off during the hook.
- Beats (s): 4.7 white flash -> "Meet James" / 7.7 December 2019 (dancing-alien meme) / 9.6 teenage photos / 12.5 TikTok
  dance clip / 15 posting daily / 19.3 black card "By August 2020" / 20.6 his old YouTube talk + 24.2 growth bar chart /
  26.3 black card "now he wanted to turn that skill" + white card "INTO A BUSINESS" / 28.5 student writing, UT Austin aerial
  / 31-34 struggle / 34.2 black card "so he changed his APPROACH" / 37 interviewing / 39.2 the School of Hard Knocks badge
  on black / 41-45 strangers montage / 45.5 black card "his big break came" -> two-size "In / 2022" / 47.5 Mark Cuban on
  stage, 49 with Cuban at SXSW / 51.1 stock door opening into light ("opened doors") / 52.3 16:9 strip montage of
  celebrity interviews / 54-56 Tom Brady, Shaq, Will Smith / 56.3 play buttons "26 million followers" / 59 "$37 million"
  / 61.7 lifestyle photos / 63-67 him again / **67.4 end card**.

## 3. Pictures, and where they come from
- **Subject's own content** (his IG/TikTok/YouTube posts, podcast clips, street interviews): ~60% of runtime.
- **Celebrity interview clips** from his channel (Shaq, Will Smith, Tom Brady, Rick Ross, Cuban): proof of the claim.
- **Stock / found**: dancing-alien meme (December 2019), a TikTok dancer (dance videos), typing hand on a phone (capture
  attention), pen on notebook (studying), UT Austin aerial (the university), a door opening into light (opened doors),
  a generic blue bar chart (growth). Literal, one noun = one picture.
- **Designed cards**: pure black #000 word cards (40-50% of the frame empty), one pure white card, the badge on black.
- A fine **halftone dot screen** is visible over bright footage (Charli clip, sky) — a texture overlay, low opacity.
- Persistent **corner watermark**: small "b + bull" logo + "BUSINESS BULLS" (Inter-like caps), top-right, y 0.093.

## 4. Captions
- **White #FFFFFF bold neo-grotesk, sentence case, tight tracking** (closest free: **Inter Bold / Inter Display SemiBold,
  -3% tracking**; looks like SF Pro Display Bold). Soft dark shadow, no box. Height incl. descenders **32 px of 1280
  (2.5%)**, width 41-72% of frame, centre **y = 0.50** fixed — same slot and look as Obsession.
- Phrases of 2-5 words, **hard swap per phrase** (no per-word build on footage), swap ~0-0.2 s after the first word's
  onset (Groq timing; ±0.2 s).
- **On black cards the words build one at a time** (strip-blackcard-build): first word blurs in over 1-2 frames, each next
  word appears hard on its onset, the line re-centres. Two-size variant: small "In" over a big "2022" (~2.3x).
- Emphasis = a word alone on its own card, in CAPS: "APPROACH" (black card), "INTO A BUSINESS" (black on white).
- Hook box: black Inter ExtraBold caps on white #FBFDFC, two lines, ~0.66-0.71 of height; pill lime **#F2FF5A** with dark
  text.

## 5. Motion / VFX (30 fps)
- **White-flash glitch transition** (strip-whiteflash, f135-f145): 2 frames of RGB-split/scan glitch -> 4 frames pure white
  -> a pink/coral light-leak flash over the next shot -> clean by f145. ~10 frames. Used 5 times (4.5, 9.0, 14.5, 24.0,
  28.0 s) and once at 53.5 s with a teal/purple glitch.
- **16:9 strip montage** (strip-pip-glitch): the picture shrinks to a letterboxed strip at y 0.33-0.67 on black and four
  celebrity interviews cut every **~0.4 s (11-13 frames)** under one caption, then glitch-flash out. FOUNDED had the strip;
  this uses it as a machine-gun list.
- Hook montage: 9-frame cuts (0.3 s) of photos of the subject.
- **End card (strip-endcard, f2013-2027):** the corner watermark grows and flies to the centre over ~10 frames while the
  background blurs; then an Instagram "Business Bulls / Follow" chip appears under it and a cursor clicks Follow. 1.7 s.
- Cuts: 48 shots (adaptive detector) + 4 strip micro-cuts it misses = **~45 cuts/min, median shot 1.3 s**.

## 6. Sound
- Driving trap/hip-hop beat (~86 BPM, 808 kicks; chroma E/D#/F/G#), **the drums drop in at ~4.7 s** = the white flash
  after the hook sentence (0-4.5 s is pad only). Loud all the way (5 dB under voice).
- **Drop-out 46-48 s** (music -33 dB vs -23) on the black card "his big break came / In 2022", back on Mark Cuban — the
  "silence before the turn" every explainer uses.
- SFX: a big low hit at 29.8 s (+29 dB, the change of scene to the university), a riser/whoosh 39.6 s (badge reveal),
  glitch clicks at 52.1/52.3 s (strip montage), shutter-like ticks at 0-1 s; descending pitch sweeps (~600 -> 300 Hz, tape
  stop / downlifter) at ~1.5-3.5, 27-29 and 47-50 s.
- Cuts are not on the beat (4/40 transients within 90 ms of a cut).

## 7. What to copy (ours: SA gold #FACC27 instead of lime; our own subject footage)
1. **Hook box over a photo montage**: the spoken hook as a static headline box + a small "MEET THE FOUNDER"-type pill, with
   the subject's photos cut every 9 frames and the payoff faces (who he met) in the first 4 s; captions off until it ends.
2. **Watermark-to-end-card**: the corner logo flies to centre over a blurred last shot + a Follow chip with a cursor click.
3. **16:9 strip machine-gun list** for "including X, Y and Z" moments, plus the black word card with a two-size year.
Avoid: the moral ending; the meme alien (off-tone for us).

**Could not measure:** fonts by eye only; whether the halftone is on every shot (seen on bright shots only); views; the
source of the stock shots (generic, no watermarks visible); which TTS.
