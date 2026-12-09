> **2026-11-26: Tal's MASTER RULEBOOK for podcast editing is `formats/podcast-rulebook.md` (verbatim). It outranks this file
> where they differ; this file keeps the measured house pass and engine notes.** Also LESSONS 269.

> **2026-11-26: "THE LEVEL" (Tal: "you see the level, copy this"), MEASURED:** `assets/references/podcast-level-refs-2026-11-26/STUDY.md`.
> R1 @morechrisgriffin "Be, Do, Have" (125K likes) is the bar: 40.5 shots/min, median 1.1 s, 219 wpm, ~72% B-roll/typography
> (moving footage, not stills), A-roll back for 0.6-1.6 s, ONE long uncut hold (8 s) on the payoff; B-roll ladder literal ->
> pun -> number -> proof -> metaphor; a visual MOTIF set up early and paid off changed at the turn; text placed INTO shots
> (perspective floors, arcs, behind objects); paper cards (#DEDCDD) with one dark word; key word sized ~41% of frame width;
> words in over 1-3 frames, out with a 5-6 frame blur; whip 4 fr, dissolve 9 fr, fade to black ~35 fr; SFX only on physical
> events (whoosh, ding, click); music ~8-12 dB under, low-passed + 3 s fade after the last word; no lower third, no logo, no CTA.
> R2 (agency): white flashes 5-7 fr between speakers, money typed digit by digit, counters. R3 (floor): no B-roll, hard
> punch-ins ~1.35x at sentence starts, counters, neon key colour. 15 engine gaps listed there.

> **2026-11-26: Tal's "cleanest editing style" before/after references, MEASURED** (5 editor portfolio reels: tapos.patikar x4,
> Fredreelz "perfect sleep"): `assets/references/podcast-edit-refs-2026-11-26/STUDY.md` (40-rule recipe). The core of the AFTER:
> 230-260 wpm, every jump cut hidden by a framing change, 26-41 picture changes/min, nothing static past ~1.3 s; open with a zoom
> OUT 1.3 -> 1.0 over 6 frames + sub boom + whoosh; punch-ins 1.00 -> 1.14 in 4-9 frames on the stressed word, hold 0.9-1.2 s,
> one zoom move every ~2 s, never past ~1.18; B-roll + text cards 30-55% of runtime, 0.5-2.3 s each, full-bleed, matched to the
> clause; a keyword on EVERY phrase (every 1.3-2.1 s) at 2-2.5x the context words, built word by word (2-frame fades); icons
> under keywords, counters for numbers, plain text cards for punchlines; hard cuts by default (whip 3 fr, slide 9, blur-in 2-3,
> flash 2, zoom-out reveal 12, circle mask 3); SFX on reveals/keyword punches, a tick on punch-ins, low hit on the last word, a
> music bed that never stops. They use Hollywood film clips: we never do (rights) - own footage, licensed stock or AI in the
> same roles. Engine gaps listed in STUDY.md ("What podcast.py doesn't do yet", 13 items).


# FORMAT — VIRAL PODCAST CLIP (a real interview cut short, with captions, B-roll and sound)

> **HOUSE PASS BUILT, 2026-11-24 (Tal: "do the house style pass on all of them").** Measured in
> `assets/references/refs-2026-11-23b/ANALYSIS-house-style.md`, now the engines' default:
> captions = a small white sentence-case phrase (Helvetica/Arial 80 px, top 1150) that CUTS ON, no pop; a KEYS / starred word becomes one
> big white Anton word stacked under it (230 px max, top 1262), cut on its own word with a low thud, at most one per 3.5 s, and a
> phrase ends on its key word; titles/punch/kinetic = white Anton with a hard 6 px #D2AE6E offset shadow at x 150, y 360, 0.12 s
> blur-in + a soft swoosh; logo = left-aligned 22/38/38 px at x 722, top 88, ACCORDS #CD9F3C (base.css); light leak (white burn +
> orange/rainbow fringe, 0.36 s, riser ending on it) into maps/kinetic/sides and into the subject's bites (engine); whip (0.24 s
> smear + whoosh) into B-roll photos; faint 45-degree halftone on B-roll photos only; `MUSIC = "house"` = ~12 dB under in the
> hook, ~19 under after, silent 0.8 s before each punch and under the last line; gold SA outro joined after. Not done yet: AI
> recreation shots (needs Higgsfield or similar; never a fake face of a real person without that being Tal's call), music track
> change at the act change, the Arabic gold line.
>
> **HOUSE LOOK, 2026-11-23 night (overrides the caption and ending rules below).** Tal sent his own two finished Social
> Accords edits as THE look: *Oasis of Peace* and *Dr. Yahunda V3* (`assets/references/refs-2026-11-23b/oasis`, `/yahunda`;
> analysis `ANALYSIS-house-style.md` when it lands), plus 14 reels (`ANALYSIS-ai-stories.md`, `ANALYSIS-diploact-tal.md`,
> `ANALYSIS-social-accords.md`). What is built into `ai-story-kit/podcast.py` and `engine.py` (LOOK "deploy"):
> - **Captions:** white sentence-case Inter 600 ~60 px, soft shadow, **centred at ~60% height**, built word by word; each word
>   appears on its own start and slides up 24 px over 0.25 s (DiploAct's measured motion: no scale, no fade). One gold key word.
> - **Title words / punch blocks / kinetic items:** Anton (upright heavy condensed caps), like his "IS NOT", "THEY BUILT THIS VILLAGE".
> - **Logo:** the THE SOCIAL ACCORDS wordmark top right (Tal may send a new logo file).
> - **Ending:** his gold SA logo outro, **1 s** (Tal 2026-11-26: "the ending screens should only be one second"; was 5 s), joined after the render (`append-outro.sh`; `queue.sh` renders one project at a time).
> - **B-roll:** every shot on its word (LESSONS 252). Places: `geo` maps with the place named in gold. A photo of the speaker while
>   he talks: `inset` (small framed photo). Contrast lines: `sides` (left dark / right light). Pride lines: `flag`. Opening: `OPEN`
>   punch-in with flash + hit. No cream wash between shots.
> - His Yahunda edit uses AI recreations of the subject's own story (prison, release, family) between interview bites, flash and
>   light-leak transitions, a small sentence line with ONE big condensed key word stacked under it (GANGSTER, 24 YEARS, LOVE).

Tal, 2026-11-23: *"I would like to do some high quality podcast clips. It's very viral nowadays
... you see how they take like the real video, and then they just do like nice captions over
it. You see how they did sound effects? ... with hyperframes, create nice motion graphics and
storyline based on my social accords logo."* His podcast sources (12 of them, with timestamps)
are in `Downloads/Tal-podcast-and-reference-library-22-Nov-2026-*.pdf`.

**Route here** when the source is someone else's long interview or podcast and the cut is ONE
speaker's best minute. When a narrator joins the guest's lines into a story, use
`ai-story-reel.md` section 0c (the DeployTLV "THE STORY" look) instead.

## 0. RE-STUDY, 2026-11-23 evening: this section OVERRULES everything below it

Tal, after Dalia, Mosab, Imam, will.i.am and Faiq: *"I feel like you're doing a bad job at editing
videos ... analyze everything ... then look at other videos in every account I sent you."* (LESSONS 250)

**What was studied.** 25 reels from 11 accounts, reading frames, frame strips, spectrograms and
Demucs-separated music stems:
- all 14 reference reels in his podcast PDF;
- 11 more reels from DiploAct, Being Jewish, BJE Alliance and DeployTLV.

The full write-ups are in `assets/references/podcast-refs-2026-11-23/ANALYSIS-*.md`, with the brief in
`STUDY-BRIEF.md` (not in git). Nobody listened to the audio: the sound findings come from levels and
spectrograms.

**Our five builds against the references.** The numbers are measured.

| | the references (every high-like reel) | our five builds |
|---|---|---|
| voice | **100% the real person.** No AI narrator in DiploAct (6 reels), Being Jewish (4), BJEA (2) or the other 8 | George narrator on 6-7 segments, about half the runtime |
| how much of the clip | Mosab 47K = **one continuous passage** (our own source, 2530-2581 s) with pauses trimmed. will.i.am 73K runs on to the payoff | stitched from 3-4 separate moments; will.i.am stops 30 s before its payoff (Psycho Killer syllable "math", source 175-205 s) |
| A-roll frame | **full-bleed 9:16 crop**, face in the upper-middle third. BJEA alone uses a 16:9 window on a blurred copy of itself | "tall50" window under a 200-330 px dark/blurred band, plus a gold name strip on every clip |
| face holds | Being Jewish holds 12-18 s; BJEA 17 s; Iran Alive 10-18 s; DiploAct cuts fast but almost all of it is real footage | never past 3.2 s |
| B-roll | **real, and mostly moving:** banners whose printed words are the spoken words, the named person, articles with the spoken sentence highlighted as it is said. **0 AI images in about 150 DiploAct shots and 6 DeployTLV reels** | 17-24 s of AI paper collage per build (21-44%), used as metaphor |
| proof | every number sits on a dated clipping or screenshot laid over the moving picture, with the outlet name | our own big title cards, no outlet |
| transitions | hard cuts. DiploAct: a 3-5 frame cream wash or a 10-13 frame light leak at the hook boundary | a whip on most cuts (Faiq 25 of 35) |
| captions | small: about 2-3% of frame height, white, no outline. Being Jewish: 1-word white caps with a 1-frame fade. DiploAct 2026: sentence case, left-anchored at y about 0.60, built word by word, one yellow key word, italic for quoted speech | about 4.5% (3x bigger), gold caps key words, a snap SFX on every gold word |
| SFX | Being Jewish and BJEA: **none** on cuts. DiploAct: whooshes only on its washes/leaks, and clicks only in its 4-frame flash montage | 52-59 per video (whoosh + mg_snap + pop + boom) |
| music | Being Jewish and BJEA: **none under the talk** (BJEA gaps -54 dB); the real songs only where he names them. DiploAct: a bed that **follows the story** (drops out under the hardest line, turns to a held chord under the long hold, swells after the hook). Others: none | a flat bed under everything |
| ending | cut on the strongest line, 0.2-0.5 s after the last word, often a callback to the hook | a 3 s card with a strike-through word and a follow line |
| length | Mosab 45 s of talk; DeployTLV 48-60 s | 71-82 s |

**The rules from now on**, for a podcast or interview clip:
1. **Find the passage the reference used** in our source, and run it whole: one argument, pauses
   trimmed, in its own order. Narration is only for when there is no such passage, and then
   section 0c below applies.
2. **Crop the A-roll full-bleed** (`"full"` framing). No band, no window, no gold strip. The name tag
   appears once, on the first clip, and wipes in.
3. **Let the face hold** while the person is doing the work: 10-18 s is normal.
4. **B-roll only where it proves or names something:** real footage of the named thing, the printed
   words, the article with the sentence highlighted as it is spoken. **No AI collage in a podcast
   clip.**
5. **Small captions:** about 2.5% of frame height, white, a soft shadow at most, 1-3 words, sitting
   in the same place throughout. Gold for at most one key word per line, with no sound on it.
6. **Sound:** no SFX on ordinary cuts. Music only where the story moves (a hook swell, a drop-out under
   the hardest line), or none at all. A song the person names is Tal's call, because of rights.
7. **End on the line**, with no strike-through card. The THE SOCIAL ACCORDS wordmark stays on
   throughout, so the reel needs no end card.
8. **Open on a claim or an answer, never a question.** The low-like reels open on a 9 s host
   question.
9. **The like gaps are confounded.** The big reels were 49-75 days old and the small ones under 5
   days, and topic and account reach also differ. Treat these as craft rules, not proven drivers.

**How it gets built (from 2026-11-23 evening):**
- **Engine:** `system/projects/ai-story-kit/podcast.py`. Its header lists every option.
- **Worked examples:** `system/projects/podcast-drphil/v1/clip.py` has our own map, kinetic and punch animations in place of the show's B-roll. `podcast-mosab/v1/` and `podcast-william/v1/` are the other two (will.i.am has a held HEADLINE and Demucs-cleaned audio).
- **Rules:**
  - Pieces are frame-exact (LESSONS 251).
  - Captions are timed on the cut's own audio.
  - Chain the build and the render with `&&`.
- **AI-voice stories in the corrected DeployTLV look:** use `engine.py` with `LOOK = "deploy"` in story.py. Examples: `ai-story-imam-abubakar/v2/` and `ai-story-wasi-mohamed/v1/`.

**Corrections to the 2026-11-23 morning recipe below:**
- "A whoosh on most B-roll cuts (23 of 32)" came from a full-mix test that fails its control: random
  times score 54-61%.
- "Bed 15-25 dB under the voice" is wrong. Separated stems measure 6-12 dB.
- No low boom at the reset (R4). Captions build word by word rather than hard-cutting on as phrases,
  and since 2026 they are left-anchored at about 0.60.
- The name tag lands on the first presenter shot after the hook (6.96 s), not at about 3 s.

## What was measured (2026-11-23, all four from @diplo.act / DiploAct)

Copies, sheets, hook strips, `words.json` and detail stills, none in git:
`assets/references/ig-DfLPQ-9kXWe/` (Dalia Ziada), `ig-DfIkFJ-oR6S/` (Amjad Taha),
`ig-DezNk6biQ5d/` (imam, San Diego), `ig-DaxyCl-kjV3/`. Measured by a reference-analyzer
subagent, which looked at contact sheets, about 40 full-size stills and spectrograms.

| | R1 Dalia | R2 Taha | R3 imam | R4 |
|---|---|---|---|---|
| length | 48.9s | 67.6s | 36.9s | 55.5s |
| likes | 19.6K | 90.4K | 10.0K | 9.7K |
| shots/min | 29 | 20 | 29 | 28 (plus punch-ins) |
| median shot | 1.38s | 2.09s | 1.94s | 1.15s |
| wpm | 173 | 161 | 129 | 204 |

Every pause is cut out with jump cuts: no gap over 0.16s in R1 or 0.44s in R4, apart from the
hook transition.

**Tone warning:** these are political advocacy reels (riot and fire B-roll, menacing quotes).
Take the grammar, not the menace. Social Accords stays warm (CLAUDE.md 0).

## The recipe

1. **Hook, 3-6s: a cold open on the guest's single strongest sentence,** often lifted from later
   in the clip and paid off again later. Hook captions are a separate style: left-aligned at
   about x 8%, building word by word, with the key noun about 2x size, bold, in yellow (#F5C518;
   ours is gold #FACC27).
2. **The reset:** 6-8 B-roll flashes of about 4 frames each, then a warm light leak of about 10
   frames with a riser into a low boom (R1: riser 5.9-7.4s, hit at 7.5s). R4 uses a hard cut.
3. **Body:** the 16:9 source **cropped full-bleed to 9:16 on whoever is speaking**: no split
   screen, no blur fill, no letterbox. Alternate a 3/4 wide with a front close-up about 10%
   tighter at the cuts. At most one snap punch-in (about 35%, 2 frames of zoom blur). The host
   appears rarely: one reaction, or the question that sets up the last line.
4. **Captions:** sentence case, bold geometric sans (Inter Bold look), white, centred, centre at
   about 70% of the height, small (56-60px at 1920), soft shadow, no outline or box. A phrase
   of 1-7 words hard-cuts on with no pop and no karaoke. One yellow key word now and then.
5. **Name tag at about 3s:** an off-white label with a yellow square accent at its top left,
   name in dark bold with a grey role line under it, on the left at about 60% height.
6. **B-roll on nouns, 40-50% of the runtime:** a church on "Christian", a campus on
   "university". Archival footage is warmed and grainy, with a tiny white **source tag** at its
   bottom left ("Tahrir Square / February 2011"). There are also photo-collage cards (B&W prints
   with torn edges on charcoal, under one big hook-style word) and a tag stack at the top left
   that grows by one per beat.
7. **Sound:** a quiet dark drone bed the whole way through, about 15-25dB under the voice. A
   whoosh on most B-roll cuts (the 5-16kHz band jumps at 23 of 32 cuts in R1). No dings on
   captions.
8. **Ending:** cut on the punchline, with the last word 0.5-1.4s before the end. No CTA and no
   end card (ours keeps THE SOCIAL ACCORDS wordmark on throughout).

## Our version

- The THE SOCIAL ACCORDS wordmark sits where their "A" watermark does, on every frame.
- Gold #FACC27 replaces their yellow.
- Captions are measured to fit and checked against the rendered file (`selfreview.mjs`,
  `caption-sync.py`). For their copy of the source, take timings from the source itself, never
  from their reel.
- Rights (CLAUDE.md 1): the source is someone else's interview. Tal asked for exactly this
  (2026-11-23, and LESSONS 105 on real clips of the subject). Credit the show on screen, as a
  name-tag line or source tag ("HERE I AM WITH SHAI DAVIDAI"). Translate and fact-check any
  claim the narration adds.
