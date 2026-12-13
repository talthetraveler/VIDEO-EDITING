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

---
# V4 — Tal's notes on V3 (2026-12-10)

Deliverables (V1-V3 kept): `IMAN_V4_REVIEW.mp4`, `IMAN_V4_REVIEW_chat.mp4`, `.qa.json/.qa.jpg`; frame sheets in
`_review/IMAN_V4_frames_*.jpg`. Specs: V3 kept as `broll-v3.json`, `edit-v3.json`, `tools/*-v3.py`; matte windows V3 times kept
as `A:/.../matte/windows-v3.json`.

## Glitches found and their causes (measured on the rendered files, then fixed at the cause)
| # | where (V3) | what Tal heard / saw | cause | fix |
|---|---|---|---|---|
| 1 | 2.6 s, "whipped 74 times" | "the word cut out" | the beat-1 out-point came from a WhisperX word end that had COLLAPSED ("74 times." squeezed into 0.5 s); the source has 530 ms more speech (2.81-3.71) in the "pause" the edit removed. Re-transcription of the render heard "whipped seventy-" | `tools/boundaries.py` measures every removed gap for speech energy; beat 1 now ends at 3.88 |
| 2 | 46 s, "280 years of prison" | "two hundred 80 years" | same: 1040 ms of speech (50.02-51.43) cut; render heard "two hundred and some". The counter-tick SFX of the big number also ran over it | beat 13 ends at 51.66; no tick SFX on big numbers; 280 YEARS held over the whole phrase |
| 3 | whole film | lip-sync and joins | build-edit encodes every beat's audio to AAC separately and concatenates: the voice drifted +21 ms -> -168 ms against the picture across the film (cross-correlation vs the source), a hard drop-out at 9.19 and clicks at joins | `tools/aroll.py`: the A-roll in ONE ffmpeg graph from the source, frame-exact trims, 8 ms fades only at real cuts; drift now +5 ms constant at every beat checked |
| 4 | 12.7 and 14.55 s, RFE/RL article | "on prescriptions, there's a glitch" | each page started with a 6-frame scale drop-in, and the second part of the SAME article cut in with its own drop-in: a jump; plus the drift above | pages start still; the two parts of the article are joined by a vertical whip (reads as a scroll) |
| 5 | 9.2 s (V3 QA) and 11.05 | small | beat-4 tail clipped 70 ms of "12." | beat 4 ends at 11.40 |
| 6 | 65.8 s | small | beat 18 started 30 ms into "Singing" | starts at 65.62 |
| 7 | 16.3 s etc. | "No one's ..." | cut-out entrances slid in over 6 frames with a cubic ease: most of the move happened on frame 1 (a jerk), and slide-ins left 2-4 frames of empty backdrop at 71.2, 82.6, 92.9 | cut-outs now cut in (c07 rises in on purpose, smoothstep over 10 frames) |
| - | 17.3, 69.9 s etc. | (qa-gate soft "clicks") | measured: the same transients are in the SOURCE at the same words ("prescriptions", "sick") - consonants / mic, not edits | left as recorded |

Word check on the V4 A-roll (Groq on the render vs the source words): all 292 words heard, including "seventy-four
times" and "two hundred and eighty years of prison". selfreview still flags beats 1 and 13 ("silence after the last
word") because it reads the same collapsed WhisperX word ends: the energy measurement and the re-transcription both show
speech there. Not a defect; the instrument is wrong on these two (LESSONS 53).

## Tal's notes -> what changed
1. Glitches: the table above; swept the whole film (every removed gap, every join's sync, a 15 fps strip across every
   cut, every qa-gate click attributed).
2. "I'm a Christian from Iran. Just put a cross ... we don't even need a background": his real footage, no cut-out, no
   backdrop; a simple gold cross pops in beside his head; the serif title stays.
3. "We don't need the shot there of all the people leaving": the walking cut-outs are gone; "After being tortured, he
   found out his life was in danger, so he had to" is on his face; "escape Iran with his family" = the paper map and the
   dashed route only.
4. "We don't need the name withheld": tag removed; the face stays pixelated + blurred, AI ILLUSTRATION label kept.
5. "Because the regime goes [after anyone] - show his face": the Evin card is gone, his face carries the line.
6. "Two hundred 80 years": glitch 2 above.
7. "That face looks weird in a little circle": no circles anywhere. On "It's not just Iran" he rises in as a cut-out at
   the bottom of the paper world map; the three circle portraits on "use our voice" are taped square prints.
8. "In the Nigeria ... show an article": two real AP articles as taped prints on paper, key line in gold:
   "Survivors of Nigeria's Plateau attacks say soldiers failed to help as gunmen killed dozens" (9 Dec 2026, the photo of a
   wounded victim left out) and "Gunmen abduct over 150 worshippers from 3 churches in Nigeria" (19 Jan 2026). The Reuters
   link (13 Nov 2026) is blocked to headless browsers ("Access is temporarily restricted") - not used.
Also: flag pops carry no name label (no text at the top while captions run); film is 94.3 s (+3.4 s of restored speech).

## V5 (2026-12-13) - Juan's cut as the bar ("how can we make ours better than his")
Files: `IMAN_V5_REVIEW.mp4` + `_chat.mp4`; plan `v5.json` (written by `tools/v5make.py`, every beat has a `why`);
renderer `tools/v5seg.py` (segments + RGBA overlays), compositor `tools/v5comp.py` (broll-comp + overlays), captions
`tools/v5captions.py`. V4 specs kept as `edit-v4.json`, `broll-v4.json`, `phrases-v4.json`, `titles-v4.json`,
`tools/render-seg-v4.py`, `broll-comp-v4.py`, `aroll-v4.py`. The A-roll is V4's one-pass `IMAN_V4_RAW.mp4`, unchanged (no word
clipped, sync +5 ms).

**The A: drive was offline all session.** Source, V1-V4 B-roll, matte, music folder and the Frame.io transcript cache all
live there. Rebuilt from C: + the web: B-roll re-fetched (yt-dlp sections, Commons originals, web captures) into the session
scratch folder; the matte for the world map re-made with u2net_human_seg (`tools/matte-v5.py`); music from levelled copies
already on C:; the transcript for phrase-captions rebuilt from filmwords + the Groq pass (`tools/v5captions.py`) and read
through a copy of phrase-captions pointed at a scratch cache (the system script was not touched). selfreview.mjs could not
run (it reads `_frameio/cache/discover-index.json` on A:).

What changed (Juan + Tal's notes to Juan):
- Iman on his REAL footage for every on-camera line; no cut-out backdrops. V4 designs kept: the escape map (now a dark news
  map, Iran red, a route drawing out with a moving dot, lion flag on "Iran"), the world map with Iman rising at the bottom
  (true cut-out, no circle), the blurred AI print on paper (taped).
- Red-box titles on the word: WHIPPED / 74 TIMES, NO ONE IS TALKING / ABOUT THIS., LASHES / 50 TIMES, 250 CHRISTIANS /
  IN IRAN (Juan's "AND IRAN" corrected to what Iman says), 280 YEARS / OF PRISON, SILENT. Gold now only in the SA outro (and
  the yellow cross Tal asked for on V3).
- Flags on country words: lion-and-sun on "In Iran" (with IN IRAN big), "from Iran", the escape map and the world map;
  Afghanistan (2013-21 republic flag), Nigeria, Myanmar, Sudan.
- B-roll on nearly every line; articles on white with a yellow highlighter sweep (Al Jazeera, UNICEF 2.6 M girls, RFE/RL
  names + hospitals + prescriptions, Reuters card over Parastoo); V4's two AP Nigeria cards (torn/taped) over Reuters'
  emptied church; a destroyed church for Myanmar; Sudanese walking out (VOA).
- Numbers short and fast, then a big graph: 250 CHRISTIANS over a row of anonymous blurred faces (drawn), the Article18
  graph (arrests 134/166/139/254, prison years 43/263/280), 280 YEARS on Evin.
- Emphasis on "no one is talking about this": punch-in, the music cuts out on "and almost", a boom on "no one", red words.
- SFX on "And now?" (punch-in + hit). Better Parastoo shots (close-ups from her concert). A Bible on "a Bible". Afghan women
  on "your own name". Tal's own films on "humanity" / "different faith". Ending: the real @thesocialaccords profile over
  him, a grid of real SA posts flying in, the website with its address highlighted, the address pill on "Let's use it for
  good", 1 s gold outro.
- Music: Hand Covers Bruise drops out for the emphasis, returns on "I'm a Christian", stops dead on "silent", and the
  Eternal Sunshine theme carries the thesis and the call.

Fact caveats added: Iman says "250 Christians ... were sentenced to a collective 280 years". Article18's 2026 report: 254
were ARRESTED in 2025; 280 years is the combined sentence of those SENTENCED (96 vs 73 - the report's own sentence is garbled
about which year had which). The graph says "arrested" and "years of prison", which is what the data is.

V5 gates (on the rendered file, 2026-12-13 17:37 build):
- qa-gate: PASS, 0 hard (flash_cuts ok on 47 cuts, -14.5 LUFS, -1.9 dBTP, logo 0.918, 0 black, no duplicates).
  Soft: caption_sync 91 captions / 89 % on words / 3 over silence; audio_clicks 17.31 46.7 47.5 49.7 69.89 87.4 are all in
  the untouched A-roll too (audioscan on IMAN_V4_RAW: 17.3 46.69 47.5 49.69 69.88 87.39 = his consonants), 65.17 is new
  (in the piano bed, not the voice); legacy title heuristic.
- min-shot: only the 1 s gold outro. First build FAILED flash_cuts (19 short shots): see LESSONS 2026-12-13 V5.
- Words: Groq on the render heard 292 of 292; the 8 "not matched" rows are matcher timing slips (each word is present
  within 0.5 s). "After" (28.1) was dropped by the whole-file pass on the first build and confirmed present on a snippet.
- 15 fps strips at all 47 cuts looked at (scratch v5cuts/cuts_0-3.jpg); frame sheets `_review/IMAN_V5_frames_0/1.jpg`.
- Pace 29.6 cuts/min detected (Juan ~35), median shot 1.63 s.
