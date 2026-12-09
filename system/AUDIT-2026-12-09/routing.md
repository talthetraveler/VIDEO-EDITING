# ROUTING AUDIT — 2026-12-09

Scope: can a phone message ("Edit this in Nas Daily's style", "make this an emotional kindness video") reach the right
format, references, tools and QA on its own? Read-only audit. Nothing in the repo was edited.

**What was read.** CLAUDE.md; `skills/tal-video-editor/` SKILL.md (all), ROUTING.md, DELIVERY.md, EDITING-DOCTRINE.md,
TAL-EDITING-BIBLE.md (headings + §0-1), COMPILATION-ORDER.md, APPROVED-JAMAICA-V14.md; all 50 `formats/*.md` (plus the
`.bak` diff), read in full by three helper agents that returned per-file records with line numbers, which this file
condenses; LESSONS.md headings (342) and lines 4464-4603, 4639-4990 (selected), 5003-5483 in full, plus lines 32-53, 1174,
1625-1668, 2013, 3479. Every path in §3 was tested with `ls`. Line numbers are each file's own. `Lnnn` = line nnn.

---

## 0. THE TEN FINDINGS THAT MATTER MOST

1. **ROUTING.md says "Load it for every edit," but its caption section is stale and wrong.** ROUTING §3 (L74-83): "GOLD/YELLOW,
   ALL CAPS ... ~68-76% of frame height ... 78px". That is the Jamaica rule, which EDITING-DOCTRINE §8 replaced on 2026-09-24
   with white captions. The newer per-format recipes then replaced it again: POV uses yellow `[252,254,0]` karaoke at y 0.623,
   Social Accords uses `classic`/`tal`, AI uses `rolefont`/`arno`. ROUTING §2 (title pill top-LEFT, held 4-5 s) and §5.6
   ("Under 60s") are also stale. The one file every edit opens is the file most likely to mislead it.
2. **The reference step points at a folder that does not exist.** SKILL STEP 0 Q2 says "Check `golden-references/INDEX.md`,
   take the 2-5 nearest." There is no `golden-references/` anywhere in the repo. STEP 1 also points at
   `references/loading-policy.md`, which does not exist either. The real catalogue is
   `skills/toolbox/tal-reference-library/references.md` plus the `assets/references/<id>/` folders the formats name.
3. **The Frame.io delivery path is broken in four places and contradicted in a fifth.**
   - CLAUDE.md §0b, SKILL STEP -1 (L311-313), `finish.mjs` and `frameio-deliver.mjs`'s default all upload to
     `FINAL VIDEOS / EDITED BY CLAUDE`.
   - DELIVERY.md (L116-131, 2026-10-04) and LESSONS 217 (L4202, 2026-11-13) say that folder no longer exists, so the
     default resolve fails.
   - `finish.mjs` has no `--folder` option, so the QA-gated upload command cannot reach any folder that does exist.
   - SKILL STEP 4 (L519-565) still saves finals to `Videos Edited by AI/Finals/`. That folder does not exist, and the
     2026-10-12 "nothing kept local" rule forbids keeping finals on the laptop anyway.
   - SKILL L676 says to deliver with `auto-deliver.mjs`. That script watches `projects/` and uploads every finished render
     on its own, which breaks the approve-first rule.
   - (I could not confirm the live folder tree: `frameio-deliver.mjs --resolve` timed out after 90 s.)
4. **Nine format files have no route at all.** `accords-story-carousel`, `aesthetic-beat-montage`, `country-template-reels`,
   `giving-things`, `name-line-then-places-burst`, `one-take-reveal-pan`, `quote-then-rich-burst` and `years-in-seconds-recap`
   are not named in SKILL.md, ROUTING.md or any other format file. `podcast-clip` and `podcast-rulebook` only point at each
   other. `kindness-test` (MD Motivator / The World Sucks) is reachable only from ROUTING §1, not from SKILL.md.
5. **Five of Tal's likely phrases have no single route:** "emotional kindness video", "like Montana", "MD Motivator", "make a
   trial reel" and "Ghost Editor captions" (§2).
6. **The denoise tool is named three ways.** THE STANDARD (L150-158) says DPDFNet at 12 dB, since 2026-11-23 (LESSONS 250,
   L4673). SKILL STEP 2's tool table (L425) still says `bin/deep-filter.exe -D -a 10`. `kindness-test` L95 and Jamaica V14
   repeat the old engine. `no-money-travel` L354/L465 still says "raw audio, no denoise", which the 2026-11-02 rule replaced.
7. **The 1.2 s shot-floor gate (`min-shot.mjs`) fails formats by design.** Erez fast cuts (0.3-1.0 s), Tal's own VO reels
   (~0.7 s), travel recreations (60% of the measured references are under 1.2 s) and beat montages all trip it. Only
   no-money-craft L18 and no-money-voiceover L944 say so. SKILL's QA table does not.
8. **The quality gates live in project folders, not in `system/scripts/`.**
   - `capcheck.py` and `edgescan.py` are only in `system/projects/icloud-pov/`.
   - `blackcheck.sh`, `glitchcheck.py`, `framescan.py`, `cutscan.py` and `audioscan.py` are only in `ai-story-kit/`.
   - `make-edit.py` exists only as per-project copies.
   - SKILL.md names none of them. Memory says "blackcheck.sh before sending" on every render.
9. **LESSONS.md is not usable at edit time as it stands.**
   - It is 5,483 lines. Headings 193-273 are bare numbers with no title.
   - 30 numbers are used twice or three times (71, 77, 81, 82, 85-88, 100, 107, 167, 171, 211-214, 222, 223, 233, 234, 237,
     238×3, 244, 250, 251, 277, 286, 290).
   - About 50 lines of AI-story engine lessons (L5415-5464) sit under the heading "Reposting to TikTok/YouTube".
   - §4 proposes per-format digests with line-number citations.
10. **Two "yellow" rules collide.** LESSONS 286 (L5179, 2026-11-29) says POV captions use yellow `[252,254,0]`, not the
    mustard gold. The lesson at L5232 (2026-12-01) says "his yellow is his gold #FACC27". The ai-story arno block uses gold
    `#E0B056` (L5345). All three are right in their own scope; no file says which scope is which (§1c, C2).

---

## 1. FORMAT MAP

### 1a. The table

Key: **R** = reachability (S = routed from SKILL.md STEP 0, RT = from ROUTING.md, F = only via another format, **— = orphan**).
**CR** = has a CURRENT RECIPE box (2026-12-05). **P** = provisional / nothing approved yet. Cut rate in cuts/min unless noted.

| format | trigger (his words where given) | targets | references | scripts / tools | R | notes |
|---|---|---|---|---|---|---|
| **pov-walk-up** | ONE stranger, surprising identity, "POV: Meeting a ___", "the Nissim one" | 55-80 s; 197-231 wpm; jump cuts full<->1.17x; title look C Arial Bold CAPS box `titleY` 260, hook only; karaoke yellow `[252,254,0]` 3 words y 0.623; DPDFNet 12 (18 loud); bed 8-10 dB under; 1 s gold outro; logo `--width 170 --y 190`; no grade | DewAic1INGP (Nissim 123K), Df8FR3ro9e5 (pastor), DeXlBu5R0Tu (teachers), DagXcvrR7ib, Df0i--RRLjG | `povlib.py`, `_povbuild.sh`, `_pov_who.py`, `phrase-captions.py`, `stamp-logo.py`, `make-outro.mjs`, `make-title.py`; gates `capcheck.py`, `edgescan.py` (icloud-pov/), selfreview, min-shot | S, RT | CR. Title has 5 versions in one file (L19 / L110 / L128 / L141 / L309). L299 points at a "section 11" that the file does not have |
| **pov-meta-glasses** | many strangers, greetings, "Shabbat Shalom / Salam", "what makes you happy" | 1 stranger per 1.2-2 s, 15-40/min, 30-60 s; white box black CAPS title + flag; yellow CAPS `[252,254,0]` 1-2 words y 0.75-0.78; no music | his *Love is the answer*, *Side of Israel*, *I love Israel for the people*; copy_9259D55F / 82D9F275 / 87328655 | `make-title.py`, `phrase-captions.py` (karaoke), selfreview | S, RT | CR. Caption colour stated 5 ways (§3 gold 0.72, §5 white, §6 karaoke 0.67, §7 mustard, recipe yellow). Two sections numbered "5". Dead: `projects/_refs/tal/` |
| **pov-kindness** | walking up and treating someone well; helping one person | open on "How you doing?"; ask → yes → help → interview over the work (cutaways 1.1-2.5 s) → reveal; no music unless asked (≥12 dB under); DPDFNet 18 on loud city; vidstab per beat; arno block or `classic`; 1 s outro | Romeo x Montana V1-V4; homeless-day-tal-edit; DerKqMcIZWC | `push.audio`, DPDFNet, vidstab, demucs, Adobe Podcast (manual) | S, RT | CR. The old table (L31-42: white caps, gold word, y 0.60-0.67) contradicts the recipe and was never struck |
| **kindness-test** | KIDNESS TEST folders; "very similar to The World Sucks"; MD Motivator | 2.5-4.5 s/shot, 12-25/min; four beats (setup, test, decision, payoff); deliver -14 LUFS / -1 dBTP; one light-leak at the payoff; Romeo/Montana refs 28-32/min | "His words in the end", C7mDUt5tsRC, CcyT0e_lYrb, Ddr6p4WIK_n, DOkA3FmgMQH, DgX9I6LJsnl, DgN08XZzWYM, DggkgdPNiXC | Groq, `caption-audit.mjs`, DeepFilterNet `-a 10` (stale) | RT only | Stale DeepFilterNet (L95); a closed contradiction left in the text (L166-172); "Under 60 s" (L97) vs his posted 120 s (L199) |
| **two-camera-kindness** | his coffee-shop cut: POV + long lens on one encounter | 18.7/min, median 2.28 s, A/B every 1.5-3 s; white caps 1-3 words; bilingual Hebrew line | `low res.mp4`, "Spread love", ROMAN | `find-coverage.mjs`, `align-cameras.py`, `caption-sync.py` | S (Standard) | L88-90 "no music library" is stale |
| **giving-things** | GIVING WATER / FLOWERS / HUG / NOTES folders | many people 25-55/min (1.1-2.3 s); one person 3-6/min; Dfu49J7I_P2 serif type-on | DS9-SeKjD6N, DT_GXspgP7x, DYwzJLmoB2S, DWwnzm1jUTn, Dfu49J7I_P2 | `build-edit.mjs`, `groqTranslate` | **—** | L59 "Gold ALL-CAPS ~72%" (stale); L62 "English only" (superseded) |
| **erez-fast-cut** | "like erezv1", "fast cuts, fast zooms": a staged surprise, two cameras, little dialogue | wide → 4-frame zoom to 2.2-2.4x → tight 0.3-1.0 s → cut; 30 fps exact; no grade, no pill, no song; one ambience bed | DdynV0UMrtr; instagram-harvest/erez.v1 | `build-edit.mjs` manual beats `z`, `make-note.py`, mpdecimate | S | Breaks the min-shot gate by design |
| **human-story** | one person with enough to carry a video (priest-01, bakery-hookB, EDEN) | 60-120 s; title held ~30-40 s; white caps + gold word y 0.60 | priest-01, bakery-hookB | `proj-new` → `proj-recaption` → `proj-render` (old loop) | S | Uses the old `proj-*` loop and the old gold caption |
| **narrated-stranger-story** | travel; one stranger with one surprising thing, his cloned VO ("like the monk one", Nas "He never eats after 12 pm") | 58 s, ~20-26/min, 131 wpm; host ≤40%; tone curve (the only grade allowed); SFX map | yt-XNfhCDX_aQE | `vo_build4.py` (not in repo; on A:) | S | P (spec only, never rendered) |
| **nas-explainer** | a SCRIPT + footage HE shot ("NAS Daily style") | hook ≤6 s in his shot; 19-34/min, median 1.7-2.1 s, 150-165 wpm, A-roll 36-45%; `captionStyle` nvidia (Arial, white, y 0.633) / nissim / fabian, NOT "nas"; Anton title word; bed 15-20 dB under; -14 LUFS / -1 dBTP; flag on every country | tal-nvidia-israel-2026-12-05, sa-birhan-all-jews-white-2026-12-05, sa-nissim-ig-DfXceQEiWTw, sa-fabian-avi-ig-DeDBrNIosDd | `build-edit.mjs`, `phrase-captions.py`, `render-caption.py`, `make-transition-fx.py`, `make-outro.mjs`; gates selfreview, caption-sync, min-shot | S, RT | CR. Says "not nas" (L22-25) while voiceover-broll's recipe uses `"nas"`. Memory "No NAS-style edits" (2026-11-14) is superseded by ROUTING §0 (2026-12-05) |
| **social-accords** | fast talking head, "the montana edit is ... someone talking to the camera" | ~41-44/min, cutaway every 1.3-1.5 s, 90-200 s; white sentence-case 1-2 words; yellow location cards | MONTANA TUCKER V3; montanatucker.md | `src/components/evidence/` | S | Dead: `skills/08-creator-formats/montana-social-accords-recipe.md`. Overlaps voiceover-broll's Montana recipe |
| **voiceover-broll** | him talking to camera, cut with lots of B-roll; "give you my voice and you do the B-rolls" | tag each phrase PIVOT/NOUN/LIST/ABSTRACT/QUOTE/SUBJECT; ~40-42/min, median ~1 s, 193-199 wpm; A-roll ~30%; `captionStyle` "nas", `captionKeys` [], capY 0.61; bed ~18 dB under, boom on section turns; -14 / -1 dBTP | Ddg_B1-gXCf (Montana receipts); his "hiding that I was Jewish" and Julius films; aija | `transcribe-local.mjs --words`, `build-edit.mjs` (`push.audio`), `npm run search`, `toolbox/find-broll`, `phrase-captions.py` | S, RT | CR. Receipt card, stepped punch-ins and ducking are NOT built (L30-32, L72-77) |
| **voiceover-broll-breakdown** | evidence for voiceover-broll | shot tables of his two VO films | same | `reference-shots.mjs` | F | Uses 5 job codes, the recipe uses 6 |
| **talking-head** | one person to camera, no script | moderate; white caps + gold word | Montana verticals | — | S, RT | L21 "6 of 7 Montana verticals are one shot" is contradicted by social-accords L65 |
| **talking-to-camera-effects** | Tal on camera asking for effects (zoom on a word, logo in hand, vanish, split screen) | guide, not measured; Juliet Simone stacked captions | Creator Stack #113, DffAyPyBO4r | `effect.mjs`, `hyperframes remove-background`, `video-edit-skill` | S | P (L13 "GUIDE, NOT MEASURED") |
| **cutout-host-story** | someone talking about a cause, cut out over changing backgrounds ("like the Women Changing the World reels") | 17-18/min, 176-224 wpm; white 1-4 words + one gold serif italic word | DfMrqjyALy_, DSudOsyjbSi | `hyperframes remove-background`, `face-eyes.py`, `make-sfx.py`, `cutout-sach/build.py` | S | L70 says "NOT built", L130 says "Built" (Save a Child's Heart) |
| **street-interview** | one question, many strangers | 2-8 s per person; white caps + gold word | Montana 9/11, erez.v1 | `signalstats` | S | L26 in-point "on the first word" vs house rule "0.12 s before" |
| **ai-story-reel** | no footage; "a cool story", "an AI video", "like the Waze one"; a real kindness story told by an AI narrator with the real voices | ~66 s (Yossi); 29-37/min house; `CAPLOOK` arno + GOLD #E0B056 at y 1180; George narrator at 1.1; logo + 1 s outro | Yossi Uzan v1 (template), Flight 1073, Thaha & Sarah, Comma Effect, Deploy, JBR | `ai-story-kit`: `new.sh`, `story.py`, `build1.sh`, `engine.py`, `musicshape.py`, `queue.sh` / `renderq2.sh`; gates `blackcheck.sh`, `glitchcheck.py`, `framescan.py`, `cutscan.py`, `audioscan.py` | S, RT | CR. Narrator: George (L36) vs Brian (L1081). "No moral" (L328) vs a meaning line (L409, L671). Dead: `ai-story-thaha-sarah/v2`, `captions.css`, the v11/v13 `build.py` |
| **ai-explainer** | no footage, explaining a THING (a deal, a mechanism, history) | 45-70 s, 165-200 wpm, `PACE` 45-60/min; `CAPLOOK` rolefont (FOUNDED standard); wcard #FACC27; GRADE on | DgGWaDZRkwD (FOUNDED), Deploy, Obsession, Business Bulls | same kit + `fx/*.py`, `lemo-opuscar` | S, RT | CR. Says it wins over ai-story-reel on explainers (L55). `map:` allowed here, banned there. Dead in kit root: `fix_words.py`, `_route/make_route.py`, `geomap.py` (geomap is in `system/tools/`) |
| **IMPLEMENTATION-AUDIT** | not a format: studied vs built for AI / NAS (82 devices) | BUILT 52, PARTIAL 13, MISSING 14, NOT WANTED 3 | — | — | S (table) | Read before promising a device |
| **podcast-clip** | someone else's podcast; one speaker's best minute | 26-41 changes/min, 230-260 wpm; five different caption specs inside the file | R1 @morechrisgriffin; DfLPQ-9kXWe, DfIkFJ-oR6S | `ai-story-kit/podcast.py`, `queue.sh` | **—** (pair) | Says the rulebook outranks it |
| **podcast-rulebook** | his pasted master rulebook | ~60 s; 6-8 words of A-roll caption; design sheet + 10 music previews BEFORE production | none by id | generic | **—** (pair) | Overrides "no plan before cutting" (CLAUDE.md 0a-2) for podcasts |
| **accords-story-carousel** | Social Accords Instagram carousel | 1080x1350, 6-8 slides; text logo, no SWIPE/CTA; video slides 5-15 s | DeeX_p9jYwY, DgF3XR-DXdu, JBR | `make-accords-carousel.py`, `carousel-sheet.py` | **—** | CLAUDE.md §5c routes "carousel" to `toolbox/carousel-creator` (generic) instead. L59 "follow CTA" vs L14 "no CTA" |
| **split-debate** | two people from a stream or debate ("like the Talia one") | stacked halves, hard cuts full-screen + whoosh; `classic` captions on the seam; no emoji, no title | Dfzp3JcqWK3, Dghqs0VKheP | `myron-shabbat-reel/build2.py`, `stamp-logo.py` | S | Steps 2, 4, 5 are overridden by the L22-25 note but still written out |
| **portraits-of-strangers** | "POV you photograph people across the world"; instant-print walk-ups | stills 3 beats each at 143.5 BPM; `classic` captions; `polaroid-fx.py` | C8Ijt77Mliq, DfEKzdHCNNu, DdOzBfCoUN1 | `polaroid-fx.py`, `phrase-captions.py` | S (Standard) | Slow-mo L42 vs L47 |
| **emotional-montage** | music-led, feeling over information | 45-90 s; white, soft shadow, no stroke | Damascus Gate sample (no id) | — | S | No CR, no measured Tal reference |
| **nonprofit-story / startup-tech / longform / longform-to-shorts** | an organisation / a product / 3+ min / one long source to many | guessed numbers | — | `longform-index.mjs`, `longform-build.mjs` (run from `system/`) | S | P. Dead: `MOTION-PROMPT.md` path (it is at `skills/tal-video-editor/reference/MOTION-PROMPT.md`), `skills/01-longform-to-short/` (it is under `toolbox/`) |
| **motion-recreation** | a motion-graphic reference to rebuild | ±1 frame on cuts | — | `reference-shots.mjs`, hyperframes-* | S | — |
| **no-money-travel** (parent of 7) | ANY travel / The Side Quester; never Israel | six kinds A-F; long form 15-23/min, -14 / -1 | Dd10WEzuHqY, DIEfg1DzwXS, Reuben Schmitz, Kerr Rawden | `sidequester/reel_brief.py`, `footage_search.py`, `grade_match.py`, `insv-reframe.py`, `concat-mcp.py`; render via `_queue/A3.txt` | S | P (no travel cut approved). Stale "raw audio" (L354, L465) |
| no-money-craft / -recipes / -templates / -grades / -voiceover / -episodes / -interaction | travel sub-presets | see agent records (summarised in C10-C12) | ~170 + ~75 + ~108 shortcodes | `reel_brief.py`, `vo_build4.py` (on A:), `grade_match.py` | S (one cell) | All P. -interaction is "his proven format" (L3-5). The country count is stated three ways (C11) |
| cinematic-trailer, ig-refs-2026-11-17, line-above-picture-no-plan, move-one-walk-montage, this-is-me-from-zero | travel recreations | measured from the references | Into the Wild, DeFGdNVtr97, Qz7yyfet7jQ, DZ8Jt1fA6ji | `life-in-taiwan/tools/build.py` (A:), `zero-dollar-recreate/` | F | Text looks contradict THE STANDARD with no override stated |
| aesthetic-beat-montage, country-template-reels, name-line-then-places-burst, one-take-reveal-pan, quote-then-rich-burst, years-in-seconds-recap | travel template recreations (2026-11-08 to 11-12) | measured | C-0yIm-ykQo, DRw49dUDE2N, C7o8OY9pXuE, DKfol4cvifn, C-AevfTo_Ma, DPHe1svk772 | `_template-reels/make_t.py`; dead `_v5mont/make.py` and `mont-jordan-aesthetic/make.py` | **—** | Orphans. Belong in the no-money-templates menu |

### 1b. Duplicates and overlaps (merge candidates)

| overlap | files | proposal |
|---|---|---|
| POV, one stranger | pov-walk-up recipe; pov-meta-glasses §5 "meeting a <religion>" (L141-170) | pov-meta-glasses §5 moves to the archive; pov-walk-up owns it |
| Helping one person | pov-kindness recipe; kindness-test (MD Motivator row); two-camera-kindness; human-story | one "kindness" router box in ROUTING §0: staged test → kindness-test; Tal helps and they talk → pov-kindness; two cameras → also two-camera-kindness |
| Talking to camera | voiceover-broll (CR); social-accords; talking-head; talking-to-camera-effects; cutout-host-story; nas-explainer | one density dial: held → talking-head; receipts / B-roll → voiceover-broll; script + his B-roll → nas-explainer; effects on cue → talking-to-camera-effects; cut-out → cutout-host-story. social-accords is now a duplicate of voiceover-broll's Montana box |
| AI narration | ai-story-reel; ai-explainer; podcast-clip §0c; narrated-stranger-story (cloned Tal) | already split by subject (ai-explainer L55). Add podcast-clip to the same row |
| Music-led travel montage | move-one, name-line-burst, aesthetic-beat-montage, country-template-reels, cinematic-trailer "Life in Java", years-in-seconds | fold all of them into the no-money-templates T-menu as named templates |
| Montana | social-accords (fast to camera), voiceover-broll (Ddg_B1-gXCf), kindness-test (Romeo x Montana), carousels (LESSONS L5482) | "Montana" is a person; route by FOOTAGE, never by name (§2) |
| Evidence files | voiceover-broll-breakdown, IMPLEMENTATION-AUDIT, ig-refs-2026-11-17, podcast-rulebook | not formats; move out of `formats/` or mark `EVIDENCE` in line 1 |
| Backup | `nas-explainer.md.bak-2026-12-05-nas` | Its removed parts are already in `archive/SUPERSEDED-2026-12-05.md` #N1-#N4. The .bak can go to the archive |

### 1c. Contradictions between files, and which one wins

Rules applied, from CLAUDE.md and SKILL.md:
- Tal's stated direction beats a measurement, and a measurement beats a guess.
- A newer measurement of HIS work beats an older one.
- The specific preset beats the bible.
- SKILL.md beats EDITING-DOCTRINE.
- A file's CURRENT RECIPE beats the body of the same file.

| # | conflict | files (date) | winner |
|---|---|---|---|
| C1 | House caption | ROUTING §3 gold caps y 0.68-0.76 (Sept); Jamaica V14 gold y 0.72; bible §1 white + one gold word; THE STANDARD white, y 0.66 (2026-09-24); per-format: POV karaoke yellow (12-05), `classic` (11-15), `tal` (11-13), rolefont / arno (12-05) | the format's CURRENT RECIPE; THE STANDARD only where a format is silent. **ROUTING §3 should be deleted or replaced with a pointer** |
| C2 | Yellow vs gold | LESSONS 286 L5181 POV yellow `[252,254,0]` (11-29); L5232 "his yellow is his gold #FACC27" (12-01, Ghost Editor); arno `#E0B056` (L5345, from his Arno frame) | scope: POV caption fill = `[252,254,0]`; brand accents, cards and key words = `#FACC27`; arno title block = `#E0B056`. No file says this |
| C3 | Delivery folder | CLAUDE.md §0b / SKILL L311 / finish.mjs → EDITED BY CLAUDE; DELIVERY.md L116-131 + LESSONS L4202 → that folder is gone; "approved, no folder named" → APPROVED FOR TRIALS (DELIVERY L129-131, 12-05); "for comments" → TO REVIEW (LESSONS 240, L4555) | DELIVERY.md (newer). finish.mjs needs a `--folder` |
| C4 | Where the final lives | SKILL STEP 4 "Videos Edited by AI/Finals/" vs CLAUDE.md 2026-10-12 "nothing kept local" | CLAUDE.md (Tal's words, newer) |
| C5 | Denoise | STEP 2 table DeepFilterNet `-a 10`; kindness-test L95; no-money-travel raw audio; vs THE STANDARD DPDFNet 12 dB (LESSONS 250 L4673, 11-23); 18 dB on loud streets (L5329) | DPDFNet |
| C6 | Music on street cuts | THE STANDARD "you don't need to add music" (09-24); LESSONS 153 L3664 "a silent cut gets music from his Drive without being asked" (10-12); L5344 "street-kindness cuts go out WITHOUT music unless Tal asks" (12-05); pov-walk-up recipe "soft bed 8-10 dB under" (12-05) | by format: POV walk-up gets a bed; street kindness gets none; a silent montage gets a Drive track |
| C7 | Title | bible white pill black caps y 0.08-0.13, held 35 s; ROUTING §2 pill top-LEFT 4-5 s; SKILL Barlow box sentence case (10-21); POV look C Arial caps `titleY` 260 hook-only (12-05); LESSONS 239 statement title, Montserrat (11-20) | the format recipe. ROUTING §2 is stale |
| C8 | NAS style | memory "No NAS-style edits" (11-14) vs ROUTING §0 NAS is one of five styles (12-05) | ROUTING §0 |
| C9 | Grade | Jamaica V14 / LOOK-AND-SOUND grade vs "no grade" (10-21) vs travel, narrated-stranger, ai-explainer `GRADE` | no grade, except where a format states an override |
| C10 | Shot floor | `min-shot.mjs` 1.2 s in SKILL QA vs erez, travel recreations (craft L18), Tal's VO (voiceover L944) | the format. The gate needs a per-format exemption |
| C11 | Country count (travel) | templates L173 "over 60"; voiceover L936 "nearly 50" (Tal 11-10); travel L468 / craft L26 "no count until he confirms"; LESSONS 242 L4598 "over 60 countries" (11-22, his own words) | LESSONS 242 (his words, newest), but confirm before printing |
| C12 | Crop vs letterbox (travel) | travel L234/L362 and grades L227 "never crop"; interaction L70 crop allowed; recipes L197 "Tal has not ruled" | open. Ask him |
| C13 | AI story narrator, moral, flags | ai-story-reel L36 George vs L1081 Brian; L328 no moral vs L409/L671; L9 bans `map:` vs ai-explainer L131 | CURRENT RECIPE: George 1.1, no moral, `geo:` not `map:` |
| C14 | Length cap | ROUTING §5.6 "under 60 s" vs pov-walk-up 55-80 s, kindness posted 120 s, Romeo x Montana ~150 s | the format |
| C15 | Plan before cutting | CLAUDE.md 0a-2 "no plan document" vs podcast-rulebook header: plan, design sheet and 10 music previews first | the rulebook, for podcasts only (Tal pasted it as THE rulebook) |
| C16 | One-word captions | memory `"captionWords": 1` (build-edit path) vs `phrase-captions.py` reads `capWords` / `karaokeWords`; no `captionWords` there | key depends on the path. Neither SKILL nor any recipe documents this |

---

## 2. PHRASE ROUTER

Pipeline column: the commands to run (§5 has the shared start and end). QA column: what must pass before the preview goes
to chat. **Bold "GAP"** = no single route today.

| Tal says | format file | reference IDs | pipeline | QA |
|---|---|---|---|---|
| "Nas Daily style" + a script + his own footage (Israel) | `nas-explainer.md` CURRENT RECIPE | tal-nvidia-israel-2026-12-05 (target), sa-birhan-all-jews-white-2026-12-05, sa-nissim-ig-DfXceQEiWTw-2026-12-05, sa-fabian-avi-ig-DeDBrNIosDd-2026-12-05 | transcribe → `align-cache.py` → edit.json (`nocap`) → `build-edit.mjs` → `phrase-captions.py` (`captionStyle` nvidia) → `make-transition-fx.py` → `stamp-logo.py` + `make-outro.mjs` | selfreview, caption-sync, min-shot; a flag on every country (L5363); no white caption on a white card (L5364); bite out-point vs the next speaker's first word |
| "Nas Daily style" + travel footage of a stranger | `narrated-stranger-story.md` (P) | yt-XNfhCDX_aQE | voice take E, `vo_build4.py` (A: only) | min-shot exempt? not stated. **Partial GAP**: "Nas" lands in two files; the deciding signal (Israel script vs travel stranger) is not written anywhere |
| "Nas Daily style", no footage of his | `ai-explainer.md` | DgGWaDZRkwD (FOUNDED) + Deploy refs | ai-story-kit (see AI explainer row) | as AI story |
| "emotional kindness video" | **GAP.** Candidates: `pov-kindness` (CR), `kindness-test`, `two-camera-kindness`, `emotional-montage`, `giving-things` (orphan), `human-story` | depends | — | — |
| ↳ proposed classifier, from the footage | Tal helps one person and they talk → pov-kindness; a stranger is TESTED → kindness-test (The World Sucks row); Tal helps, they tell their story → kindness-test MD row + pov-kindness recipe; many people given things → pov-meta-glasses / giving-things; no speech, music-led → emotional-montage; two cameras on any of these → add two-camera-kindness | Romeo x Montana V1-V4, CcyT0e_lYrb, C7mDUt5tsRC, homeless-day-tal-edit | build-edit (+ vidstab per beat) → `phrase-captions.py` (`classic` or arno) → logo + outro | selfreview, caption-sync, check-beats; listener single ≤1.5 s (L5371); speaker on screen for their line (L5351); no music unless asked (L5344) |
| "POV walk-up", "POV: meeting a…", "the Nissim one" | `pov-walk-up.md` §0 + CURRENT RECIPE | DewAic1INGP, Df8FR3ro9e5, DeXlBu5R0Tu | `povlib.py` (`Pov(slug).B(...)`) → `_pov_who.py` sheet → `_povbuild.sh <slug>` (approach + hook, captions, logo, outro) | `capcheck.py`, `edgescan.py` (both in icloud-pov/), selfreview, min-shot, `caption-offset.py` vs the final audio |
| "like Montana" | **GAP** (a person, not a format). By footage: talking to camera with receipts → `voiceover-broll` (Ddg_B1-gXCf); Montana on the street helping someone → `pov-kindness` / kindness-test Romeo x Montana (DOkA3FmgMQH, DRANNlKEclc); a carousel → `accords-story-carousel` + LESSONS L5482; a fast talking head → `social-accords` (MONTANA TUCKER V3) | as named | — | — |
| "AI story", "a cool story", "like Yossi Uzan", "like the Waze one" | `ai-story-reel.md` CURRENT RECIPE | `ai-story-yossi-uzan/v1/story.py` (template, L5244), Flight 1073, Thaha & Sarah, Comma Effect (Dd4DErXug8O) | `ai-story-kit/new.sh <proj> v1` → write story.py (hook from `toolbox/tal-scriptwriting` §2) → `build1.sh <dir> draft` → `queue.sh` / `renderq2.sh` | `blackcheck.sh`, `glitchcheck.py`, `framescan.py`, `cutscan.py`, `audioscan.py`, read-back of the finished audio vs the script (L5305, L5480), `repeats2`, `verify_story` |
| "AI explainer", "explain how X works" | `ai-explainer.md` CURRENT RECIPE | DgGWaDZRkwD (FOUNDED), DgaoGGrx6Z1 (Deploy), De9Mk8GphXi | same kit; `CAPLOOK` rolefont, `PACE` (45, 60), `GRADE`, `MUSIC_CUES` | as AI story + the `PACE` line must print OK |
| "travel", "Side Quester", "no money", a country folder | `no-money-travel.md` → `no-money-craft.md` → sub-file (`-interaction` first for real moments, `-voiceover`, `-templates`, `-episodes`) | `reel_brief.py <shortcode>`; quality bars Dd10WEzuHqY, DIEfg1DzwXS | `reel_brief.py` → `footage_search.py` → frameio-discover / fetch-hq → build; **heavy jobs via `_queue/A3.txt`** (RENDER-RULES.md) | selfreview, min-shot (except recreations), the reference's own song in the preview only |
| "talking to camera with b-roll", "here's my voice, do the B-roll" | `voiceover-broll.md` CURRENT RECIPE | Ddg_B1-gXCf; his "hiding that I was Jewish" film; Julius | `transcribe-local.mjs --words` → tag the phrases → `npm run search` / `toolbox/find-broll` → `build-edit.mjs` (`push.audio`) → `phrase-captions.py` (`captionStyle` nas, `captionKeys` [], capY 0.61) | selfreview, caption-sync, min-shot; check IMPLEMENTATION-AUDIT before promising receipt cards or ducking |
| "podcast clip" | **GAP** (orphan pair). Should be `podcast-rulebook.md` (wins) + `podcast-clip.md` | R1 @morechrisgriffin; DfLPQ-9kXWe, DfIkFJ-oR6S, DezNk6biQ5d | `ai-story-kit/podcast.py` → `queue.sh`. The rulebook requires a plan, a design sheet and 10 music previews BEFORE production | blackcheck, selfreview, caption-sync |
| "carousel" | **GAP**: `accords-story-carousel.md` is an orphan. CLAUDE.md §5c sends "carousel" to generic `toolbox/carousel-creator` | DeeX_p9jYwY (Frank Meeink, his model), DgF3XR-DXdu | `make-accords-carousel.py <spec.json>` → `carousel-sheet.py` | LESSONS 244-248 (L4611-4635): real photos credited, full-sentence headlines, no counter, files named 1,2,3 |
| "make a trial reel" | **GAP**: only a trigger word in SKILL's description. A trial reel is a DESTINATION, not a format | — | route the footage as usual → preview → approval → `frameio-deliver.mjs ... --folder "SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS" --allow-any-folder`. Scheduling: max 3 IG trials a day on SA, Instagram-only, never Facebook (LESSONS 290 L5223) | brand check with `getBrandSettings` before any booking (L5221) |
| "like erez", "fast cuts fast zooms" | `erez-fast-cut.md` | DdynV0UMrtr; instagram-harvest/erez.v1 | read his reel at 30 fps → edit.json manual beats with `z` ramps of exactly 4 frames → `build-edit.mjs` | frame count = duration × 30, mpdecimate (no frozen frames), selfreview; **min-shot will fail by design** |
| "Ghost Editor gold captions", "the editorial captions" | **GAP**: no format and no SKILL tool row. Only REPOS.md L1371-1394 | `A:/tools/repos/_tests/ge-pov` preview | Ghost Editor at `A:\tools\repos\ghost-editor` with `skills/toolbox/patches/ghost-editor.patch`, `"brand": {"capColor": "#FACC27"}` in reel.json; `finals.py preview ... --style editorial` | his gold `#FACC27`, never a new yellow (L5234); a test uses the whole encounter (L5238) |
| "one-word captions" | no format row; memory + LESSONS 88 (L2380) | — | build-edit path: `"captionWords": 1` (needs aligned clips). phrase-captions path: `"capWords": 1` / `"karaokeWords"`. vo_build4: `cap_words: 1` | compare the caption cue count with the word count (L4601); `capcheck.py` (words silently dropped: LESSONS 238 L4510) |
| "MD Motivator" | **GAP (two meanings).** ROUTING §1 → `kindness-test.md` (help one person, ~2.1 s/shot, 27/min, CcyT0e_lYrb). But LESSONS L5364-5368 "MD Motivator V1-V5" is an AI explainer ABOUT him (FOUNDED standard) | CcyT0e_lYrb / DgGWaDZRkwD | decide by footage: his own street footage → kindness-test; no footage → ai-explainer | — |
| "The World Sucks" | `kindness-test.md` | "His words in the end", C7mDUt5tsRC, CcyT0e_lYrb, "A little expensive for a chocolate" | Frame.io → transcribe → build-edit (4 beats: setup, test, decision, payoff) → captions | selfreview, check-beats; deliver at -14 LUFS, not his -6 to -9 (L182-185) |
| "Shabbat Shalom / Salam montage", "what makes you happy" | `pov-meta-glasses.md` CURRENT RECIPE + COMPILATION-ORDER.md | Love is the answer, Side of Israel | build-edit → `phrase-captions.py` (yellow caps) | COMPILATION-ORDER rules 1-6; never two similar people back to back |
| "two people / debate / livestream" | `split-debate.md` (read the L22-25 override first) | Dfzp3JcqWK3, Dghqs0VKheP | `myron-shabbat-reel/build2.py` | crop the stream's chat out, never paint it out (L5273) |
| "like Sheri / Women Changing the World" | `cutout-host-story.md` | DfMrqjyALy_, DSudOsyjbSi | `hyperframes remove-background`, `cutout-sach/build.py` | **study only until he sends the footage** (LESSONS 286 L5166) |

---

## 3. TOOL ROUTING — dead paths

Every row of SKILL.md's "sub-problem → open" table was tested with `ls`. **All 34 `toolbox/` paths in that table exist**
(cut-video, cut-silences, cut-mistakes, 04-captions..., embedded-captions, remotion-captions, caption-qc,
multilingual-dialogue-qc, 02-multicam..., 06-story-structure, director, video-storytelling, 03-audio-post, find-broll,
clipify, add-zooms, ffmpeg-skill, 07-cinematic-reference, 08-creator-formats, tal-reference-library, 01-longform-to-short,
youtube-clipper, vertical-video-editing, 05-motion-graphics, motion-doctrine, style-library, tal-scriptwriting,
instagram-agent/README.md, video-prompting, seedance2-prompting, ai-ad-prompt-guide, video-edit-skill,
ai-video-editor-cooked, hypit, herk-edit-kit/style-library/registry.json). So do `system/vendor/Autocrop-vertical`,
`ai-story-kit/fx/*.py`, `musicshape.py`, `system/src/effects`, `skills/lemo-opuscar`, `skills/brag-slim`, `skills/ig-caption`
and the OpenArt PROMPT-ANATOMY.md. All 52 `system/scripts/*` names SKILL.md and CLAUDE.md use exist except `blackcheck.sh`
(it is in `ai-story-kit/`).

**Dead or wrong paths elsewhere in SKILL.md:**

| where | path as written | reality |
|---|---|---|
| STEP 0 Q2 (L377) | `golden-references/INDEX.md` | **does not exist anywhere** |
| STEP 1 (L410) | `references/loading-policy.md` | **does not exist** |
| STEP 1 table (L400-405) | `skills/04-captions-and-typography`, `skills/03-audio-post`, `skills/06-story-structure`, `skills/08-creator-formats`, `skills/05-motion-graphics`, `skills/01-longform-to-short` | all are under `skills/toolbox/` |
| STEP 2 (L425) | `bin/deep-filter.exe` | at `system/bin/deep-filter.exe`, and no longer the default (DPDFNet) |
| STEP 2, 3 (L431-445) | `tools/verify-captions.py`, `tools/qa-check.py` | `system/tools/...` (they exist) |
| STEP 4 (L519, L537) | `Videos Edited by AI/Finals/` | **does not exist**; forbidden by the nothing-kept-local rule |
| DELIVERY (L676) | `auto-deliver.mjs <slug>` | exists, but uploads every finished render on its own to the dead EDITED BY CLAUDE folder |
| STEP -1 (L311) | `finish.mjs` → "Edited by Claude" | the folder is gone (DELIVERY L116); finish.mjs has no `--folder` |
| L200 | "49 format presets" | 50 `.md` files in `formats/` (47 formats + IMPLEMENTATION-AUDIT + 2 evidence files) |
| CLAUDE.md §5c | routes "carousel" to `carousel-creator`, "edit this" to `ai-editor` | both exist, but SKILL.md now owns "edit this", and the Social Accords carousel is `accords-story-carousel.md` |

**Dead paths inside format files** (from the agents' `ls` checks):
- `system/projects/_refs/tal/` (pov-meta-glasses L32)
- `skills/08-creator-formats/montana-social-accords-recipe.md` (social-accords L56)
- `MOTION-PROMPT.md` at the root (startup-tech L25; it is at `skills/tal-video-editor/reference/MOTION-PROMPT.md`)
- shared `make-edit.py`, `capcheck.py`, `edgescan.py` (pov-walk-up; per-project only)
- `_v5mont/make.py` (country-template-reels), `mont-jordan-aesthetic/make.py` and `refsong.sh` (aesthetic-beat-montage)
- in ai-story-reel and ai-explainer: `ai-story-thaha-sarah/v2`, `ai-story-kit/captions.css`, `caption-compare.jpg`,
  `ai-story-fx-test/index.html`, `build.py` in `daryl-davis/v11`, `v13`, `retik-quigley/v2`, `zaal-boger/v2`, and in the
  kit root `fix_words.py`, `_route/make_route.py`, `geomap.py` (geomap is at `system/tools/geomap.py`; the others are
  per-story copies only)
- `skills/01-longform-to-short/` (longform-to-shorts; it is under `toolbox/`)
- `vo_build4.py`, `vo-style-notes.md`, `VOICE-PICK.md` (no-money-voiceover, narrated-stranger-story): not in the repo; on
  `A:/CLAUDE WORK/reels/shorts/work/`, which is off-repo and missing whenever drive A: is unplugged (LESSONS L5383)

**Tools used in practice that SKILL.md never names:** `povlib.py`, `_povbuild.sh`, `_pov_who.py`,
`icloud-pov/capcheck.py`, `edgescan.py`, the ai-story-kit QA set (`blackcheck.sh`, `glitchcheck.py`, `framescan.py`,
`cutscan.py`, `audioscan.py`, `renderq2.sh`, `render-watchdog.sh`), `tools/caption-offset.py`, `tools/fix-words.py`,
`scripts/match-apple-sdr.py`, `scripts/tidy_beats.py`, `toolbox/patches/ghost-editor.patch`, and the render queue
(`A:/CLAUDE WORK/reels/shorts/work/_queue/A3.txt`, RENDER-RULES.md).

---

## 4. LESSONS — making them reach the edit

**Diagnosis.** LESSONS.md is a chronological log. Its useful rules are mixed with one-off incidents, and some of those
rules were later reversed (e.g. 237 "yellow capCaps" was replaced the same day by 238 "karaoke"). No edit can read 5,483
lines, and nothing tells it which 20 matter for the format at hand. SKILL.md says "read before a rebuild", which in
practice means never.

**Proposal.**
1. **One digest per format**, at the top of each format file directly under its CURRENT RECIPE, titled `TOP LESSONS`, at
   most 15 one-line rules, each ending with its LESSONS line number. The recipe says *what to build*; the digest says *what
   has gone wrong building it*.
2. **One shared digest** (`LESSONS-CORE.md`, ≤25 lines) for rules that hold in every format: section 2 rules 1-10 (L34-46),
   caption hold (62, L1625), never an empty screen (249, L4639), study a reference before building in its style (250,
   L4656), B-roll on the word (252, L4712), a picture appears once (261, L4814), source clips carry their own edits (266,
   L4880), re-send a fixed video (284, L5153), a clip number means the whole run (285, L5162).
3. **Fix the index**: give the 34 untitled headings (193-273) a title; renumber the duplicates, or cite by line/date
   (no-money-craft L617 already says "cite the date"); move L5415-5464 under their own heading.
4. **Append rule**: when a correction lands, add it to LESSONS (as now) AND, if it changes a format, add or replace one
   line in that format's TOP LESSONS. SKILL STEP 5 already says lessons go to the format file; this makes it mechanical.
5. Mark superseded lessons in place (`SUPERSEDED BY Lnnnn`) so a reader never applies 237 after 238.

### Draft digests (rules quoted or tightly paraphrased from LESSONS.md; line numbers are LESSONS.md's)

**pov-walk-up — TOP LESSONS**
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

**kindness-test — TOP LESSONS** (also for pov-kindness and the Romeo x Montana cuts)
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

**nas-explainer — TOP LESSONS**
1. Transcribe the take the moment it lands and compare it with the script before gathering B-roll. — L5186
2. A country named on screen gets its flag; a key name gets the big gold word. — L5363
3. With a country list said back to back, put 0.25-0.3 s breaths before the names so each flag gets a beat. — L4602
4. No Palestinian flag graphic, even when the words name Palestinians; the words and real footage stay. — L5227
5. Every B-roll shot illustrates the exact word under it; a place gets a map with its name, or real footage of it. — L4722-4723
6. A line about GOING somewhere shows the place, not a portrait of the speaker. — L4983-4986
7. Never a white caption over a white card; the card carries the words. — L5364
8. Check every bite's out-point against the NEXT speaker's first word in the word timings. — L5364
9. Ask of every beat "is this more surprising than my hook?" If yes, it goes in the hook. — L5365
10. Speech is cleaned with DPDFNet at 12 dB by default; never above 18. — L4673-4676
11. SFX stay 5-9 dB under the voice. — L5230
12. His yellow is his gold #FACC27; never invent a shade. — L5234
13. After a one-word caption build, compare the cue count with the word count. — L4601

**ai-story-reel — TOP LESSONS** (also for ai-explainer)
1. "Like Yossi Uzan" = `ai-story-yossi-uzan/v1/story.py`: format B, LOOK deploy, George at 1.1, real voices carry the decision and the ending; no collage, no `title:` / `arrow:` / `map:`. — L5244-5248
2. A bite is the speaker ON CAMERA in sync; phone audio over B-roll is not a bite. — L5262
3. Write the hook with `tal-scriptwriting` §2: a named hook shape, a real number, a concrete contrast; check both numbers against two sources. — L5284, L4843-4848
4. A hook that says "this man" shows that man on the word. — L5333
5. Every second carries a picture; `blackcheck.sh` on every render; no card darker than luma 70. — L4645-4650
6. A picture appears ONCE (the exceptions are listed); a bite cut must land in silence (RMS every 20 ms). — L4817-4825
7. A number is on screen once. Do not crop a source to hide its overlays if the crop cuts the face. — L4834-4838
8. Missing pictures: realistic Nano Banana stills, hands and backs only; no collage; check every frame of an animated shot. — L4858-4866, L4852-4854
9. Source clips carry their own edits: measure their cuts first; start ≥2 frames after one and end ≥2 before the next. — L4881-4890
10. Changed a line in L? Delete that segment's `vo/<seg>.wav` and `vo/el_<seg>.mp3`, then read the finished audio back against the script. — L5303-5306
11. Changed SEQ? Do not use the touch trick; rebuild voice.wav and read `_readback.txt`. — L5476-5480
12. A spoken number gets a graphic that acts it out; a place named gets map + flag on the word. — L5288, L5293
13. Final encode `loudnorm=I=-14:TP=-1.5:LRA=11`, `-ar 48000`; `NO_GLOW = True`. — L5366
14. When he says "glitches" without a time, ask for one second in one video; jump cuts and moving captions were his "glitches". — L5451, L5454-5461
15. Check the drives (`Get-PSDrive`) before blaming a render hang; render with TEMP on C:. — L5383-5387

**voiceover-broll — TOP LESSONS**
1. Gather B-roll from the words actually spoken, not from a pasted script. — L5186
2. Say it, see it: each named thing (money, a plan, a camera) is on screen; copy a reference's device, never its shot type. — L5120-5122
3. Every B-roll shot illustrates the word under it; a place gets a map or real footage. — L4722-4723
4. A line about going somewhere shows the arrival and life there, not the speaker's photo. — L4983-4986
5. A photo of the speaker while he speaks goes in SMALL (`inset`), never full screen. — L4725
6. A country named gets its flag; a key name gets the big gold word. — L5363
7. "I moved to Israel because..." pattern: the hook is the decision, then credentials with a flag on each country; his own live lines beat VO lines. — L4598-4599
8. Never add a country he did not say. — L4600
9. Check every bite's out-point against the next speaker's first word. — L5364
10. A picture appears once; a bite cut lands in silence. — L4817-4825
11. In a cut-out or host style, background pictures say the story's point, never the institution's building; kindness pictures pop in FRONT. — L5206-5209
12. No mid-sentence zoom jumps: one framing per scene, a 12 ms fade on every voice join. — L5210-5211
13. SFX 5-9 dB under the voice. — L5230

---

## 5. DRAFT — proposed SKILL.md section (NOT inserted)

```markdown
## AUTOPILOT — from a phone message to a delivered video

Tal sends footage (Frame.io link, iCloud clip numbers, a drive folder) and one line. Do every step without asking,
except where a step says ASK.

0. **Start of session.** Read `system/studio/queue.json` and do any `waiting` request first. Check free disk
   (`(Get-PSDrive C).Free`, stop under ~2 GB) and that drive A: is mounted (`Get-PSDrive`).
1. **Get the footage, read-only.** Frame.io: `node system/scripts/frameio-discover.mjs "<folder>" --fetch` then
   `node system/scripts/frameio-transcribe.mjs --words`. A named clip = every clip from the same hour (LESSONS L5162).
   Local clips: `python system/tools/align-cache.py <ids>`. Never copy sources into the project.
2. **Classify from the FOOTAGE, then the words.** Print one line: `FORMAT: <file> — confidence HIGH|MEDIUM|LOW`.
   - script + his to-camera + his B-roll (Israel) → `nas-explainer`
   - him to camera with lots of B-roll / "my voice, you do the B-roll" → `voiceover-broll`
   - Meta-glasses, ONE stranger → `pov-walk-up`; many strangers → `pov-meta-glasses` (+ COMPILATION-ORDER.md)
   - helping one person → `pov-kindness`; a stranger tested → `kindness-test`; two cameras → also `two-camera-kindness`
   - no footage of his: a person's story → `ai-story-reel`; how a thing works → `ai-explainer`
   - someone else's podcast → `podcast-rulebook` + `podcast-clip`; two people side by side → `split-debate`
   - any travel / Side Quester (never Israel) → `no-money-travel` → `no-money-craft` → its sub-file
   - a person's name ("like Montana", "MD Motivator") is NOT a format: decide by the footage above.
   ASK only when two candidates differ by more than 2x in cut rate and the footage fits both.
3. **Load exactly:** the format's CURRENT RECIPE + its TOP LESSONS + `LESSONS-CORE.md` + the reference folders the recipe
   names (`assets/references/<id>/NOTES.md`). Nothing else unless a step needs it. For a reference Tal just sent: copy,
   measure, write it into formats/, catalogue it (CLAUDE.md §0b), then build.
4. **Choose before cutting.** Read every transcript, contact-sheet every clip every ~10 s (LESSONS L5338), pick the
   hook (the most surprising picture, L5365), and check every line has its reply and every promise its payoff.
5. **Build (one render at a time; if builder agents are running, heavy jobs go through
   `A:/CLAUDE WORK/reels/shorts/work/_queue/A3.txt` per RENDER-RULES.md).**
   - POV: `system/projects/povlib.py` spec → `python system/projects/_pov_who.py <slug> sheet.jpg` (look at it) →
     `bash system/projects/_povbuild.sh <slug>`
   - NAS / VO / kindness / split: `node system/scripts/build-edit.mjs <slug>` (full size, never `--preview` before
     captions) → `python system/scripts/phrase-captions.py <slug> preview` →
     `python system/scripts/stamp-logo.py <in> <out> --width 170 --y 190` (outro appended, 1 s)
   - AI story / explainer: `bash system/projects/ai-story-kit/new.sh <proj> v1` → story.py →
     `bash system/projects/ai-story-kit/build1.sh <proj> draft`, or `renderq2.sh` for already-built stories
   - podcast: `system/projects/ai-story-kit/podcast.py`, after the rulebook's plan and music previews
6. **QA gate — non-zero exit = do not send.**
   - `node system/scripts/selfreview.mjs <edit.json> <render.mp4>`
   - `python system/scripts/caption-sync.py <render> <slug>`
   - `node system/scripts/min-shot.mjs <render>` (skip for erez-fast-cut, travel recreations, Tal's own-VO format)
   - street/POV: `python system/projects/icloud-pov/capcheck.py <slug>`
   - AI: `ai-story-kit/blackcheck.sh`, `glitchcheck.py`, `framescan.py`, `cutscan.py`, `audioscan.py`, and the
     finished-audio read-back against the script
   - Then LOOK: stills of the opening, every in-point, the last 3 s; captions visible where people speak; no caption on
     a face or on a white card; translated captions = "timing verified, wording unverified".
7. **Preview in chat.** A tiny copy (360x640, crf 32). One line: `<Title> | <format> | <m:ss> | Review V<n>`. Then the
   video. Nothing else, except a must-know caveat after it.
8. **Revise on his notes.** Append each correction to LESSONS.md AND one line to the format's TOP LESSONS in the same
   turn. Re-send any fixed video and say it replaces the earlier one (L5153).
9. **On "approved".** Fetch HQ only for the spans used (`node system/scripts/fetch-hq.mjs <slug>`), render full
   quality, re-run step 6, then
   `node system/scripts/frameio-deliver.mjs <final.mp4> --name "<Title>.mp4" --folder "<folder he named>" --allow-any-folder`.
   With no folder named, use `SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS`; for timeline comments, use `.../TO REVIEW`.
   Never `auto-deliver.mjs`, never a review render, and never EDITED BY CLAUDE (it no longer exists).
10. **After the upload verifies:** delete the local full-quality file and old review copies; keep only text (edit.json,
    NOTES.md). Record `review_rounds` and `corrections_to_approval` with `node system/scripts/video-manifest.mjs`.
    Nothing is posted or scheduled without his explicit yes; a trial booking is Instagram-only (LESSONS L5223).
```

(56 lines inside the block.)

**What the draft depends on that does not exist yet:** `LESSONS-CORE.md` and the per-format TOP LESSONS (§4 has the text
for five); a `--folder` flag on `finish.mjs`, which would let step 9 keep the QA-gated path; and moving `capcheck.py`,
`edgescan.py` and `blackcheck.sh` into `system/scripts/` so step 6 does not depend on project folders.
