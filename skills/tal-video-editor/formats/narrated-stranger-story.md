# FORMAT: NARRATED STRANGER STORY (one person, one surprising fact, his own reason)

Tal, 2026-11-18, handing over Nas Daily's "He never eats after 12 pm"
(`youtube.com/shorts/XNfhCDX_aQE`): *"Nice type of video, I like this. Sound effects,
storytelling was great ... and the color ... if there's any interesting [person] we've met,
you can make a voice[over] kinda like this other story."*

Use it when a travel clip has **one stranger with one surprising thing about their life**
(a rule they live by, an object only their people have, a job nobody guesses) and that person
says the reason in their own words on camera. Tal's cloned voice narrates around them.

Relatives: `no-money-voiceover.md` -> "This is Josh" (third-person profile VO, faster, no host),
`nas-explainer.md` (Nas's long-form numbers), `human-story.md`. This file is the **one-minute,
one-person** version, and the only one with measured SFX and grade.

> **Not the 2026-11-14 "no NAS-style edits" case.** That rule skips Tal's *scripted host
> shoots* (Oasis, Nissim, Younes, Kama). This format is VO over **unscripted** travel footage.

Files: `assets/references/yt-XNfhCDX_aQE/` (source.mp4, info.json,
`transcript/source.mp4.json` Groq words, `contact/` sheets + per-cut strips + spectrogram,
`measure/measurements.json` every number below, `measure/*.py` the instruments).

---

## 1. What was actually done (honesty)

- **Picture:** 116 frames at 2 fps on two sheets, every one of the 19 transitions on an 8-frame
  25 fps strip, 10 fps strips on every big-word caption, 25 fps strips on the flash, light
  leak and whip. Looked at, not inferred.
- **Words:** Groq whisper-large-v3 word timings. They match the burned-in captions on every
  sampled frame.
- **Sound: not listened to.** Measured: demucs vocals / no-vocals split, band energies, onsets,
  event-locked deltas against a random-time control, a spectrogram I looked at. Every SFX
  "kind" below (thud, whoosh, riser) is read from band shape and decay, not heard.
- **Controls (LESSONS 53):**
  - The cut detectors: ffmpeg scene and PySceneDetect agree on 17. Both missed the flash, the
    light leak and the whip, which the strips found. PySceneDetect called 36.76-48.76 one 12 s
    shot; it is three events.
  - The onset scanner found 7 of 7 whooshes and thuds injected into the real mix.
  - Demucs bleed: the other stem correlates 0.02 (mid band) / 0.08 (rms) with the vocal, so no
    speech leaked into it.
  - signalstats read known flat colours correctly (grey 125, black 16, white 235).
  - The first onset pass on the full mix was **useless**. Nas talks wall to wall, so every
    onset was inside a word. Separate first, then scan.

## 2. The numbers

| | |
|---|---|
| Length | 58.0 s, 1080x1920, 25 fps, -15.1 LUFS, LRA 4.7 |
| Shots | **20** (19 transitions) = **19.7 cuts/min**. Mean 2.90 s, **median 2.16 s**, shortest 0.96, longest 8.52 (the hook) |
| First cut | **8.52 s**. The hook holds ONE two-shot (host + subject) for 8.5 s, kept alive by captions and one big word |
| First face | frame 0, the subject, cut out with a glowing orange outline for 0.5 s |
| Speech | 125 words, **131 wpm / 2.18 w/s**. Slow and punchy, one idea per sentence |
| Who talks | host on camera ~21 s (37 %), **subject in his own voice 4.4 s (8 %)**, VO over B-roll ~32 s (55 %) |
| Voice | Third person, present tense, about the subject ("He doesn't..."). Turns first-person plural for the lesson ("we can only be at peace...") |
| Where cuts land | **17/19 just before the first word of the phrase the new shot illustrates (median 0.15 s early)**. 1 J-cut: the monk's voice starts 0.40 s before his picture. **0 cuts on a reaction.** Cuts are NOT on the music: 6/19 within 60 ms of a beat, vs 28 % for random times (chance) |
| Captions | White sentence case, bold rounded sans, soft dark shadow, **~3.2 words per card (1-6)**, two lines, **~0.62 H**. They jump to ~0.20 H when the subject fills the bottom of frame. Most cards light one key word yellow |
| Big words | **8 slams** in condensed bold caps, ~0.60 H, replacing the small caption while up: 12 PM (white), CLEAN, PEACEFUL (yellow) + AND CALM (white), THE MIND! (white+yellow), AT PEACE, DISTRACTIONS (**red**), DISTRACTED! |

## 3. Story, beat by beat (copy this skeleton)

| t | beat | what it does |
|---|---|---|
| 0-8.5 | **HOOK: the person + one rule + one number.** "The guy you see here does not eat anything after 12 pm, for eight years." | Face at frame 0, the rule, the number on a big word |
| 8.5-13.1 | **Rule out the obvious reasons, one shot each.** "Not for health / diet / six-pack." 2.1 / 1.0 / 1.5 s | Each guess gets a literal picture (food for "diet") |
| 13.1-15.8 | **The tease**, host on camera: "The reason will surprise you." | |
| 15.8-17.9 | **Who he is**: "This is a Buddhist monk." | Glow outline + the biggest early boom |
| 17.9-25.1 | **Proof list of 3**: no hair / no new clothes / no bank account or social media | One literal shot each, 1.6-2.0 s |
| 25.1-28.8 | **The why**, in VO: "keep his mind CLEAN" | Big word |
| 28.8-32.8 | **HIS OWN LINE**: "I live like this to keep my mind peaceful and calm." | The loudest hit of the film opens it (+3.8 dB over the voice). His voice leads his picture by 0.4 s |
| 32.8-41.2 | **Widen it**: what he avoids, "the only thing that matters is THE MIND!" | Composite overlay (phone/money), flash punch-in |
| 41.2-48.8 | **Host turns it into a lesson**, walking beside him | Light-leak in |
| 48.8-55.6 | **The lesson for us**, 3 host B-roll shots: "if we want to be happy, maybe we should stop being DISTRACTED!" | |
| 55.6-58.0 | **Sign-off**, host + subject together | Whip in, music out at 56.6 |

The scriptwriting skill's Rule 0 holds even here: the one line that explains *why* is the
subject's own, not the narrator's.

## 4. SOUND EFFECTS, in detail

Measured on the demucs no-vocals stem. "Above control" = above the 90th percentile of the
same measurement at 300 random times.

- **11 of 19 transitions carry an SFX.** Two families:
  - **Low impacts (sub < 100 Hz +22 to +46 dB over the local baseline, decay to -10 dB in
    0.4-0.6 s): 8.52, 10.60, 15.84, 17.92, 21.68, 28.76.** They sit on the first cut after the
    hook, the food shot, the identity reveal, the list items and the subject's own line. These
    are the reveal and proof cuts.
  - **High whooshes (3-8 kHz +16 to +24 dB, 8-16 kHz up to +17): 23.52, 32.76, 36.76, 39.52,
    48.76.** These are the section changes, the flash punch-in, and the turn to the lesson.
  - **One riser**: hi band climbing 16 dB/s for 1.2 s into the 41.2 light leak.
- **8 cuts have no SFX** (11.56, 13.08, 19.72, 25.08, 51.28, 53.48, 55.6, plus the
  host-on-camera cuts). Not every cut gets a sound.
- **Big words:** only THE MIND! (a whoosh, with the flash), DISTRACTIONS (a mid-band hit,
  +18 dB at 300-3000 Hz), 12 PM (a light air shimmer, 14 dB under the voice) and AT PEACE
  (borderline) clear the control. CLEAN, PEACEFUL, AND CALM, DISTRACTED! are silent.
  **Half the slams are silent.**
- **Level:** most SFX peak **1-8 dB under the surrounding voice** (50 ms peak vs 2 s voice RMS).
  Exceptions: the boom that opens the monk's own voice is **+3.8 dB over the voice**, and the
  train shot at 48.76 is +0.7 dB (it may be location wind; there is a two-tone event at
  49.3-49.9, ~800 Hz + 2.4 kHz, that looks like a train horn on the train picture, which
  would be a literal picture-matched effect).
- **Bed:** a music bed sits **~12.5 dB under the voice** between hits (other stem -9.6 dB
  overall, dipping 3.6 dB under speech: light ducking).
  - **0-8.4 s:** a plucked melody only (500-2500 Hz), with almost nothing under 300 Hz.
  - **8.4 s:** the bass enters on the first cut, under the first boom.
  - **21.5 s:** the texture thickens.
  - **56.6 s:** the music ends, 1.4 s before the file does.
- **Rule of thumb for our builds:** thud on reveal / proof / subject-voice cuts, whoosh on
  section changes, a riser only into a transition effect, half the big words silent, and the
  loudest hit of the film where the subject starts speaking.

## 5. COLOUR / GRADE, in detail

| per shot (signalstats, limited range) | mean | min | max |
|---|---|---|---|
| YAVG | 118 | 93 | 171 |
| YLOW (p10) / YHIGH (p90) | 58 / 183 | 33 / 151 | 92 / 212 |
| SATAVG | 24.9 | 9.1 | 41.9 |
| VAVG / UAVG | 143 / 115 (warm: red up, blue down) | 129 / 102 | 158 / 126 |

- **YMIN 0 / YMAX 255 in every shot is the captions** (white fill, dark outline), not the
  picture. On a text-free crop the picture's p1 is 15-67 and p99 104-237: **blacks lifted,
  almost never crushed, whites almost never clipped.** A soft, low-contrast tone.
- **One hero colour.** Saffron/orange pixels (robe, Nas's scarf) sit at HSV saturation
  **0.61-0.84 (mean ~0.78)**. Everything else sits at **0.13-0.48 (mean ~0.27)**: overcast
  sky, grey streets, muted greens. Orange covers 26-69 % of the frame on monk shots.
- **Most of that is wardrobe and location, not grade.** The Nas-only shots (17-19) read
  VAVG 129-134, near neutral, with saturation 9-18. Nobody pushed a global warm grade. They
  shot an orange subject in grey weather and kept the rest muted.
- Effects, used sparingly:
  - a glow outline on the subject (twice: frame 0, and the reveal at 16.3)
  - one white flash punch-in (39.52-39.64)
  - one orange light-leak dissolve (41.0-41.8)
  - one motion-blur whip (55.56-55.64)
  - one faded photo composite in the top half (32.76-36.76)

**THE STANDARD says no grade (SKILL.md, Visual treatment). This format overrides it, the way
`no-money-travel.md` does, but only for the tone curve:**
- **Allowed:** lift the blacks and cap the highs. This filter string was tested on two
  stills of Tal's iPhone HLG footage after the builder's tone-map; it took p1 from 3 to 15
  and p99 from 251 to 233:
  `curves=m='0/0.06 0.25/0.25 0.5/0.5 0.85/0.83 1/0.93'`
- **Not allowed:** a global saturation boost. Builder looks A/B/C all raise contrast and
  saturation, the opposite of this reference.
- **The hero colour comes from choosing the subject and the frame, not from a filter.** On
  the same stills, `huesaturation` +0.30 on reds/yellows moved hero saturation 0.50 -> 0.50:
  there was almost no warm hero colour to push (1.5-5 % of frame, a man in black).

## 6. Tal's version: the recipe

1. **Pick** a stranger with one concrete, surprising thing *and* a usable answer in their
   own voice (any language; it gets an English caption). Check the picture before the words
   (LESSONS: good words in bad footage lose).
2. **Hook, 2-3 shots, under 5 s:** frame 0 is their face; then the fact, said concretely
   (a number, an object, a rule), one big word.
3. **Who they are** in one VO line, with a thud and a big word on the identity.
4. **Their own line**, 3-6 s, with the loudest hit at its start. Two or three of these at
   most. The reference uses one (8 %). Tal's Rule 0 pushes it higher; ~40 % is the ceiling
   before it stops being this format.
5. **Natural sound as SFX:** if the subject plays, cooks, or rings something, 1 s of that
   real sound is a better hit than a synthesised one.
6. **Lesson** in Tal's voice, plural or second person, then **end on the subject's face**
   (his last live line). No CTA card; the travel series has its own sign-off if Tal wants one.
7. **Voice:** TAKE E (`vo-voice-take-e` memory) with Tal's 2026-11-18 flow rule: speed 1.2,
   `gap_max` 0.1, `gap_in` 0.04, no breaths inside sentences. That runs faster than Nas
   (131 wpm). Keep Nas's *sentence shape* (short, one idea, punch word last), not his pace.
8. **Pace:** ~20-26 cuts/min. Cuts land ~0.1-0.15 s before the word the new shot illustrates.

## 7. What `vo_build4.py` can and cannot do for this format (do not hack the shared builder)

| reference element | vo_build4 today |
|---|---|
| Thud / whoosh on cuts, levels per hit | **Yes**: `sfx` with `kind` thud/whoosh, `at`/`cut`/`t`, `db`, `off` |
| Big-word slams | **Yes**: `pops` (Poppins ExtraBold, white/yellow, `pop_hide_caps`). **No red** (DISTRACTIONS) and no condensed face: needs a `color: "red"` and a `pop_font` key |
| Subject's own line with captions | **Yes**: `inserts` with `caps`; `RUNIN:j` plays the take into it |
| Small captions with a yellow key word | **Yes**: `cap_keys` + `cap_key_color`, `cap_y`. It lights *every* key word in a card; Nas lights one |
| Natural sound beats | **Yes**, as a captionless insert (it loudnorms to the voice level; use `db`) |
| **Riser** | **No**: needs a `kind: "riser"` (rising band-noise, ~1.2 s, ending on the cut) |
| **Music bed** ~12.5 dB under, bass entering on the first cut, out 1.4 s before the end | **No**: voice + SFX only. The coordinator adds music afterwards |
| **Flash / light-leak / whip transitions** | **No**: hard cuts only. Needs a per-shot `trans` key rendered at the concat |
| **Glow outline on the subject** | **No**: needs a subject matte (rembg or similar) per shot. Not worth building for one beat |
| **The tone curve on HDR shots** | **No**: `look` is skipped whenever the source is HLG, which is most iPhone footage. Needs a `tone` key applied after the tone-map |
| J-cut (voice before picture) | **No**: an insert's picture and sound start together |

## 8. First build

`system/projects/vo-vietnam-hung-hmong-host/` (2026-11-18, spec only, not rendered).
Hung, a Hmong homestay host in northern Vietnam: the khèn ("to carry the dead up to heaven")
and the mouth harp ("the messenger of love"), in his own Vietnamese with English captions.
Shot reasons, sources and caveats are in that folder's `NOTES.md`.
