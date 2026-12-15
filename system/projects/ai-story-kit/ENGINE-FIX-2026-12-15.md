# ENGINE FIX 2026-12-15: the glitch gate (from AUDIT-2026-12-15.md)

Tal asked for the glitches in the AI explainer / AI story videos to be fixed. The audit found glitches in 51 of 54 titles. This pass
fixes the ENGINE so that those glitch types cannot be built again. Re-building and re-rendering each video is a separate, later step.

**engine.py, the shared gate tools and every story.py were NOT touched.** The ai-story-mashaly build was running at the time, so all
the work sits in `_next` copies. Swap them in once that build has finished:

| new file (ai-story-kit/ unless noted) | replaces | what |
|---|---|---|
| `engine_next.py` | `engine.py` | the engine with the GLITCH GATE (fixes 1-8 and the two later cases) |
| `srccuts_next.py` | (new helper) | each source clip's own cuts, its video-stream length and its dark frames, measured once and cached in `_cache/srccuts/` |
| `faces_next.py` | (new helper) | face boxes (CenterFace, two scales), cached in `_cache/faces/` |
| `facesheet_next.py` | (new tool) | face-box contact sheet: proof that a caption is placed off every face |
| `blackcheck_next.sh` | `blackcheck.sh` | adds a NEAR-black check (92 % dark for 0.5 s or more) |
| `append-outro_next.sh` | `append-outro.sh` | no outro judder, no audio drop-out at the join |
| `system/scripts/make-outro_next.mjs` | `make-outro.mjs` | builds the outro without judder (cached as `_brand/outro2-*.mp4`; never deletes `outro-*`) |
| `renderq2_next.sh` | `renderq2.sh` | renders only a folder that passed the gate; uses the two `_next` scripts above |

How to swap them in: rename each `_next` file over the file it replaces, and fix the names it calls. `engine_next.py` imports
`srccuts_next` and `faces_next` (keep those two names, or rename the imports). `renderq2_next.sh` calls `append-outro_next.sh`
and `blackcheck_next.sh`, and `append-outro_next.sh` calls `make-outro_next.mjs`. `qa-gate.mjs` runs `blackcheck.sh` by name,
so the upload gate picks up the near-black rule once `blackcheck_next.sh` becomes `blackcheck.sh`. `renderq2_next.sh` accepts any
gate stamp whose version starts with `2026-12-15`.

## How the gate works

`engine_next.py` behaves like `engine.py` until it is about to write anything. Then it prints

```
GLITCH GATE 2026-12-15.1: <n> refused, <m> notes
  NOTE    ...   (every automatic fix, and why)
  REFUSED ...   (what is wrong, where, and what to change)
```

If anything is REFUSED, it does not write `index.html` or `timeline.json`. Instead it writes `_GATE-REFUSED.txt` and exits with 1.
On a pass, `timeline.json` gets a `"gate"` stamp: the version, sha1 of story.py, sha1 of index.html, the final in-point of every clip,
and the notes. It also writes `_facegate.json` for `facesheet_next.py`. `renderq2_next.sh` refuses to render a folder unless that
stamp is there and both hashes still match. A changed story.py or a hand-edited index.html means "rebuild first".

**The gate only auto-fixes B-roll.** A `b_*` bite (lip-synced to the voice) is never moved. It is refused with a message that
says what to change.

### New story.py shot flags

These are escape hatches. Use one only after LOOKING at the frames, and never out of habit:

- `cutok`: the "source cut" in this shot is real camera motion or a designed punch-in (e.g. Hedy's doc_88 / doc_case punches).
- `jumpok`: this repeat or jump inside the same clip is intended.
- `darkok`: a near-black picture is allowed, but ONLY if the shot carries text from its first frame (`title:`, `num:`, `count:`,
  `check:`, `card:`). `darkok` on its own is still refused.
- `capok`: leave this shot out of the caption-on-face check.

No new field is required. Changed meanings:
- `x = "strip"` / `"strip30"` no longer makes a strip. It makes a full-frame shot. The number is the fallback crop x when no face is found.
- `count:cap||0..N` no longer starts at 0 (see fix 5).
- `flash` / `bigflash` / `wflash` keep their sounds but no longer draw anything. `whip` keeps its scale pop and whoosh but loses the white veil.

## The fixes, each with its control test

Every test ran on COPIES in the scratch folder `C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/enginefix/`
(`stories/<slug>` = a copy of the real v1 folder; `plants/<name>` = a copy of Faiq with one planted defect in the COPY's story.py,
made by `plant_variants.py`). Nothing was rendered.

The instrument was checked first (LESSONS 53). The new source-cut detector compensates for motion: optical flow warps frame i
onto frame i+1, and a cut is a leftover that is more than 12 and more than 3x its neighbours. Results on known cases:
- A planted cut at exactly 1.000 s: found at 1.0.
- Hayun `meet.mp4`: the audit's inserted frames at 0.2, 0.43-0.47 and 1.2-1.3 were all found, plus more. A strip at 2.7-3.3 s
  shows they are real inserted frames.
- Shared Gold `h_face` / `h_run` (sprint and zoom, which plain frame difference scores 25-50 on every frame): no cuts. The strip
  shows a continuous zoom, so the audit's "h_face cuts" were camera motion.
- Faiq's clean talking head: no cuts.

### 1. A clip that plays past the end of its file (it freezes): DONE
The gate measures the VIDEO stream's real length (frames / fps), because the container's length can include a longer audio track.
- If a B-roll shot runs more than 1 frame past the end, its in-point moves earlier to the nearest clean span (`FIXED in-point`).
- If there is no clean span, or the shot is a `b_*` bite, it is refused (`CLIP` / `BITE`), with the frozen seconds and the clip named.
- The old `WARNING overrun` line and the `MAXLEN` assert are gone; the gate replaces them.

Control tests (`plants/`):
- `A_overrun_broll`: faiq_b@3.0 for 2.2 s of a 3.8 s file -> `FIXED ... 1.40s FROZEN -> moved to @1.53`, exit 0.
- `B_overrun_bite`: b_b1_0 for 1.31 s of 0.97 s -> `REFUSED BITE ... 0.34s FROZEN`, exit 1, no index.html.
- Clean case: faiq builds, exit 0.

On real copies the gate refuses every overrun the audit listed, and no others:
- Hayun: wing 0.34, alt 0.07, b_yb2 0.09, tab3 0.10, sw2 0.16, yt2 0.23.
- Al Samawi: r_saved 0.94, b_b3_0 0.23.
- Buffett: b_b1_0 0.04, b_b4_0 0.06.

### 2. A source clip's own cut inside the played range or within 3 frames of the in-point (a flash of another picture): DONE
This uses `srccuts_next.py`, one cached measurement per file. A cut counts if it is inside the played range, within 3 frames
before the in-point, or within 2 frames after the out-point.
- B-roll: the in-point moves to the nearest clean span of the same length, avoiding the other uses of the same clip nearby,
  and the shift is printed.
- Bites and clips with no clean span are refused.
- `cutok` lets a real camera move or a designed punch-in through.

Control tests:
- `C1_cut_broll`: a planted cut at 1.0 s, shot @0.5 for 1.37 s -> `FIXED ... moved to @1.13 (+0.63s)`.
- `C3_cut_2frames_after`: an in-point 2 frames after the cut (@1.067) -> moved to @1.13.
- `C2_cut_cutok`: the same as C1 with cutok -> builds unchanged.
- `C4_cut_noroom`: a 2.4 s shot over a clip with only 2.33 s clean -> `REFUSED CLIP`.

On real copies the hits match the audit:
- Hayun meet.mp4 (0.2-1.27).
- Al Samawi b_b3_0 (0.43, 5.27) and b_b5_0 (5.13).
- Buffett house2, b_b4_0.
- Shared Gold mc_face, mc_cel, mc_run, mc_jump and b_b2_0. b_b2_0 is pushed over a cut by SNAPOFF lip-sync, which only a post-snap check can see.
- Victor b_m3_0 (the audit's 50.73).
- Hedy doc_88 (the audit's 36.87) and doc_case.

Auto-fixed: Victor walmart and icedtea, Hanukkah candles_tl, Shared Gold k_b2, k_t2 and k_b1, Hedy doc_drawN and clip_smith.

CAVEAT: doc_88, doc_case, doc_drawN and clip_smith in Hedy are designed graphics, and their "cut" is a designed punch-in.
An auto-shift can skip the designed moment. Read every `FIXED in-point` line, and set `cutok` where the jump is the design.

### 3. A clip cut back into itself (replay / "it starts again"): DONE
Two shots of the same clip within 4 shots and 6 s are checked. A shot is fine when the clip carries on in real time across a
cutaway (lip-synced bites split around B-roll stay legal).
- `REPLAY`: the two ranges overlap by more than 2 frames.
- `JUMP`: back-to-back shots skip inside one continuous take at the same zoom (within 15 %). A source cut between the two ranges
  means two different shots of the source, which is an ordinary cut.
- B-roll is carried on from where the clip was. If that crosses a cut or the file end, a REPLAY moves to another clean span; a JUMP is refused.
- Bites are refused. `jumpok` allows an intended repeat.
- The old "auto-join only when the frames look alike" rule is replaced.

Control tests:
- `D_replay_broll`: faiq_a@0.5 after @0 (2.15 s) -> `FIXED replay ... REPLAYS 1.65s -> now @2.15`.
- `E_replay_bite`: b_b4_0@1.0 after @2.3 -> `REFUSED REPLAY ... A lip-synced bite cannot be moved`.

On real copies:
- Hanukkah: alley +2.42 and kotg are now one continuous range, and the audit's kotg 2.26 s replay is gone. Hanukkah now passes the whole gate.
- Victor: youngman and tayhug fixed.
- Shared Gold g_cast20 (replays 1.52 s) and Al Samawi r_boat (0.28 s) are refused: carrying on would cross a source cut.
- Faiq faiq_a: the +0.25 s jump the audit noted is now continuous.

### 4. Yellow cards with a blank first frame: DONE
- A card's own text: its first word is on from the card's first frame. It used to be pulled up only when it was more than
  0.12 s late, which left 1-3 blank frames.
- An empty card: the running caption is pulled onto it on ANY lateness, exactly at the card's start (it was +0.01, one frame late).
- Every caption's first word is now timed before its clip starts, so the first frame is never part-transparent.
- New CARD GUARD: counted frame by frame on the PRINTED times. A hole of up to 4 frames right after a caption is closed by
  holding that caption (`NOTE card ... held`); any other blank frame is refused (`CARD`).

Control: `tools/cardblank.py`, a separate counter that does not use the engine.
- Hedy: the old engine has 16 blank frames on 11 cards (21.90 x2, 34.82, 40.22, 48.69, 50.27 ...: the audit's list). engine_next
  has 0 (`plants/I_hedy_cards`).
- The current Mashaly story: old engine 1 blank frame (wc3 at 4.97), engine_next 0.

THE MASHALY RENDER (coordinator's case b): `mashaly V1 FAILED-QA.mp4` at 26.50-26.77 s shows 2 plain yellow frames, at 26.600
and 26.633. That build's index.html had the card at 26.60 and the caption at 26.64, 0.04 s late. The old rule pulled only past
0.12 s, so nothing was pulled. The builder has changed story.py since that render, so that exact cut cannot be rebuilt. Under
engine_next the same layout pulls the caption to 26.60, and the guard would refuse any frame left blank.

### 5. Counters that show "0" in a sentence: DONE
- `count:cap` and `count:` cards whose start is 0 (implied or explicit) start at about 60 % of the value.
- The roll ends on the spoken onset of THAT number: the word whose digits match, never a year such as "1952".
- If there is no time to roll, the final value is up from the first frame.

Controls:
- `G_counter`: "120,000" is spoken 0.03 s into the shot -> the static final value, no "0" and no roll.
- `G2_counter_roll`: the shot starts 2.8 s earlier -> it shows 72,000, rolls from 42.23 and lands at 42.96 = the spoken "120,000".

CAVEAT: in G2, "72,000" stands still for about 2 s before the roll.

### 6. White-flash transitions and letterbox strips: DONE
- `flash`, `bigflash` and `wflash` no longer draw anything (their sounds stay). `whip` keeps its pop and whoosh but loses the 10 % white veil.
- On Faiq, the only HTML differences are the 25 removed `wf*` veils plus the faiq_a jump fix. Every caption, timing and shot is identical.
- `strip`/`stripNN` becomes a full-frame cover crop. The x is set on the biggest face (CenterFace), or the strip's own x if no face is found.
- Ruth (`plants/J_ruth_strips`): 45 strip shots became full-frame, with 0 `stripbar` divs and no strip CSS (the old engine had 45 strips).

CAVEAT: a 16:9 close-up cropped full-frame becomes an EXTREME close-up. Ruth's captions then hit fix 7's FACE refusal (19 of them).

### 7. Captions on faces: DONE (rolefont/twofont captions and caption-slot counters)
- Each shot's faces are measured with CenterFace at 3 times, at two scales; the small padded pass finds a face that fills the frame,
  such as Mashaly's close-up, which the full-size pass missed.
- The faces are mapped through the shot's own crop (mode, object-position, push-in and punch zoom), and the WHO name label is added.
- The caption goes to the look's slot if it is clear (20 % hair margin, 40 px under the chin). Otherwise it goes to the nearest
  clear y, every 20 px from 380 to 1640. Failing that, it goes onto the hair above the face box. Failing that, it is REFUSED (`FACE`).
- Faces under 110 px on screen are ignored as crowd.
- `facesheet_next.py` draws the proof sheet.

Proof sheets: `facesheet_head-covering2.jpg`, `facesheet_hanukkah.jpg`, `facesheet_mashaly_who.jpg`, `facesheet_ruth.jpg`.
- Head-covering: 42 captions moved from mouths to under the chin; 17 selfie close-ups refused (the face fills the frame).

On real copies: Hanukkah 7 moved; Victor 41; Shared Gold 21; Hedy 24; Mashaly 12 moved and 3 refused.
- Mashaly's father bite: ROLEFONT_LOW 1600 sits on his chin by the 40 px rule.

CAVEAT: the detector also finds a coin profile, a breast prosthesis (Ruth "invention.") and a towel. These move a caption for nothing; they never cover a face.

### 7b. Text on text (coordinator's case a): DONE
- After the build, every text element gets a box from its printed time, top, font size and text length: captions, WHO label,
  credits, counters, card text, titles, tags, big numbers, headline boxes and the logo.
- Two boxes that share more than a frame of time AND space are refused (`OVERLAP`).
- A caption's own small line and its big word are exempt, because they are stacked by design.
- The caption placement (fix 7) also steers clear of the WHO label in advance.

Control (`plants/H_overlap_who`, a Mashaly copy with the render-time `WHO = {"b1": ...}`):
- With caption avoidance switched off (`GATE_TEST_NOAVOID=1`, test only): `REFUSED OVERLAP text c14 (y 1567-1633) and who_b1 (y 1570-1616)` x6.
- Normal build: c15-c17 move 1600 -> 960. c14, c18 and c19 are still refused, because that face-filling close-up has no free slot.

False-positive control: the earlier faiq / al-samawi / hayun / buffett OVERLAP hits (the logo vs credits, and a caption vs its
own big word) were wrong box estimates. They were fixed: the wordmark measures 88-165 px, and a block is not compared with
itself. Faiq, Hanukkah and the planted copies build with 0 OVERLAP.

### 8. A near-black screen for 0.5 s or more fails, and the pipeline stops on a failed black check: DONE
- Engine: a picture with 92 % of its pixels under luma 30 for 0.5 s or more is refused (`BLACK`), unless it has `darkok` AND text from frame 1.
  - Measured: Hedy icon_alldark 0.95, Buffett black.jpg 1.00. Hedy's noir silhouette cr_silh (0.86, a real picture) passes. The 85 % first try refused it.
  - Controls: `F1_black` refused; `F2_black_darkok_text` builds with a NOTE; `F3_black_darkok_notext` refused.
  - Real: Hedy icon_alldark 3.75-6.03 refused; Buffett black.jpg 34.03-37.83 refused.
- Render: `blackcheck_next.sh` keeps the old rule (0.2 s at 95 %) and adds near-black (0.5 s at 92 %).
  - Control `black/planted_bigtext.mp4`, a black card 92.8 % dark with big text: old exit 0 (missed), new exit 1.
  - `planted_nearblack.mp4`: both exit 1. Clean grey: both exit 0.
  - Buffett small.mp4: both flag 34.03-35.37.
  - Faiq, Chiune, Al Samawi, Ladany, Winton, E. Taylor, Uzan (old renders): no false hit.
- Where Hedy shipped: `_renderd4.log` 18:14, 2026-12-06, says `BLACK FRAMES ... 3.766667-6.033333`, then `DONE hedy-lamarr`.
  - The renderq2.sh of that day ran `append-outro.sh && blackcheck.sh` and ignored the result (see `renderq2.sh.bak-2026-12-09`, line 27).
  - Since 2026-12-09, renderq2.sh gates on it (`FAILED-QA`), and qa-gate.mjs refuses an upload on black.
  - `queue.sh`, `renderq.sh` and `build1.sh` still do NOT gate. Do not use them.
- `renderq2_next.sh` also refuses to render without the engine's gate stamp. Tested on the stamp check alone:
  - Passes: faiq_new, G_counter, hanukkah.
  - Fails: a story.py edited after the build, a hand-edited index.html, an old-engine build.
  - The full runner was not executed (no renders allowed); `bash -n` is clean.

### 9. Outro judder and the audio drop-out at the join: DONE
Judder:
- His outro file is 25 fps motion in a 30 fps container, so every 6th frame is a repeat.
- The 12-06 hand-rebuilt cache (`_brand/outro-efafcbe042.mp4`) still repeats frames 18 and 25 (one of them at 0.6 s, mid-motion).
- `make-outro.mjs` would rebuild the full judder version on `--force`.
- `make-outro_next.mjs` drops the repeats (mpdecimate), puts the frames on a 25 fps clock and interpolates them to 30 (minterpolate mci).
  Result `_brand/outro2-c2f16587ee.mp4`: 30 frames, 0 repeats; the contact sheet looks clean (`outro_test_strip.jpg`).

Drop-out:
- A HyperFrames draft's audio ends about 20 ms before its picture. Chiune: video 70.500, audio 70.480, and the audit's drop-out
  is at 70.48. Ladany (71.41) and Save a Child's Heart (72.72) fit the same pattern.
- The concat filled the gap with silence.
- `append-outro_next.sh` pads/trims the audio to the picture length and eases it out over 0.12 s.

Test on an old render (Chiune draft.mp4, `outro/chiune_new.mp4`), scanning 68.5-71.6:
- Old final_draft: `hard drop-outs [70.48]`, repeated frames at 70.6, 70.8, 71.0, 71.2, 71.37 and 71.4.
- New: drop-outs `[]`, repeated frames `[]`, clicks `[]`.

## What the per-video rebuild must do

- **Already finished November stories:** first decide whether the picture needs fixing (see below). If only the end is wrong,
  run `append-outro_next.sh draft.mp4 final.mp4` on the kept draft. That removes the judder and the drop-out with no re-render.
- **Everything else:** run `engine_next.py` (after the swap, `engine.py`) in the v1 folder and read the GLITCH GATE block:
  - `REFUSED BITE`: trim the bite share to end before the cut / file end, or split the bite at that file time and cover the cut with B-roll.
  - `REFUSED CLIP`: shorten the shot, or swap the clip. If the "cut" is camera motion or a designed punch-in, look at a strip and add `cutok`.
  - `REFUSED REPLAY/JUMP`: play one continuous range, or use another clip, or `jumpok` if it is intended.
  - `REFUSED BLACK`: use a real full-frame picture. For a dark title card, put the text on it from frame 1 and add `darkok`.
  - `REFUSED CARD`: give the card its own text (`wcard:#FACC27:Words`) or move it onto speech.
  - `REFUSED FACE`: re-frame (a wider take, another clip, a window) or move the line. `capok` only after looking.
    This is the big one for strip-heavy stories (Ruth, Karachi, Lourd, Salk, Acho, Chabad ...) and selfie stories (Head covering).
  - `REFUSED OVERLAP`: move the WHO label (or give it a shot where captions are in the middle), or change ROLEFONT_LOW.
  - Read every `NOTE FIXED` line: an auto-moved in-point can skip a designed moment.
  - Run `python ../../ai-story-kit/facesheet_next.py` and LOOK at the sheet.
- Then render with `renderq2_next.sh`. It refuses folders the gate did not stamp, and it gates on near-black.
- Static run of engine_next on the copies made here (what each will need):

| story | result |
|---|---|
| Hanukkah | PASSES (3 fixes, 7 captions moved) |
| Hayun | 6 CLIP + 1 BITE |
| Al Samawi | 2 BITE, 1 CLIP, 1 REPLAY |
| Buffett | 2 BITE, 1 CLIP, 1 BLACK |
| Shared Gold | 1 BITE, 4 CLIP, 1 REPLAY, 1 FACE |
| Victor | 1 BITE |
| Hedy | 2 CLIP (designed punches: cutok after a look), 1 BLACK |
| Head covering | 17 FACE |
| Ruth | 19 FACE |
| Mashaly (live story, copied 05:18) | 3 FACE on the father close-up |

## Known limits (honest)
- Face detection is a model. It misses some faces and finds some non-faces (coin profile, prosthesis, towel). The sheet is the check.
- Text boxes in the overlap guard are estimates from font size and text length, not a layout engine. They are rough, but the
  control and the 0-false-hit runs above hold.
- The near-black rule (engine and render) also fails a deliberately dark card with big text, unless `darkok` + text (engine).
  This matches `_no_dark`.
- Not run: any render, hyperframes, the full renderq2_next.sh, or qa-gate.mjs. The 28 explainers with no local render were checked
  statically only.
- Caches live in `ai-story-kit/_cache/` (keyed by path + size + mtime). Delete them to force a re-measure.

## 2026-12-15b: gaps found by the rebuild builders (fixed in the LIVE files)

The `_next` files went live as engine.py, srccuts.py, faces.py, facesheet.py, blackcheck.sh, append-outro.sh, renderq2.sh and
make-outro.mjs (commit fe05333). These fixes were edited and tested in `engine_wip.py` / `faces_wip.py` / `renderq2_wip.sh`, then
copied to a temp name in the same folder and `mv`ed over the live file. Every replaced file has a `.bak-2026-12-15b`.

### b1. The face gate covers EVERY caption look and the name label
Before, only rolefont/twofont captions were placed off faces. Deploy (small line at 1150 + big Anton word at 1262), arno, house
`capx` and obsession captions sat wherever the look put them. wasi v3 had them on his mouth.

What changed:
- Each caption block's geometry is read from its own HTML: every line's top, its font size and its text length.
- The whole block moves to the nearest clear centre (the same search as rolefont: the look's slot, then every 20 px, between the
  logo and Instagram's UI), and every `top:` inside it shifts by the same amount. `caplow` is honoured: the block prefers to sit
  under the chin.
- The WHO name label is checked against the faces under it, and refused if it sits on one.
- `facesheet.py` now sees every look, so it no longer says "no captions over faces" on a deploy story.
- faces.py v3: the face box ends at the CHIN LINE (mouth + 0.65 x eye-to-mouth, from the landmarks), not at the detector's loose
  box. On wasi b0 the loose box ran to 0.85 of the frame height while his chin is at about 0.74, which made every slot look blocked.
- Test-only switch `GATE_TEST_WRITE_REFUSED=1` writes the refused build, so an outside checker can count what is left.

Control tests. The outside checker is the builder's `capface.py` (copied as `scratchpad/enginefix/tools/capface_wip.py`, using faces v3):
- wasi v3 copy, live engine: `0 refused`, 22 caption/face hits (the builder counted 18 + the WHO label).
- wasi v3 copy, new engine: `14 refused`.
  - 13 captions are refused because the face fills the frame: b0 0-6.9 (HBO close-up, punched in further at 4.97), c22 at 19.0 and c66 at 55.0.
  - who_b0 is refused because it sits on his chin.
  - 5 captions moved (c21, c23, c24 from 1194 to 1640; c64, c65 to 1620).
  - capface on the written-anyway build: the 17 remaining hits are exactly the refused captions and the label. The captions the engine placed have 0 hits.
  - So wasi v3 cannot reach 0 without a story change. Its b0 picture has no room under the chin in the safe area; the gate now stops it instead of shipping it.
  - Sheet: `scratchpad/enginefix/wasi_facesheet.jpg`.
- Planted case (`b/K2_deploy_facefill`, Faiq deploy with the b3 bite at full frame z2.2): `REFUSED FACE` for c18 and c19, plus `REFUSED FACE name label who_b3`, exit 1.
- Clean deploy story (Faiq): passes, with 5 captions moved off his face to 1480, and capface counts `0 caption/face hits`.

### b2. Saving story.py no longer wipes words.json
`_voice.stamp` holds three hashes, compared on every run instead of file times:
- **words** = the bytes of every vo/<seg>.wav, plus BITELANG and BITES_AR. If it changes, words.json is re-transcribed.
- **mix** = words + SEQ order/gaps + the mix method. If it changes, voice.wav is re-mixed and words.json is KEPT. words.json is
  per segment, so the mix never affects it.
- **script** = narration lines L, VOICE, SPEED and ON bite ranges. If it changes while the audio did not, the engine prints a WARNING
  and keeps both files: the new text is not spoken until voice.py / prep.py re-make vo/<seg>.wav, and that changes "words".
- No stamp, or an older stamp format: the current words.json is adopted, unless a vo/*.wav is newer than voice.wav. An unreadable
  stamp is never treated as "changed", because that would wipe hand fixes. This cost one test copy before it was fixed.

Control (`b/V_stamp3`, Faiq copy, GROQ key unset on purpose so nothing reaches the network):

```
start: words 23a9094a31 voice 4013014b9f
(a)  first run, no stamp            -> adopted words.json; mix re-done once (round)     words 23a9094a31 (kept)
(a2) old-format stamp file          -> adopted                                          words 23a9094a31 (kept)
(b)  PLAN flag edit, story.py newer -> nothing rebuilt                                  words 23a9094a31 (kept)
(c)  SEQ gap n6 .25 -> .30          -> voice.wav re-mixed (words.json kept)              words 23a9094a31, voice 2e3d080560
(d)  narration line n6 edited only  -> WARNING ... KEPT (they match the audio)          words 23a9094a31 (kept)
(e)  vo/n6.wav re-made (new audio)  -> voice.wav rebuilt + words.json re-transcribed    (stops at KeyError GROQ_API_KEY = it tried)
LIVE engine.py, step (b) on a copy  -> words.json deleted, then KeyError GROQ_API_KEY  (the reported bug, reproduced)
```

### b3. renderq2.sh names the output after the version folder
`VER` is taken from the folder name: `.../ai-story-wasi-mohamed/v3` gives `wasi-mohamed V3.mp4`, `V3 (phone).mp4` and `V3 FAILED-QA.mp4`.
A folder that is not named vN stays V1. The gate-stamp check is untouched. `bash -n` is clean. Naming test:

```
/x/ai-story-wasi-mohamed/v3     -> "wasi-mohamed V3.mp4" + "wasi-mohamed V3 (phone).mp4"
/x/ai-story-wasi-mohamed/v3/    -> "wasi-mohamed V3.mp4" + ...
/x/ai-story-hedy-lamarr/v1      -> "hedy-lamarr V1.mp4"
/x/explainer-red-sea-resort/v12 -> "explainer-red-sea-resort V12.mp4"
/x/ai-story-foo/draft           -> "foo V1.mp4"
```

### b4. voice.wav placement rounded, not truncated (Hayun builder)
`adelay=int(T*1000)` truncated float error, so a segment due at 32.605 s started at 32604 ms. At a 0-gap join that leaves a 1 ms hole
mid-word, which is a click. It is now `round()`.
- Measured: 741 of 90,000 three-decimal start times lose 1 ms with `int()` (1.001 -> 1000, 32.605 -> 32604).
- The mix stamp carries `mix=adelay-round-v2`, so every folder re-mixes voice.wav once on its next build and keeps its words.json.

### b5. The WHO name label ends with its speaker's shot (Hayun builder)
The label used to live for the whole segment's speech, so it ran on over the next B-roll. Now it runs from the segment start to the end
of the last in-sync shot (a `b_*` bite or a VID clip) of the first run of them in that segment. A segment with no in-sync shot (a
narrator naming someone over their picture) keeps its speech span. The face check, the caption avoidance and the overlap guard all use
the new span.

Control (Faiq copy, old live build vs new):

```
who_b0 0.00-7.15  -> 0.00-6.00   (bite shots end 6.00; dangoor.jpg follows)
who_b3 27.05-31.35 -> 27.05-28.50 (first bite shot ends 28.50; g_ledger.jpg follows)
who_b4 49.38-56.56 -> 49.38-55.28 (three bite shots end 55.28; g_keys.jpg follows)
```

### b6. glitchcheck's "1 frame early" planned cuts (Hayun 61.53, 28.83): the render, not the comparison
The tab3 case is withdrawn: the pink-shirt picture is tab2.mp4 frame 0, the next planned shot. The detector stays as it was (tab3:
0 cuts, shake residual 5.1 / 4.8 against a threshold of 12; a planted tab3+tab2 join at 2.70 is found at 2.7).

What actually happens:
- `_eng.log` put the cut at 61.56, which is frame 1846.8 at 30 fps.
- The render's picture changed at **frame 1846 (61.533)**, seen frame by frame in that draft. That draft has since been rebuilt by
  the Hayun builder, so this cannot be re-checked now.
- glitchcheck measured the render correctly. The cut lands one frame before the plan because the boundary is not on the frame grid
  and the renderer starts the clip on the frame before it. glitchcheck's frame-level stray pass then reads it as a change 1 frame from
  another change.
- So glitchcheck's comparison is not off by one; plan times that are not on frames are.
- The cure is to snap every shot boundary to the 1/30 s grid in the engine and print it so that the renderer's rounding cannot move
  it. It is not done here: it moves every build by up to 17 ms, and how the renderer rounds `data-start` has to be confirmed with one
  test render first (renders are not allowed in this pass).
- Until then, a glitchcheck flag within 1 frame of a planned cut, showing the planned next shot, is the planned cut.

### b7. darkok accepts a big caption word (Buffett n3, Tal's black "$72 BILLION" card)
- `darkok` with no `title:` / `num:` / `count:` / `check:` / `card:` flag is now decided after the captions are laid out.
- It passes if a big caption word (the deploy key word / BIGTXT Anton line) is on screen within 2 frames of the shot's first frame and still on at that point.
- Otherwise it is refused, and the message says when the word arrives.

Control (Buffett copies, `GATE_TEST_NOFACE=1`):

```
K3a black.jpg "still darkok" as built (word 1.31 s late): REFUSED BLACK ... darkok, but no text is on the near-black picture within 2
    frames of its start (the big word arrives at 35.34, 1.31s in). Start the shot on the word, or put the word up from the first frame
K3b same card, the shot starts on the word (-5.42 portrait, then black): NOTE darkok shot 10 n3 black.jpg at 35.33: near-black for
    2.50s, a big caption word is on it from 35.34 - allowed
```

So Buffett as built is still refused. Its card sits black for 1.3 s before the number, which is the audit's 34.0-35.4. The rebuild
should start the black shot on "$72 billion".

### b8. A short whip, and the same photo cut to itself (builders)
- `whip` / `pan` take at most half the shot. A shot of 0.26 s or less used to make the push-in duration negative; the live build of the planted case had `duration:-0.06`.
- Every push duration is at least 0.04 s.
- When the same PHOTO follows itself at the same x and z, with no whip, pan or punch on the second shot, the push-in now carries on
  from where it stopped instead of jumping back to 1.0. A `NOTE photo` line is printed.
- A different z on the second shot is still a deliberate punch-in.

Control (`b/L_whip_photo`, Faiq copy: g_door 0.2 s whip, then g_door at the same framing):

```
live engine.py : duration:-0.06 ; v20 restarts {scale:1.0, x:18} after v19 ended at 1.1 -> a jump back
new            : no negative duration ; v19 ends {scale:1.1, x:18} -> v20 {scale:1.1, x:18} to {scale:1.2, x:18}
                 NOTE photo shot 20 n4 g_door.jpg at 37.54: ... push-in carries on (scale 1.1 -> 1.2)
```

### Swap record (2026-12-15b)
- Live now: `engine.py` sha1 601b727e, `faces.py` f9c87a4a, `renderq2.sh` f2b17f71.
- Backups: `engine.py.bak-2026-12-15b`, `faces.py.bak-2026-12-15b`, `renderq2.sh.bak-2026-12-15b`. These were the 05:53 swap, unchanged until this replacement.
- Each file was written to a temp name in the kit folder, syntax-checked, then `mv`ed over.

Post-swap check with the live files:

| copy | result | words.json |
|---|---|---|
| Faiq | 0 refused | kept |
| L_whip_photo | 0 refused | kept |
| Hanukkah | 0 refused | kept |
| K3b black card | BLACK allowed | kept |
| wasi v3 | 14 FACE refused; capface: 17 hits = only the refused items | kept |

The deploy look is the one the builders listed (Al Samawi, Wasi, Winton, Sugihara, Buffett, Ella). The house look (capx at y 1322)
and obsession now go through the same face placement. On the copies:
- Al Samawi: 9 FACE refusals.
- Buffett: 6 FACE refusals.
- Faiq: 5 captions moved, 0 left on faces.

### b9. glitchcheck counts a cut within 1 frame of a planned cut as planned (no frame-grid snapping)
A planned cut that falls between frames lands on the neighbouring frame. glitchcheck's micro-shot and stray-frame passes then flagged
it, which FAILED QA on Hayun V2 and Red Sea V2. Both passes now skip a change within 1/30 s + 0.006 of a planned boundary. The
0.006 covers the 2-decimal times in `_eng.log`. Pass 1 already allowed ±0.11 s. Backup: `glitchcheck.py.bak-2026-12-15b`.
Replaced via temp file + `mv`.

```
hayun V2.mp4      old: 28.83, 60.57, 60.77, 61.57 -> "4 not in the plan"   new: 60.57, 60.77 (tab3 handheld, still shown) -> "2 not in the plan"
red-sea V2.mp4    old: 28.10 (plan 28.12)          -> "1 not in the plan"   new: "0 not in the plan", exit 0
```

Trade-off: a real 1-frame stray sitting exactly one frame before a planned cut (the Yossi 29.43 kind) is no longer caught here.
cutscan.py (two big changes within about 5 frames of a planned cut) still looks at that spot. Frame-grid snapping in the engine
would remove the ambiguity once no build is mid-wave.

### b10. Safe chin on close-ups and big key-word blocks (2026-12-15c, Sugihara Rick Salomon)
What changed:
- `faces.py` v4: the chin is the LOWER of the detector's box bottom and mouth + 1.0 x eye-to-mouth. 12-15b used the HIGHER of the
  box and mouth + 0.65 x eye-to-mouth.
- `engine.py`: the no-free-slot fallback now relaxes only the hair margin. The 40 px under the chin always holds.
- The refusal message now names the face, the chin margin and the name label.
- Big key-word blocks (deploy BIGTXT / Anton word + its small line) were already checked as one box. The Rick block measured
  1152-1488 px (half 168).
- Backups: `engine.py.bak-2026-12-15c`, `faces.py.bak-2026-12-15c`. Replaced via temp file + `mv`.
- New sha1s: engine.py 04459380, faces.py bc8cb6ce.

Control (copies of Sugihara v2: `story.py.bak-blessed` = the old b1, and the current story with b1 in tall50 z0.7):

```
old b1 (BLESSED), engine before this fix : 0 refused - c48 block moved 1312 -> 1320 (face box bottom 1107)
old b1 (BLESSED), live engine now        : REFUSED FACE c48 'We were blessed,' - safe chin 1193 + 40 px, and the name label at
                                           1562-1624 leaves no room for the 336 px block
current story (tall50 z0.7), live now    : 0 refused
```

Measured on the old render (`_qa/old/chiune-sugihara V2.mp4`, frames at 48.4 / 49.0 / 49.8 on a 240 px grid):
- Rick's chin is at about y 1080.
- "We were" starts about 1170. BLESSED spans about 1280-1460, on his collar and tie.
- So in that render the block sat about 90 px under the chin, not on the lip. The y 1484 chin figure does not match these frames.
  It may have come from a different frame or scale.
- The 12-15b estimate (box bottom about 1107) was right for this shot. The new rule is deliberately conservative: about +113 px here.

Cost of the safer chin on the other copies:

| copy | before (12-15b) | now |
|---|---|---|
| Faiq | passed | 1 FACE (c37, b4 tall bite + name label); 4 lines go to the hair margin above his head (y 480-500) |
| Buffett copy | 6 FACE | 8 FACE |
| Hanukkah | passes | passes |
| Sugihara (current) | passes | passes |

Expect more FACE refusals on close-up bites in the rebuild wave.

### b11. Big numbers, titles, card text and tag chips go through the face check too (2026-12-15d, Buffett v2 "99%")
Before, only captions (and the WHO label and caption-slot counters) were checked against faces.

What changed:
- After the build, every `num:` big number, `title:`, full-card `count:`, `tag:` dateline chip, `hbox:` headline and word-card text
  is checked with its full box from the built HTML. It is compared with the face boxes (20 % hair margin above, 40 px under the
  safe chin) of every shot it is on screen over.
- A shot whose own overlay is a solid card (`card:`, a full `count:`, `wcard:`) hides the picture and is skipped. `capok` skips a shot.
- These elements are REFUSED, not moved, because their placement is designed.
- Backup: `engine.py.bak-2026-12-15d`. Replaced via temp + `mv`.

Control (copy of Buffett v2):

```
live engine before : 1 refused (caption c10 only) - the 99% passed
now                : 2 refused - REFUSED FACE big number (num:) bn8 (29.86-33.40, box y 640-870) covers a face in shot 8
                     ku-portrait.jpg (face y 339-1045)
```

Regression:
- Hanukkah: 0 refused. Current Sugihara: 0 refused.
- Faiq copy: one more refusal. The `title:` "FAIQ AL-SHEIKH ALI" (y 1090-1360) is over the faiq_a tall shot, whose face box with
  the safe chin runs to 1196. Its old render is gone, so this was not checked by eye.
