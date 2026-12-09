# IMPLEMENTATION AUDIT - studied vs built, AI explainer / AI story pipeline (2026-12-05)

Tal, 2026-12-05: *"run through all my stuff ... make sure that it's the best ... you've done the deep study, make sure that this is
all implemented."* This file lists every distinct device found in the 2026-12-05 studies and says, **checked in the code, not the
docs**, whether our pipeline can do it. Sources read: `formats/ai-explainer.md` (all sections), every
`assets/references/*-2026-12-05/NOTES.md` (19 IG reels with notes + Birhan, Fabian, Nissim, Tal x NVIDIA; `DS-Viv5jv9Z` and
`DgLqSBnuVA5` have measurements but no NOTES), `nas-explainer.md` / `voiceover-broll.md` top boxes, Tal's "this is the level" reel `ig-DgGWaDZRkwD` (added mid-audit), and the code:
`system/projects/ai-story-kit/engine.py`, `musicshape.py`, `fx/*.py`, `system/scripts/build-edit.mjs`, `phrase-captions.py`,
`render-caption.py`, plus the independent review `system/projects/REVIEW-2026-12-05.md` (our three AI videos vs the references).

**Counts (82 devices):** BUILT 52 (16 of them built in this audit) · PARTIAL 13 (pace now has a gate) · MISSING 14 · NOT WANTED 3.
"Refs" = how many of the ~23 studied reels use it. Engine syntax goes in `story.py` (flags are the 5th field of a PLAN shot).

## The honest headline
The kit can now do almost every device the references use. **What our videos lack is mostly USE, not code** (REVIEW-2026-12-05):
our three AI videos run 22-27 cuts/min against 48-58, sit 35-45 % in the blurred `band` layout (the references: full frame or a strip on
black, 0 %), and leave out proof screens that exist (`fx/`). The highest-value next step is in the story specs: more, shorter shots
(`PACE = (45, 60)` now says so on every build), `strip` instead of `band`, a proof clip for every claim, `MUSIC_CUES` on every video.

## A. Captions
| # | device | refs | source reels | status | how (syntax) |
|---|---|---|---|---|---|
| 1 | each word appears IN PLACE on its spoken onset (phrase laid out first) | 10 | Deploy A, Obsession x5, Zach King, Corteiz, FOUNDED, Business Bulls | BUILT | `CAPLOOK = "obsession"` or `"twofont"` |
| 2 | per-word blur-in 2-5 frames | 5 | Deploy A, Zach King, Corteiz, FOUNDED, Business Bulls cards | BUILT | `CAPBLUR = True` (obsession, 6 px/4 f); built into `twofont` (3 px/3 f) |
| 3 | two sizes, key word 1.35-2.3x on its own line | 6 | Deploy A, Obsession A/C, Zach King, Business Bulls "In / 2022" | BUILT | `*word` in TEXT (obsession 1.35x; deploy/arno big Anton word) |
| 4 | **two fonts in ONE line: caps sans + serif-italic numbers/years/names 1.9x** | 2 | Corteiz De9Mk8GphXi (33K), Deploy A dates | **BUILT (audit)** | `CAPLOOK = "twofont"`, `TWOFONT_GOLD = True`, `TWOFONT_FS = 46` |
| 4b | **two fonts by word ROLE: function words + numbers serif italic, content words heavy sans, one small size (51 px), y 0.50** | 1 | DgGWaDZRkwD ("this is the level") | **BUILT (audit)** | `CAPLOOK = "rolefont"`, `ROLEFONT_FS = 51` |
| 5 | big gold word on key names / places | 5 | SA Fabian, Nissim, Birhan, NVIDIA, Tal's Arno | BUILT | `CAPLOOK = "arno"` + `*Name` (gold Anton), `GOLD` per story; NAS: `"fabian"`, `titleword` |
| 6 | gold Anton with an OFFSET white keyline + brown drop | 1 | Birhan | PARTIAL | arno has a pale stroke, not the offset hollow copy |
| 7 | **dark box behind the caption on busy shots** | 2 | Deploy A (#1A1514), REVIEW must-fix | **BUILT (audit)** | `CAPBOX = True` (every caption) or shot flag `capbox` (LOOK deploy / arno); obsession: `OB_BOX = True` (main session, same day) |
| 8 | caption placed off faces / in the empty part of the picture | 3 | Zach King, Corteiz, Hex | PARTIAL | shot flag `caplow` (arno, twofont) and `captop` (arno); no free x/y per shot |
| 9 | captions OFF on proof screens / cards with their own words | 6 | Zach King, USVC, Obsession, Montana | BUILT | `nocap`; automatic on `title: card: count: check: map: wcard:TEXT hbox:` |
| 10 | spoken caption small at the bottom + tilted label chips at the top (role colours) | 1 | wandora DgiZ-6vJgw3 | MISSING | - |
| 11 | always-on subtitle chip + staircase kinetic phrase | 1 | saasflash | MISSING | - |
| 12 | text BEHIND the subject (person matte) | 1 | Birhan | MISSING | needs a per-frame matte |
| 13 | translation line under every caption | 3 | Nissim, Fabian, Birhan-family | PARTIAL | NAS pipeline only (`"sub"` in phrases.json, fabian/nissim styles); engine has none |
| 14 | name chip that never wraps | - | REVIEW must-fix x2 | **BUILT (audit)** | automatic: a `WHO` chip wider than 1000 px shrinks to one line |

## B. Cards, counters, titles
| # | device | refs | source reels | status | how (syntax) |
|---|---|---|---|---|---|
| 15 | red / white word cards carrying the connecting phrase | 9 | Obsession x5, Zach King, Corteiz, Business Bulls x2 | BUILT | `wcard:red:Until_one_day`, `wcard:white:...`, `+grain` |
| 15b | **deep red card #DB080E + vignette, every year on a card, 2-frame flash card** | 1 | DgGWaDZRkwD (17 cards, 19 %) | **BUILT (audit)** | `wcard:deep:In_2017`; flash = share `-0.07`; the year rule is a script choice |
| 16 | BLACK word cards | 4 | Corteiz, Business Bulls x2, FOUNDED | NOT WANTED | `_no_dark` refuses dark cards (LESSONS 249, Tal: never an empty black screen) |
| 17 | highlighter sweep on card words | 3 | Obsession, Deploy B, Zach King | BUILT | `wcard:white:Rule_*number_one*`, `HLCOL`; fx/clipping `hl` |
| 18 | **typed year/date card** (one digit every 6-7 frames) | 2 | Business Bulls DfPxxvsSp6E, Deploy logo | **BUILT (audit)** | `wcard:white+type:In_1999` (`TYPEFR = 6`), key tick per character |
| 19 | **headline-box hook + small tag over 9-12-frame photos** | 2 | Business Bulls DgfgxCjNsPx, DfPxxvsSp6E | **BUILT (audit)** | `hbox:MEET_THE_FOUNDER\|THIS_24-YEAR-OLD/BUILT_AN_EMPIRE@4.5` + short shots (-0.3) |
| 20 | full-frame number card with a sub-drop | 3 | Deploy A, Hex, Obsession | BUILT | `num:3.5_MILLION`, `card:#hex\|lead\|BIG`, `MUSIC_AUTO = True` |
| 21 | number card that BLURS in (no slam) | 1 | Deploy A | PARTIAL | `num:`/`card:` slam in (scale 2.4/1.9); no blur entry option |
| 22 | counter in the caption slot, on twos, across a cut | 5 | Obsession x3, Togi, MD | BUILT | `count:cap\|her\|$788..$12,000`, `count:cap\|\|-$800,000\|\|2.4` |
| 23 | year counter rolling back to the event | 1 | wandora (2026 -> 167 BC) | PARTIAL | `count:cap\|\|2026..167\|_BC` counts down; no camera dive with it |
| 24 | name-title lockup ("Meet" / big serif name / "FOUNDER OF" + logo) | 1 | Corteiz | PARTIAL | `title:Meet\|Clint` (Montserrat), or `twofont` with `*Clint Ogbenna`; no lower-third logo |
| 25 | ticking list | 1 | (Tal's own) | BUILT | `check:#hex\|title\|item\|item` |

## C. Transitions and camera
| # | device | refs | source reels | status | how (syntax) |
|---|---|---|---|---|---|
| 26 | hard cut ON the word onset | 8 | Corteiz (44/62 cuts), Birhan, Montana, Deploy | **BUILT (audit)** | `SNAPCUTS = True` moves in-segment cuts to the nearest onset within 0.3 s |
| 27 | **chapter white flash ~10 frames (no glitch)** | 2 | Business Bulls x2 | **BUILT (audit)** | shot flag `wflash` (`bigflash`, `flash` also exist) |
| 28 | glitch / VHS tear transitions | 2 | Nissim, Business Bulls | NOT WANTED | Tal rejected glitch between shots (NAS pipeline still has `"glitch-flash"` for his SA host stories) |
| 29 | light-leak burn at chapter changes | 4 | Fabian, Nissim, Birhan, FOUNDED end | BUILT | shot flag `leak` (audit); LOOK deploy does it into every bite; NAS `"trans": "leak"` |
| 30 | whip / zoom blur | 4 | Birhan, Fabian, NVIDIA, Sheikh Musa | BUILT | `whip`, `pan`; NAS `"whip"` |
| 31 | **punch-in on the same still ON a word (~1.6x)** | 2 | Corteiz x2, Montana (1.15x jump cuts) | **BUILT (audit)** | `punch:Nike` or `punch:Nike:1.8` + whoosh |
| 32 | slow push 1-4 %/s on stills | all | every reel | BUILT | automatic; `z1.5` zooms a shot, `still` stops it |
| 33 | diagonal wipe between map chapters | 1 | wandora | MISSING | - |
| 34 | double-exposure dissolve | 1 | Birhan | MISSING | - |
| 35 | 1-frame full-frame -> strip collapse | 1 | Corteiz | BUILT | two shots of the same picture: `(.4, "P", "x.jpg", 50, "")`, `(.6, "P", "x.jpg", "strip", "")` |

## D. Layout and finish
| # | device | refs | source reels | status | how (syntax) |
|---|---|---|---|---|---|
| 36 | **16:9 letterbox STRIP on black, caption across it** | 4 | Corteiz (18 %), Business Bulls x2 (46 %), FOUNDED | **BUILT (audit)** | position field `"strip"` or `"strip30"` (photo or video); twofont/obsession captions sit at y 0.50 over it |
| 37 | strip machine-gun list (4 clips at 0.4 s under one caption) | 1 | Business Bulls | BUILT | `strip` shots with fixed shares `-0.4` |
| 38 | 4:3 band over its own blur | 1 | Montana (5 %) | BUILT (overused) | `"band"` - REVIEW: ours is 35-45 % of runtime, prefer `strip` |
| 39 | feathered-edge screenshot strip | 1 | Corteiz | MISSING | - |
| 40 | receipt card over the speaker's blurred A-roll | 1 | Montana | PARTIAL | `"inset"` sits on paper, not on blurred self |
| 40b | one group photo cropped to each person ON their name | 1 | DgGWaDZRkwD | PARTIAL | by hand: the same photo again with `z1.8`, its x% on the face, flag `hit`; no face-box helper |
| 41 | 2-5-frame photo-flash montage | 3 | USVC, Business Bulls, Corteiz hook | BUILT | fixed shares `-0.1` to `-0.3` |
| 42 | persistent corner logo | all | every account | BUILT | SA wordmark, always |
| 43 | halftone texture | 3 | Corteiz, Business Bulls, Deploy | BUILT | `LOOK = "deploy"` (photos only) |
| 44 | **ONE warm grade over every source** (highlights rolled off, +saturation) | 4 | DgGWaDZRkwD, Corteiz, FOUNDED, Deploy B | **BUILT (audit)** | `GRADE = True` (SVG tone curve + saturate 1.35 on every picture) |
| 45 | graph-paper grid + dust overlay | 2 | Deploy B, Obsession B | MISSING | - |
| 46 | CRT scanlines + RGB split finish | 2 | USVC, Birhan archive | PARTIAL | `crt` in fx/retroscreen for its own clips only |
| 47 | 12 fps boil / stepped archive motion | 3 | Hex, FOUNDED collage, Birhan | MISSING | (cut-out pops boil at 6 fps: `cuts:`) |
| 48 | mirror-floor reflection under A-roll | 1 | Deploy DfFHYOJtB9y | MISSING | low value |

## E. Sound
| # | device | refs | source reels | status | how (syntax) |
|---|---|---|---|---|---|
| 49 | music drop-out before the turn / section out / back bigger | 12 | Deploy x3, FOUNDED, saasflash, Obsession, Corteiz, Business Bulls, Nissim, Zach King | BUILT | `MUSIC_CUES`: `gap`, `drop`, `cut`, `return`, `thin`, `level` (musicshape.py) |
| 50 | sub-drop / boom on numbers, cards, the name | 7 | Deploy A, Hex, Obsession, Montana, NVIDIA, Corteiz, wandora | BUILT | `("sub", A)`, `("boom", A)`, `MUSIC_AUTO = True`; `num:` adds a boom |
| 51 | ding on counts | 2 | Obsession | BUILT | `count:cap` chime; `("ding", A)` |
| 52 | **faint tick on every cut** | 3 | Corteiz, Business Bulls x2 (shutter) | **BUILT (audit)** | `CUTTICK = True` (-8 dB shutter) or `CUTTICK = -12` |
| 53 | whoosh into punch/flash/leak | 5 | Corteiz, Fabian, Birhan, NVIDIA | BUILT | automatic with `punch:`, `wflash`, `leak`, `flash`, `whip` |
| 54 | typewriter ticks | 2 | Deploy logo, Business Bulls year | BUILT | `wcard:...+type` |
| 55 | music stops dead on the last word | 2 | Corteiz, saasflash | BUILT | `("cut", "n11.end")` |
| 56 | riser into a reveal / before the wall | 4 | DgGWaDZRkwD, Corteiz, Business Bulls, Birhan | **BUILT (audit)** | `("riser", "t4", 1.5)` in `MUSIC_CUES` (musicshape.py) |
| 56b | **impacts on person intros, dates and the end (~1 per 6.5 s, not every cut)** | 2 | DgGWaDZRkwD, Montana | **BUILT (audit)** | `IMPACTS = True`; shot flag `hit` |
| 57 | muffled (low-passed) chatter under a collage | 1 | Birhan | MISSING | - |

## F. Proof screens, maps, flags
| # | device | refs | source reels | status | how (syntax) |
|---|---|---|---|---|---|
| 58 | real article with highlighter | 4 | Deploy B, Zach King, Montana, Deploy A | BUILT | `fx/clipping.py` (clipping, ledger); LOOK deploy article band |
| 59 | look-alike social UI (comment, profile count) | 3 | Obsession x2, Zach King | BUILT | `fx/socialcard.py` comment/comments/profile |
| 59b | article proof: 2.3x punch onto the headline, red underline in 4 frames, page tilt + edge blur | 2 | DgGWaDZRkwD, Montana | PARTIAL | `punch:WORD:2.3` on the article still + fx/clipping `underline`; no perspective tilt / DoF on a real screenshot |
| 60 | YouTube grid / sliding TikTok panel / selfie that shrinks into a post | 3 | Obsession, Zach King | MISSING | (fx/README "not built") |
| 61 | fake period computer screens | 1 | USVC | BUILT | `fx/retroscreen.py` editor / browser (no date-picker) |
| 62 | ledger + red ellipse | 1 | Togi | BUILT | `fx/clipping.py` mode ledger |
| 63 | diagram kit (waffle, connectors, meter, ACQUIRED stamp) | 2 | saasflash, Deploy B | MISSING | try `/lemo-opuscar` styles first |
| 64 | hate-content collage wall | 2 | Birhan, NVIDIA | MISSING | - |
| 65 | map fly-in, place lit | 4 | wandora, Hex, Obsession, Birhan | BUILT | `geo:NAME`, `map:` |
| 66 | map hop with plane and dashed trail | 1 | Togi | BUILT | `fx/maphop.py` |
| 67 | map chapters with per-chapter styles, hatched territories | 1 | wandora | MISSING | try Lemo-Opuscar first |
| 68 | map QA (the shape IS the place named) | 1 | Hex error | PARTIAL | manual still check only |
| 69 | **flag on every country word** | 3 | Birhan (Tal x2), NVIDIA, Hanukkah | **BUILT (audit)** | `flag:ae@Emirates`, `flag:gb@London@540,600`; PNGs in `ai-story-kit/flags/` (ae bh gb il in pk us so far) |

## G. Story, hook, pace (script rules; no code needed unless noted)
| # | device | refs | status | where |
|---|---|---|---|---|
| 70 | first sentence = number or alarm + the open question | all | BUILT (rule) | ai-explainer.md 0.2 |
| 71 | flash-forward hook with the payoff picture, bookend at the end | 1 | BUILT (spec) | reuse the picture in PLAN (Corteiz) |
| 72 | false ending before the turn | 1 | BUILT (rule) | script |
| 73 | ironic callback last line | 6 | BUILT (rule) | ai-explainer.md 0.3 |
| 74 | a moral at the end | 1 | NOT WANTED | Business Bulls; never |
| 75 | subject's own voice on the strongest lines | 4 | BUILT | `b*`/`c*` bites, `ON` |
| 76 | **pace 45-60 picture changes a minute** | 8 | PARTIAL -> gate BUILT (audit) | `PACE = (45, 60)` prints OK / OUTSIDE on every build; our videos are at 22-27 |
| 77 | narrator 165-200 wpm, no pause over 0.9 s | all | PARTIAL | `SPEED`, engine prints the longest pause; REVIEW found 0.9-1.16 s pauses |

## Built in this audit (all opt-in; syntax + examples in ai-explainer.md 4b "Built (audit)")
`flag:`, `strip`, `punch:`, `wflash`, `leak`, `hbox:`, `wcard:+type`, `wcard:deep`, `CAPLOOK = "twofont"` / `"rolefont"`, `CAPBOX`,
`GRADE`, `IMPACTS` + `hit`, `CUTTICK`, `SNAPCUTS`, `PACE`, musicshape `riser`, and the WHO chip fit (automatic, the only change a
story gets without asking). Regression and render checks: see ai-explainer.md 4b "Built (audit)".

## Still missing, by value
1. Free caption placement per shot (x/y, off faces) - 3 refs. 2. Grid/dust finishing layers - 2-3 refs; a face-box crop helper.
3. Feathered screenshot strip, YouTube grid, sliding panel, diagram kit - proof-screen variety. 4. Label chips + map chapters (wandora).
5. Per-shot riser flag. 6. Blur-in number cards. None blocks a good video; items 1-2 are the next build.
