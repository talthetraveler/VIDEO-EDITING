# iman-social-accords — NOTES (Review V1, 2026-12-10)

FORMAT: voiceover-broll (talking to camera + B-roll) — confidence HIGH. Model: Tal's own "Dr Jonna V6" (structure),
"Levels of editing" (finish), Montana "Human Right v3" (SFX / VFX energy).

## Deliverables (nothing uploaded, posted or committed)
- `IMAN_V1_REVIEW.mp4` — 1080x1920, 30 fps CFR, h264 yuv420p tv/bt709 + AAC 48 k, 92.0 s (91.0 s film + 1.0 s gold SA outro),
  SA logo top right (170 px, y 190). `IMAN_V1_REVIEW.mp4.qa.json` + `.qa.jpg` from qa-gate.
- `IMAN_V1_REVIEW_chat.mp4` — 720x1280 preview, < 30 MB.
- Intermediate films (kept for a fast revision): `IMAN_V1_RAW.mp4` (A-roll only), `IMAN_V1_BROLL_RAW.mp4` (+ B-roll, leaks,
  SFX, music, key lines), `IMAN_V1_BROLL_INS_RAW.mp4` (+ motion inserts), `IMAN_V1_BROLL_CAP.mp4` (+ captions).
- Specs: `edit.json` (A-roll beats + 12 inserts), `broll.json` (36 segments, 4 leaks, 19 SFX, 2 music cues, 9 key lines),
  `phrases.json` (caption wording; the key-line words are left out so nothing doubles), `SCENE-PLAN.md` (generated),
  `SOURCES.md`, `AI-SHOTS.json`, `filmwords.json`, `cues.json`.

## Pipeline (each step re-runnable; rebuild only what changed)
```
node system/scripts/build-edit.mjs iman-social-accords      # A-roll: set edit.json "out" back to IMAN_V1_RAW.mp4 first
python tools/render-seg.py broll.json [--only id,...]         # B-roll segments (cached by spec) -> A:/CLAUDE WORK/studio-data/iman-broll/segs
python tools/keylines.py                                       # key lines + phrases.json from the aligned words
python tools/broll-comp.py broll.json                          # -> IMAN_V1_BROLL_RAW.mp4
node system/scripts/apply-inserts.mjs iman-social-accords --stills
python system/scripts/phrase-captions.py iman-social-accords
python system/scripts/stamp-logo.py IMAN_V1_BROLL_CAP.mp4 IMAN_V1_REVIEW_LOGO.mp4 --width 170 --y 190
ffmpeg ... aresample=192000,alimiter=limit=0.79 ...            # true peak < -1 dBTP (stamp-logo's AAC pass overshot to -0.3)
```
(The full chain is the scratch script `chain.sh` the agent used; the commands above are it.)

## What I actually did (CLAUDE.md §1 Honesty)
- Transcribed the take with Groq (audio only, this is Tal's own footage) and WhisperX-aligned it locally.
- References: analysed locally only (no upload). Human Right: 135 frames + transition strips; Dr Jonna V6: 80 frames;
  Levels: 84 frames. Local faster-whisper for their words.
- Looked at: contact sheets of the source, every downloaded clip, every rendered segment, every insert still, and the
  final file at 2 fps plus ~50 full-size stills (opening, each insert, each changed shot, the last 3 s).
- I cannot hear. Every sound statement is a measurement.

## Story decisions
- The take's own first line is the strongest hook ("In Iran, a woman was just whipped 74 times."), so no restructure; the
  tightening only removed dead air (98.3 s -> 91.0 s; 2.1 s after "prison.", 1.5 s after "74 times", 1.06 s before the thesis).
- 25 A-roll beats, jump cuts alternating 1.0x / 1.15x (1.18x on "And the world is silent.").
- His face alone is on screen ~20 % of the film (the speaker-in-front-of-a-print splits counted as covered); the
  moments it stays are the turns: "Her crime?", "no one is talking about this", "the world is silent", the thesis lines,
  "Let's use it for good".
- Music: a tense bed to the silence, a hard cut + deep boom on "silent", a swelling one for the call to action.

## Cut vs references (same instruments: scdet >= 8 merged 0.25 s; CenterFace face > 25 % width at 4 fps)
| | Iman V1 | Dr Jonna V6 (Tal) | Human Right v3 |
|---|---|---|---|
| length | 91.0 s + 1 s outro | 79.5 s | 135.4 s |
| cuts/min | **31.0** (47 cuts in 91.0 s; the jump cuts inside A-roll runs count) | 33.2 | 34.1 |
| median shot | **1.80 s**, 15 % < 1 s, 58 % < 2 s | 1.50 s, 29 % < 1 s | 1.20 s, 41 % < 1 s |
| face on screen (instrument) | **<= 34 %** (counts the split shots, where his face is large) | <= 32 % | <= 43 % |
| face alone (from the plan) | 20 % (18.2 s of 91.0 s) | — | — |
| web pages (near-white) | 2 % (the pages carry a dark caption band, so most read as B-roll) | 0 % | 25 % |
| bed | continuous (0.1 % silent frames); frames between words 8.3 dB under the speech median | continuous, 4.7 dB | continuous, 2.3 dB |
| SFX | 40 placed (19 B-roll cues + 21 insert cues), each at voice LUFS - 7 dB minus its loudest 50 ms | not measured | not measured |
| min-shot | every shot >= 1.2 s except the 1.0 s outro | 29 % of shots < 1 s | 41 % < 1 s |

Iman is a touch slower than both (31 vs 33-34 cuts/min, median 1.8 vs 1.5 s) because Tal's 1.2 s minimum-shot gate is
hard in qa-gate and both references break it; it carries more designed graphics than either (12 motion inserts, 9 key
lines, 8 prints/splits, 6 highlighted pages).

## Known weak points / judgement calls
- `split` is NOT a cut-out: no matting model here, so his own frame is scaled into the lower part with feathered edges
  and the print sits over the top of it.
- min-shot: every shot >= 1.2 s except the 1.0 s outro (house rule). To get there the thesis triple is picture-picture-
  picture-face instead of picture/face alternation, and the Myanmar / Sudan run is two shots, not four.
- Two flags (Myanmar, Sudan) are stacked mid-frame: the flag-pop component always centres its label, so side-by-side
  flags collided (component limitation, not fixed: other agents have uncommitted edits in components.mjs).
- The Afghanistan map shows the Afghan (Republic) tricolour from the map engine; Iran's map has no flag on purpose.
- `counter` (3,490 killed in Nigeria) was removed after Tal's "no text top and bottom" note; that number is not on screen.
- Captions over the white web pages and the paper prints sit on a soft dark band (never white on white).

---
# V2 — "Bro use the alliance level edit on Iman" (2026-12-10)

Deliverables (V1 kept untouched): `IMAN_V2_REVIEW.mp4` (1080x1920, 30 fps, 92.0 s incl. 1 s outro, logo top right),
`IMAN_V2_REVIEW_chat.mp4` (720x1280, 13.1 MB), `.qa.json` / `.qa.jpg`. Specs: `broll.json` (V2; V1 kept as `broll-v1.json`),
`edit.json` (V2 out + inserts; V1 kept as `edit-v1.json`). Intermediates `IMAN_V2_BROLL_RAW / _INS_RAW / _CAP.mp4`.

## What changed
- **True cut-outs:** `npx hyperframes remove-background` (CPU, ~1-1.5 fps) on a ZOOM-FREE rebuild of the A-roll
  (`tools/flatfilm.py`; the 1.15x jump-cut frames cut his hair at the top edge). 12 windows, 25.3 s, matte on A:
  (`matte/windows_matte.mov`). Hair edges checked on full-size stills: clean. Side edges of his frame are faded (his
  shoulders run off the source frame). Dark-room A-roll left in the film: only the 2 s glitch on "loud, evil voices".
- **Backdrops** (`tools/backdrops.py`): violet, magenta, night gradients; parchment with torn strips and stains; newsprint
  printed with the stories' real headlines, faded.
- **New kind `comp`** in `render-seg.py`: backdrop + prints / circle portraits / framed videos placed around and BEHIND the
  cut-out + collage maps (Natural Earth) + dashed animated routes + cut-out figures.
- **Paper collage** for the uncle's escape (no footage exists): Iran on a paper map, a dashed route out, real people with
  suitcases cut out of the FRANCE 24 Meghri-crossing clip walking across it. Replaces V1's border clip + Iran map fly-to.
- **World map + circle portrait** on "And it's not just Iran": the four countries of the next lines in red, Iman speaking
  inside a circle.
- **Circle portraits** around him on "use our voice" (the Malawi man, Parastoo, Tal + Nakwan).
- **Framed video windows**: the Nigeria vigil on the night gradient, the Kaduna church on paper.
- **Myanmar:** Tal's CSW link: Htingnan Kachin Baptist Church, Banmaw, burning (Oct 2026); the 2015 camp photo is gone.
- **Flags:** Myanmar on its own beat (53.6-54.7), Sudan on its own beat (54.7-56.5), each centred at y 0.30.

## QA (rendered file)
qa-gate PASS (0 hard): -14.6 LUFS, -1.9 dBTP, 0 black frames, logo found (score 0.978), no duplicate shots. min-shot: every
shot >= 1.2 s except the 1 s outro. selfreview: no boundary problems. caption sync: 83 captions, 82 % on-words, 3 over
silence (soft, same 3 as V1), open error 0.06 s.

## V2 vs the Alliance reel (same instruments)
| | Iman V2 | Alliance | Dr Jonna V6 | Iman V1 |
|---|---|---|---|---|
| cuts/min | 29.0 | 34.7 | 33.2 | 31.0 |
| median shot | 1.87 s | 1.20 s | 1.50 s | 1.80 s |
| face > 25 % width | 32 % (now cut-outs, not the dark room) | 18 % | 32 % | 34 % |
| dark-room A-roll | ~2 s (glitch only) | — | — | ~18 s |

Device by device:
| device | Alliance | Iman V2 | still weaker |
|---|---|---|---|
| cut-out subject on gradient / paper | yes, still photos | yes, LIVE talking cut-out, 12 windows | always the same chest-up centred framing; soft faded shoulders; no poses or props |
| gradients | violet / magenta with watercolour leaves | violet / magenta / night with ink blooms + grain | no leaf / watercolour texture |
| parchment | torn edges, tape, stains | torn strips, stains, newsprint variant | no tape, prints have no torn edges |
| paper-collage scenes | 3 (flag maps + walking man, sun + graves, armchair + props) | 2 (escape map + route + walkers; red world map) | fewer, simpler, no illustrated props |
| prints / framed videos / poster | many | 7 prints, 2 framed videos | — |
| circle portraits | 1 (slides in) | 4 (one live) | ours pop in, no slide |
| highlighted article screenshots | 1 | 6 | — |
| mixed type | italic serif + bold sans TITLES at the top | Georgia bold italic + Anton KEY LINES in the caption band | no top titles (Tal: never top + bottom text) |
| transitions | 4 white flashes into warm leaks, 1 upward wipe | 4 warm leaks | no white-flash punch, no wipe |
| pace | 34.7 / min, 1.2 s | 29.0 / min, 1.87 s | slower: the hard 1.2 s gate + longer cut-out holds |
| bed | loud (2.9 dB under voice) | ~8 dB under | quieter by choice (Tal's "well below dialogue") |

---
# V3 — "I need to fix up the Iman video": V2 taken the full way into the Alliance look (2026-12-10)

Deliverables (V1 and V2 kept untouched): `IMAN_V3_REVIEW.mp4`, `IMAN_V3_REVIEW_chat.mp4`, `.qa.json` / `.qa.jpg`.
Specs: `broll.json` = V3 (V2 kept as `broll-v2.json`), `edit.json` = V3 (V2 kept as `edit-v2.json`). Tools changed:
`render-seg.py` (V2 copy kept as `render-seg-v2.py`), `broll-comp.py` (V2 copy `broll-comp-v2.py`).

## What changed from V2
- **Poses vary** (never the same centred chest-up twice in a row): right third, left third, small and alone, big
  chest-up punch, circle; he slides or pops in. Placement by eye line (`facey`), with the cut at his chest faded.
  Long talking stretches are split into two poses with a whip between them (17.70, 39.70, 69.30, 81.10).
- **Prints get torn edges, masking tape and paper grain** (`_paperize`), everywhere a photo or video is framed.
- **4 collage scenes** (V2 had 2): Afghanistan (map + taped schoolyard video print + a yellow AGE 12 stamp on "12",
  replaces the map fly-to + full-bleed schoolyard), the escape route, the red world map with Iman in a circle, and a
  Social Accords scrapbook page (the mark + two taped prints from Tal's films; replaces the website page).
- **Transitions:** white flash into a warm leak at 4 chapter turns (16.30, 41.30, 59.05, 70.52), a torn-paper wipe at 3
  (6.02, 49.11, 77.26), real directional-blur whips on 7 cuts; each with its SFX (flash pop / paper flip / short whoosh)
  at the house level, voice LUFS - 7 dB minus the cue's loudest 50 ms.
- **Serif chapter titles at the top** (Georgia italic small line + Montserrat ExtraBold line, gold #FACC27 key words):
  "In Iran, / a woman was just", "In / Afghanistan,", "I'm a / Christian from Iran", "And it's not just / Iran.",
  "I joined / the Social Accords". Each is the words he says at that moment; the captions are OFF while a title shows
  (Tal's rule: never top + bottom text). The IMAN lower third is gone (the title carries the identity).
- **Colour grade** (Tal today: NAS-daily look): S-curve `curves=0/0 .25/.21 .5/.5 .75/.81 1/1`, saturation 1.2, slightly
  warm (`colorbalance rm +.035 bm -.035, rh +.02 bh -.02`), on the pictures only (type, captions, logo laid on after).
- **Music under every second:** the first bed now fades out over 1.4 s into the second, which starts at 58.30; the boom
  on "silent" stays.
- Kept: the uncle's AI face pixelated + blurred with NAME WITHHELD and an AI ILLUSTRATION label, logo top right, 1 s gold
  outro, -14 LUFS, every fact caveat above.

## Still weaker than the Alliance reel
1. **The cut-outs are video of a seated talking head.** Alliance cuts out still photos in varied, full-body poses with
   props; Iman is always chest-up holding a microphone, and his chest fades out (his frame ends there).
2. **Collages are simpler** - flat maps, prints, one stamp, walking figures. No illustrated props (Alliance's sun, graves,
   armchair, floating book) and no cut-out objects.
3. **Gradients have ink blooms and grain but no watercolour leaves.**
4. **Pace:** 33.0 cuts/min, median 1.63 s (Alliance 34.7 / 1.20 s; V2 was 29.0 / 1.87 s) - the hard 1.2 s gate keeps the
   median up.
5. **The bed** sits ~8 dB under the voice (Tal: "well below dialogue"); Alliance's is 2.9 dB under.
6. **The SA mark on the scrapbook page** has white "THE SOCIAL" letters that are faint on parchment.

## V3 QA (rendered file)
qa-gate PASS (0 hard): -14.6 LUFS, -1.8 dBTP, 0 black frames, logo found (0.948), no duplicates. min-shot: every shot
>= 1.2 s except the 1 s outro. selfreview: no boundary problems. caption sync (soft): 78 captions, 81 % on-words, 4 over
silence. Frame sheets looked at: `_review/IMAN_V3_frames_0.jpg`, `_review/IMAN_V3_frames_1.jpg` (2 fps, whole film).
