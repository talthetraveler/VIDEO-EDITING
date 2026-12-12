# FORMAT — AI EXPLAINER (a voiced explainer of a deal, a mechanism or a piece of history, built from real proof + designed graphics)

> **ONE STYLE NOW (Tal 2026-12-12: "I shouldn't have like 20 styles").** Every AI explainer and AI story is built in
> `sa-story-style.md`, THE SOCIAL ACCORDS STORY STYLE. The looks and references in this file are its evidence: read them
> for the measurements, never pick one as the look. A new reference is folded into `sa-story-style.md` as one line.


## TOP LESSONS (read before building; from LESSONS.md, 2026-12-09)

Also read `../LESSONS-CORE.md`. Line numbers are LESSONS.md's. Add one line here whenever a correction changes this format.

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
16. A news explainer about an attack: never name or show the attacker; an eyewitness bite that answers hate with kindness goes where the story turns (TMJ4 Elliot, `assets/references/ig-Dg1BZDEB6FF`). — 2026-12-12 Milwaukee



## PRODUCTION WORKFLOW (2026-12-09)

Built in `system/projects/ai-story-kit` (story.py -> engine.py -> musicshape.py -> renderd.sh queue). Script method and fact
ledger: `../SCRIPT-TO-SCREEN.md`.

- **Inputs:** a topic (a deal, a mechanism, a piece of history), no footage of his; the real proof (articles, the company's
  footage, the subject's own interview).
- **Footage selection:** no INDEX.md of his. When the subject's own interview is indexed (`tools/footage-index.py`), take bites
  from `shot_kind` "talking" clips and `[stat]` / `[date]` moments; measure a source clip's own cuts first and stay ≥ 2
  frames inside them (TOP LESSON 9). A bite = the speaker on camera in sync (TOP LESSON 2).
- **Script / VO:** the kit narrator (ElevenLabs via `voice.py`, take-E-style settings), 165-200 wpm, no pause over 0.9 s
  (recipe 1); the subject's own voice carries the strongest lines. **Not TAL VOICE** unless Tal asks for his own voice on a
  specific video (then `tools/tal-voice.py` with consent). Hook: tal-scriptwriting §2, both numbers checked against two
  sources (TOP LESSON 3). Never a moral; an ironic callback last (recipe 3).
- **Inserts:** search the library first. ai-story-kit `num:` / `card:` / `wcard:` / `count:` / `check:` / `hbox:` /
  `punch:` / `flag:CODE@WORD` / `geo:`, the `fx/` generators (clipping, socialcard, retroscreen, maphop), `/lemo-opuscar` for
  drawn diagrams. ONE look (A-F) and ONE accent colour per video (recipe 5).
- **Captions:** `CAPLOOK = "obsession"` (look E), `LOOK = "deploy"` (A/B) or `"arno"` mid-frame (y 1180); captions OFF over
  every `fx/` clip and white card (recipe 6).
- **Music / SFX:** `MUSIC_CUES` / `MUSIC_AUTO` -> `musicshape.py`: a drop before the turn, a sub-drop under each number
  card; bed ≥ 10 dB under the voice in the speech band (recipe 8). Cleared licence only. Final `loudnorm=I=-14:TP=-1.5`
  (TOP LESSON 13).
- **Pace:** 45-70 s. Footage-led reels cut every 0.7-1.3 s (Deploy 58/min, FOUNDED 87/min); designed-world reels hard-cut
  9-18/min but change something every 0.5-1 s (section 0.5); kit `PACE = (45, 60)`.
- **QA extras:** `blackcheck.sh`, `glitchcheck.py`, `framescan.py`, `cutscan.py`, `inpoints.py`, `audioscan.py`; the finished
  voice transcribed and read back against `L` (TOP LESSONS 10-11); a still of every map (the shape is the place named).
- **Done =** every second carries a picture, every number its card on its word, read-back clean, 1 s gold outro, logo.
- **KEY DIFFERENCES:** vs `ai-story-reel` - this explains a THING (question -> mechanism -> proof -> twist) with designed
  graphics and `map:` allowed; the AI story is a PERSON's turn ("Until one day") carried and ended by the real people, with
  no `title:` / `arrow:` / `map:` flags. vs `nas-explainer` - no Tal on camera, an AI narrator, a designed picture system.

## CURRENT RECIPE (2026-12-05) — AI explainer. Read this first; the measurements and the build notes are below it.

**Input:** a topic, no footage of his (ROUTING.md section 0). It explains a THING (a deal, a mechanism, a piece of
history); a PERSON's kindness story with a turn is `ai-story-reel.md`. Built in `system/projects/ai-story-kit`
(story.py -> `engine.py` -> `musicshape.py` -> render), the same engine as the AI story.

1. **45-70 s**, one narrator (ElevenLabs, VO take E settings), 165-200 wpm, no pause over 0.9 s. If the subject has a
   real interview clip, **his own voice carries the strongest lines**; the narrator only bridges.
2. **Hook = a number or an alarm + the open question**, from `toolbox/tal-scriptwriting/SKILL.md` section 2 (a named hook
   shape, a real number, a concrete contrast; both numbers checked against two sources; LESSONS 2026-12-04 Buffett).
   **The most surprising picture goes in the hook** (LESSONS 2026-12-05).
3. **Skeleton:** hook -> question -> backstory in one-second beats -> THE MECHANISM in one concrete picture or analogy ->
   proof (dated clippings, the real article, the subject's own words) -> the turn -> an ironic callback last line.
   **Never a moral.**
4. **Every noun a picture, every number its own card, ON its word** (check each big number's `#kbN` time against the
   word; a merged Groq token pushed one a word late on Buffett V2 - `fix_words.py`). Real footage first, designed
   graphics second, AI only for period or analogy pictures. **Every place named = a map + its flag on the word**; check
   the map shape is the named place on a still. No Palestinian flag; no stock pictures of anonymous aid children.
5. **Pick ONE look per video (section 1: A-F) and one accent colour** (SA gold #FACC27; a story may set its own `GOLD`).
6. **Captions:** `CAPLOOK = "obsession"` (Inter 700, y 0.50, starred words 1.35x, optional `CAPBLUR`) for look E;
   `LOOK = "deploy"` for A/B; or Tal's own title block `CAPLOOK = "arno"` (white serif caps over a gold Anton word),
   which goes **mid-frame (y 1180) on every shot, top only on a hook pop-in shot** (`captop`). Captions OFF over every
   `fx/` clip and over any white card (LESSONS 2026-12-05: a white caption on a white card is invisible).
7. **Devices already built - reuse, don't rebuild:** `wcard:red|white[+grain]:TEXT` word cards with `*highlighter*`,
   `count:cap|...` counters in the caption slot, `num:` / `card:`; the `fx/` generators (`clipping.py` clipping + ledger,
   `socialcard.py` comments/profile, `retroscreen.py` 90s editor/browser + `crt`, `maphop.py` pin-to-pin plane); the
   cut-out pop-in (`_pop/make_pop.sh`); `/lemo-opuscar` for map/counter/diagram inserts rendered as clips. Audit build
   (section 4b "Built (audit)"): `flag:CODE@WORD`, `"strip"` shots, `punch:WORD`, `wflash`, `leak`, `hbox:`, `wcard:+type`,
   `CAPLOOK = "twofont"`, `CAPBOX`, `CUTTICK`, `SNAPCUTS`, `PACE = (45, 60)`.
8. **Sound has a shape:** `MUSIC_CUES` / `MUSIC_AUTO` in story.py -> `musicshape.py` (a gap or drop before the turn, a
   cut + `return` +3 dB, a sub-drop under each card/number, a boom on the name reveal, a ding on a count). Keep the bed
   >= 10 dB under the voice in the speech band (the script prints the margin).
9. **Voice cache:** after ANY change to a line in `L`, delete `vo/<seg>.wav` and `vo/el_<seg>.mp3` for every changed
   segment; then transcribe the FINISHED file and read it against `L` (LESSONS 2026-12-04, Flight 1073 V5). Check each
   interview bite's out-point against the next speaker's first word (LESSONS 2026-12-05).
10. **End:** the payoff line, then the 1-second gold SA outro. Logo top right.

Gaps still to build: section 4 + 4b BUILD ORDER below, and `IMPLEMENTATION-AUDIT.md` for what the code really does.

---

> **Source, 2026-12-05.** Tal sent reels as references for "AI explainer videos with voice" he wants us to make at this level.
> Six measured here (frames, words, stems), each with a full `NOTES.md` in `assets/references/ig-<shortcode>-2026-12-05/`:
> @deploytlv x3 (`DgaoGGrx6Z1`, `Dfo4Qn5Ce2t`, `DfFHYOJtB9y`), @founded `DfFZ1E8ufOG`, @saasflash `Dez7Jh-smFp`, @hex_creatives
> `DdDvS3ZC1gg`. Two more (USVC `DgS9LxSiwSI`, Obsession `DghtN6QtY6d`) and five others are measured by parallel agents and get
> merged into this file by the main session.
>
> **Why a new file and not `ai-story-reel.md`:** that file is a PERSON's story with an emotional turn (kindness, a life, "until one
> day"), told mostly over found pictures. These six explain a THING: why Nvidia buys chips in Israel, how a 10-month startup sold
> for $100M+, why the internet's PHP is broken, how the Fed was born. The skeleton is question -> mechanism -> proof -> twist, the
> picture is a designed system (number cards, clippings, diagrams, collage), and the sound is structured (drops, drop-outs).
> DeployTLV was studied before for the story look: `ai-story-reel.md` section 0c and `LOOK = "deploy"` in `ai-story-kit/engine.py`.
> This file adds what is NEW in their explainer reels and the other three accounts. Where the two disagree on an explainer, this one wins.

## 0. THE RECIPE (combined, measured)

1. **Length 45-70 s, narrator 165-197 wpm with no pause over 0.9 s** (four of six never pause over 0.35 s). One even male narrator,
   very likely AI (ours: ElevenLabs, VO take E settings). If the subject has a real interview clip, **his own voice carries the
   strongest lines** (Palmer Luckey = 55% of DfFHYOJtB9y; Jensen Huang's two bites in DgaoGGrx6Z1), the narrator only bridges.
2. **Hook in the first sentence = a number or an alarm + the open question.** "Israel's getting more than 200,000 NVIDIA AI chips.
   So why Israel?" / "Two Israeli engineers ... Ten months later, Nebius paid over a hundred million dollars" / "The whole internet
   is at risk right now" / "In 1910, six men representing a quarter of the world's wealth disappeared." A question card or line
   ("So why Israel?", "So what the f**k is happening?") lands at 4-17 s.
3. **Skeleton:** hook number -> open question -> backstory in one-second picture beats -> THE MECHANISM, explained with ONE
   concrete picture or analogy (a chip that earns nothing while it loads; a cook who serves on dirty plates) -> proof (dated
   clippings, the real article, the subject's own words) -> the turn ("But the screen stops him", "So Nebius didn't wait") ->
   an ironic/callback last line ("Not bad for one bid", "...the very bankers it was supposed to keep in check"). **Never a moral.**
   CTA, if any, is spoken once ("Follow Deploy for...") or only in the description.
4. **Every noun gets its own picture, every number gets its own card.** Real footage first (press photos, the company's own B-roll,
   drone shots, article pages); designed graphics for what has no footage (diagrams, maps, counters); AI only for period or
   analogy pictures (Hex's 1910 newspaper, saasflash's kitchen).
5. **Pace by type:** footage-led reels cut every 0.7-1.3 s (Deploy 58/min, FOUNDED 87/min); designed-world reels hard-cut rarely
   (9-18/min) but change something on screen every 0.5-1 s (camera drift, a new element, a word).
6. **Captions are the design.** Each account has ONE caption system and ONE accent colour, and never mixes:
   Deploy orange #F8620F / cream #EAE4DA, FOUNDED white-on-black, saasflash orange #E07818 on warm grey, Hex yellow #F0E060 on grey.
   Words arrive on their spoken onset. **Ours: SA gold #FACC27 as the one accent, white/cream/near-black otherwise.**
7. **Sound has a shape, not a flat bed:** bed 10-17 dB under the voice; a **sub-bass drop or boom on every number card / new idea**
   (Deploy holds a 20-150 Hz drop 2-3 s under each number card; Hex booms every 3-7 s); **the music cuts out for the explanation or
   for 0.3-0.5 s right before the turn, then comes back bigger** (Deploy x2, FOUNDED x2, saasflash x1). Not beat-cut (every reel
   ≈ chance).
8. **End:** the last line is the payoff; then 1-1.7 s brand sting (Deploy typed logo with typewriter ticks; FOUNDED light-leak burn
   + blur-in logo) or nothing (Hex, saasflash). Ours: the 1-second SA outro (ending-screen rule).

## 1. THE FOUR LOOKS (pick one per video, never mix)

> **LOOK I - EDITORIAL ORIGIN STORY (Traded: Miami `DgLkQB4CWyP`, deep study 2026-12-12, `assets/references/ig-DgLkQB4CWyP/STUDY.md`).**
> Charcoal panels + cream dusty paper + ONE accent colour (theirs lime #9ED36A; ours SA gold). Caption = small bold white sans,
> 2-4 words, built word by word (grey -> white), the key word in SERIF ITALIC accent colour. Designed props instead of stock:
> period newspaper with the subject's photo, a postcard carrying the anchor number (postmark lands when the number returns),
> a CRT/slide photo frame with a typewriter label. Stacked 2-3 panel split-screens, a numbered tile grid for a count, torn-paper
> then-vs-now wipe, accent count-up on money. Ends on a pinned-photo detective board with string. Script: name + "his story
> starts long before X" -> year -> "Back then..." -> anchor number -> idea as a question -> proof -> "And here's the incredible
> part" (the anchor number returns) -> thesis. 157 wpm, 24 hard cuts/min with constant motion inside shots, -14 LUFS.

> **LOOK H - HOLOGRAM INVENTORY (Tal 2026-12-12, "Nice style we can do like this"; Graded by Reality `DfplEP4FMGU`, full study
> in `assets/references/ig-DfplEP4FMGU/STUDY.md`).** Near-black navy, ONE cyan wireframe hologram object per line with ONE gold
> hotspot, slow push + soft dissolves (no hard cuts), chapter time-stamp header (gold time + white word, dotted rule), tiny caps
> label -> big name grey->gold ON its word -> tiny caps detail; lists as a lit dashboard; stats as huge numbers over a hologram
> globe. Hook = the opponent's slogan + a calm "Fine. Here's where you start."; ironic closer. Objects: AI stills in one fixed
> prompt (needs an approved image budget) or `/lemo-opuscar` `hologram-hud` drawn in code.


| look | from | caption | cards / graphics | texture | best for |
|---|---|---|---|---|---|
| **A. Number-card news** | Deploy `DgaoGGrx6Z1` | two-tier word build, mid-frame (y 47%): small mixed-case words over a big CAPS key word (1.8x), each word blur-fades in over 3 frames; dates and durations in white serif italic; black box #1A1514 behind it on busy shots | full-frame orange number cards (blur-in 3 f, hold 1 s, sub-drop under), cream question/quote cards, real article pages, orange name chip | none, hard cuts | business/tech news with 2-4 big numbers |
| **B. Paper clippings** | Deploy `Dfo4Qn5Ce2t`, `DfFHYOJtB9y` | serif italic black on a small off-white label (y 62%), 2-3 words, hard-cut per phrase; or the full-width quote band (y 61-74%) | torn dated clippings that fade up in ≈ 7 frames and get a soft red highlighter wipe in time with the words; a "$/hr" meter; an ACQUIRED stamp | graph-paper grid + dust over every shot, desaturated warm/teal grade, vignette, mirror-floor reflection under A-roll | deals and claims that need a source on screen |
| **C. Cinematic fast** | FOUNDED `DfFZ1E8ufOG` | white ultra-tight heavy grotesk, one line at y 50%, grows word by word; a new line scales 1.15 -> 1 with blur over 8 frames | 16:9 letterbox strips on black, pure white/black word cards, logo run, one paper-collage card with stop-motion boil | warm filmic grade, flash frames, light-leak ending | founder/success stories |
| **D. Designed world** | saasflash `Dez7Jh-smFp`, Hex `DdDvS3ZC1gg` | saasflash: a black subtitle chip (y 86.5%) always on + staircase kinetic type with the key word bold-italic accent; Hex: white serif italic on a dark translucent box, placed and rotated ON the object (along rail tracks, in the map) | diagrams (waffle chart, UI cards with dashed connectors, numbered circles), archive cut-outs with yellow name tags, map cut-out + spotlight cone, document collage | one paper backdrop with vignette and long drop shadows; Hex is B&W + one yellow and runs at 12 fps on purpose | mechanisms (analogy) and history |

## 2. PER-REEL MEASUREMENTS (full detail in each NOTES.md)

| reel | account, date, likes | topic | len | cuts/min (median shot) | wpm | voice | look |
|---|---|---|---|---|---|---|---|
| `DgaoGGrx6Z1` | Deploy TLV, 1 Dec 2026, 10.6K | why Nvidia sends 200,000 chips to Israel (Mellanox) | 44.7 s | 58 (0.98 s) | 165 | AI narrator + 2 Jensen bites | A |
| `Dfo4Qn5Ce2t` | Deploy TLV, 12 Nov 2026, 2.5K | Inferize: 17 people, no product, sold to Nebius in 10 months | 48.6 s | 28 (1.28 s) | 177 | AI narrator | B |
| `DfFHYOJtB9y` | Deploy TLV, 29 Oct 2026, 9.9K | Palmer Luckey's US laptop, except the Chinese screen | 45.2 s | 20 (2.37 s) | 170 | Palmer 55% + narrator | B (quote band) |
| `DfFZ1E8ufOG` | FOUNDED, 29 Oct 2026, 11.2K | Aaru: three teenagers, a $1B AI focus-group startup | 71.2 s | 87 (0.67 s) | 196 | AI narrator | C |
| `Dez7Jh-smFp` | saasflash studio, 22 Oct 2026, 10.2K | two PHP vulnerabilities, explained as a cook | 86.2 s | 9 hard cuts (4.4 s), visual change ≈ every 0.5-1 s | 197 | accented human or clone | D (analogy) |
| `DdDvS3ZC1gg` | Hex Creatives, 9 Sep 2026, 4.2K | Jekyll Island 1910: bankers designed the Fed | 66.5 s | 18 (2.4 s), 12 fps | 177 | AI documentary narrator | D (archive collage) |

All six: -14.1 LUFS (Instagram-normalised, LESSONS 58), 720x1280. Music beds sit 6 dB (FOUNDED) to 17 dB (Deploy A) under the voice.

**Animation timings measured frame by frame (30 fps unless noted):**
- Deploy word build: 3-frame blur (≈ 6 px) + fade (≈ 40% -> 100%), no scale; the line re-centres as words add.
- Deploy number card: 3-frame blur-in, no scale, no pop; hold 0.9-1.2 s.
- Deploy clipping: white panel 30% -> 100% over 4 frames, text fades in over the next 3; 1-2° tilt, torn bottom edge.
- Deploy highlighter: soft red ≈ #E59090, wipes left -> right across ≈ 7 frames in step with the spoken words.
- Deploy logo outro: "DEPLOY." typed 1 letter per 2 frames, tagline typed 1 letter per frame with a block cursor, handle chip pops; 1.7 s, typewriter ticks in the audio.
- FOUNDED new line: scale 1.15 -> 1.0 + blur 8 px -> 0 over ≈ 8 frames; words then add hard. Ending: light leak over-exposes over 8 frames, logo blurs in over 8 frames on a film-dust frame.
- FOUNDED collage: every element jitters 1-3 px every 2 frames (12 fps boil) during a slow push-in; hand-written labels pop in one by one.
- saasflash (24 fps): waffle squares scale in on a diagonal wave, ≈ 1 frame per diagonal; kinetic words cut on 3-5 frames apart; camera drifts 1-2 px a frame.
- Hex (12 fps): a 1-frame white placeholder rectangle precedes each photo (it "develops"); photos land one per frame; highlighter bars grow over ≈ 3 frames; map cut-out blurs + scales in over ≈ 4 frames, then a yellow spotlight cone grows from the place.

**Sound measured on demucs music stems (`spec_music.png` per reel):**
- Deploy A: drone pad ≈ 700-1000 Hz the whole way; 20-150 Hz sub drops held 2-3.3 s at 1.2, 6.0, 15.8, 25.8, 38.0 s = exactly the number/date cards; ticks on card entries; typewriter under the logo.
- Deploy B: a pulse bed (kick every ≈ 0.5 s); cut to near-silence 24.3-37.0 s for the explanation with ONE falling sub-boom on "twenty seconds" (30.8 s); slams back on the turn (37.0 s); a stamp hit at 40.6 s.
- Deploy B (Palmer): sub-boom on "But the screen stops him" (29.0 s); a 0.4 s drop-out at 37.5 s, back bigger on the last turn.
- FOUNDED: loud driving track only 6 dB under the voice, whooshes on early cuts, two hard music cut-outs (55.0, 61.0 s) before the two biggest proof lines.
- saasflash: steady melodic bed 13.5 dB under; dead stop at 29.4-30.3 s to start the analogy; music ends ≈ 82 s, last line dry.
- Hex: soft music-box bed 13 dB under; sub-boom + whoosh on each new idea (≈ 1.0, 19.9, 23.6, 30.2, 32.5, 36.0, 38.0, 41.3, 48.8, 62.8, 63.7 s).

## 3. WHAT OUR PIPELINE CAN ALREADY DO (ai-story-kit, checked in engine.py 2026-12-05)
- AI narrator (ElevenLabs, take E), Groq word timings per segment, words-on-onset captions, `LOOK = "deploy"` small sentence captions.
- `card:#hex|lead|BIG` solid-colour word cards, `num:` big numbers, `count:` roll-up counters, `check:` ticking lists, `title:`,
  `map:` / `geo:` maps, `arrow:` hand-drawn arrows, cut-out pop-ins (`npx hyperframes remove-background` + `_pop/make_pop.sh`),
  `cine` dark window, whip/pan/flash transitions, a large SFX library with boom/impact/stamp/pop/whoosh/riser per event.
- The DeployTLV article highlight: `cap-deploy` + `band-deploy` + `hl` (italic EB Garamond in a white band, soft red wipe;
  ai-story-reel.md section 0c / line 604). That covers look B's quote band.
- Real proof: article screenshots, logo tiles, named photo cards (ai-story-reel.md).

## 4. GAPS TO BUILD (concrete, in priority order)
1. **Two-tier word-build captions (look A).** New CAPLOOK "build": function words small mixed case on line 1, the key word CAPS
   1.8x on line 2, each word blur 6 px + opacity 0.4 -> 1 over 3 frames on its onset, line re-centred; time phrases (years,
   "Four years", "Last quarter") switch to a serif italic; a `box` flag puts #1A1514 at 90% behind the block on busy shots.
   Source: DgaoGGrx6Z1. Also covers FOUNDED's grow-a-line (one line, no tiers, entry scale 1.15 -> 1 + blur over 8 frames).
2. **Music automation.** `music.py` lays one flat bed. Needed: a per-video envelope from story.py — `drop:` (bed to -inf for
   0.3-0.5 s before a turn, or for a whole explanation section), `return` (bed back +3 dB on the turn), and a **sub-drop layer**
   (a 40-80 Hz sine/808 tail, 2-3 s, -18 dBFS) auto-placed under every `card:`/`num:` card, replacing today's 0.16 s pop.
   Source: every reel; DgaoGGrx6Z1 and Dfo4Qn5Ce2t are the clearest.
3. **Card entry option "blur".** `card:` and `num:` slam in (scale 1.9/2.4 -> 1 + pop). Look A wants blur-in over 3 frames, no
   scale, no pop, card held ≥ 0.9 s, plus a cream question/quote card variant with an accent attribution line.
4. **Explainer diagram kit (look D).** Waffle chart (10x10, diagonal build, accent fill to N%), UI cards joined by dashed accent
   connectors, numbered accent circles "1" "2", a draining meter bar with a unit label ("$/hr"), a stamp graphic ("ACQUIRED"-style,
   rotated -8°, distressed). Sources: Dez7Jh-smFp, Dfo4Qn5Ce2t. None of these exist as HTML components yet.
5. **Torn clipping overlay over moving footage (look B).** Off-white torn-bottom paper, outlet small caps + italic date + rule,
   fade-up 4 f then text 3 f, 1-2° tilt, then the existing `hl` wipe on the key phrase. Today's article highlight is a full card,
   not an overlay.
6. **Letterbox strip mode (look C).** A 16:9 strip across y 34-66% on pure black with the caption on it, for landscape stock;
   `cine` is a tall darkened window, not this.
7. **Finishing layers.** Graph-paper grid + dust overlay (look B), mirror-floor reflection under A-roll (DfFHYOJtB9y), light-leak
   burn ending (FOUNDED), a 12 fps stepped render option and a 2-frame "boil" jitter for collage cards (Hex, FOUNDED).
8. **Dual caption system (saasflash):** a subtitle chip at y 86.5% always on + staircase kinetic key phrase in the scene.
9. **Photo-slam collage with name tags (Hex):** portraits landing one per frame after a 1-frame white placeholder, yellow (ours:
   gold) name tags, then regrouping into a grid; captions placed and rotated on objects.
10. **Map QA rule:** Hex's "coast of Georgia" shows the COUNTRY of Georgia. Any `map:`/`geo:` shot gets a check that the shape is
    the place the narrator names (render the still, read the label).

**What we cannot do yet, plainly:** no HTML diagram components (waffle, connectors, meter); no dynamic music envelope; no blur-in
word build; no stop-motion/12 fps mode; no letterbox strip. Everything else in the four looks is buildable from parts we have.


## 4b. MERGED 2026-12-05 (main session): the five @theobsession reels + what is already built

**Look E. Obsession (person-explainer)** — `DgXGYZGyTVH`, `DeZAw23S31i`, `DgKb-8QySub`, `DfwmvCkydzn`, `DeoY3BsSaH-` (full detail
in each NOTES.md). 60-90 s, 48-73 cuts/min, one male narrator at 168-219 wpm with no pauses over 0.25 s; 45-65% of pictures are
the subject's own posted clips, the rest literal B-roll per noun (warm filmic grade even on phone selfies). Devices, ranked by how
many of the 13 reels use them:
1. **Captions:** white #FDFAF7, bold geometric sans (closest free: Plus Jakarta Sans ExtraBold / Figtree Bold / Inter Display 600,
   -2% tracking), ~54 px on 1080, sentence case, centred at y 0.50, faint soft shadow; each word appears in place ON its spoken
   start, no animation, phrases of 1-4 words; key word 1.35x (C) or a serif-italic second line at 1.3x (A).
2. **Red word cards** (#EB3010 grained / #EE330C vignette / #F6451C flat) and white cards, 0.5-1.5 s, every 6-8 s, carrying the
   connecting phrase ("Until one day", time jumps, list items alternating red/white). 24% of runtime in DfwmvCkydzn.
3. **Counters in the caption slot:** a new value every 2 frames, linear over 20-24 frames; the hook counter keeps counting ACROSS
   a cut (Togi "-$800,000").
4. **Recreated social UI on pure white** (IG profile, comment, YouTube grid): a #F8765E highlighter sweeps each comment in time
   with the narration, follower/view counts roll up, captions off on these cards; a selfie clip shrinks (~14 f) into a post card
   with a running heart count.
5. **Sound shape:** music 5-24 dB under the voice; drums drop out for a section and return on the climax; music CUTS OUT on the
   turn ("the turn that changed everything"); a sub-bass boom on the name reveal and on numbers; a notification ding on counts.
6. **Proof beat:** the narrator stops 2.4 s and the subject's real audio (singing) proves the claim (DgKb-8QySub) - same idea as
   our ON bites.
7. **Ledger / red circle:** money typed on paper, red highlight wipes (~12 f each), zoom out, red ellipse drawn round the answer
   (~10 f); red marker underline (~10 f).
8. **Map hop:** satellite map, pin, typed label, plane with a dashed trail and drifting clouds (~42 f) - our `_route/make_route.py`
   (Flight 1073) is the nearest part.
9. **Openers:** 3x3 pixel-mosaic grid with blue-negative tiles resolving to sharp in ~0.8 s (A); four photos of the subject in the
   first second (D).
10. **Whole-frame finish** for AI-image videos (B): 15 px grid at ~3%, glow on bright edges, vignette, grain.

**Already built today (2026-12-05), reuse don't rebuild:** cut-out pop-in with silhouette flash (`_pop/make_pop.sh`, flag `pop1`);
Tal's Arno title-block captions (`CAPLOOK = "arno"`: white Source Serif caps line over a gold Anton word, width-fitted, at the top;
`GOLD` per story); per-story `GOLD`; Lemo-Opuscar (`/lemo-opuscar`, 100 code-drawn styles: transit-map, satellite-briefing,
caption-news ...) for map/counter/diagram INSERTS rendered as clips.

**Built (2026-12-05, `ai-story-kit/engine.py`, all OPT-IN; a story that does not use them builds a byte-identical index.html +
timeline.json, checked on 6 stories: thaha-sarah (arno), hayun, buffett, dalia-ziada, parastoo, faiq-alsheikhali):**
- **Obsession captions** — `CAPLOOK = "obsession"` in story.py (with or without `LOOK = "deploy"`). White #FDFAF7 Inter 700,
  54 px, sentence case as typed in TEXT, centred on y 0.50, soft shadow, no box. Each "|" phrase is laid out at full width and
  every word appears IN PLACE on its own spoken start (hard on). The starred words (`*` on; `!` = whole phrase) get their own
  line at 1.35x (73 px, 800). Long lines shrink to fit 960 px, never wrap. `CAPBLUR = True` adds the blur-in: 6 px + 40% -> 100%
  over 4 frames. No word sounds. On a light `wcard` with no text the caption prints black.
- **Caption-slot counter** — extends `count:`; first field `cap` instead of a colour:
  `count:cap|LEAD|FROM..TO|SUFFIX|STAY`, e.g. `count:cap|her|$788..$12,000`, `count:cap||0..3.5|_million`,
  `count:cap||-$800,000||2.4`. No card: it sits in the caption slot (y 0.50 with obsession, else top 1170) and hides the
  captions while up. Ticks on twos (`steps(11)` over 22 frames, linear); prefix ($, -$, +), commas and decimals are read
  from TO. STAY (s) may outlive the shot, so a hook counter keeps counting across a cut. Sound: `mg_counter` + `mg_chime`.
  The old `count:#hex|lead|N|suffix` full card is unchanged.
- **Word cards** — `wcard:STYLE[:TEXT]`, STYLE = `red` (#F6451C, white text) | `white` (#FFFFFF, black text) | `#hex`, plus
  `+grain` for moving grain + soft vignette. The card fills its shot, so give the shot a fixed share (-0.5 to -1.5). TEXT: `_`
  = space, `|` = new line; each word appears on its spoken start (matched in words.json, else with the word before).
  `wcard:red:Until_one_day`, `wcard:red+grain:Ten_years_later`. With TEXT the captions are hidden for the shot; with no TEXT
  (`wcard:red`) the running caption carries on over it ("the card IS the caption"). Size: `WCARD_FS` (64 with obsession, else 96).
- **Highlighter** — inside wcard TEXT, `*...*` marks words: a bar (`HLCOL`, default #F8765E; white on a red card, the marked
  words turn red) sweeps left -> right over 7 frames from the first marked word's spoken start, with the `marker` sound.
  `wcard:white:Rule_*number_one*`.
- Card stacking: word cards sit ABOVE the top/bottom shade and the deploy halftone (both greyed or dotted the card in the first
  test), under the logo and captions. The white logo is faint on a white card - accepted, like the reference.
- STAY on a counter hides every caption phrase that starts inside it, so keep STAY short (counting across ONE cut).
- Also in this build: the words.json step retries a segment 6 x 15 s when Groq returns no words (rate limit), prints Groq's
  error text, and stops with the segment name instead of saving an empty list (it crashed later at `ws[j]["start"]`).
- Test render (A:/_work/enginetest/feat, 5.2 s draft) looked at frame by frame: blur-in mid-word at 0.30 s and 3.27-3.33 s,
  sharp by 3.40 s; words keep their place; highlighter half over "Jewish" at 1.33 s, full at 1.60 s; counter 3 -> 10 -> 37.


**Also measured (reels G, H):** `DgS9LxSiwSI` (@usvchq, Palmer Luckey) has NO narrator - the subject's own stage story with every
pause cut (266 wpm), 73 cuts/min, lower-case Arial Bold captions at y 0.62, one finish over every source (4 px scanlines, 2-3 px
colour split, bottom gradient, blended corner logo), fake period computer screens (Notepad typing then selecting the misconception,
date picker, Wikipedia/Google News with the phrase selected), 2-5-frame photo flashes as proof. `DghtN6QtY6d` (@theobsession, Zach
King): two-size captions with ~5-frame blur-in PLACED in the empty part of each picture, off on proof screens (32% of runtime), a
proof screen for EVERY claim (listing, channel page, sliding TikTok panel, article + red highlighter), white-then-red cards
(#F74A1E), music drops in at 9.6 s, stops dead before the turn, swells at the end. Add to the build order: retro screen templates
(G), a one-finish preset (G), placed captions (H).

**MUSIC SHAPE - built 2026-12-05 (`ai-story-kit/musicshape.py`, item 1 of the build order below).** Runs inside a version
folder after `engine.py` and before the render (`build1.sh` and `queue.sh` call it only when story.py has `MUSIC_CUES`/`MUSIC_AUTO`
or the bed was shaped before). It rewrites the bed the composition plays (`sfx/music_lo.wav`), keeps the original as
`sfx/music_lo_flat.wav`, always starts from that copy (re-running never stacks; removing the cues restores the flat bed
byte-identical; a story with no cues is never touched). Cues in story.py: `("gap", "t4")` 0.4 s silence before t4 (`, 0.3` to
change), `("drop", "n4", "n5.end"[, 3])` silent section, `("cut", "n6@why+0.4")` + `("return", "t4.end", 3)` stop dead / come back
+3 dB, `("level", "n2", -4)`, `("thin", "n2", "n3.end")` bed low-passed 450 Hz -5 dB (our stand-in for "drums out": we have no stems),
`("sub", A)` 2.6 s 80->40 Hz sub-drop peak -18 dBFS, `("boom", A)` kick+sub -14 dBFS (name reveal), `("ding", A)` mg_chime on a
count. Anchors: `n5` start, `n5.end` last word, `n5.slot`, `n5@word`, +/- seconds, or plain seconds. `MUSIC_AUTO = True` adds a
sub-drop where each `num:`/`card:`/`count:` lands and under big gold key words (cards first; >= 1.5 s apart, key words >= 4 s;
none inside a silence; tails never ring into a later silence). `--dry` prints the resolved times. Proof on a copy of Thaha & Sarah
V1 (A:/_work/musictest): drop/gap/cut windows -inf dBFS; +3.00 dB after the return, 0.00 dB in an untouched window; sub-drops
+5.6 to +6.0 dB in 40-80 Hz with the >150 Hz band unchanged (+0.4/+0.6 dB); re-run md5 identical. **Level fact found:** the
picked bed (pickmusic.py's reference level) is only 5-10 LU under the voice full-band, but 11-25 dB under it in 200 Hz-5 kHz where
it can mask speech; the script prints that speech-band margin and warns under 10 dB (use a `level` cue there).

**BUILD ORDER (merged across all 13 reels + Tal's own work):**
1. Music envelope (drop-outs before the turn, return on the climax, boom/sub-drop on names and numbers, ding on counts) - every reel. BUILT: musicshape.py (above).
2. Word-on-the-word captions with two sizes (key word 1.35-1.8x) and an optional 3-frame blur-in - Deploy, Obsession, FOUNDED.
3. Number counters in the caption slot + red/white word cards - Obsession x5, Deploy.
4. Clipping/ledger overlay with highlighter wipe + red ellipse/underline draw-on - Deploy x2, Togi. BUILT: fx/clipping.py (below).
5. Social-UI cards (comment, profile, grid) with highlighter and roll-up counts - Gazi, Grandma. BUILT: fx/socialcard.py (no grid yet).
6. Diagram kit (waffle, connectors, numbered circles, meter, stamp) - saasflash, Deploy; try Lemo-Opuscar styles first.
7. Map hop from `_route/make_route.py` generalised (pin, typed label, plane, dashed trail) + the map QA still check. BUILT: fx/maphop.py.
8. Finishing layers (grid+grain, light leak, letterbox strip, 12 fps/boil) - lowest. (G's CRT finish: `crt` in fx/retroscreen.py.)

**Built: fx/ generators (2026-12-05).** `system/projects/ai-story-kit/fx/`, one python file per device, each renders ONE
1080x1920 30 fps H.264 yuv420p clip (limited range, bt709-tagged, no audio) that a story uses like any other clip:
`CLIPS = {"ledger": ("A:/.../ledger.mp4", 0, 4.2, 1.0)}`. Spec = a small JSON (keys in each file's docstring), any key can be
overridden on the command line, colours are arguments (`--accent "#E0B056"`). Drawn with PIL and piped into ffmpeg: one process,
no frame files, light on RAM (no HyperFrames/Remotion). Render to A:, never C:. Times are seconds from the clip start; take
word onsets from the story's words.json so wipes and typing land on the spoken word. **Captions OFF over every one of them**
(the clip carries its own words). Run from `system/projects/ai-story-kit` as `PYTHONUTF8=1 python fx/<tool>.py spec.json OUT.mp4`.
- `clipping.py` - mode `clipping`: torn off-white clipping (outlet small caps + italic date + rule, 1.5 deg tilt) over a
  video/photo/paper/colour; panel 30->100 % in 4 f, text in 3 f; `hl` soft red #E59090 wipes (`frames` 9, or word `times`),
  `underline` and `circle` (hand-drawn red, ~10 f), `zoom` [1, 0.95] slow zoom out. Mode `ledger`: typewriter rows on paper on
  a wood desk, solid red #E5432B boxes wipe (12 f), camera keys `[t, x, y, z]` from close on the rows out to the whole sheet,
  red ellipse round the result. `python fx/clipping.py clip.json out.mp4 --body 'Nebius is buying it for up to $150 million'`
- `socialcard.py` - generic look-alike UI on #FDFDFD (no platform logos): `comment` (avatar or coloured initial, user, age,
  text, likes, heart; style `ig`/`tiktok`), `comments` (a stack, each cuts in at its `t`), `profile` (follower count rolls on
  twos over 22 f inside a #F8765E box that wipes in first; row auto-fits). Highlight `times` = per-word onsets, in sync.
  `python fx/socialcard.py comment.json out.mp4`
- `retroscreen.py` - mode `editor`: 90s text window pops from 25 % in 5 f, types each word on its onset (underscore cursor),
  blue drag-selection + hand cursor, optional hard `punch`; mode `browser`: period browser + encyclopedia-style page (serif,
  `[links]`, contents box), hard punch-in with the page's left margin on the frame edge, phrase selected (never wrapped),
  arrow cursor. On twos; `crt` finish (6 px stripes, 2 px colour split, bottom gradient). `python fx/retroscreen.py editor.json out.mp4`
- `maphop.py` - pin drops on A, label types one char a frame, plane on a dashed bowed trail to B (short way round the date
  line), B pin + label; `mode` `follow` (camera rides the plane, Togi) or `fit` (both in frame, 4 % push); `style` `sat`
  (NASA Blue Marble graded teal + tiled cloud banks with parallax; soft under ~20 deg across) or `house` (geomap.py vector
  colours, gold pins, Anton caps). Labels go on the side away from the trail, shrink to fit, else sit above the pin.
  `python fx/maphop.py hop.json out.mp4 --a '{"name":"Dubai","lat":25.25,"lon":55.3}' --b '{"name":"Tel Aviv","lat":32.08,"lon":34.78}' --style house --mode fit`
Checked 2026-12-05 on test renders in A:/_work/fxtest (frames looked at against the reference strips; ffprobe yuv420p/tv/bt709;
blackdetect 0; white #FDFDFD reads Y 233). Not built: the YouTube-grid / phone-frame post card, the date-picker dialog, the
ACQUIRED stamp and $/hr meter, a map QA check that the shape is the named place. Full notes: `fx/README.md`.

**Built (audit, 2026-12-05 evening) - `ai-story-kit/engine.py`, all OPT-IN.** Full studied-vs-built table:
`IMPLEMENTATION-AUDIT.md`. Flags go in the 5th field of a PLAN shot; settings are lines in story.py.
- **Flag on the word** - `flag:CODE@WORD[@X,Y]`: `(1, "V", "burj.mp4@0", 50, "flag:ae@Dubai")`. The flag (photos/flag_CODE.png,
  copied from `ai-story-kit/flags/CODE.png` if missing; ae bh gb il in pk us there now - add new ones once) pops on the word's spoken start
  as a white-bordered sticker (-4 deg, 0.2 s back-out, slap + pop), stays to the shot's end. Default centre x 540, y 1600 with
  `CAPLOOK = "arno"` (under the block), else y 520; 2-3 flags in one shot spread across. Replaces hand-made `cuts:cut_xx` stickers
  that popped at a fixed time, not on the word. No political flags (recipe 4).
- **Letterbox strip** - position field `"strip"` (or `"strip30"` = framing 30 % across): `(.5, "P", "alcatraz.jpg", "strip", "")`.
  Photo or video in a 1080x608 band at y 656-1264 (0.34-0.66) on #020202 bars that sit ABOVE the picture, so its push never moves
  the strip's edges. `twofont`/`obsession` captions sit at y 0.50 across it. Corteiz's one-frame collapse = the same picture twice,
  full then `strip`. Use this instead of `band` (REVIEW 2026-12-05: band is 35-45 % of our runtime, 0 % of theirs).
- **Punch-in on a word** - `punch:WORD[:FACTOR]`: `punch:Nike` (1.6x) / `punch:Nike:1.8`. The picture jumps by FACTOR on the word's
  spoken start and keeps its slow push before and after; a whoosh leads into it.
- **Chapter white flash** - `wflash`: white up over the last 2 frames of the outgoing shot, pure white ~3 frames, fades over ~5
  (≈ 10 frames, Business Bulls) + whoosh. NO glitch (Tal). **Light leak** - `leak`: the deploy bite leak (`.leakh`) on any cut.
- **Headline-box hook** - `hbox:TAG|LINE/LINE[@STAY]`: `hbox:MEET_THE_FOUNDER|THIS_24-YEAR-OLD_BUILT/A_$37M_EMPIRE@3.0` on the first
  shot, then quick photos (`-0.3` shares). Static black Inter 800 caps on #FBFDFC at y ~1200-1450, a GOLD pill tag above; STAY may
  outlive the shot; captions hidden while it is up.
- **Typed card** - `wcard:white+type:In_1999`: typed like a typewriter, one character after another from the first word's spoken
  start, TYPEFR frames apart (default 6, Business Bulls' year), faster when needed so the last lands 0.25 s before the card ends;
  a soft key tick each. (Typing each word from its own onset left gaps, "A yea  la", in the first test render.)
- **Deep red card** - `wcard:deep:...` = #DB080E with a corner vignette, no moving grain (DgGWaDZRkwD, Tal's "this is the level"
  reel: 17 red cards, 19 % of runtime, every year on one). `wcard:deep` with no text = the running caption is its text; a 2-frame
  flash card = a shot with share `-0.07`. The dark-card guard now lets a saturated colour through (max channel >= 150); black and
  near-black are still refused.
- **Two-font caption line** - `CAPLOOK = "twofont"` (+ `TWOFONT_GOLD = True`, `TWOFONT_FS = 46`). Inter 800 CAPS; every word with a
  digit, and every starred word that starts with a capital (a Name), in Cormorant Garamond italic 600 at 1.9x on the same baseline,
  cream or GOLD. Each word blur-fades in place on its onset (30 % -> 100 %, 3 px -> 0, 3 frames). y 0.41 on pictures, 0.50 on strips
  and word cards, 0.61 on `caplow`; dark brown on a light card; one line, shrinks to 960 px. Corteiz De9Mk8GphXi + Deploy dates.
- **Role-font line** - `CAPLOOK = "rolefont"` (+ `ROLEFONT_FS = 51`): DgGWaDZRkwD's caption. Same in-place word line, but function
  words (in, his, on, a, the, and ... a fixed list `STOPW`) and every number/date in the serif italic, content words Inter 800 at
  -3 % tracking, ONE size (51 px = 0.047 W), sentence case as typed, white #F8F8F5, y 0.50 on every shot, each word HARD on its
  onset (`CAPBLUR = True` adds the 3-frame blur). Stars do nothing here: the font contrast is the emphasis.
- **One grade** - `GRADE = True`: every picture (photos, clips, bites) goes through one SVG filter: a warm tone curve that rolls
  the highlights off (white -> R 0.84 / G 0.80 / B 0.72) and saturation 1.35 - the reference's p99 ~178, sat 0.50, R-B +26 against
  ours p99 203-216, sat 0.30. Stacks with `grey`/`dim`/`cine`/`pan`. Cards, captions and fx text are not graded. Cost: one more
  filter per frame in the browser render.
- **Impacts on intros, dates, the end** - `IMPACTS = True`: impact2 + boomshort on each `WHO` chip start, on every spoken year
  (a 1500-2099 word in words.json), and on the last spoken word, at least 1.5 s apart; a shot flag `hit` adds one at that shot's
  start (the person-intro crop: the same group photo again with `z1.8` and its x% on the face, flagged `hit`). About one hit per
  6.5 s in the reference, NOT on every cut.
- **Riser** (musicshape.py) - `("riser", "t4", 1.5)` in `MUSIC_CUES`: a 1.5 s noise + gliding tone (220 -> 880 Hz) that swells
  into the anchor, peak -15 dBFS; if a `gap`/`cut`/`drop` silence starts inside it, it ends where the silence starts (its loud end
  was muted by the gap in the first test). Riser never displaces an auto sub-drop. Measured on a copy: -65 -> -32 dBFS RMS over
  1.5 s, ending at the gap; with no riser cue the shaped bed is md5-identical to the old script.
- **Caption box** - `CAPBOX = True` (or a shot flag `capbox`): LOOK deploy / arno captions get a #1A1514 86 % box behind the small
  line and the big word (Deploy A on busy shots; REVIEW: thin white serif over the lit Burj, engravings, a gold menorah).
- **Cut tick** - `CUTTICK = True` (shutter -8 dB, written once as `sfx/tick_soft8.wav`) or `CUTTICK = -12`: a faint tick on every
  picture change except whip/pan/flash/wflash/leak cuts (they have their whoosh). Corteiz, Business Bulls.
- **Snap cuts** - `SNAPCUTS = True`: every cut inside a segment moves to the nearest word onset - 0.04 s if one is within 0.3 s
  (Corteiz: 44 of 62 cuts on a word). Longer video shots must still fit their clip (the engine asserts it).
- **Pace gate** - `PACE = (45, 60)`: the build prints `PACE n picture changes a minute ... OK` or `OUTSIDE 45-60`.
- **Name chip fit (automatic):** a `WHO` chip estimated wider than 1000 px is set to one line at a smaller size (REVIEW must-fix:
  "...MAURY POVICH, 2025" and "...TO THE US, 2020" wrapped over themselves). Chips that fit are untouched.
- Also merged: the main session's `NO_GLOW = True`. Word traps: the engine still checks some flags as substrings (`run`, `door`,
  `thud`, `glass`, `boots`, `cine`, `whip`, `tint`), so a `flag:`/`punch:`/`hbox:` word containing one of them ("Brunei", "Medicine")
  also fires that sound/effect - pick another word.
- Backups: `engine.py.bak-2026-12-05-audit`, `musicshape.py.bak-2026-12-05-audit`. Test renders (draft, 6.6-7.8 s, frames looked at):
  A:/_work/audittest/feat-hk (strip, flag on the word, hbox, wflash, punch, leak, CAPBOX) and feat-md (twofont, rolefont, typed
  deep card, strip, GRADE). Not verified by ear: CUTTICK, IMPACTS (placement checked in index.html only); riser measured on the wav.
- **Regression gate:** old vs new engine on copies of thaha-sarah, hanukkah, md-motivator, hayun (A:/_work/audittest): index.html,
  timeline.json and the build log byte-identical, except the intended WHO-chip line on the three stories with long chips.

## 5. COPYRIGHT
Describe and measure only. FOUNDED uses recognisable feature-film clips and brand product shots; Deploy uses press footage and
article screenshots under news use. We take structure, timing and devices; our pictures come from real sources we can credit
(press pages, the subject's own channels), our own graphics, and AI stills only where nothing real exists. Never their fonts'
exact lockups, their colours (orange/yellow), their logo stings or their music.

## 6. LOOK F, ANIMATED MAP EXPLAINER + two more reels (merged 2026-12-05 evening)
`DgiZ-6vJgw3` (@wandora.world, Hanukkah, 72 s): ONE map whose style changes per chapter (satellite -> cream relief -> navy night ->
calendar ring -> back to the globe), chapters joined by a 5-8 frame diagonal wipe; hatched territories with matching name labels;
spoken words as small condensed caps at y 0.715 + tilted label chips at the top (white bar grows 4 f, text 5 f; colour = role: gold
#C7A023 / red #C61130 / purple #584085); a YEAR COUNTER that rolls back to the event (2026 -> 167 BC in 49 frames) while the camera
dives to the place; AI narrator 151 wpm with regular 0.3 s pauses; ~7.5 cuts/min but something changes every ~0.5 s; bed 11 dB
under, a sub-boom only on the 8 chapter beats; ends on the practical date. `DgfgxCjNsPx` (Business Bulls, 69 s): look E + FOUNDED
word cards; ends on a moral (we avoid). Copyable: headline-box hook with a small pill over the subject's photos cut every 9 frames;
corner logo flies to centre over a blurred last shot + a Follow button clicked by a cursor.
**Add to BUILD ORDER:** map chapters with per-chapter styles, hatched territories + labels, bar-wipe label chips (Lemo-Opuscar's
satellite-briefing / transit-map styles may cover part - try first); the year counter; headline-box hook; ~10-frame white flash +
glitch; 16:9 strip list montage; logo-to-end-card.
`DfPxxvsSp6E` (Business Bulls, BRABUS founder, 62 s, ~59 changes/min): confirms that account's template = look C layout with look E's
person skeleton. Landscape archive goes in a full-width strip on black (46% of runtime, strip 0.41 of height) with the caption across
its middle; people and hero shots full frame; white cards 11%. Captions: tight bold sans (Inter Tight Bold / Helvetica Now), white,
0.042 of width, y 0.50, whole phrase at once; emphasis by CASE ("SOLD") or size ("EUR100" 2.4x), not colour. Trap beat drops in at
~5 s only ~6 LU under; one 0.25 s dead stop under the big claim. SFX: a shutter tick on each car change, mouse clicks on the follow
button. Devices: year typed one digit every 6-7 frames on a white card -> one-word cards -> logo blurs in; hook = headline box + tag
over four 12-frame photos, then a 9-frame-per-shot product carousel with a one-frame streak + shutter tick. **Raise the letterbox
strip in the BUILD ORDER** (main layout here), add: product carousel with streak frames, typed year, 11-12 frame chapter flash, edge
colour-fringe finish, Follow-button outro.
`De9Mk8GphXi` (@danalystt, Corteiz vs Nike, 67 s, 33.1K likes - the best performer in the set): look C + E (Business Bulls
template) + Deploy's serif-italic numbers. 56 cuts/min on word onsets, gapless narrator 201 wpm. Full frame 73%, letterbox strip
18% (numbers and places), flat cards 9% (red #DA2E1F, black #0A0A0A, cream logo card). Almost all REAL pictures (subject, campaign
photos, fans' drop videos, celebrity photos, an IG screenshot); AI only for abstract beats. Finish: warm amber grade, 45° halftone
texture, ~2%/s push-in on stills, orange logo chip top-left. Music: drill beat ~10 LU under; bass drops IN on the name reveal,
out twice (secrecy section, final turn), back for the last line, stops dead on the last word; faint tick on most cuts.
Devices: (1) two-font caption line: heavy sans ALL CAPS ~0.039 W with every number/year/price in serif italic (Instrument Serif)
~1.9x on the same baseline, each word blur-fades in place over 2-4 f, y 0.41 on photos / 0.50 on cards; (2) hook tells the ENDING
first with the real payoff photo, restarts "Meet Clint" on the music drop, fakes an ending ("So that's the end of X, right?"),
then closes on the same photo + zoom + number; (3) a strip for every number. **New to build:** two fonts in one caption line;
letterbox strip mode with a 1-frame collapse from full frame; a hard ~1.6x zoom on the same still on a word; auto tick on cuts.
