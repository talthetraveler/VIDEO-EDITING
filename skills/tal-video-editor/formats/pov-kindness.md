# FORMAT — POV Kindness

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

No script. The beat list comes from the footage. INDEX.md = `system/projects/<slug>/index/INDEX.md` from `tools/footage-index.py`: per clip `shot_kind`, capture time, language, `speakers` (with `--diarize`), moments tagged `[question] [reveal] [emotion] [stat] [place] [date] [hook] [laugh] [audio]`, `flags`.

- **Inputs:** footage of Tal helping or giving to ONE person (POV, often a second camera; then also `two-camera-kindness.md`).
- **Footage selection:** a contact sheet of every clip every ~10 s first (TOP LESSON 6; INDEX.md frames + scenes); capture-time
  order; a location change is a new beat; `conversation` clips hold the interview that runs over the work; `[emotion]` moments
  for the reaction and "how did it make you feel".
- **Script / VO:** none. Their words and Tal's. **No TAL VOICE, no narrator.** Keep their hard story, tight on the face
  (TOP LESSON 7); cut polite procedural lines (TOP LESSON 15).
- **Inserts:** `push.audio` cutaways every 1.1-2.5 s (the interview over the work, recipe 3); vidstab per beat on long-lens
  handheld (TOP LESSON 9); a 0.5 s dip to black for a time jump only when he asks; title box "POV: ..." sentence case.
- **Captions:** the Arno title block (Romeo V3, "same color, same everything") or `"classic"` phrase captions; English only
  (recipe 7).
- **Music / SFX:** **no music unless Tal asks** (then ≥ 12 dB under the voices) - plan `music.policy` "none-format-rule";
  DPDFNet 18 dB on loud city footage (recipe 6).
- **Pace:** 30-75 s; quick between moments but every reaction held (table below); cutaways 1.1-2.5 s; a listener single
  ≤ ~1.5 s while someone else delivers news (TOP LESSON 14). With two cameras: 18.7 cuts/min, median 2.28 s (two-camera-kindness).
- **QA extras:** qa-gate; look at whose mouth moves for every line (TOP LESSON 13); the giving is seen, never a hand over the
  lens (TOP LESSON 3); stabilisation check on a still.
- **Done =** opens on speech ("How you doing?"), ask -> yes -> help -> interview over the work -> reveal -> feeling, warm line,
  1 s outro.
- **KEY DIFFERENCES:** vs `kindness-test` - nothing is hidden: Tal openly helps, there is no decision beat. vs `pov-walk-up` -
  a transformation with cutaways over the interview, no karaoke yellow, no myth Q&A. vs `nas-explainer` - never narrated,
  no music, no inserts beyond the title.

## CURRENT RECIPE (2026-12-05) — POV kindness (helping or giving to one person). Evidence below.

Many strangers greeted or given something = `pov-meta-glasses.md`; one identity interview = `pov-walk-up.md`.
Newest notes: Romeo x Montana V1-V4 (LESSONS 2026-12-05).

1. **Before choosing beats, contact-sheet every clip every ~10 s.** A location change (an escalator, a car, a shop) is
   a scene and gets a beat; transcripts alone missed it.
2. **Open on speech** ("How you doing?"): the walk-up from behind, then a HARD CUT to the person being greeted on the
   greeting line. No silent walk-in.
3. **Order (Homeless Day template, below):** the ask -> the yes -> the person helped -> the interview running OVER the
   work (`push.audio` cutaways every 1.1-2.5 s) -> the transformation reveal -> how it made them feel.
4. **The camera is on whoever says the line** (look at whose mouth moves); a two-shot when the creator sits beside the
   subject; the creator on screen for her closing lines. Hand-place crops from gridded frames when the tracker drifts.
5. **Keep the hardest truth in, tight on the face** (her kids, the abuse); leave out only what could harm them. Keep
   the giver CHOOSING the gift (the payoff shot) and the crying reaction, tight. Cut polite procedural lines.
6. **Sound:** **no music unless Tal asks** (if he asks, start >= 12 dB under the voices); DPDFNet at 18 dB on loud-city
   footage, or Adobe Podcast Enhance through his Chrome when he asks. **Stabilise** long-lens handheld (vidstab per
   beat before the crop). A 0.5 s dip to black for a time jump is allowed when he asks.
7. **Captions / title:** the Arno title block (white serif caps over a gold Anton word, matched widths) as copied on
   Romeo V3 ("same color, same everything"); otherwise his `"classic"` phrase captions. English only. Title: white
   rounded box, sentence case, "POV: ..." with the emoji. Ending: the warm line, then the 1 s gold SA outro.

---

Walking up to strangers and treating them well: greetings across religions,
giving something, feeding someone, a small act. **The payoff is always a face
changing.** **[S]**

| | |
|---|---|
| **Title card** | Yes. `POV: ...` or `WISHING <group> ...` template, top y ≈ 0.11 |
| **Title hold** | `hook` ~6s, or ~35s if it's one sustained interaction |
| **Captions** | White caps, one word gold, 2–3 words, y ≈ 0.60–0.67, speech-only |
| **Hook** | Kind A (question to viewer) or D (premise + rejection montage) |
| **Pacing** | Quick between greetings (1–2s), **but hold every reaction** |
| **B-roll** | Almost none |
| **Graphics** | Title + captions only |
| **Music** | Low or none. Warmth comes from the people |
| **Runtime** | 30–75s |
| **Natural audio** | **Maximum** |

## Structure

Compilation by nature — many short interactions stronger together than apart.
But **the ordering is a creative act, not a shuffle**: open on the warmest or
most surprising reaction, vary the people, end on the strongest human moment.

**Hook kind D is powerful here:** state the stakes, show "No" ×3, and the
tension becomes *will anyone say yes*. Then the yes lands. **[M]**

## The rule that protects this format

**Greetings score highest in any ranked selection and will hijack the edit.**
That is fine *here* — greetings are the point. It is fatal in `human-story`.
Never let a ranked top-N build a story; here, let it build the montage. **[L]**

## Failure states

- Cutting a reaction short to fit more greetings in
- Music loud enough to flatten the ambience
- Captions running over the silent beat after the handshake — speech-only
- Treating it as a full story. It is a compilation, cut as one

---

## Measured: Tal's own "Homeless Day" cut (2026-11-13)

Source: `assets/references/homeless-day-tal-edit/tal-edit.mov` (720x1280, 30 fps, 103.4 s). Per-shot list with the words under each shot: `tal-edit.shots.md`; frames: `tal-edit.sheet1-2.jpg`. Footage: Frame.io SHOT IN ISRAEL / NEEDS TO BE EDITED / HOMELESS DAY. Tal gave it as *"the storyline ... the clips use an order something like this"*. He also said the barber stop "wasn't so good", so the order is the model and the execution can still be improved.

**Story order (the template for a "give a stranger a transformation" film):**
1. The cash ask, POV, cash fanned at the lens: *"For a thousand shekels, will you do an act of kindness with me?"* No. A cyclist: no. **0-10 s.**
2. The yes: the stranger who joins in (Ben, a barber). Let him resist in full (*"I'm a barber, I'm on my way to work"*, plus the watch look) before *"you live once"* wins. **10-24 s.**
3. The walk-up to the person being helped, wide, then punch in on his face for *"Really?"*. Then the chair is set down and *"come"*. Then the cape. **24-38 s.**
4. **The interview runs OVER the work.** Questions and answers continue while the picture cuts every **1.1-2.5 s** across haircut angles: close-up clippers, eye macro, beard trim, wide. The lines are who he is, *"every day is hard"*, why (*"because of drugs"*), the dream (*"to be clean"*), family (*"nothing"*), and his message (*"don't touch drugs"*). **38-66 s, ~17 shots.**
5. A wordless water/shampoo montage under music (bucket, pour, lather), ending on *"you're going to be the most handsome man in the country"*. **66-78 s.**
6. Hand washing: *"Who do you miss most?" "My grandma."* **78-83 s.**
7. The helper's heart: *"How does it make you feel?" "The happiest in the world."* Then *"so much hate on social media ... more love"*. **83-91 s.**
8. The transformation reveal: new jacket, arms out, hair styled, big smile. **91-96 s.**
9. *"How did what we did today make you feel?"* Then an end card: "Follow our journey as we spread kindness and human connection around the world". **96-103 s.**

**Numbers:** 46 detector hits ≈ 44 real shots in 103 s, so **~26 cuts/min**. Median shot is ~1.7 s in the interview section and up to 5-7 s on the dialogue setups (the ask, Ben). 161 wpm.

**Captions in his cut:** small white sentence-case with a soft shadow, one line, at ~0.70 of frame height. On this job he asked for them **bigger and higher**, so he wants more than he made himself.

**Music:** one bed under everything, continuous, audible under the dialogue. To reuse his bed, run `demucs --two-stems=vocals` on his edit and take the `no_vocals` stem.

**What his order teaches that a transcript order does not:** don't hold one shot per Q&A line. The conversation is the audio spine, and the picture keeps moving through the work being done for him. Build that with `push.audio` cutaways: the question plays over a B-roll angle, and the answer cuts back to his own face so it stays in sync.

## Measured: Social Accords "POV: A Jew meets a Muslim in New York" (DerKqMcIZWC, 2026-11-19)
Tal handed it over as the model for re-cutting its own raw footage (OneDrive "October 6 feed homeless", Gabe's account): *"look at the first video to make it like the most correct interactive"*. Files: `assets/references/DerKqMcIZWC/` (mp4, sheet.jpg, frames3.png, transcript.json).
- **146.7 s, 42 shots, median shot 2.3 s, 16.8 cuts/min** (PySceneDetect, threshold 27). Handheld POV the whole way; no B-roll, no music bed audible over speech; **-14.1 LUFS** (platform-normalised, LESSONS 58).
- **Story order:** "Excuse me. As-salamu alaykum" (0 s, face to camera) -> "Are you Muslim?" / "I'm Jewish" -> "I was looking to find a Muslim today and make friends with him" -> "I want to go feed the homeless right now... would you want to come?" / "Of course" (by 20 s) -> "You're a doctor?" (his scrubs) -> buying water and fruit ("apple a day keeps the doctor away") -> handing out on the street (kids, a family from Ecuador, a man in a wheelchair, "Can I have a hug?") -> **ending: "we're in New York City, I'm Jewish, you're Muslim... how can this inspire the world?" / "We need to spread good in this world. We got to come together."**
- **Title:** a white rounded box, black regular sentence case, two lines, top third (~0.17 H): "POV: A Jew meets a Muslim in New York ✡️☪️". From frame 0.
- **Captions:** bold white sentence case, ~0.77 H, one phrase (2-5 words), **one or two key words in YELLOW (~#F2C230)**: *Muslim, love, friends, improving their day, doctor away, waters, homeless, scrubs, New York City*. A soft dark shadow, no box. A small yellow Arabic translation line underneath. **Tal 2026-11-18: no Arabic line and no translation on his cuts; English only, same look.**
- What makes it "interactive": a question every few seconds and a reply on camera ("Are you Muslim?" / "You're a doctor?" / "You want a banana?" / "What's your name?" / "Where are you from?"), the hand-out run kept fast (one exchange per person), and a closing question that asks the other person to say the message.
