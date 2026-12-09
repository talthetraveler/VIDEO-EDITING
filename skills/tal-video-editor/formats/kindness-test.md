# FORMAT — KINDNESS TEST ("The World Sucks" style)

## TOP LESSONS (read before building; from LESSONS.md, 2026-12-09)

Also read `../LESSONS-CORE.md`. Line numbers are LESSONS.md's. Add one line here whenever a correction changes this format.

1. 0.12 s before the first word, ~0.45 s after the last; a line and its reply are one unit. — L34-36
2. A caption holds until the next one replaces it; the screen clears only in a real pause. — L1625-1639
3. The giving IS the shot: choose the part where the gift is seen, never a hand over the lens. — L1660-1665
4. The same action from a second angle is a repeat, not coverage. — L2013-2018
5. A "say ..." line Tal feeds the person, and the answer to it, is out; use the clean re-ask. — L3479-3486
6. Contact-sheet every clip every ~10 s before choosing beats; a location change is a scene that gets a beat. — L5338
7. Do not pre-censor their own hard story; keep it, tight on the face. Leave out only what could harm them. — L5339
8. Keep the moment the giver picks the gift, and keep the creator in focus. — L5340
9. Stabilise long-lens handheld beats (vidstab before the crop). — L5341
10. Street kindness goes out WITHOUT music unless he asks; if he asks, start ≥12 dB under the voices. — L5344
11. On loud city footage start DPDFNet at 18 dB. — L5329
12. The first sound is the greeting; no silent walk-in. — L5350
13. Put the person saying the line on screen; the listener gets only the reply. — L5351
14. A listener single over ~1.5 s while someone else delivers news is too long. — L5371
15. Cut polite procedural lines ("Do you mind if I sit down?"). A 0.5 s dip to black for a time jump is allowed. — L5352, L5355



## PRODUCTION WORKFLOW (2026-12-09)

No script. Shape = the four beats below. INDEX.md = `system/projects/<slug>/index/INDEX.md` from `tools/footage-index.py`: per clip `shot_kind`, capture time, language, `speakers` (with `--diarize`), moments tagged `[question] [reveal] [emotion] [stat] [place] [date] [hook] [laugh] [audio]`, `flags`.

- **Inputs:** KIDNESS TEST footage: a stranger quietly tested (shop owner, coffee shop, women on the floor).
- **Footage selection:** `[question]` moments = THE TEST (the ask); `[emotion]` / `[reveal]` = THE DECISION and THE PAYOFF; the
  payoff is the stranger SAYING WHY, in close-up (the shape below). Arabic or Hebrew `language` -> translated captions with a
  smaller original line only when it adds context (section "ARABIC AND HEBREW").
- **Script / VO:** none. **The payoff is the stranger talking, never the creator narrating.** No TAL VOICE.
- **Inserts:** none beyond captions; one light-leak at the payoff (AUDIT 1a). No title over the decision.
- **Captions:** THE STANDARD (white caps, 1-3 words) stays the default; his two kindness looks are a flagged contradiction
  (section "Captions: two looks") - ask before using them.
- **Music / SFX:** none unless he asks (TOP LESSON 10; plan `music.policy` "none-format-rule"); DPDFNet per THE STANDARD (the
  `deep-filter -a 10` line further down is stale, AUDIT finding 6); deliver -14 LUFS, -1 dBTP.
- **Pace:** 2.5-4.5 s per shot, 12-25 cuts/min (His words in the end 12.2, chocolate 25.1, `C7mDUt5tsRC` 21.6, MD Motivator 27.3).
  Hold on the stranger while they speak.
- **QA extras:** never cut away from the face during the decision; the ask is understood without context; selfreview,
  `caption-audit.mjs`.
- **Done =** SETUP (5-10 s) -> TEST -> DECISION -> PAYOFF in their own words, last.
- **KEY DIFFERENCES:** vs `pov-kindness` - the kindness is a hidden test and the stranger's choice is the turn; slower
  (12-25 vs quick cutaways). vs `pov-walk-up` - no identity Q&A, no karaoke yellow. vs `ai-story-reel` - our own camera,
  no narrator.

For: `KIDNESS TEST/*` — shop owner 1-7, muslin guy in coffee shop, women on
floor. Tal: *"these videos are going to be very similar to The World Sucks."*

Measured from two references Tal supplied (`projects/_refs/study/`):

| Reference | Dur | Cuts | /min | Avg shot |
|---|---|---|---|---|
| *His words in the end* (Arabic, shop owner) | 59s | 12 | **12.2** | 4.54s |
| *A little expensive for a chocolate* | 179s | 75 | **25.1** | 2.36s |
| `C7mDUt5tsRC` restaurant moment (Tal named it most important) | 58s | 21 | 21.6 | 2.65s |
| `CcyT0e_lYrb` MD Motivator — Michael | 44s | 20 | 27.3 | 2.09s |

**Target: 2.5-4.5s per shot, 12-25 cuts/min.** Slower than a greeting
compilation, faster than a single-take conversation. The short reference is the
slower one — when the subject is *speaking*, hold on them.

---

## THE SHAPE — four beats, always in this order

```
1. SETUP     who they are, where we are. Fast, minimal. 5-10s.
2. THE TEST  the ask. One clear moment. The viewer must understand
             exactly what is being requested and what refusing would mean.
3. THE DECISION  the stranger chooses. THIS IS THE TURN. Do not rush it and
             do not cut away from their face while they decide.
4. THE PAYOFF  the stranger SAYS WHY, in close-up, in their own words.
```

**The payoff is the stranger talking, never the creator narrating.** In *His
words in the end* the final 30 seconds are one man's face saying
*"goodness has no limits — it surpasses all religions."* That is the video. The
kindness itself is only the setup for him saying that.

Tal: *"let the stranger reveal who they are before delivering the payoff."*

---

## WHAT THE REFERENCES ACTUALLY DO

**Push in as they speak.** Both references get visibly tighter on the face
through the payoff — wide at the setup, close by the last line. On horizontal or
static footage this is a punch-in inside the take, not a cut.

**End on the face, mid-thought-completed.** Neither reference ends on a walking
shot, a logo, or the creator. Both end on the subject's face having just
finished the line that matters.

**The money/goods are shown, not discussed.** A hand extending cash, a bag being
handed over. One shot each, no lingering.

**Captions in the references are small white lower-third sentence case.**
**Do NOT copy that.** Tal's own system is bold WHITE uppercase with a dark
outline, 1-3 words, lower-middle of frame (SKILL.md -> THE STANDARD) — see
ROUTING.md §3. Copy their *structure*, never their typography.

---

## ARABIC AND HEBREW

Several of these shoots are in Arabic (`muslin guy in coffee shop` especially).

- **Transcribe with Groq; trust the model's own detected language.** Never assume
  English because it "reads like" English — two clips on a previous shoot were
  actually Arabic.
- **Keep the original-language transcript. Translation is a SEPARATE field**,
  never overwritten onto the original.
- Captions for a translated line are **timing-verified, wording-unverified** —
  say so rather than claiming the captions are verified.
- Run the second-model diff (`scripts/caption-audit.mjs`) on any clip that
  reaches the final cut; disagreements are where the model guessed.

---

## PER-SHOOT NOTES (from the Frame.io folders)

| Folder | Files | Note |
|---|---|---|
| `muslin guy in coffee shop` | 5 · 7GB | Tal: *"the folder is great."* C0481 = Sony/main, VID = Meta POV. Use both angles. |
| `SHOP OWNER` … `Shop owner 7` | 1-5 each | Small folders — if the story is weak, **do not force it**. Tal said so explicitly. |
| `WOMEN ON FLOOR..` | 6 · 495MB | Strongest moment first, then reveal context. |

**Two cameras:** the Sony/main angle should show WHAT is happening; the Meta POV
should make the viewer FEEL it. Switch only when the change brings the viewer
closer — not on a rhythm.

---

## RULES THAT BITE HERE

- **Never cut the stranger off mid-sentence.** Their words are the whole payoff.
- **Reduce background noise** (DeepFilterNet `-a 10`, never `-a 25`) — shops and
  streets are loud, but the ambience stays; it is the proof it is real.
- **Under 60s** unless the subject's own speech genuinely needs longer.
- **Nothing negative.** Cut any moment of awkwardness or refusal that reads badly.

---

# HIS OWN SHORT CUTS — measured 2026-09-28

Three of his own finished kindness tests, from the same zip as
`voiceover-broll.md`. Originals: `assets/references/voiceover-broll-drive-2026-09-28/`,
every shot on a contact sheet in `assets/analysis/voiceover-broll/`.
**These are HIS edits. Where they disagree with the World Sucks numbers
above, these win.**

| | `2 updated` bread stall, Damascus Gate | `3 enhanced audio` coffee cart, Carmel market | `4 revised` same cart, later cut |
|---|---|---|---|
| runtime | 59.7s | 59.3s | 65.7s |
| real shots | 16 | ~15 | ~15 |
| cuts/min | 15 | 15 | 14 |
| longest hold | 12.5s (the reveal, one POV take) | 14.8s (the reveal) | 11.2s |
| speech | 161 wpm | 212 wpm | 236 wpm |
| loudness | −9.1 LUFS, peak **+0.5** | **−6.2 LUFS, peak +1.9** | −6.4 LUFS, peak +1.7 |
| audio | mono | mono | mono voice + a stereo layer (side −22 dB), rising toward the end |

**Inside the 12-25/min band above, at the slow end, and the long holds are
all on THE DECISION and THE PAYOFF**, exactly as the four-beat shape says.
The reveal ("actually I do have money... this was a test") runs 11-15s as
one unbroken take. Nobody cuts away from the face while it decides.

## The shape, as he cut it

```
ASK (0-11s)        "I ran out of money... I'm really thirsty"   POV, counter height
THE YES (11-30s)   he gives; Tal asks why; identity exchange:   "I'm Jewish" / "We're brothers"
REVEAL (30-45s)    "I actually do have money. This was a test."  ONE long take
REFUSAL (45-57s)   the stranger won't take the money: WHY       "because I decided to give you without money"
PAY IT ON (57-65s) light-leak flash -> Tal carries it to a       the street cleaner in the orange vest
                   street cleaner
```

**The ending is the kindness passed on**, same as `two-camera-kindness.md` §2.
Bread stall: "I will take this bread, I will give it to someone who needs it."

## What changed from V3 to V4: his own revision

The same footage, cut twice, two days apart (`3 enhanced audio` 09-24 ->
`4 revised` 09-26). **What he put BACK in is the lesson:**

1. **The stranger's identity.** V3 cut straight from "why not?" to "I'm
   Jewish". V4 restores **"We were raised in love, my friend... as an Israeli
   Muslim Arab guy" / "Oh, you're a Muslim?"**. The line that makes "we're
   brothers" MEAN something. (Same failure as LESSONS: context beats fell out
   of Jamaica in a restructure.)
2. **The stranger's pushback on the premise**: "No, no, no. You're really not
   thirsty." Human, a little funny, kept.
3. **The refusal said twice**: "But I have 400 shekels for you" is repeated so
   the second refusal lands.
4. **A longer ending** with the cleaner: ~3s -> ~7s, down to a close-up of the
   drink in his hands.

Net +6.4s, and every added second is **identity or payoff**. None is setup.

## Captions: two looks in his own kindness cuts

| | bread stall (`2 updated`) | coffee cart (`3`, `4`) |
|---|---|---|
| colour | **colour by speaker: the stranger GOLD, Tal WHITE** (checked on 12 crops) | gold/yellow, both speakers |
| case | sentence case | **ALL CAPS**, condensed display face (Bebas-like); V3 had no punctuation, V4 added it |
| amount | **1-3 words**, each word fades in | **a full line, 1-2 lines** per caption |
| height | y ≈ 0.71 | y ≈ 0.72-0.74 |

> **CONTRADICTION: flagged for Tal, not resolved here.** THE STANDARD says
> white ALL-CAPS 1-3 words. The coffee cuts use gold ALL-CAPS full sentences;
> the bread stall uses gold/white sentence case by speaker. **THE STANDARD
> stays the default until he says otherwise.** The bread stall's
> speaker-colour rule is the one worth asking about: it tells you who is
> talking without a name, which matters when the stranger speaks broken
> English.

## The light-leak flash

A warm orange/white light-leak washes the frame for ~0.3-0.5s **once**, at
the cut from the counter to the walk to the cleaner. THE STANDARD already
allows "a brief light/flash accent to mark a major hook or transition". This
is it, measured in both coffee cuts (the bread stall has none): once, on the
payoff transition, never on ordinary cuts.

## Do NOT copy his loudness

−6 LUFS with peaks at **+1.9 dBFS** is clipped. That's what "enhanced audio"
did. Deliver at −14 LUFS, −1 dBTP as always. Street ambience stays in.

---

# THE POSTED CUT closes the caption flag (measured 2026-09-28)

His **posted** coffee-cart kindness test (`Ddr6p4WIK_n`, 233K) is **120 s**,
~22 cuts/min, **white bold caps 1-3 words** (y~0.54; later English + a smaller
Hebrew line at y~0.69), a VO hook with a light-leak flash, a pay-it-forward
ending to an Eritrean cleaner with a second flash, and a Social Accords
watermark + end card. **So the gold full-sentence captions of the V3/V4 files
above were drafts; his posted look agrees with THE STANDARD.** The flag above
is closed. Source: `skills/toolbox/tal-reference-library/instagram-2026-09-28/talthetraveler.md`.

**"Under 60s" is wrong when there is a second act.** His posted cut is 120 s;
MD Motivator's are 105-180 s.

# MD MOTIVATOR'S TEMPLATE: 10 reels, 2.7M-44.6M views (measured 2026-09-28)

Full file: `skills/toolbox/tal-reference-library/instagram-2026-09-28/mdmotivator.md`.

- **The first spoken line is the hook, captioned from frame 0**: a question or
  an ask ("Would you rather have a brand new Spider-Man or $1,000 cash?"). No
  title card.
- **7/10 open on a ~3-4x punched-in face that pulls out to the wide in ~0.25 s.**
  (Not in the pipeline yet.)
- **Jump-cut the talk (median shot 1.5-4.5 s); HOLD THE REVEAL in one unbroken
  shot.** The top 3 hold the first reveal **9.8-18 s (mean 13.3) vs 7.8 s** for
  the other 7, the only thing found that separates them (hypothesis, n=10).
  Tal's own reveal holds (11-15 s) already sit in the top-3 range.
- **2-4 reveals ("one more surprise")**, and **6/10 end with the recipient
  passing it on**: the ending Tal already uses.
- **Music: dry open -> the bed enters at the story turn (16-19 s) -> swells
  3-9 dB at the reveal, or is pulled out entirely for it.** Tal's V4 "rising
  stereo layer" is the same move.
- Time jumps covered by a small tag (`*10 minutes later*`), a pan, or a white flash.
- Long lens for the ask, close camera for the reveal (= the two-camera rule).
- Yellow marks the **hook and payoff lines only**, not the speaker (matches
  CLAUDE.md rule 3). Keep THE STANDARD's type; take the colour logic.

**Never copy:** a faked disability or injury as the test; the money / sponsor /
celebrity escalation; true peaks over 0 dBFS.

---

# HOMELESS BLESSING - measured 2026-12-05 (Romeo x Montana brief)

Tal: *"like this, watch these, deeply study them, and music and everything."* Files + frames + transcripts + separated
stems: `assets/references/romeo-montana-refs/` (`_f/sep/htdemucs/<id>/vocals|no_vocals.wav`).

| | **DOkA3FmgMQH** @mdmotivator "I'm so tired of being homeless" | **DRANNlKEclc** @joshlilj "Blessing a Homeless Mom" |
|---|---|---|
| size | 157.6 s, 8.5M likes, 205K comments | 152.5 s, 1.04M likes |
| camera | ONE long lens from across the pavement, through foreground (flowers, railings); he never looks at it | ONE static wide, almost no cuts |
| cuts | 48 (18/min), inside the same take: wide <-> tighter | 11 (4/min): the take runs, the words carry it |
| shape | approach + "how much is a hotel?" (0-24) -> "I'll be back" -> *20 minutes later* food (25) -> eat together, prayer, dream for the kids, backstory (40-96) -> blanket offered back -> "$1000" (115) -> *Crying*, hug (119-140) -> her lines go YELLOW: "I'm so tired of being homeless" -> phone number for a job -> goodbye, crowdfund | "Hey, what's wrong?" -> her story -> "what's your biggest prayer?" -> friend joins -> "$500 + a fundraiser" (85-104) -> hug -> baby reveal (127) -> what she'll do with it -> "we don't just post a video and leave" |
| captions | sentence case, condensed bold, EVERY line ends "...", white thin outline, ~0.62 H. Stage notes in YELLOW italic asterisks (*20 minutes later*, *Crying*, *Hands me blanket*). From the reveal on, her lines turn YELLOW. Last: *CrowdFund Link in Bio* | comic italic CAPS, white outline, ~0.66 H; "CROWDFUND LINK IN BIO" yellow |
| music | soft, low (centroid ~860 Hz), ~136 BPM; builds from near-silent over the first 25 s; voices -15.3 LUFS vs music -20.5 (5 dB under) | soft, slow (~65 BPM, centroid ~570 Hz); in from ~5 s, almost level with the voices (-16.7 vs -17.1) |

The question that opens both: *what's your biggest prayer / dream* - it makes the stranger say what they need in their
own words before anything is given. The gift lands as a number said out loud, then the face, then the hug.
Song names are not in either post's metadata; neither track is ours to reuse.

## How they move between camera angles - measured 2026-12-05 (cut pairs before/after every cut)
Tal: *"study these deeply, how they move between one camera angle to the other."* Frames:
`assets/references/romeo-montana-refs/_f/<id>_cutpairs.jpg` (frame -0.12 s | frame +0.08 s for every cut).

| | **DgX9I6LJsnl** @stevenschapiro, Walmart Thanksgiving (88.6 s, 291K likes) | **DgN08XZzWYM** @emanblendit, haircut for a kid (136.7 s, 397K likes) |
|---|---|---|
| cuts | 42 = **28/min** | 73 = **32/min** |
| angles | (A) two-shot over his shoulder, (B) tight single on HER face, (C) tight single on HIM, sometimes shot through a blurred foreground object | (A) kid close-up, (B) barber mid, (C) extreme close inserts: clippers, a hand on the head, the fade |
| when the angle changes | on the SPEAKER CHANGE, ~a beat early: the cut lands on the person about to answer | same, plus the listener's face held while the other one talks |
| caption across the cut | the SAME caption sits on both sides of most cuts - the cut falls mid-line, the sound runs through (J/L cuts) | same |
| transitions | none: hard cuts only, no zoom moves, no whips | hard cuts; the 1 s detail insert IS the transition between two faces |

Recipe on ONE wide camera (Romeo x Montana, 1080p 16:9): the two angles are two crops of the same frame - a wide 9:16
crop holding both people and a tight crop on one face - switched on the speaker change, the reaction held under the
other person's words, ~25-30 cuts/min. Never animate between crops; cut.

### Back-and-forth, measured on DggkgdPNiXC (@kenichimario x Happea's owner, 124.6 s) - 2026-12-05
Tal: *"if you watch this example, you can see how it moves ... do a deep study case on this, on how it moves back and
forth."* Files: `assets/references/romeo-montana-refs/DggkgdPNiXC.mp4`, `_f/Dggk/` (cuts.txt, groq.json, first17s.jpg,
shots.jpg). Measured with scdet + Groq word times; every cut checked against the nearest word.

| | measured |
|---|---|
| cuts | 32 shots in 124.6 s = **15/min overall**, but **14 shots in the first 17 s** (~50/min) |
| the greeting (0-17 s) | ping-pong on EVERY line: "Hi sir, excuse me" (Ken, from behind) -> "Sorry for interrupting" (Danny's face) -> "Are you the guy..." (Ken) -> "I am" (Danny). Shots 0.5-1.3 s. The reply is always on the face of whoever answers |
| where a cut lands | **within 0.1 s of the first word of the next line** (27 of 31 cuts; median offset -0.02 s). Never mid-word, never on a pause |
| the story (16 s on) | ONE face holds while its owner tells the story: 13.8 s, 5.2 s, 4.6 s...; the asker only gets the screen for his question. Inside a long answer the cut is a SIZE change on the same person (wide -> tight, 43.8 / 46.9 / 50.6 s), on a sentence start |
| inserts | 3.3-8.2 s: his earlier POV clips, letterboxed, as context for "your first time" |
| captions | white sentence case, 2-3 words, mid-frame, a yellow key line; no "..." |

**The rule it gives a two-person street cut:** fast back-and-forth while they greet and size each other up (a cut on every
line, the listener's face on the reply); once someone starts their story, stay on them and change the size instead of
cutting away; go back to the other person only when they speak. Tal's version for Romeo x Montana: *"How you doing? And it
switches to her. Look at her. And switches back. This is my friend Montana. And then switches back to her."*
