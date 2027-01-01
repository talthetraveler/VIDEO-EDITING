# FORMAT — POV walk-up interview

**For @thesocialaccords, read `social-accords-house-guide.md` first** (Tal's guide, 2026-12-26: title box, story order, length, 8-point check).

## TOP LESSONS (read before building; from LESSONS.md, 2026-12-09)

Also read `../LESSONS-CORE.md`. Line numbers are LESSONS.md's. Add one line here whenever a correction changes this format.

1. A 3.5-4.6 s cold open of Tal's own "Wait, so you're a ___?" line is allowed; "never a teaser" was too strong. — L5005
2. Hide jump cuts by alternating a ~1.17x punch-in (17 of 21 cuts on the 123K reel). — L5011
3. Push in on the STRANGER while they talk. Run `_pov_who.py <slug> sheet.jpg` first: reframed iCloud exports swing to Tal mid-answer. — L5017-5026
4. If a statement is Tal's voice (pitch, his mouth on the selfie side), cut it; do not reframe it. — L5037
5. Start on the words that carry the hook: a dead first second reads as "it starts on 2 seconds". — L5059
6. Pop the thing the speaker names, on the word: flag, symbol, or a real credited archive picture, never generated. — L5061-5064
7. The title is a STATEMENT of facts said on camera ("HE IS FROM NIGERIA 🇳🇬 / AND LIVES IN ISRAEL 🇮🇱"), not "POV: MEETING A". — L4537
8. Logo `--width 170 --y 190`, title at `titleY` 260; the top ~250 px belongs to the phone UI. — L4557
9. Caption fill is bright yellow `[252,254,0]`, not the measured mustard (it reads orange). — L5181
10. Run `capcheck.py`: fast words were silently deleted, and selfreview still said "0 flagged". Use `captionMaxWords` 4. — L4510-4513
11. Never pass `--preview` to build-edit when captions go on afterwards; captions land below the frame. — L4485
12. Karaoke timing: check every flag against the RMS trace before changing anything; fix only the flagged stretch. — L5095-5096
13. HDR: check one frame against Apple's own SDR copy before editing; a LUT belongs only to the source it was fitted on. — L5076, L5130
14. List `width,height` and the `rotation` tag of every converted clip; any odd one gets a still of the RENDER. — L5141, L5148
15. A named clip is a pointer: transcribe every clip from the same hour and read them as one interaction. — L5162



## HIS NEWEST TARGETS (2026-12-26, measured; these win over the older numbers below)

Tal sent four reels in one evening: colours + flow = Dfkjpa7vk9u, captions = DgA4TzhRAxr, title + everything = DhV54H_hisX.
| | Dfkjpa7vk9u (Hava, 78, Shabbat food) | DgA4TzhRAxr (Black Jew) | DhV54H_hisX (Lebanese Christian) |
|---|---|---|---|
| length / cuts a min / median shot | 152 s / 10.3 / 6.2 s | 82 s / 7 / - | 112 s / 10.7 / 4.8 s |
| words a minute | 169 | 225 | 206 |
| title | white box, italic condensed, 3 s | "POV: MEETING A BLACK JEW ✡️ IN ISRAEL 🇮🇱", ~8 s | "POV: MEETING A LEBANESE CHRISTIAN 🇱🇧 ✝️ / IN ISRAEL 🇮🇱", ~3 s |
| captions | white, two lines | **the ones to copy:** CAPS, one line, spoken word yellow | as spoken, bold italic, spoken word yellow, thick black edge |

- **Title:** white rounded card (~920 x 130 at 1080), black Arial Bold CAPS ~42-52 px, two centred lines, the identity on line 1 with its flag and symbol, "IN ISRAEL 🇮🇱" on line 2, top at ~y 300, only over the walk-up.
- **Captions (default for POV now):** karaoke, CAPS, `[248, 233, 9]`, size 77, one line of 2-5 words, `capY` .667, soft shadow, no punctuation except "?".
- **Shape (Lebanese):** greeting mid-step -> who he is inside 6 s -> quick question, quick answer -> a small framing change at each question -> the camera turns to Tal for his own reaction ("What's your dream, man?", "When innocent people die, it hurts my heart") and swings back, the blur of the swing is kept as the transition -> the name and a handshake -> "You are the best".
- **No music bed**, only the place. Hard cuts. Full natural frame. Colours: LESSONS 303.

### THE QUIET POV - his own pick for POV videos (DhoECdMi_Jj, a rabbi in Indonesia, 2027-01-01, measured)
Tal: *"the POV style is also just understanding the flow ... those are the parts that I chose ... the title card, how big it is ... the captions."*
- **Flow:** 62 s, 12 shots, median 4.4 s, one place, no B-roll. Greeting mid-step; who he is comes out by second 6; surprise; "how is that possible?"; family; what he built;
  people together; message; ends on his most hopeful line. Each question is short and the answer starts at once. Cuts inside an answer are hidden by a small change of framing.
- **Title card** at 1080x1920: white, 672 x 162, top at y 378, two centred lines, black bold sans capitals 37 px high (font about 51), line step 56, gone at 2.15 s.
  Longer title = still TWO lines: who + where from + flag whole on the first line ("POV: MEETING A FORMER SLAVE FROM SUDAN [flag]"), what is special under it
  ("WHO LOVES JEWS [star]"). Tal, 2027-01-01; he turned down three lines. A first line that long forces smaller letters or a narrower font: show him
  both on the real opening frame BEFORE rendering.
- **Captions:** Segoe UI Bold Italic 79 (near-identical to his), as spoken, 1-3 words, one line, spoken word (245,250,6), black edge 8 px slightly deeper below,
  centre y 1055. When the man is close and his chin is lower, one steady lower spot for the whole film (measure the chin per shot), never over the face.
- **Music:** "True Tone" (Zaak Media), 15 dB under the voice, about 2 notes a second, almost no bass, hardly changes. Free ones that measure the same (CC-BY, credit needed):
  Scott Buckley "Solace" and "Amberlight". What he called distracting had 5-6 notes a second and grew 16 dB.
- **Ending:** the new gold-sparks ending (`host-explainer.md`, "The ending screen"), not the one in that reel.

### THE QUIET PORTRAIT - for one person's life story (Tal's reference, 2026-12-28, Humans of New York, measured)
Tal: *"the intro is just him standing or sitting ... and then just him speaking over that. So how about you do the same thing."* Use it when an older or quiet
person tells their life; keep our own captions.
- **Reference:** 99.75 s, only 9 shots (cuts at 5.4, 18.1, 25.4, 32.5, 52.5, 58.6, 66.0, 78.0 s), most 7 to 20 s long.
- **Opening, 0 to 5.4 s:** a tight portrait, he is silent and looks at the camera, while his voice already says the heaviest line.
- **Then** a medium shot of him speaking, a tighter one, 7 s of a photo on a phone, 13.6 s of him at work while the voice goes on, and the end holds on his smile.
- **No** grade, transitions, effects, big words or stickers. Small white captions, thin black outline, about 3/4 down.
- **Ours:** open on the person doing their thing (playing, cooking, working) with "I'm ..., I was born in ..." over it. Go back to that picture when the story talks
  about it, and let the last shot be that again. Music as in lesson 349.

### THE LOST-WALLET SHAPE - "This is amazing, loved this video, great editing here" (Tal, 2026-12-26)

Reference `assets/references/lost-wallet-yemenite-jew/reel.mp4` (POV: MEETING A JEW ✡️ FROM YEMEN 🇾🇪 IN ISRAEL 🇮🇱). 117 s + outro, 11 cuts (5.6 a minute), ~190 words a minute while people talk. Copy this shape for every "I lost my wallet, can you help me?" clip:
1. **0 s** the ask, mid walk-up, no intro: "Hey, excuse me, I just lost my wallet and I'm really hungry". Title box for the first ~5 s only.
2. **7 s** "Of course. You want to eat?" The yes comes inside 10 s.
3. **10 s** "Why did you decide to help me?" straight away. The answer IS the story (his family came from Yemen with nothing and people helped them).
4. **21-56 s** who are you: quick questions, common ground; the camera turns to Tal for his own reactions four times, the swing blur stays in.
5. **56 s** something to look at with the hands (the malawach being made).
6. **64 s** the reveal: "I actually want to be honest. I actually do have money", the notes held in the frame.
7. **70-88 s** he refuses. "Then take it, and the next person that comes, give them a free meal." The refusal is the best part: keep all of it.
8. **92 s** he plays music, everyone dances: joy, no captions, no talking for ~9 s.
9. **107 s** "Now let's go make someone happy" -> the food goes to a street cleaner -> his smile -> outro. **The kindness is passed on, on camera.**
Long takes, almost no zooms, no music bed under the talk.

## PRODUCTION WORKFLOW (2026-12-09)

No script, no plan table beyond the beat list (AUTOPILOT step 4). Build with `povlib.py` -> `_pov_who.py` -> `_povbuild.sh`. INDEX.md = `system/projects/<slug>/index/INDEX.md` from `tools/footage-index.py`: per clip `shot_kind`, capture time, language, `speakers` (with `--diarize`), moments tagged `[question] [reveal] [emotion] [stat] [place] [date] [hook] [laugh] [audio]`, `flags`.

- **Inputs:** POV clips of ONE stranger (Meta glasses or iCloud). A named clip means the whole hour (TOP LESSON 15).
- **Footage selection:** INDEX.md clips of that hour in capture order (`shot` time); `conversation (2 speakers)` clips;
  `[question]` moments (a question + its reply = one unit), `[reveal]` for the identity, `[hook]` for Tal's opener. Prefer
  myth-tested lines (recipe 2). Cut a question nobody answers. `_pov_who.py` sheet for who is on screen per line (TOP LESSON 3).
- **Script / VO:** none. Tal's and the stranger's own words only. **No TAL VOICE, no narration, ever.**
- **Inserts:** title look C (white box, black Arial Bold caps, `titleY` 260, hook only) or his STATEMENT title (TOP LESSON 7);
  a pop of the thing named, on the word: flag, symbol or credited archive, never generated (TOP LESSON 6); jump cuts
  full <-> 1.17x (TOP LESSON 2); logo `--width 170 --y 190`.
- **Captions:** karaoke, yellow `[252, 254, 0]`, `karaokeWords` 3, `capSize` 74, `capY` 0.623 (recipe 5).
- **Music / SFX:** DPDFNet 12 dB (18 on a loud street); his targets carry a soft bed 8-10 dB under that Tal picks at upload,
  so the preview goes out without one unless asked; few SFX (recipe 6).
- **Pace:** 55-80 s; 197-231 wpm with no pause over ~0.65 s (recipe 3). His 505K reel had 5 cuts (5.5/min, median 7.9 s): the
  pace comes from removing air, not from cutting (section 0b).
- **QA extras:** selfreview, `capcheck.py`, `edgescan.py`, min-shot, the `_pov_who` frames; size + rotation of every converted
  clip (TOP LESSON 14); HDR check (TOP LESSON 13).
- **Done =** speech at 0.00 (HOOK question or APPROACH), the identity out loud by ~7 s, a warm end, white flash, 1 s outro.
- **KEY DIFFERENCES:** vs `pov-kindness` - an identity conversation where myths are tested, not a help + transformation;
  no cutaways laid over an interview. vs `pov-meta-glasses` - one person held 55-80 s at ~5 cuts/min, not many strangers at
  15-40 cuts/min. vs `nas-explainer` - no script, no narration, no B-roll inserts, yellow karaoke not nvidia captions.

## CURRENT RECIPE (2026-12-05) — POV walk-up (one stranger). Read this first; section 0 is the evidence.

**POV is three files:** this one = ONE stranger with a surprising identity ("POV: Meeting a ___");
`pov-meta-glasses.md` = many strangers (greetings, "what makes you happy", giving out things);
`pov-kindness.md` = helping / giving one person a transformation (Homeless Day, Romeo x Montana).

1. **55-80 s.** Two versions when asked, HOOK first: (a) HOOK = Tal's own question, UNANSWERED, 3-5 s over the
   stranger's face, ending on the question mark, then a hard cut to the walk-up; (b) APPROACH = start on "Hey, excuse
   me. Sorry." from behind. The first sound is speech, never a silent walk-in (2026-12-05). Nothing else in front.
2. **Ladder:** the identity out loud by ~7 s -> their story -> what do you do -> what makes you happy -> message to the
   world -> warm end. Prefer myth-tested lines (Tal says what the internet claims, the stranger answers). Cut a question
   nobody answers, and polite procedural lines.
3. **Pace by removing air** (197-231 wpm, no pause over ~0.65 s), one take jump-cut; jump cuts toggle full <-> ~1.17x
   (`"push": {"z": [1.17, 1.17], "manual": true, "y": 0.42}`). **The camera goes to whoever speaks:**
   `_pov_common.py` `on="him"`, then check `_pov_who.py` frames; hand-place a crop where the tracker drifts and check it
   at the END of the shot too. Tal on camera 3-5 times from the selfie angle.
4. **Title (look C, DEFAULT):** white rounded box, black Arial Bold CAPS, "POV: MEETING A <identity> <emoji>" + the twist,
   flag emoji for every country named, `titleY` 260, on screen for the hook only. iCloud walk-ups may carry his
   STATEMENT title instead (LESSONS 239). The title names the identity; it never answers the question.
5. **Captions (look C):** `"captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": true, "karaokeOutline":
   true, "karaokeWords": 3, "capSize": 74, "capColor": [252, 254, 0], "capY": 0.623`. Yellow, never the mustard/orange
   (LESSONS 286). Optional small Arabic `sub` line, always reported "wording unverified".
6. **Sound:** DPDFNet 12 dB (18 on a loud city street). His three targets carry a soft bed 8-10 dB under the voice that
   Tal picks at upload; never lift a track. Few SFX.
7. **End warm:** a hug or Tal's one-line thesis, a white flash, the gold SA outro **1 s**; logo
   `stamp-logo.py --width 170 --y 190`. No grade.
8. **Gates:** selfreview, `capcheck.py`, `edgescan.py`, min-shot, then look at the frames (who is on screen per line).

---

Street POV only. Nothing here applies to a travel video (`no-money-travel.md`).

## 0. THE TARGET — his three reels, measured 2026-11-26 (this section wins over everything below)

Tal, 2026-11-26, handing over three of his own posts as THE reference for the next POV edits (iCloud POV
footage next): the pastor reel is *"an amazing example ... see how I go up to him"*; the teachers reel is
*"the captions you should be copying ... sometimes Arabic under ... the title card, that's great"*. He wants
the next ones to look exactly like these. **Newer measurement of his own posts: where it contradicts Tab's
handbook numbers below (section 1 on), this section wins.**

| | **DewAic1INGP** "POV: Meeting A Black Jew In Israel" (Nissim Black) | **Df8FR3ro9e5** "POV: Meeting a Christian in Israel" (the pastor) | **DeXlBu5R0Tu** "POV: Meeting a Muslim and a Jew that work together" |
|---|---|---|---|
| account, date, likes | @thesocialaccords 2026-11-12, **122,935** | @thesocialaccords 2026-11-19, 8,742 | @talthetraveler 2026-10-11, 3,041 |
| length (talk + end card) | 78.0 s (73.0 + 5.0) | 137.2 s (133.0 + 4.2) | 124.2 s (118.9 + 5.3) |
| real cuts / per min / median shot | 21 / **17.3** / 3.35 s | 24 / 10.8 / 4.0 s | 15 / 7.6 / 6.3 s |
| of which jump cuts in one take | 17 - **every one toggles a punch-in 1.00 <-> 1.14-1.18** | 17, no zoom change | 8, one 1.07 punch |
| speech | 228 wpm, first word 0.12 s, first question 1.7 s, **no pause > 0.66 s** | 231 wpm, 0.02 s, 1.8 s, no pause > 0.64 s | 197 wpm, 0.0 s, 3.4 s, longest pause 1.6 s |
| opening | walk-up from BEHIND at 0 s, "Hey, excuse me. Sorry. Are you Jewish?" | 4.6 s cold open: "Wait, so you're a Christian that's visiting Israel?" + "You're bringing 500 pastors to Israel?", then walk-up "Hey, excuse me. Sorry." | 3.5 s cold open over both faces: "You are a Jew that teaches Arabic and you are a Muslim that teaches Hebrew?", whip, walk-up "Hi, excuse me. Random question." |
| the identity said out loud | "Wait, so you are a Black Jew?" 7.0 s | 15 s (and in the hook) | in the hook, then 7-16 s |
| second angle | Tal on a selfie angle for his questions (36-37 s, 44-47 s) and the hug (70-73 s) | Tal on camera once, "Welcome home" (130 s) | Tal selfie for questions (30-33 s, 49-50 s) and his closing thesis (113-119 s) |
| ending | "more love" -> hug from the selfie angle -> white flash -> end card | "Welcome home" / "Let's make the world a better place" + "FOLLOW FOR PART 2" -> end card | Tal to camera: "this is the side of Arabs and Jews that people don't really see ... we are all similar" -> white flash -> end card |
| logo | THE SOCIAL ACCORDS stacked mark top right, whole video | same | none (posted before the logo rule) |

Measured how: every second of all three looked at as frames (`sec_NN.jpg` in each folder), Groq word timings
(`*.words.json`), cuts by a frame-difference spike detector and ORB feature matching across each cut for the
punch scale (`cuts.txt`), music/SFX on a demucs voice/background split (spectrogram + onset analysis). Nobody
listened: audio findings are measured, not heard.

### The recipe (what all three share)

1. **Hook = the contradiction, said by Tal, in the first 2 s.** Either the walk-up from behind with the identity
   question at once (Nissim, the 123K one), or a 3.5-4.6 s cold open of his own "Wait, so you're a ___?" line and
   the answer, cutting to the walk-up "Hey, excuse me. Sorry." **This refines section 1 rule 1** ("never a
   teaser"): the teaser Tal rejected was a later clip that "doesn't really make sense" without context. His posted
   hooks are the contradiction itself, which makes sense alone. Nothing else goes in front.
2. **The identity out loud by ~7 s** ("Wait, so you are a Black Jew?"), then the ladder: their story ("Wait, can you
   tell me your story?") -> "Tell me about yourself" / what do you do -> **What makes you happy?** -> **message to
   the world** (to people who use social media to spread hate) -> warm ending. Tal repeats each twist back in one
   line ("So you were born a Muslim, raised a Christian, and now you're a Jew?").
3. **Pace by removing air, not by cutting faces:** 197-231 wpm, and on the two hits no pause between words is
   longer than ~0.65 s. One take, jump-cut. On the 123K reel **every jump cut alternates the framing between
   full and a ~1.17x punch-in** (10 in, 7 back out, 1.14-1.18): build it with
   `"push": {"z": [1.17, 1.17], "manual": true, "y": 0.42}` on every other beat of the same take (static, cropped
   from the 2x canvas so it stays sharp; existing feature, not re-rendered in this study).
3b. **The camera goes to whoever speaks** (Tal 2026-11-26, on Arno: *"when Arno is speaking, the camera needs to move to
   him ... or zoom in on him"*). Build with `projects/_pov_common.py`: Tal's lines wide, the stranger's lines `on="him"`
   (a push on THEIR face, measured; 1.15->1.30 over 5 s, 1.22 static, `on="deep"` 1.22->1.38 for the reveal). **Then look
   at `python projects/_pov_who.py <slug> sheet.jpg`**: the iCloud walk-ups are reframed exports that sometimes point
   at Tal while the stranger talks - push only where the frames show the speaker, split a beat where the export swings,
   leave it wide (and tell Tal) where the speaker is never in frame. LESSONS 275.
4. **Tal on camera 3-5 times** from the second (selfie) angle: asking "What makes you happy?", reacting, the hug,
   the closing thesis. On the teachers reel a whip pan leads into the selfie shots.
5. **End warm:** hug, or Tal's one-line thesis to camera, a white flash, then the gold SA end card. His posts hold
   the card 4.2-5.3 s; **the house rule since 2026-11-26 is ONE second (`make-outro.mjs`) and wins.** The pastor
   reel adds "FOLLOW FOR PART 2" (yellow caps) over the last line, as a two-parter.
6. **Music is on all three**, a soft bed ~8-10 dB under the voice (demucs split: Nissim 10.1 dB, teachers 8.4 dB
   below the voice; pastor ~21 dB):
   - Nissim: a light plucked loop from 0 s, then **the full track (bass + chords) drops in at 12.8 s, on "tell me
     your story"**; steady pulse ~76 / 152 BPM, to the end.
   - Pastor: a tonal bed (no steady beat) 0-71 s, then **no music** for the second half (the talk carries it).
   - Teachers: **silent under the cold open**, music enters with the walk-up at 3.4 s, soft tonal bed to the end.
   **Tracks NOT identified** (Instagram's own audio label could not be read: his Chrome tab froze). Never lift a
   track off a reel: Tal picks it in Instagram's library at upload, or a track he has rights to.
7. **SFX: few.** Pastor: a hit as each archive photo card lands (23.1, 28.0, 31.3, 34.3, 35.5 s ... 98.3, 100.5 s).
   Nissim: one loud hit at 2.1 s (just after "Are you Jewish?"; what made it is unknown); everything else in its
   background is the music's pulse.
   Teachers: none found. White flash into the end card on two of three.
8. **Loudness** reads -14 LUFS on all three = Instagram's normalisation (LESSONS 58), not his mix. **Grade:**
   natural, nothing added. **Logo:** stacked SA mark top right on the SA posts (top ~0.03 H); our placement
   (LESSONS 240: `stamp-logo.py --width 170 --y 190`, Tal asked for it lower) stays.

### The three looks, and the settings that rebuild each (built and tested 2026-11-26 against his frames)

**DEFAULT for the next POV cuts = look C** (the captions and title card he named), with the walk-up of B, cut to
**55-80 s** (section 0b: his 505K reel is 55 s, the 123K one 78 s, the flat 127 s one got 527 likes).

**A — the 123K Nissim look.** Title with NO box. Small subtitle + keyword cards.
- Title: white Title Case "POV: Meeting A Black Jew" + gold second line "In Israel 🇮🇱", Montserrat Bold ~62 px,
  soft shadow, mid-frame (line 1 at ~0.42 H), 0-3.5 s:
  `"title": "POV: Meeting A Black Jew\n*In Israel 🇮🇱*", "titleStyle": "pill", "titleFont": "montserrat",
  "titleMode": "plain", "titleSize": 62, "titleY": 760, "titleHold": 3.5` (`*...*` = the gold line).
- Subtitle: sentence case WITH punctuation, white Montserrat Bold ~46 px, at most two short lines, gold key words
  (#DFC12C = 223,193,44, sampled), centre 0.69: `"captionStyle": "povsub"`. Mark the gold words in
  `phrases.json` as `*Muslim*`; unmarked phrases get one automatic word (longest real word).
- Keyword cards above it (2-4 s each, ~12 in 73 s): gold Georgia Bold Italic lead-in + big white ExtraBold caps,
  big word centre 0.527: "meet / NISSIM BLACK", "raised / MUSLIM", "then / CHRISTIANITY", "now / JUDAISM",
  "moved to / ISRAEL", "recording / ARTIST", "more similar / THAN DIFFERENT", "his message / TO THE WORLD",
  "God loves / EVERY ONE OF US"; a number big and gold ("converted in / 2013"). A short shout REPLACES the
  subtitle at its own height: "EXCUSE ME", "WE EXIST.", "I'm a / BLACK JEW" (gold), "man, / MORE LOVE".
  `"pops": [{"beat": 3, "word": "Muslim", "lead": "raised", "hold": 2.2}, {"beat": 1, "word": "excuse",
  "big": "Excuse me", "replace": true, "hold": 1.0}, {"beat": 4, "word": "2013", "lead": "converted in"}]`
  (starts on that word's WhisperX onset in that beat). Measured against his "raised / MUSLIM" frame: lands
  within a few pixels; "raised" 160 px wide vs his 162.

**B — the pastor look.** Boxed sentence-case title, caps karaoke, archive cards.
- Title: white rounded box ~0.9 W, black Montserrat Bold ITALIC sentence case, emoji inline, box top ~159 px,
  on screen ~0-4 s: `"titleStyle": "pill", "titleFont": "montserrat-italic", "titleSize": 62`.
- Captions: `"captionStyle": "karaoke"` (section 6 of `pov-meta-glasses.md`, built 2026-11-20): one caps line of
  2-4 words, the spoken word yellow (255,222,0), centre 0.67. `?` and `!` stay.
- Cards: big number pop ("30" + "TIMES", gold) = a `pops` entry with the number; an info card ("500 PASTORS / One
  trip to Israel · Nov 2026"), a quote card ("“2 OUT OF 3 WERE JEWS”", black caps on white), and **dated archive
  photo cards** (white-bordered B&W photo, black date strip "SELMA, MARCH 21, 1965", one-line caption, tiny credit)
  for history he mentions, with the caption moving to the top (y ~0.2) while a card fills the lower half. **The
  info / quote / photo cards are NOT built in this pipeline** (they exist in the ai-story / podcast engines).

**C — the teachers look (DEFAULT).** Boxed CAPS title, lowercase italic karaoke + Arabic line.
- Title: white rounded box ~0.8 W, black Arial Bold CAPS ~37 px, two lines, emoji in the line, on screen for the
  cold open only (0-3.5 s): `"title": "POV: MEETING A MUSLIM ☪️ AND A JEW ✡️\nTHAT WORK TOGETHER",
  "titleStyle": "pill", "titleSize": 37`. His box top is at 210 px; **`titleY` 260 stays** (Tal 2026-11-21:
  "move title card lower"). The text = "POV: MEETING A <identity> <emoji>" + the twist; the statement titles of
  LESSONS 239 ("HE IS FROM ... AND LIVES IN ISRAEL") stay right when he asks for them.
- Captions: lowercase as spoken (a capital only on a name or "I"), NO punctuation, bold italic rounded sans with a
  hard black outline, 3 words a line, the spoken word pure yellow (252,254,0), line centre 0.623; under it a small
  Arabic translation of the whole sentence (~0.48 of the face, white, black outline) that holds while the
  English pieces advance:
  `"captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": true, "karaokeOutline": true,
  "karaokeWords": 3, "capSize": 74, "capColor": [252, 254, 0], "capY": 0.623` + `"sub": "<Arabic>"` on each
  phrase in `phrases.json`. **The Arabic is a translation nobody here can verify: "wording unverified", every
  time.** His own reel draws the Arabic letters UNJOINED (a CapCut shaping bug); ours are shaped properly - do
  not copy the defect. "spoken" lowercases a sentence-initial name too ("yemen is ...") - fix with `captionFix`.

### What he posts NOW vs the target (the three newest SA posts, 2026-11-20..25)
Df-v3XfojoG (church), DgJMHQRIWef (Muslim man's message), DgLceGjozC- (Oasis of Peace, a scripted explainer) use
a different, plainer look: small white upright sentence-case captions at ~0.63 with a small GOLD Arabic line under
every caption, no yellow word, no italic; boxed CAPS statement title or none; 1.1K-1.6K likes. None matches our
project folders' settings (re-cut elsewhere). The three target reels above are the look he asked for.

### Before / after pairs (same people, two posts)
- Nissim Black: a 150 s narrated biography (DfXceQEiWTw, 27.5K: VO, archive, flashes, the dark backstory) vs the
  78 s live walk-up (DewAic1INGP, **123K**): all narration and negative backstory gone, only the encounter.
- The teachers: a 136 s narrated explainer (DdcS8vLRcvF, 6.4K) vs the walk-up (DeXlBu5R0Tu, 3.0K). Opposite
  directions; n=1 each, different dates. Not proof of anything except that he now cuts the encounter, not a bio.

### Still not possible here
- The archive photo / info / quote cards of look B (in other engines, not in `phrase-captions.py`).
- Identifying the music (no audio fingerprinting on this machine; Instagram's label unread).
- Finding the gold key word reliably by itself: mark it by hand (`*word*`), the automatic pick is a fallback.
- Placing captions clear of a face is still not measured (THE STANDARD).

Files: `assets/references/pov-DewAic1INGP/`, `assets/references/caption-yellow-Df8FR3ro9e5/`,
`assets/references/pov-DeXlBu5R0Tu/` (mp4 + info.json, `sec_NN.jpg` = every second, `*.shots.md`, `*.words.json`,
`cuts.txt`, `frames/`); older walk-ups studied 2026-11-26 in `assets/references/instagram-harvest/talthetraveler/study-*`,
`_ddcs/`, `assets/references/pov-extras-2026-11-26/`.

### 0a. The two openings — HOOK or APPROACH (Tal 2026-11-26, his own edit as the reference)

Tal: *"Sometimes I like to do a video for POV style where it starts with the hook ... then the video starts ... 'Hey
excuse me sorry' ... make both versions: one with the hook, one with just the approach."* His reference (8.6 s, the
opening of his Black-Jew cut, `assets/references/pov-hook-ref-2026-11-26/`, every 0.25 s looked at):
- **0-5.3 s, the HOOK = Tal's own question, UNANSWERED**, over the stranger's face as he reacts: "Wait, so you are a
  black Jew who's visiting Israel and you want to live here? **Why?**" No answer - the answer is the video.
- **5.3 s: hard cut** (no flash, no whoosh) to the walk-up from BEHIND: "Hey, excuse me. Sorry, bro. I love your style."
- The title box is on screen for the hook ONLY (0-5.2 s) and gone at the walk-up. Captions = look C.
- Build: `make-edit.py hook` puts one beat first (the question, `on="him"` so the frame holds his face) and sets
  `titleHold` to its length; `make-edit.py approach` starts on the walk-up. **A hook that includes the answer is
  wrong** ("I am a former neo-Nazi" after the question gives it away) - end on the question mark.
- Send both when asked; otherwise the hook version is the first one he sees.

### 0b. Three more of his reels, same day — WHY they hold (measured 2026-11-26, sonnet agent + my read)

Files `assets/references/pov-refs2-2026-11-26/<id>/` (sec_*.jpg, *.shots.md, *.words.json, cuts.txt). Music/SFX
NOT measured for these four (the demucs split was stopped to free the CPU for edits).

| | **DagXcvrR7ib** "MEETING A CHRISTIAN ✝️ IN ISRAEL" | **DfwzKzRRmaq** "MEETING A NIGERIAN IN ISRAEL" | **DdQjQ_WkbtQ** "HE IS FROM IRELAND AND JUST LANDED IN JERUSALEM" |
|---|---|---|---|
| likes | **504,940** (Tal: ~3M views), 9,358 comments | 20,498 | 527 |
| length | **54.9 s**, no end card | 64.8 s | 127.1 s |
| cuts | 5 (5.5/min), median 7.9 s | 6 (5.6/min), median 6 s | 3 (1.4/min), one flat take |
| first 3 s | "You're a Christian? And you're a police officer in Israel?" over an armed, smiling Arab Christian cop | COLD OPEN: "They're kidnapping and killing Christians in Nigeria, and you guys came to Israel to escape? Yeah." (0-6 s), then the walk-up | a back walking away, "Hey, excuse me, sorry, are you from Israel? No." - the title gives the answer away |
| turn | 3 s: "I cannot enter Al-Aqsa because I'm not Muslim?"; 10.5 s "I thought Christians are not allowed to be police officers" | 31 s the love feast, 38 s "people think in Israel you cannot be Christian - no, no, no" | 20 s "as a Christian do you feel safe?" |
| payoff | 38-43 s "they say it's apartheid ... here you don't see any apartheid?" + a YELLOW PILL card "It's not what you see" ON the myth line | 52-60 s "a woman from Africa, it's safe? Yes" -> "You are welcome here. Always." | 100 s "Palestinians invited me to their home ... we're all human" |
| captions | sentence case ITALIC, white, one yellow word, 2-4 words, y ~0.70 | caps karaoke, 2 words, y ~0.62 | caps, one yellow word |
| title | white box, black caps, 0-3 s only | 0-6 s | 0-34 s |

**Why the 505K one works, and the rules it adds (they refine section 0, nothing is replaced):**
1. **The contradiction is in the first sentence AND in the picture**: a uniform + a cross + "police officer in Israel".
   The viewer's question ("an Arab Christian cop - how?") is asked before a second has passed. The title only names
   the identity; **it never answers the question** (the Irish title did, and that one is flat).
2. **Every exchange is a myth tested on camera**: "I can't enter Al-Aqsa?", "Christians aren't allowed to be police?",
   "they say it's apartheid?" - Tal says what the internet claims, the stranger answers. Pick lines like that.
3. **Short:** 55-65 s for the two that worked, 127 s for the one that didn't. **Target 55-80 s.** Cut to it.
4. **A yellow pill card on the myth line** ("It's not what you see", black text on yellow, y ~0.70, ~2 s) - one per
   video, at the moment the claim is spoken. NOT BUILT yet (a `pops` variant).
5. **End on warmth, no outro text:** "Wow, amazing, I love that." / "You are welcome here. Always."
6. A COLD OPEN on the hardest line, then the exchange replayed in place, is allowed (Nigerian: 0-6 s, then again).

Unresolved, ask Tal: "Medicine" (about DdQjQ_WkbtQ - the man is Irish; no medicine or doctor is mentioned in it) and
"He's bleeding" (about DfwzKzRRmaq - no blood in any frame, no such word in the transcript).

**The compilation ("What makes you happy?", TikTok 7679215850603269407, 36.2 s, 259.5K views):** ~10-11 strangers,
1.3-6.5 s each (median ~3 s), **the question re-asked fresh for every person** ("Hey, excuse me, sorry, what makes you
happy?") then a 1-3 word answer ("my best friend", "cats", "surfing", "my husband"); every cut a new face, ~15/min;
title box "ASKING PEOPLE IN ISRAEL 🇮🇱 / WHAT MAKES THEM HAPPY" 0-4.3 s; big gold ALL CAPS 1-2 word captions at
y ~0.68-0.70 (= `pov-meta-glasses.md` sections 1-4, the greeting-compilation look); his pointing hand in nearly every
shot; ends on a warm "my husband" -> "I'm happy". Order does not build to one best answer; the end is the warmest.

---

## 1. Earlier: Tab's handbook (2026-11-01), "POV: Meeting a Black Jew in Israel"

From Tab's Editing Handbook v2. **Measured by Tab from the edit, not re-measured here.** The reasons it
worked are Tab's guesses. Section 0 re-measured the posted reel (DewAic1INGP): where they differ, section 0 wins.

## The formula

1. **Open on the walk-up, never a teaser.** First frame: the person from behind or side-on, from his
   POV, with his hand or voice coming in: "Hey, excuse me." No later clip in front. Tal rejected
   that on this video: *"it doesn't really make sense."*
2. **A person with a visible contradiction,** named in the title in six words or fewer: "POV: Meeting
   a ___". White rounded box, black bold italic condensed, top of frame, 0 to about 3.6 s.
3. **First question by 1.5 s:** a yes/no identity question.
4. **Say the contradiction out loud by about 0:08:** his "Wait, so you're a ___?" and their
   confirmation. Push in on the answer and keep their shortest quotable line.
5. *(Tab's "first 12-15 s one continuous take, no music, no coloured words" moved to `../archive/SUPERSEDED-2026-12-05.md` #P1. Section 0 (2026-11-26) wins: jump cuts that toggle a punch-in, a soft bed, look C karaoke.)*
6. **Second twist by 0:15-0:25,** their backstory, right where people swipe away. He repeats it back
   in one sentence.
7. **Back half:** "Tell me about yourself" → "What makes you happy?" → "If you could send one message
   to the world?". He is on camera once. Cut only when the question or speaker changes.
8. **End warm:** a hug or handshake, a warm goodbye, then the end card. No call to action. 60-80 s.

## The cut, measured

| what | number |
|---|---|
| length | 1:17, talk to 1:13, then a 4 s end card |
| cuts | 0 in the first 15 s, then about 13 in 58 s, one every 4.5 s |
| push-ins | five, slow, 1.15-1.18×, on the biggest lines |
| shortest shot | 1.2 s |
| first words | 0.0 s; first question 1.2 s; the turn 2.2 s |
| audio | raw phone sound, lifted to reel loudness; no music, no effects |
| colour | natural |

*(Tab's caption spec ("one layer, pure white, no coloured words") and "Plainest won" moved to `../archive/SUPERSEDED-2026-12-05.md` #P2. Replaced by section 0, look C (Tal 2026-11-26: "the captions you should be copying").)*

## Hook template

```
TITLE (0-3.5 s): POV: Meeting a [identity that sounds surprising]
0.0 s  [person from behind or side-on]  "Hey, excuse me. Sorry."
1.2 s  "Are you [A]?"  ->  "Yeah, I'm [A]."
3 s    "Wow, nice to meet you, man. What's your name?"  ->  [name]
5.5 s  "Wait, so you're a [A + B]?"  ->  "I'm a [A + B]."  [push in]  + their short line
11 s   "Wait, tell me your story."  ->  [the second twist, by 0:25]
```

**Open job:** POV #01-#11 (#075-#085) open on a teaser from later in the interview. Tab's main proposed
change is re-cutting them to open on the walk-up. The per-video list of titles and first lines is in
the handbook, local in the kit: `assets/references/sidequester-kit/Tal_Editing_Handbook_v2.pdf`.

## Measured: "POV: Meeting a Christian from Japan in Israel" (Df0i--RRLjG, Tal's own post, 2026-11-16)

Tal handed it over 2026-11-20 as THE model for his iCloud POV walk-ups: *"edit my style ... captions like this"*.
Files: `assets/references/Df0i--RRLjG/` (mp4 720x1280, info.json, `df0i-rrljg.shots.md`, `df0i-rrljg.sheet1.jpg`).
11,037 likes / 288 comments at download. Posted as a collab with @thesocialaccords.

- **100.5 s** = 96.1 s of conversation + a 4.4 s Social Accords end card (gold logo on black). 365 words, 229 wpm
  (fast because the dead air is gone, not because anyone talks fast).
- **One continuous take, jump-cut.** 20 cuts in 96 s (~12.5/min), every one inside the same walk-up, removing
  pauses and repeats. No B-roll, no music, no second camera. The only angle change is the hug at the end.
- **Story order:** "Hey, excuse me. Sorry. Are you guys from Israel?" (0 s, from behind) -> "From Japan" ->
  "Are you Jewish? Muslim? Christian?" -> "We're Christians" / "welcome home" (by 15 s) -> **what makes you happy**
  -> **what's your dream** -> **one message to the world** ("Choose love") -> what are you doing in Israel (their
  card project) -> who do you give them to ("everybody ... Jewish people, Muslims") -> **group hug** -> "see you in
  Japan" -> end card.
- **Title:** the `pill` title (`"titleStyle": "pill"`, `make-title.py`): white rounded box, black bold CAPS, emojis
  after the identity and the country ("POV: MEETING A CHRISTIAN ✝️ / FROM JAPAN 🇯🇵 IN ISRAEL 🇮🇱"), top edge
  ~0.135 H, on screen for the first shot only (~0-5.9 s). This overrides section 11's sentence-case Barlow box FOR
  THIS FORMAT: it is what his posted walk-ups use.
- **Captions:** `"captionStyle": "street"`: bold ALL CAPS, white, ONE yellow word per caption, heavy black outline,
  **two words at a time** ("HEY EXCUSE", "GUYS JEWISH", "CHOOSE LOVE"), centred at ~0.67 H. Height ~2.6% of frame.
- **One number callout:** a big yellow "4" with "MONTHS MARRIED" under it, over the line about their wedding. One per
  video at most, only on a real number.
- **Logo:** THE SOCIAL ACCORDS mark top right throughout (the posted version).
- **Ending:** a hug, a warm goodbye, then the end card. No call to action.

**Built from it, 2026-11-20 (iCloud "PPL ON STREET" walk-ups, `system/projects/icloud-pov/make.py`):** `"titleStyle": "pill"`,
`titleSize` 56, `titleY` 260, `titleHold` 5.5, `"captionStyle": "street"`, **`"captionMaxWords": 4`** (2 lost fast words,
LESSONS 238), `capY` 0.67, `capSize` 74, `denoise` 10, no grade. Beats are found by first/last words in the aligned
transcript, then `tidy_beats`; gates per video: selfreview, `capcheck.py` (every word captioned), `edgescan.py` (a word
fragment at a cut, control-tested). Flags the title can carry are drawn in `make-title.py` (LB, IN, DE added).

**CORRECTED 2026-11-20 (LESSONS 239): the title on his iCloud walk-ups is a STATEMENT** - "HE IS FROM JAMAICA 🇯🇲 AND
GHANA 🇬🇭 / AND LIVES IN ISRAEL 🇮🇱" (his posted reel of the same man, 1M views) - in Montserrat Bold
(`"titleFont": "montserrat"`), box top ~161 px. "POV: MEETING A ..." stays for the Japan-reel style only when he asks.
