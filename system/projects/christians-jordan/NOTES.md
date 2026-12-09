# christians-jordan — NOTES (Review V1, 2026-12-09/10)

**Deliverables (not uploaded, nothing posted):**
- `CHRISTIANS_JORDAN_V1_REVIEW.mp4`: 1080x1920, 30 fps CFR, h264 yuv420p tv/bt709 + AAC 48 k, **80.67 s** (79.60 s film + 1.0 s
  SA outro), 133 MB, cut from the 4K originals (fetch-hq, 20 spans, ~870 MB in `_frameio/cache/hq`).
- `CHRISTIANS_JORDAN_V1_REVIEW.mp4.qa.json`: **pass: true**, sha256 checked against the file. Sheet: `.qa.jpg`.
- `CHRISTIANS_JORDAN_V1_REVIEW_chat.mp4`: 720x1280, 23.8 MB, decodes clean.
- `SCENE-PLAN.md` (21 beats, film + source in/out, why), `edit-v1.json` (= `edit.json`), `phrases.json`, `cues.json`.

Format: `formats/nas-explainer.md`, confidence MEDIUM: it is a script with several takes (NAS), but the host is not Tal and half
the film is the team's own interview answers, so it sits between NAS and a POV interview reel.

## What I actually did (CLAUDE.md §1 Honesty)

- Read INDEX.md for all 96 clips; re-transcribed 31 candidates with Groq turbo (word level) and WhisperX-aligned all 31.
- LOOKED at: an overview frame of every one of the 96 clips; full contact sheets of IMG_0887/0889/0896/0929; 2-4 fps strips of
  every span that was cut; draft stills (every in-point + mid-beat, 3 rounds); the final file (opening, every in-point, the last
  3 s, full-res crops of the caption band); the qa-gate sheet.
- I cannot play video or hear audio. All sound statements are measurements.

## Footage facts that changed the brief

1. **The to-camera host is NOT Tal.** She is a woman at Yardenit (the "YARDENIT, the Galilee baptismal site" sign is in frame).
   Tal is the man in the black T-shirt asking the team questions (IMG_0887-0894; "My name's Tal" in 0889).
2. **IMG_0929 (the long take) and IMG_0909 are read off her phone** for their whole length (eyes on the phone in every frame).
   0909 is used only as voice-over; 0929 is not used.
3. **No lunch, no Druze village, no Jerusalem and no basketball game exist in the 96 clips.** All 96 were shot 11:26-12:36 on
   2026-10-24 at Yardenit; the "lunch in a Druze village" takes (0926/0928/0929) were filmed in front of the Yardenit
   building. Show it or don't say it -> **not said.** "Played their first game ... against a professional team" is cut
   after "outside America" and paid off by a player saying it (IMG_0878), but **the game is never shown**.
4. Groq: 0929 says "a city holy to Jews, Christians and Muslims" (the local index had "Druze"). "Drew's Village" = Druze village.
5. 0856 and 0860 are landscape-coded with no rotation tag (sideways); not used.
6. **Israeli flags:** IMG_0887 68.0-68.5 s (held, fills the frame) and 80.7-81.8 s (on a pole behind him). Brief: no flags. Both
   covered by cutaways (beats 16, 18). A 1.3x pull-out was tried first on 80.7 s and did NOT keep the flag out; checked on frames.
7. The IMG_0896 speaker (Project Max / Allen University shirt) and the "pastor of Allen University's team" (0885/0886) may not
   be the same man (different beard). **No name or title is put on him.** Nakwan's name is spoken but not captioned (spelling
   unverified: Groq "Nakwan", local "Nakwon").

## Takes chosen (by words AND frames)

| line | takes | chosen | why |
|---|---|---|---|
| "These Christian basketball players came to Israel to get baptized where Jesus was baptized" | 0875, 0877 | **0875** | starts clean (0877 starts "and"); team in white in the river behind her |
| "...same river where Jesus was baptized 2,000 years ago" | 0903/0905/0906/0908 | (0908) not used | repeats the hook's line 3 s later |
| "Right here in Israel!" | 0910, 0911, 0912 | **0911** | arms wide, steps in; 0910 far wide; 0912 starts "and" |
| "But they didn't just come here to play basketball" | 0914, 0915 | **0915** | 0914 runs into a garbled second sentence |
| "They came here to fight racism, antisemitism..." | 0917, 0921 | neither | the coach says it himself (0896): a fact about a person is said by that person |
| "By meeting people they wouldn't have otherwise met back home" | 0923, 0924 | not used | length; the ending SHOWS it (Tal and Nakwan meet) |
| "Because sometimes the best way to fight hate is simply by meeting each other" | 0933/0935/0938 | **0938** | 0933 drops "by"; 0935 starts "two, three" |
| "That's why right now we're eating lunch in a Druze village" | 0926/0928/0929 | not used | no lunch footage |

## Build decisions (each one measured or seen)

- `"autoFrame": false`: every source is 9:16 portrait. The face crop (1.55x) cut the team out of the hook.
- **Captions `"tal"` (outlined), not the recipe's `"nvidia"`:** on the V1 render with nvidia, **33 of 74 captions (45 %) sat on
  white-ish background** (mean luma > 165 in the caption band; median 156): the white robes. nvidia is a faint shadow, no outline.
  y kept at the recipe's 0.633 (also clears the lower third). Verified readable on full-res crops after the switch.
- **Map dropped.** `map-flyto` for "US": the country bbox spans the antimeridian (Aleutians), so the fly opens on a tiny world in
  black. **blackdetect on the render: 0.77 s black** = a hard QA fail and "never an empty screen". Replaced by a `lower-third`
  (ALLEN UNIVERSITY / South Carolina, USA). With `cityWidthDeg: 14` the END of the map was good (state-level pin); the opening
  can only be fixed in `components.mjs`, which had another agent's uncommitted edits, so I did not touch it.
- `big-number` not used for 1870: it formats "1,870". `kinetic-headline` "FOUNDED 1870" (gold 1870) instead.
- B-roll swaps after looking at stills: 0858 out (the man is visibly talking under the VO); 0895 out (same man and place as the
  coach bite, and the crop hid ALLEN UNIVERSITY); 0873 out (same posed group as 0874, was on screen 3 times); 0870 hug was on
  screen twice -> 0853 embrace for "Even my parents".
- selfreview flagged 3 then 2 cut-off endings (punctuation rule, checked in `verify-cut.mjs`): fixed by running beat 19 to
  "...to understand it all." and by turning the ending into one continuous take (26.90-37.45) that ends on "Yes, sir." with
  nobody speaking after. No transcript punctuation was edited to make a check pass.
- Cut for length (V2 options): the pastor's formula (IMG_0867 10.99-14.40) and "Like home, you know. / I felt safe in that
  water." (IMG_0887 40.45-45.85).
- No music (THE STANDARD: "you don't need to add music"; brief: optional). SFX: only the inserts' own (lower-third whoosh,
  two stamps on FOUNDED / 1870), placed 7 dB under the voice by apply-inserts.

## QA — measured on the RENDERED file (CHRISTIANS_JORDAN_V1_REVIEW.mp4)

| gate | result |
|---|---|
| `selfreview.mjs` | "No boundary problems. Safe to send." 0 captions flagged as ASR errors. It does NOT check the 8 push.audio (cutaway) beats; their audio windows were set at word gaps by hand from the aligned timings, and the 0909 VO run is contiguous (no fades). Its caption dump prints the PICTURE clip's transcript for those 8 beats (words not in the film); the real captions are cues.json, read line by line. |
| `min-shot.mjs` | 20 cuts, 21 shots. Only "SHORT" = 79.67-80.67 s = the 1.0 s SA outro (house rule). Exit code lists it. |
| `caption-sync.py --render --cues` | 66 captions, coverage median 1.00, **76 % on-words**, 2 over <50 % speech ("How was it?" 44 %, "It was good." 48 %: Tal's quiet off-camera question and a 0.3 s answer, held to be readable), open-err 0.07 s, adrift 0. Not flagged. |
| `qa-gate.mjs` (professional) | **PASS, 0 hard failures.** -14.2 LUFS, true peak -1.1 dBTP, 0 black, 0 freezes, 0 flash cuts, 0 silence gaps, 0 duplicate shots, logo found (0.849 at w170 y190). Soft warns: `audio_clicks` at 45.61, 46.26-46.28, 75.57 s (inside Tal's own mic takes, not at joins; probably mic handling; I cannot hear it) and `qa_final_legacy` (title-card heuristic, no title in this format). |

**Judged, not measured:** the hook's pull, the story order, whether the cutaways read as intended, the emotional pacing of the
ending, the caption line breaks as English (read them all; they read), colour (no grade; HLG -> SDR conversion only).
**Facts:** "Allen University ... South Carolina, a black college founded in 1870, five years after slavery ended" is the host's
script. It matches my general knowledge (Allen University, founded 1870, an AME college now in Columbia, SC; the 13th Amendment
was 1865), but **I opened no primary source**: status `secondary`, check before posting.

## HARSH self-comparison (numbers, not adjectives)

Same instrument for every cut count (`min-shot.mjs`, scene > 0.3). Reference numbers for NVIDIA / Birhan / Matthew / Kitchen are
the measured values in `formats/nas-explainer.md`. TAB = `assets/references/tab-finished/tab-01..04` (wpm from their
transcript.json word counts; tab-01's music/caption numbers from its LOCAL.md). **The TAB examples are travel voice-over films,
not NAS-style interviews: compare density, not content.** The references-index.json "key_numbers" for NVIDIA (27/min, 200 wpm)
are regex-extracted and contradict the format file's measurement (19/min, 164 wpm); I used the format file.

| | **this V1** | NVIDIA (target) | Birhan (SA, guest host) | NAS recipe | TAB 01 / 02 / 03 / 04 |
|---|---|---|---|---|---|
| length | **80.7 s** (brief 45-75) | 65 s | 94.3 s | Hard Rule 16: 55-65 s | 25.6 / 74.5 / 45.0 / 56.2 s |
| cuts/min | **14.9** (20 cuts) | ~19 | 34 | 19-34 | 42 / 33 / 24 / 49 |
| median shot | **2.90 s** | 2.1 s | 1.67 s | 1.7-2.1 s | tab-01 0.92 s |
| longest shot | **10.55 s** (ending), 9.35, 7.53, 7.15 | 10.3 s (CEO bite) | n/a | | tab-01 5.07 s |
| words / wpm | **238 words / 179 wpm** | 164 wpm | 150 wpm | ~160 words, 150-165 wpm | 239 / 211 / 259 / 225 wpm |
| host to camera | **18 %** | ~45 % A-roll | 36 % A-roll | 36-45 % | n/a (VO) |
| talking faces (interviews + Tal) | **52 %** | (CEO bite ~16 %) | street guests inside the 36 % | | |
| B-roll / cutaways | **26 % (+4 % wordless)** | ~55 % | 61 % | | ~100 % B-roll under VO |
| hook | host + team in the river, 5.5 s, **no number** | his face, the number, <=6 s | stereotype in her mouth + title, 1.7 s | <=6 s, surprise + number | first cut 2.27 s (tab-01) |
| graphics | **2** (lower third, FOUNDED 1870) | title words, flags, 3-D chips, PiP | gold title words, flags, 7 leaks, 5 whips | titleword per number/term | text on screen 75 % (tab-01) |
| transitions | **hard cuts only** | hard + hits on reveals | 7 leaks, 5 whips | leak at chapters, whip on punch-ins | 4 black/flash runs: 2 black, 2 one-frame flashes (tab-01) |
| music | **none** | bed 15-20 dB under | hot bed | bed under every second | tab-01 bed -16 dB under voice |
| SFX | **3** (insert cues) | hits on 6 reveals | whoosh on leaks | hits on reveals only | |
| loudness | -14.2 LUFS / -1.1 dBTP | -15.6 / -1.3 | -11.0 / +0.9 | -14 / -1 | tab-01 -14.45 |
| captions | Arial Bold outlined, sentence case, y 0.633, 66 cues | Arial regular, y 0.633 | ~50 px, y 0.636 | nvidia | tab-01 y 0.625, ~9.4 words/caption |

Where V1 is weaker, measured:
- **Too slow and too talky for the format.** 14.9 cuts/min is below the recipe floor (19) and a third of TAB-04 (49); the median
  shot (2.90 s) is 0.8-1.2 s longer than the recipe; four shots run 7-10.6 s; 52 % of the runtime is a face talking. 238 words
  is ~50 % over the ~160-word rule, and the film is 5.7 s over the brief's upper bound.
- **The NAS toolkit is mostly missing.** No music bed (every reference has one), no number in the hook (the recipe's first
  rule), two graphics against the references' dozens, no leak/whip transitions, no SFX hits on the reveals (the dunk and
  "Right here in Israel!" carry no hit). The map, the one graphic that explains a place, had to be dropped (engine black opening).
- **The script's turn is told, not shown.** "They came here to fight racism by meeting people they wouldn't have met" was meant
  to be proven by the Druze lunch; that footage does not exist, so the proof is the coach's sentence plus the 10 s Tal-Nakwan
  ending. The 13.6 s backstory is voice-over (read off a phone) over generic robe B-roll; there is no archive of the college.
- Better than the references on: every promise that IS said is paid off on screen (baptism, "first time playing
  internationally" in a player's mouth, the meeting); the most surprising picture is the hook's first frame; it ends on a real
  human moment (the hug and the name exchange), not on a line.

## RAM / render log (the laptop was shared)

- Free RAM ranged 306-3284 MB; CPU sat at 100 % from other applications. My jobs ran at BelowNormal (QA at Idle at first).
- **Two rule breaks by me:** the resumed proxy build started at **822 MB** free and the first caption pass at **1009 MB** (my runner
  printed RAM but did not gate). Fixed: the runner (`scratchpad/cj/lowrun.ps1`) now waits until >= 1250 MB. It then waited
  **273 s** (820 MB free) before a caption pass and **31 s** before a QA run.
- Free RAM fell to 306 MB while my stale apply-inserts composite ran; I stopped that process (mine) and waited.
- One proxy build failed on ffmpeg "Error opening input: Invalid argument" on a readable proxy (transient; RAM was low around then).
- Proxy build of 22 beats ~50 min under contention; HQ build of 25 beats ~30 min; `--reuse` rebuilds 2-5 min.
- I killed only processes whose command line carried this project's name or my runner (my build, apply-inserts, QA, two of my
  bash shells). Another agent shares the session scratchpad and replaced my `strip.py`; my helpers moved to `scratchpad/cj/`.

## Pipeline findings for the parent (not fixed here)

1. `inserts/components.mjs` `map-flyto`: a country crossing the antimeridian (US, Russia, Fiji) opens on ~0.8 s of black. Needs
   a bbox that ignores far-off islands, or a `bbox` / `wideDeg` prop.
2. `big-number` formats a year with a thousands separator ("1,870"); needs a year / no-grouping mode.
3. `build-edit.mjs` cfgSig includes `captionStyle`, `capSize`, `capY`: with every beat `nocap`, a caption-look change forces a
   full re-render (30-50 min at HQ). I worked around it by building with the old keys and switching them before captioning;
   `edit.json` now equals `edit-v1.json` (tal / 52 / 0.633).
4. `selfreview.mjs` skips push.audio beats in the boundary check and prints the picture clip's words for them.
5. `caption-sync.py <render> <slug>` (positional) silently prints an empty table; the working form is `--render ... --cues ...`.
6. `"nvidia"` captions have no outline; on bright footage they need one (45 % of captions here were on white).
7. footage-index calls phone-read takes "talking, mostly continuous speech"; a gaze-down / reading flag would have saved time.
8. `plans/EXAMPLE-christians-in-israel.plan.json` is about a different shoot (Nazareth officer, Nigerian family) despite the name.
9. No `plan.json` was written for this project (SCENE-PLAN.md + the `why` on every beat in edit-v1.json carry the plan).
