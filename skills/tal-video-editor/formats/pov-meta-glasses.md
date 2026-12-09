# FORMAT — POV STREET (greetings & questions)

## PRODUCTION WORKFLOW (2026-12-09)

No script; order by `../COMPILATION-ORDER.md`. INDEX.md = `system/projects/<slug>/index/INDEX.md` from `tools/footage-index.py`: per clip `shot_kind`, capture time, language, `speakers` (with `--diarize`), moments tagged `[question] [reveal] [emotion] [stat] [place] [date] [hook] [laugh] [audio]`, `flags`.

- **Inputs:** Meta-glasses clips of MANY strangers (greetings, "what makes you happy", giving things out).
- **Footage selection:** one `[question]` + reply unit per stranger; `[laugh]` / `[emotion]` for the reaction; drop
  "fragment (<1.5 s)" clips. Capture order is NOT the cut order: strongest answer 3rd or 4th, never two similar people in a
  row, everyone happy (COMPILATION-ORDER.md, recipe 1).
- **Script / VO:** none. **No TAL VOICE, no narration.**
- **Inserts:** `make-title.py` white box, black caps, flag emoji, held to the first cut (recipe 3); one 1.3-1.5x punch-in on a
  name or the key reveal (recipe 6); optional FOLLOW FOR MORE box or the 1 s gold outro.
- **Captions:** YELLOW ALL CAPS `[252, 254, 0]`, 1-2 words, y 0.75-0.78, one at a time (recipe 4).
- **Music / SFX:** live voice, **no music**; DPDFNet (recipe 5). Plan `music.policy` "none-format-rule".
- **Pace:** one stranger per ~1.2-2 s, 15-40 cuts/min, 30-60 s (recipe 1); giving-out montages run 40-55/min (ROUTING §1).
- **QA extras:** a question and its answer never split; never two similar people in a row; end on the warmest reaction, never
  a walking shot; selfreview.
- **Done =** speech at 0.00 on a face mid-approach, a varied run of happy faces, the warmest last.
- **KEY DIFFERENCES:** vs `pov-walk-up` - many people, one exchange each, 15-40 cuts/min, captions low (0.75-0.78) and 1-2
  words. vs `pov-kindness` - no single transformation, no cutaways. vs `nas-explainer` - no script, no music, no inserts.

## CURRENT RECIPE (2026-12-05) — POV many strangers (greetings, questions, giving out things). Evidence below.

One stranger with a full conversation is `pov-walk-up.md` (its recipe is the POV default); helping one person is
`pov-kindness.md`. This file is the COMPILATION, and its newest measurement of his own work is section 7 (2026-11-29).

1. **One stranger per ~1.2-2 s** (15-40 cuts/min, measured at scene threshold 0.20), one exchange per shot, a question
   and its answer never split. Alternate the greeting (Shabbat Shalom <-> Salam Aleikum); never two similar people in a
   row; everyone happy; end on the warmest reaction, never a walking shot. 30-60 s.
2. **Open on a face already mid-approach, with speech at 0.00 s.** "What makes you happy" style: the question re-asked
   fresh for every person.
3. **Title:** white rounded box, black CAPS, flag emoji inline ("ASKING PEOPLE IN ISRAEL 🇮🇱 / WHAT MAKES THEM HAPPY"),
   held to the first cut on a montage (`make-title.py`).
4. **Captions:** YELLOW ALL CAPS `capColor [252, 254, 0]` (not the measured mustard, LESSONS 286), heavy geometric bold,
   thin dark outline, 1-2 words, y 0.75-0.78, one caption on screen at a time.
5. **Sound:** live voice, **no music**; DPDFNet cleanup. Optional "FOLLOW FOR MORE" box at the end of a montage, or the
   1 s gold SA outro on a Social Accords post.
6. One 1.3-1.5x punch-in on a name or the key reveal; one held silent look. No grade.

---

**This is Tal's signature format.** Meta Ray-Ban POV, first person, hand visible
reaching into frame. He walks up to a stranger, says one thing, and the whole
video is what their face does next.

Covers: *"what makes you happy"*, *"Shabbat Shalom / Salam Aleikum"*,
*"Shana Tova"*, flowers, water, hugs, notes — anything where the shape is
**approach → one line → reaction → next person.**

Everything below is **measured off Tal's own finished, posted edits**, not
inferred. Sources in `projects/_refs/tal/`.

---

## 1. MEASURED REFERENCES — his own cuts of this exact format

| His edit | Dur | Cuts | Cuts/min | Avg shot |
|---|---|---|---|---|
| *Love is the answer* (what makes you happy) | 36s | 16 | **26.5** | 2.1s |
| *The side of Israel you do not see online* (Shana Tova) | 59s | 30 | **30.4** | 1.9s |
| *I love Israel for the people* (Shabbat Shalom) | 45s | 12 | **15.7** | 3.5s |

**Target: ~2 seconds per person, 15–30 cuts/min.** One exchange per shot. The
cut IS the structure — every cut is a new face.

### ⚠ MEASUREMENT TRAP — do not repeat this mistake

ffmpeg `select='gt(scene,N)'` is **threshold-sensitive on similar-looking
footage**. Beach after beach after beach scores low even at a real cut.

| Threshold | *Love is the answer* |
|---|---|
| 0.30 | 5 cuts — **wrong** |
| 0.20 | 16 cuts — **matches the dialogue** |
| 0.12 | 20 cuts |

At 0.30 this file once recorded "his biggest reel has ZERO cuts." At 0.20 it has
4. **Always measure at 0.20, and sanity-check against the transcript** — if the
transcript shows 18 exchanges, 5 cuts is a measurement error, not a style.

---

## 2. STRUCTURE

```
[0-1s]  FIRST FACE, already mid-approach. Never open on an empty street.
        Title pill appears immediately and holds ~4-5s.
[…]     approach → the line → their reaction → CUT to next person
        ~2s each. Do not linger once the face has done its thing.
[mid]   one THESIS line dropped in Tal's own voice, e.g.
        "That's the Israel that the media is not seeing."
[end]   warmest reaction of the batch, or the funniest. Never a walking shot.
```

**Alternate the greeting.** Tal: *"you can do Shabbat Shalom, Salam Aleikum,
back and forth."* The switching between Jewish and Muslim greetings IS the
content, not decoration.

**Cast for visible diversity — deliberately.** Tal: *"I choose like a blonde
woman then a black guy — you want to show that diversity."* Order the cut so
consecutive people look different from each other: age, dress, hijab/kippah,
skin tone, tourist/local. Never three similar people in a row.

**Everyone is happy.** Tal: *"they just need to be happy, happy, happy."*
No confusion, no awkwardness, no one saying no. Cut those, even if the line is
funny.

---

## 3. CAPTIONS — measured off *Love is the answer*

- **GOLD/YELLOW, ALL CAPS, heavy bold, black outline.** Not white.
- **2–3 words on screen at a time.** Observed: `ME SORRY` · `FRIEND HAHAHA` ·
  `YOU HAPPY` · `HER OH` · `WHAT MAKES`
- **Position: ~72% of frame height** (y≈1380 on 1080x1920). Lower third, but
  clear of the very bottom.
- **One caption on screen at a time. Never two.** Groq word timestamps overlap
  when people talk over each other and the list is not time-sorted — sort, then
  force strictly non-overlapping windows, or they render on top of each other.

**A second system exists** (seen on his account-wide reels): white text with the
key word alone in gold. Use that only when a reference for that specific video
shows it. For this format, all-gold is correct.

---

## 4. TITLE CARD

White **rounded** pill, top-centre, black bold ALL-CAPS, two lines, flag emoji
inline. Holds the first ~4-5s, then gone.

```
ASKING PEOPLE IN ISRAEL 🇮🇱
WHAT MAKES THEM HAPPY
```
```
MEETING A LEBANESE 🇱🇧
IN ISRAEL 🇮🇱
```

Rendered by `scripts/make-title.py` — ffmpeg `drawtext` can only draw a hard
rectangle and it looks cheap next to his own reels. Keep it under 1080px wide;
drop to 46-48px font if it overflows.

---

## 5. RULES THAT APPLY HERE (from the bible, repeated because they bite here)

- **Never cut anyone off.** 0.12s before the first word, ~0.45s after the last.
  At 2s per shot the temptation to trim tight is strongest exactly here.
- **If they reply, the reply is in the shot.** A question and its answer are one
  unit and must never be split across a cut.
- **Verify against the render, not the transcript.**
  `node system/scripts/selfreview.mjs <EDIT.json> <render.mp4>` before it is sent.
- **Under 60 seconds** unless the story genuinely needs more.
- Music optional. These carry on voices and faces alone.

---

## 5. POV "MEETING A <RELIGION> IN ISRAEL" — the single-subject POV (measured 2026-09-28)

**A different format from the greeting compilation above**, and currently his
best: the two top reels of his last 10 (**1M** `Ddt3vEkMYVz`, **536K**
`Ddw_hauoMDq`, both collabs with @thesocialaccords). Full measurement:
`skills/toolbox/tal-reference-library/instagram-2026-09-28/talthetraveler.md`.

| | compilation (sections 1-4 above) | **meeting a <religion>** |
|---|---|---|
| people | many, ~2 s each | **one** (or one + a friend), a full conversation |
| runtime | 36-59 s | **63-72 s** |
| cuts/min | 15-30 | **~2 (536K: essentially one take) to ~18 (1M)**; holds of 4-7 s |
| captions | gold ALL CAPS (measured on *Love is the answer*) | **WHITE**. 1M: bold italic ALL CAPS, **one word**, y~0.70. 536K: lowercase serif 2-3 words, y~0.69 |
| title pill | ~4-5 s, y~0.11 | white rounded pill "POV: MEETING A MUSLIM IN ISRAEL", **y~0.15-0.19, 3-9 s** |

**The shape:**
1. Title pill from frame 0 naming the religion.
2. Open mid-approach on a face.
3. The identity reveal happens IN the dialogue ("you are Muslim, I am Jewish"
   -> "we're brothers"), Tal the curious outsider.
4. **The stranger says the thesis** ("we're all human, it doesn't matter").
5. Something shared on screen: food, a hug, a tourist asked about Israel.
6. End warm ("Welcome to Israel, bro" / "Shabbat Shalom"); SA end card on the 1M.

The 1M has 3 scenes with food as the thread, one-word captions, a music bed and
more cuts; the 536K is one take. **What both share is the religion in the
title, not the pacing.** Across his last 10, the top four each name a religion
or a Jewish holiday up front (a pattern to test, n=10).

*(The 2026-09-28 "caption colour: white here ... until he says otherwise" paragraph moved to `../archive/SUPERSEDED-2026-12-05.md` #P3. Tal settled it: section 6 below (karaoke, 2026-11-20) and `pov-walk-up.md` section 0 look C (2026-11-26).)*

## 6. KARAOKE CAPTIONS — the house look for street-stop POV (Tal 2026-11-20, supersedes section 3 here)

Tal, sending his own Social Accords reel `Df8FR3ro9e5` ("POV: Meeting a Christian ✝️ in Israel 🇮🇱", 137 s, the pastor
bringing 500 pastors): *"Make captions like this!!! Watch this"*. Copy + frames in
`assets/references/caption-yellow-Df8FR3ro9e5/` (sheet_1fps.jpg = every second; frames/ = full-res stills).

MEASURED on the 720x1280 download, scaled to 1080x1920:
- ONE line, 2-4 words, ALL CAPS, heavy round sans (Montserrat ExtraBold matches), white, soft dark shadow, no hard
  outline. The word being spoken is YELLOW (~255,222,0); the rest of the line stays white. Line centre at y 0.67.
  "YOU'RE BRINGING 500" spans ~78% of the width = a ~74 px face.
- Punctuation: ? and ! stay ("PASTORS TO ISRAEL?"); commas and full stops go ("SO YOU ARE A").
- When a photo card sits in the lower half (archive shots, dated "1967 / Dr. King plans a pilgrimage..."), the
  caption moves to the TOP (y ~0.22) for those seconds.
- Big number pops for a spoken figure: "30" huge yellow + "TIMES" small white, centred, replacing the caption.
- Info card: small white rounded card, black bold "500 PASTORS" + grey sub-line "One trip to Israel · Nov 2026".
- Title box here: white rounded, black BOLD ITALIC sentence case, top (y ~0.08), emoji inline. (His Japan reel uses
  the caps title instead - both are his; the caps one is what he asked for on 2026-11-20.)

BUILT: `"captionStyle": "karaoke", "capY": 0.67, "capSize": 74, "capColor": [255, 222, 0]` in edit.json ->
`phrase-captions.py` splits each hand phrase into <= 4-word lines (`karaokeWords`) and times every word from the
WhisperX-aligned transcript (proportional by length when the words do not line up), `render-caption.py
render_karaoke` draws one PNG per word. First used on G (Black Jew) V3 and Nigeria PhD V3. NOT built yet: the number
pops, info cards, photo cards and caption-to-top move.

**2026-11-26 UPDATE - the single-subject walk-up now lives in `pov-walk-up.md` section 0** (three of his posts
measured as THE target: the 123K Nissim reel, this pastor reel, the teachers reel). Karaoke gained options there:
`"karaokeCase": "spoken"`, `"karaokeItalic"`, `"karaokeOutline"` and a per-phrase `"sub"` (the small Arabic line).
Number pops are now built (`"pops"` in edit.json, `phrase-captions.py`); the info / quote / photo cards and the
caption-to-top move are still not. For a walk-up, read `pov-walk-up.md` first; this file stays the guide for the
greeting compilations (sections 1-4).

## 7. HIS THREE VIRAL META-GLASSES EDITS, measured 2026-11-29 (newest measurement of his own work: wins where it differs)

Tal, 2026-11-29: *"I love this video so much. It went so viral ... the raw clips for this video are from meta videos on meta glasses ... you can make something similar."* Measured by a reference-analyzer agent and copy-video-style style cards: contact sheets at 1 fps, PySceneDetect + ffmpeg scene scores (they agree within ~2 cuts), Groq word timings, EBU R128, demucs. Working files are in `assets/references/tal-viral-2026-11-29/_look/`, the style cards in `A:/CLAUDE WORK/copy-style/tal-viral-*`. Raw clips: `A:/FROM LAPTOP/Downloads/VIDEOS OF META/` (iCloud names `video-NNNN_singular_display`, `od_video-...`).

| | **copy_9259D55F** (5 Jun, 41.7 s) | **copy_82D9F275** (13 Jun, 89.3 s) | **copy_87328655** (2 Jun, 180 s) |
|---|---|---|---|
| what | "Shabbat Shalom" greeting montage, ~17 strangers on the beach | "POV: MEETING A MUSLIM ☪️ IN ISRAEL 🇮🇱", Khamis (14) at his grandfather's bakery | "POV: MEETING AN ARAB CHRISTIAN ✝️ IN ISRAEL 🇮🇱", Cesar, a stylist |
| cuts | 27 / ~39 per min, median 1.18 s, one stranger per shot | ~18 per min, median 2.65 s, jump cuts in one take; punch-ins ~1.3-1.5x at ~7-10 s and ~13 s | ~11 per min, median 4.0 s, longest 25.4 s |
| speech | 88 wpm (greetings) | **200 wpm, longest pause 0.52 s** | 207 wpm, one held 3.7 s silent look |
| hook | "Shabbat Shalom" x3 over women in hijab smiling, at 0.00 s | "Assalamu alaikum. I heard you guys are the best bakery in Israel." at 0.00 s | **cold open** of Tal's sharpest question, 3.5 s ("As an Arab Christian living in Israel, do you feel any racism?"), replayed in sequence later |
| title | black text in a **white rounded box** (Instagram text tool), 0.155-0.225 H, held to the first cut (2.2 s) | same box, 0.23-0.29 H, held 6 s | same box, 3 lines, 0.125-0.285 H, held 3.8 s |
| captions | **mustard-gold ALL CAPS** (about RGB 205,170,70), heavy geometric (Montserrat Black look), thin dark outline, 1-2 words, ~0.75 H, quick fades | the outlier: small white sentence case with soft shadow, 2 words, 0.68-0.73 | gold caps like 9259, ~0.78 H, cap height ~3.9% |
| name card | - | "KHAMIS" in big white caps, ~5.5% H, at 0.64 | - |
| ending | "FOLLOW FOR MORE" in the white box, 2 s | warm line, "that's the future of the Middle East"; no end card | cut at Instagram's 180 s cap mid-thought; no end card |
| sound | -18.2 LUFS, **no music**: street sound 12 LU under the voice | -19.8 LUFS, bed 18 LU under (room tone or very quiet music: unknown) | -18.7 LUFS, final = raw audio at 0 dB, no music |
| logo | none | none | none |

**Source map, copy_87328655** (audio-matched, matcher control-tested 1.000 on a known window): video-2610 0.5-4.5 (the cold open) -> 2627 in 12 pieces -> 2622 in 7 -> 2632 in 5 -> 2610 again -> 2632 102.8-111.8. Kept 180 of 428 s (42%). **video-2603 is NOT in it**, though Tal remembered it was: it is an unused take of the same man.

**What they share, and why they likely held (inferred):** speech from 0.00 s; the identity contrast in the title in the first second; the stranger looks into the glasses and Tal's hand reaches in; Tal plays the outsider ("I see videos saying ...") so the stranger refutes it on camera, the share trigger; pauses cut hard (~200 wpm); a warm last line.

**Recipe for a new Meta-glasses edit in this look:**
- Story 85-120 s, ending on the strongest warm line, not on the clock. Montage ~40 s, one stranger per ~1.2 s, never two similar people in a row.
- Cold-open Tal's sharpest identity question (3-4 s, replayed later), then the approach. Pay the title's identity off within 10 s.
- Title "POV: MEETING A [IDENTITY] [emoji] IN ISRAEL 🇮🇱" in a white rounded box, black text, ~0.13-0.29 H, held 3-6 s (a montage: to the first cut).
- YELLOW ALL CAPS captions (`capColor [252, 254, 0]`, NOT the measured mustard 205,170,70, which Tal called orange, LESSONS 286), 1-2 words, at 0.75-0.78; the name as a big white caps card. No music, live voice about -18 LUFS. "FOLLOW FOR MORE" box only on a montage. One 1.3-1.5x punch-in on the name or the key reveal, and one held silent look.
