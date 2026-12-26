# Builders of the Middle East: Parastoo Ahmadi reel (DgK4cCHNUBT), studied 2026-11-25/26
Tal: "Let's make a video about this - something similar, generate AI shots" ... "study every detail: SFX, VFX, captions, colors,
everything, logo, ending screen" ... "make something a bit similar, but better" ... "Don't copy the exact same as builders ...
It cannot look the same ... we're gonna make the same similar story."

Low-res copy (360x640, 25 fps, 48.6 s), info.json, words.json (Groq whisper-large-v3 word timings), shots.png (one frame per shot,
labelled), study/ (frame strips of the open, the glitch and the end; spectrograms). Posted 25 Nov 2026 (International Day for the
Elimination of Violence Against Women); 928 likes, 78 comments when pulled. Loudness -14.2 LUFS = Instagram normalisation (LESSONS 58).

## Numbers (measured)
- 32 shots in 48.6 s = 39.5 cuts/min, mean 1.5 s. 133 words = 164 wpm. Voice starts at frame 1, "Share this." at 47.8 s, then the file ends.
- Script, verbatim timing in words.json: claim (0-4.6 "A woman in Iran has been lashed 74 times for singing without a hijab") ->
  name (4.8) -> what she did (6.9-14.9: 2024, private concert, YouTube, 3.3 million) -> the price (15.4-25.5: two years later, 74
  lashes, banned from performing and leaving for two years) -> the law (25.5-32.8) -> the date hook (33.3-43.9: International Day
  ... the regime commits that violence every day) -> "For what? For a woman who simply wanted to sing." -> "Share this."

## Picture (judged by eye, shots.png)
- 0-4.8: AI VIDEO, their signature look: a woman in black holding a mic before a red wall, a man's shadow with a whip; a black-gloved
  hand with a whip, red background. Slow motion in both (real AI video, not stills).
- 4.8-15.3: her real concert (close-up, wide caravanserai stage).
- 15.3-21.4: aerial of a prison, a guard on a walkway, then stock footage of a PUBLIC CANING in white robes (this looks like Aceh,
  Indonesia, not Iran - misleading; we do not do this).
- 21.4-25.8: concert again; 3-frame GLITCH transition (RGB split + horizontal smear + motion blur) into a desaturated, vignetted,
  chromatic-aberration treatment for "banned from performing ... for 2 years".
- 25.8-32.8: Tehran aerial with flag, police motorbikes, an official, a cleric, women in hijab on a street.
- 33.2-41: UN General Assembly hall, orange #NoExcuse #16Days event, a speaker, a march.
- 41-48.6: caning again, "For what?" on a white-robed close-up, concert wide, black-and-white concert close-up under "Share this".
- Grade: high contrast red/black for the AI open; source footage untouched; B&W for the ban beat and the ending.

## Text
- Captions: small white bold sans, sentence case, phrase by phrase (2-4 words), centre of frame (~38% height), HARD swap (no
  animation); a yellow Arabic translation line under every English line.
- Logo: "BUILDERS Middle East" white wordmark top right, every frame.
- No title card, no lower thirds, no arrow, no numbers on screen, no end card: it ends on the B&W concert + "Share this".

## Sound (spectrograms; I cannot listen)
- A dark music bed under everything (sustained low tones visible from ~0 s and steady from ~17 s).
- Broadband hits on the lash beats (~1.6 s, ~18.5 s cut into the caning), a noise burst under the glitch (23.3-24.1 s), a whoosh
  into the UN section (37.9 s). Music runs to the end, no stinger.
- (The HF-band scan mostly found the narrator's sibilants: not a usable SFX detector on narrated reels.)

## What we take, and what we do NOT
Take: the claim-in-the-first-sentence hook, real concert footage as proof, the law explained in one line, end on her humanity.
Do NOT copy (Tal: "it cannot look the same"): the red-wall/whip-shadow AI open, their caption look and Arabic line, the glitch +
B&W treatment, the UN segment, the logo position, the "Share this" ending, and never stock footage from another country.
Ours (system/projects/ai-story-parastoo/v1/story.py): the house deploy look; Tal's hook "THIS WOMAN" with the gold arrow on her REAL
face; her REAL voice (she speaks to camera at 57.5 s of her own concert: "I'm Parastoo Ahmadi ... wherever in this world you are,
be well and be happy"); her real written statement card; AI only where no camera was (phone, arrest, court, the lash, Qom drone,
street); her own band's instrumental as the bed, which drops out when her voice comes in.
