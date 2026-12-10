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


---

# V2 (2026-12-10) — NAS Daily style, rebuilt against Tal's v4 and finished to the Dr Jonna v6 level

Why: Tal, V1 "wasn't good"; his v4 is the structural target ("way more exciting ... my NAS daily style"), Montana's 3
notes on v4 apply, and his "Tal X Dr Jonna v6" ("This is the level of editing we should be doing") sets the finish.
Study: `assets/references/christians-v4-tal/STUDY.md`. Spec: `edit-v2.json` (= `edit.json`). Plan: `SCENE-PLAN-V2.md`.

## Source facts found while rebuilding (the parent should tell Tal)
- **10 of the 96 source clips have been DELETED from Frame.io since 2026-12-09** (IMG_0846, 0860, 0889, 0896, 0908, 0910,
  0921, 0923, 0924, 0929; not moved: a fresh read-only inventory of all 71,811 files has no file of those names).
  0889 (Nakwan) and 0896 (the coach) survive only as the 4K spans fetched for this project
  (`_frameio/cache/hq/`, 24.9-39.5 s and 6.4-18.0 s). 0908, 0924, 0929 survive only as 360p proxies.
- **13 of v4's 34 shots are not in Tal's Frame.io at all** (the yellow-jersey shore, the game, the gym, the scarf-coach
  interview, the rooftop player, the seafront player, the tour, the dinner, two re-recorded host VO lines). They live in
  the v4 editor's workspace. 6 more are stock/archive/web of unknown licence. V2 uses neither.

## What V2 takes from v4, from NAS, and from Jonna (and why)
| choice | taken from | why |
|---|---|---|
| hook = 0875 on the team, CHRISTIAN title in gold at the top | v4 + Montana #1 | v4's line; held 5.5 s (v4 1.9 s) |
| punch-in jump cuts on the host and the coach | v4 | NAS energy without new footage |
| 2,000 YEARS LATER over the dunk | v4 (2000 ago) + NAS (number in the hook) | 0908's spoken "2,000 years ago" is deleted from Frame.io |
| the full 0909 history VO incl. "fought against segregation" | v4 | V1 had dropped it |
| floating photo card over a blurred backdrop for "Allen University" | Jonna | a still of the team from our own footage, not a web photo |
| 1865 -> 1870 timeline | NAS (number graphic on the word) | replaces v4's web photos and archive film |
| OUTSIDE AMERICA + US flag pop -> whip -> RIGHT HERE IN ISRAEL | v4 + Jonna (flag under the place) | no Israeli flag: this video's brief keeps it covered |
| "against a professional team" NOT said | house rule | no game footage exists for us |
| small outlined sentence-case captions + big headline words that REPLACE the caption | Jonna + Tal ("No need text in top and bottom") | outline: 45 % of V1 captions sat on white robes |
| NEARLY A LIE., GO VIRAL (gold) headline words | Jonna ("Let's make kindness GO VIRAL") | same words in Nakwan's mouth |
| music bed under every second + a 0.45 s drop before "Right here in Israel!" | NAS + v4 | v4's track unidentifiable (see below) |
| leaks at chapters, a whip, a flash, a hit on the dunk | v4 | a white "flash" into the dunk scored as a 1-frame shot (hard fail), so it is a leak |
| ends on Tal and Nakwan meeting, logo top-right throughout, 1 s gold outro | house rule + Montana #2/#3 + Jonna | v4 ended on 3 s of black |

## Music
v4's bed: measured, not identified. The chroma matcher over Tal's 269 local tracks FAILED its control (a planted
track did not rank in the top 12; every score 0.958-0.969), so its v4 ranking was discarded (LESSONS 53).
V2 uses **Empire of the Sun - "Walking on a Dream" (Instrumental)** from Tal's Sound Design library (Storytelling) and
his viral-100 list, which he used on the Paolyn reel: the steadiest instrumental near v4's ~117 BPM (129 BPM, dynamics ratio
2.0). **Commercial song, licence not cleared: Instagram may mute it. Flag for Tal.**

## Pipeline bugs found in V2 (not fixed in shared code; worked around)
1. `phrase-captions.py`: an animated pop is a looped still read for `-t film+1` and the overlay has no `shortest`, so any film
   with an animated pop comes out 1 s long with a frozen last frame. Workaround: `scratchpad/cj/trimcap.ps1` cuts the
   captioned film back to `cues.json` `total` (x264 crf 14) before stamp-logo.
2. `build-edit.mjs` `"trans": "flash"` can score as a 1-frame shot (scene > 0.3) and fail qa-gate's hard flash-cut check
   (it did on the dunk; it did not on the thesis). Use `leak` where the next picture is bright.
3. `inserts/components.mjs` `map-flyto` opens black for the USA (antimeridian bbox) - from V1, still open.

## V2 deliverables
- `CHRISTIANS_JORDAN_V2_REVIEW.mp4`: 1080x1920, 30 fps, h264 yuv420p tv/bt709 + AAC 48 k, **80.53 s** (79.53 s film + 1 s gold
  SA outro), 143 MB, every beat cut from the 4K originals (fetch-hq; 0889/0896 from spans fetched before their deletion).
- `.qa.json` pass true, sha256 matches. `CHRISTIANS_JORDAN_V2_REVIEW_chat.mp4` 720x1280, 25 MB, decodes clean.
- `edit-v2.json` (= `edit.json`), `SCENE-PLAN-V2.md`, `phrases.json`, `cues.json`, `card_team.png` (the photo-card still).

## V2 QA (on the rendered file)
| gate | result |
|---|---|
| selfreview | "No boundary problems. Safe to send." 0 captions flagged. (push.audio cutaway beats not boundary-checked; their windows sit at word gaps) |
| min-shot | 23 cuts; only "SHORT" = the 1.0 s outro |
| caption-sync | 51 captions, coverage 1.00, **76 % on-words**, 2 over <50 % speech ("How was it?" 38 %, "It was good." 41 %: Tal's quiet off-camera question + a 0.3 s answer, now under a music bed), open-err 0.07 s, adrift 0. Not flagged |
| qa-gate | **PASS, 0 hard.** -14.2 LUFS, -1.4 dBTP, 0 black, 0 freezes (after the trim fix), 0 flash cuts (after flash -> leak), 0 silence gaps, 0 duplicate shots, logo 0.841. Soft: audio_clicks at 15.4, 19.2, 49.8 s and later (inside the takes / insert SFX; not heard) |
Fixed on the way, each seen on frames: hook punch-in cut the host in half (x 0.33 -> 0.42); "To get baptized" caption
doubled the CHRISTIAN title (pops now replace the caption); AMERICA title + US flag ran past the whip onto the host; the
flag sat on a player's face; NEARLY A LIE. ran into the next shot; the last caption sat over near-silence (dropped).

## V2 vs v4 — same instruments, measured on both files
| | v4 | V2 | V1 |
|---|---|---|---|
| length | 93.9 s (90.9 film + 3.0 black) | 80.5 s (79.5 film + 1.0 outro) | 80.7 s |
| cuts/min, automatic (ffmpeg scene>0.3, merged <0.25 s) | **19.1** (29 cuts) | **16.6** (22) | 14.3 (19) |
| cuts/min incl. cuts confirmed on frames / planned joins | 21.1 (33) | 19.6 (26 joins; 3 punch-in jump cuts the detector misses) | 14.9 |
| median shot (automatic) | 2.72 s | 2.87 s | 2.98 s |
| longest shot | 9.43 s | 8.90 s (the meeting) | 10.53 s |
| words, wpm (local WhisperX on the render) | 271, 173 | 230, 171 | 238, 179 |
| speech coverage (VAD) | 94.5 % | 90.0 % | - |
| music (side-channel test) | bed, beat 0.40, flatness 0.0001 | bed, beat 0.53, flatness 0.0 (sits ~2.7 dB hotter vs the voice) | none (0.16, 0.25) |
| loudness, footage-index instrument | -18.5 LUFS, **+0.4 dBTP (clips)** | -17.2 LUFS, -1.5 dBTP | |
| loudness, qa-gate (house standard -14 / -1) | not run (private reference) | -14.2 / -1.4 | -14.2 / -1.1 |
| big headline words | 8 | 6 (CHRISTIAN, BAPTIZED, AMERICA, ISRAEL, NEARLY A LIE., GO VIRAL) + 2,000 YEARS LATER | 0 |
| graphics | globe, 3 photo boards, archive x2, aerial, website, 3-panel collage | photo card on blur, 1865/1870 timeline, 2,000 slam, US flag pop | lower third, 1870 |
| transitions | 8 | 6 (5 leaks/whip/flash + a hit) | 0 |
| team on screen at the open | 1.9 s | **5.5 s** (Montana #1) | 5.5 s |
| logo / outro | none / 3 s black | **top right all through + 1 s gold outro** (Montana #2, #3) | yes |
| Israeli flag | shown 67.5 s | **covered** | covered |
| third-party stock/web | 6 shots | **0** | 0 |
| ending | host's line, black | **Tal and Nakwan meet: "kindness GO VIRAL", the hug, the names** | same |

### Where V2 beats v4 (and how)
1. Montana #1: the team in the river holds 5.5 s with a punch-in, vs 1.9 s.
2. Montana #2 + #3: SA logo top right from frame 0, gold outro instead of 3 s of black.
3. Ends on a human moment that proves the thesis (Tal and Nakwan meeting, hugging, swapping names) instead of a scripted line.
4. A reaction beat ("How was it?" / "It was good." + the smile) that v4 does not have.
5. No Israeli flag on screen (v4 shows one filling the frame); no stock/archive/web material of unknown licence (v4: 6 shots).
6. Master inside the house standard (-14.2 LUFS / -1.4 dBTP); v4 clips at +0.4 dBTP.
7. Captions readable on the white robes (outline), and never a top title with a bottom caption on the same frame.
8. "it felt like home / I felt safe in that water" on pictures of the river and a baptism, not on his off-face shot.

### Where V2 still falls short of v4 (measured, honest)
1. **Pace:** 16.6 vs 19.1 cuts/min on the same detector; median shot 2.87 vs 2.72 s. V2 has 22 % fewer automatic cuts.
2. **Less material:** 230 vs 271 words, 79.5 vs 90.9 s of film. v4's best extra beats (the rooftop player on racism, "I
   expected a war zone", "You don't know if you don't go", the game, the tour, the dinner) are not in Tal's Frame.io.
3. **The history has no real archive:** v4 shows the college (photos, website) and 1900s America; V2 shows the team plus a
   timeline and a photo card of the team. "Played their first game ... against a professional team" is cut because no
   game footage exists for us.
4. **Fewer graphic devices** than Jonna v6 / the rabbi reel: no cut-out people, no article/receipt cards, no org logo card,
   no yellow date stamp (the timeline carries the dates).
5. Music: v4's track not identified; V2 uses "Walking on a Dream" (not licence-cleared) and the bed sits ~2.7 dB hotter
   relative to the voice than v4's (by the side-channel level; judged acceptable, not ear-checked).
6. Two short quiet captions ("How was it?", "It was good.") sit over low measured speech.

### Next (V3) if Tal wants it
- The v4 editor's extra footage (rooftop player, seafront player, scarf coach, game, tour, dinner) uploaded to Frame.io.
- Real Allen University photos with credit lines (Wikimedia/press kit) for framed archive cards, with his OK on rights.
- The team cut out over a Jordan River backdrop for the backstory (`hyperframes remove-background`), per the rabbi reel.
- Restore 0908 / 0924 originals if they still exist somewhere (only 360p proxies remain locally).
