# SUPERSEDED 2026-12-05 - older rules a newer dated decision overrides

Moved here VERBATIM on 2026-12-05 (Tal: *"run through all my stuff ... taking out the parts that we don't need
anymore"*). Nothing was deleted. Each block says which file it came from, the line range it had there, and what
replaced it. The original file keeps a one-line pointer to the block's id. **These are history, not rules: do
not build from them.** If a newer rule turns out wrong, the old text is here to compare against.

## N1 - from `formats/nas-explainer.md` (lines 179-182 before the move)

**Replaced by:** the 2026-12-05 NVIDIA / Birhan boxes at the top of formats/nas-explainer.md ("where these disagree with anything below in this file, these win") and its CURRENT RECIPE.

````text
> **For a Social Accords video, skip to the section at the bottom** —
> measured 2026-09-27 from two of his own. It overturns this table on the
> things that matter most: **1–2 caption words, not 4–6; ~180 wpm, not 132;
> 29–39 cuts/min, not 22.** The table below is NAS Daily's own channel.
````

## N2 - from `formats/nas-explainer.md` (lines 187-202 before the move)

**Replaced by:** formats/nas-explainer.md CURRENT RECIPE + 2026-12-05 boxes (Tal's NVIDIA cut: 19 cuts/min, 164 wpm, captions y 0.633, 2-4 words) and by its own 2026-09-28 section "NAS DAILY AS OF 2026-09" ("The top table of this file is out of date").

````text
All numbers below are **measured** from 10 top-performing NAS Daily verticals
(477K–6.8M views), not from blog posts. **[M]**

| | |
|---|---|
| **Title card** | Optional. If used, a centre reveal card rather than the top pill |
| **Captions** | **Bottom third y ≈ 0.76**, SENTENCE case, white bold, **NO stroke** (soft shadow only), **4–6 words visible**, ONE span lit `#FFE21F` |
| **Caption emphasis** | **Static semantic emphasis, NOT karaoke.** ~half the cards have no lit word at all — this is the key difference from the street format |
| **Hook** | Strong first line of the script. State the surprise immediately |
| **Pacing** | **22 cuts/min** (range 16–27). Median shot **2.4s**. 15% of shots under 1s |
| **Speech rate** | **132 wpm** — slower than conversational. Derived rule: **one cut every ~6 spoken words** |
| **B-roll** | Heavy. The picture illustrates the narration continuously |
| **Graphics** | Yes — numbers get their own full-screen animated beat |
| **Music** | Continuous bed under the VO |
| **Runtime** | **64–178s, median 157s** |
| **Natural audio** | Under the VO, present but secondary |
````

## N3 - from `formats/nas-explainer.md` (lines 299-302 before the move)

**Replaced by:** the 2026-12-05 caption looks measured off Tal's newest work (formats/nas-explainer.md top boxes and CURRENT RECIPE): NVIDIA 2-4 words at y 0.633 with no gold word, Nissim 1-3 words, Birhan 2-5 words; key names go in a big gold TITLE word, not an inline caption word.

````text
- **1–2 words at a time**, sentence case, white, **no heavy stroke**, soft shadow.
- **One key word lifted in yellow/gold**: *story*, *paycheck*, *Coffee shop*,
  *the Holocaust*, *Margaret Feder*, *per year*, *America*, *In need*.
- Lower-middle of frame.
````

## N4 - from `formats/nas-explainer.md` (lines 351-392 before the move)

**Replaced by:** Replaced for this format by the 2026-12-05 caption looks "nvidia" / "nissim" / "fabian" (formats/nas-explainer.md, "Built 2026-12-05" box); the 2026-12-05 target box says "nas" is "Bahnschrift with a gold word at 0.72 - wrong for all three". The code option is unchanged.

````text
## USING IT — `"captionStyle": "nas"` (built 2026-09-27)

```json
{
  "captionStyle": "nas",
  "captionKeys": ["paycheck", "Coffee shop", "the Holocaust", "per year"]
}
```

- **`captionStyle: "nas"`** switches `build-edit.mjs` to this look. Leave it
  out and every project renders the street style exactly as before — the
  change is 4 guarded lines in the builder and a purely additive block in
  `render-caption.py` (verified by diff: 0 lines of the street path removed).
- **`captionKeys`** names the gold phrases. **Gold is never automatic** —
  about half their captions have none. A caption containing a key gets it
  lifted; the longest match wins; everything else stays white.
- Height defaults to block-centre **y 0.72** (white line ~0.70, gold ~0.77).
  `capY` still overrides.

**How it was matched, not guessed:**

| | theirs (measured) | ours |
|---|---|---|
| gold | #F7CB30 – #FACC27 | `#FACC27` |
| font | narrow humanist sans | Bahnschrift **SemiCondensed** — width **94.5–96%** of theirs at matched height |
| gold word | 1.4× white, line below | 1.4×, line below |
| gold size at 1080 wide | ~142px | 140px |
| case | sentence case | preserved end to end, including hand corrections |
| edge | soft shadow, no outline | soft wide shadow + a tight one, no outline |
| numbers | big bold white, words beneath | Bold SemiCondensed 1.6×, words beneath |

**Two deliberate differences:**
- **A second, tighter shadow.** Theirs alone failed on a bright busy
  background — white words over a white blanket went grey-on-white in the
  first real render. Still no stroke.
- **Always centred.** They sometimes stagger the white line left of the gold
  one; that reads as a per-shot hand choice, so centre is the default.

**Not identical:** the typeface family. Theirs is rounder and softer;
Bahnschrift is more squared-off. Proportions match, personality does not
quite. If Tal supplies their actual font file, swap `NAS_FONT` in
`render-caption.py` and nothing else changes.
````

## A1 - from `formats/ai-story-reel.md` (lines 858-878 before the move)

**Replaced by:** the HOUSE LOOK box (2026-11-23, "overrides the caption and ending rules below") and the HOUSE PASS (2026-11-24) at the top of formats/ai-story-reel.md, and since 2026-12-05 by CAPLOOK "arno" (LESSONS 2026-12-05 Romeo/Thaha notes; CURRENT RECIPE).

````text
Tal: *"you choose the best or whatever you want, to make our own style."*
Chosen, and built in `system/projects/ai-story-kit/captions.css` (sample:
`ai-story-kit/tal/tal-story-style.mp4`). It has not been used on a real video
or approved on one yet; treat his first reaction as the real test.

It is the Comma Effect's system in his colours, not their red:

| piece | class | what |
|---|---|---|
| caption | `cap-tal` | white rounded pill, black Montserrat 800 caps, 48px, 2-3 words, key phrase only, at 65% height |
| the number / the turn | `cap-tal gold` | the same pill in his gold `#FACC27` |
| name card | `cap-tal-name` | the name in white Cormorant Garamond, a gold tag line under it |
| a real quote | `cap-tal-quote` | white italic EB Garamond (the Jewish Business Report feel), key words on a gold highlight |
| big number | `cap-tal-big` | the figure huge in gold over a darkened shot |
| article proof | `hl-gold` | the DeployTLV re-typeset article, highlight wipe in gold |

Why these: the pill reads on any picture without an outline, white and gold
are already his (LOOK-AND-SOUND: gold `#FACC27`), the serif is kept for names
and real quotes so a quote looks different from narration, and nothing here is
another account's colour. Script in the Venture voice, music 14 dB under the
voice, a whoosh only on designed transitions.
````

## A2 - from `formats/ai-story-reel.md` (lines 956-957 before the move)

**Replaced by:** the HOUSE LOOK (2026-11-23) and CAPLOOK "arno" (2026-12-05); see formats/ai-story-reel.md CURRENT RECIPE.

````text
- **Captions:** the Comma red pill, key phrase only, one at a time. On a Tal
  story swap red for his own colour once he picks one.
````

## A3 - from `formats/ai-story-reel.md` (lines 926-937 before the move)

**Replaced by:** section 9 of formats/ai-story-reel.md (ElevenLabs key added 2026-10-05, "use it for the narrator instead of Kokoro"), the VO take E settings (2026-11-11) and the George narrator of the Yossi Uzan template (LESSONS 2026-12-04).

````text
- **Voice, free and local:** `npx hyperframes tts` (Kokoro). Installed and
  working on this machine as of 2026-10-05 (`pip install kokoro-onnx soundfile`
  was the missing piece). Male voices: `am_adam` (116 Hz, 199 wpm at speed 1.1,
  the closest to Venture/TNG), `am_michael` (117 Hz, 170 wpm), `bm_george`
  (British, 134 Hz, 181 wpm). Kokoro leaves 15-17 pauses of 0.3-0.6s per 45s;
  close them with ffmpeg `silenceremove` to match the references.
- **Voice, Groq:** the key already in `system/.env` lists
  `canopylabs/orpheus-v1-english` (an open-source model), but it answers
  "requires terms acceptance". Tal has to accept that himself at
  console.groq.com; it is not something to click for him.
- **Voice, paid:** ElevenLabs (`system/scripts/generate-voiceover.ts`), no key
  set.
````

## A4 - from `formats/ai-story-reel.md` (line 945 before the move)

**Replaced by:** the HOUSE PASS (2026-11-24: MUSIC = "house", ~12 dB under in the hook, ~19 after, silent 0.8 s before each punch) and musicshape.py (2026-12-05, formats/ai-explainer.md section 4b).

````text
- **Mix:** voice on top, music 14 dB under it (the Comma / Venture mix).
````

## A5 - from `formats/ai-story-reel.md` (lines 998-1002 before the move)

**Replaced by:** section 9 (ElevenLabs) and the ai-story-kit engine flow (story.py -> engine.py -> build1.sh/queue.sh), see formats/ai-story-reel.md CURRENT RECIPE.

````text
2. **Voice:** `npx hyperframes tts` (Kokoro, runs locally, free). The command
   exists on this machine; no voice has been generated or judged yet. The
   ElevenLabs pipeline (`system/scripts/generate-voiceover.ts`) is the upgrade
   if Tal wants a specific voice. Target 170-200 wpm with no gaps: generate,
   then close every pause over 0.3s.
````

## A6 - from `formats/ai-story-reel.md` (line 1005 before the move)

**Replaced by:** the HOUSE PASS (2026-11-24, MUSIC = "house", pickmusic.py) and musicshape.py (2026-12-05).

````text
5. **Music is Tal's**: deliver with the voice on its own track and leave room.
````

## P1 - from `formats/pov-walk-up.md` (line 216 before the move)

**Replaced by:** formats/pov-walk-up.md section 0 (Tal's three target reels, 2026-11-26, "this section wins over everything below"): the 123K reel jump-cuts from the start with alternating 1.17x punch-ins, all three carry music, look C lights the spoken word yellow.

````text
5. **First 12-15 s are one continuous take.** No music, no sound effects, no coloured words.
````

## P2 - from `formats/pov-walk-up.md` (lines 235-241 before the move)

**Replaced by:** formats/pov-walk-up.md section 0 look C (DEFAULT, 2026-11-26): lowercase italic karaoke, spoken word yellow [252,254,0], y 0.623, optional Arabic sub line.

````text
**Captions:** one layer, sentence case, pure white, extra-bold sans, soft drop shadow, lower third, at
most 2 lines, hard cut in and out, at least 0.8 s each. No coloured words, no pop-ups, no emojis. Both
speakers the same. This overrides THE STANDARD's caps for this format, because this is what the
posted cut did.

**Plainest won.** Five versions were made. The one with yellow key words, title cards, pop-ups and
whooshes was stripped back for the final to match the approved reference.
````

## P3 - from `formats/pov-meta-glasses.md` (lines 150-154 before the move)

**Replaced by:** section 6 of formats/pov-meta-glasses.md (Tal 2026-11-20, "Make captions like this!!!": karaoke, spoken word yellow) and formats/pov-walk-up.md section 0 look C (2026-11-26).

````text
**Caption colour, resolved by format:** white here and in THE STANDARD
(2026-09-24); gold stays for the greeting compilation it was measured on.
**Open question for Tal:** the 536K's lowercase serif breaks THE STANDARD's
uppercase sans, and the pipeline has no serif style. Default stays white
uppercase sans until he says otherwise.
````

## S1 - SKILL.md lines rewritten on 2026-12-05 (pointer fixes, old wording kept here)

**Replaced by:** the current SKILL.md text: the stabilisation line in THE STANDARD (Tal's Romeo x Montana note, LESSONS 2026-12-05), the appendix table (49 presets, the archive, IMPLEMENTATION-AUDIT.md, ~290 LESSONS), and the STEP 0 rows for nas-explainer / ai-explainer / ai-story-reel / split-debate (ROUTING.md section 0; LESSONS 2026-12-04 Myron x rabbi V2).

````text
  (There is no stabilisation in the pipeline today — do not add a blanket one.)

| `formats/*.md` | the 16 format presets — the more specific rule wins |

| `LESSONS.md` | 49 defects and their causes. **Read before a rebuild.** |

| Script/VO explaining something, facts, numbers | `nas-explainer` |

| `ai-story-reel` — narrated true story over found photos and real articles, serif captions, built in HyperFrames |

hard cuts to one face full-screen with a whoosh, identity emoji pops with a pop sound, 3 s title card |
````
