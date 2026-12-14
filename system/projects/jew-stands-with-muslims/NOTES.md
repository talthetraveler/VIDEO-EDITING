# jew-stands-with-muslims - NOTES (Review V1, 2026-12-13)

FORMAT: voiceover-broll / talking-to-camera + news B-roll, the Iman V5 recipe (his real face on every emotional line, red-box
titles on the word, flags/maps on country words, credited news B-roll, punch-ins on emphatic words). The speaker is not named
anywhere (not assumed to be Tal).

## Deliverables (nothing uploaded, posted or committed)
- `JSWM_V1_REVIEW.mp4` (+ `.qa.json`, `.qa.jpg` from qa-gate) - 1080x1920, 30 fps, h264 yuv420p tv/bt709 + AAC 48 k,
  72.2 s (71.2 s film + 1.0 s gold SA outro), SA logo top right (170 px, y 190).
- `JSWM_V1_REVIEW_chat.mp4` - 720x1280 preview.
- Plan `v1.json` (written by `tools/v1make.py`, every segment / title / SFX has a `why`); A-roll beats `edit.json`
  (written by `tools/beats.py`, every beat has a `why`); captions `phrases.json` (`tools/phrases.py`).
- Frame sheets: `_review/JSWM_V1_frames_*.jpg` (1 fps), `_review/JSWM_V1_cuts_*.jpg` (15 fps across every cut).
- Kept for a fast revision: `JSWM_SDR_MEZZ.mov` (the one tone-mapped mezzanine), `JSWM_V1_RAW.mp4` (A-roll),
  `JSWM_V1_BROLL_RAW.mp4`, `JSWM_V1_BROLL_CAP.mp4`. Segments live in the session scratch folder (`.../scratchpad/jswm/segs`).

## Pipeline (each step re-runnable)
```
bash tools/mezz.sh                     # THE LOOK, once: IMG_2872.MOV (HLG) -> JSWM_SDR_MEZZ.mov; chain in tools/look.txt
python tools/beats.py                  # edit.json (beats, source seconds, ground-truthed)
python tools/aroll.py                  # one-pass A-roll from the mezzanine -> JSWM_V1_RAW.mp4 (+ beats_v1 stubs)
python tools/groq.py JSWM_V1_RAW.mp4 _review/rawwords.json   # film-time words
python tools/v1make.py                 # v1.json
python tools/v5seg.py v1.json          # segments + RGBA overlays (Iman V5 renderer + a new "pins" map kind)
python tools/captions.py; python tools/phrases.py   # caption transcript (scratch cache) + hand phrases
bash tools/chain.sh                    # v5comp -> nocap windows -> phrase captions -> stamp-logo + outro -> true peak
bash tools/qa.sh                       # every gate on the render
```
To change the look only: edit `tools/look.txt`, run `mezz.sh`, `aroll.py`, then `chain.sh` (punch-in segments are cut
from the A-roll, so re-run `v5seg.py v1.json --force --only p01-stand,p02-dehum,p03-heart,p04-stand,p05-unacc,p06-extrem,p07-alone`).

## The look (HDR -> SDR)
iPhone HLG (bt2020 / arib-std-b67), tone-mapped ONCE. Tried on frames at 3/40/85 s: the Apple table
(`iphone-hlg-hable-to-apple.cube`) turned his skin magenta-red (face RGB 162/67/61 vs 177/115/96 without it - LESSONS 281
again: the table belongs to the clips it was fitted on). Plain hable npl=100 and plain mobius npl=203 were rejected by
Tal via the coordinator (warm / beige walls). In use: option B = mobius npl=203 + `colorchannelmixer=rr=0.90:bb=1.14` +
`eq=contrast=1.08:saturation=1.05` (white walls, natural skin), checked on a still before the build.

## What I actually did (CLAUDE.md §1 Honesty)
- Read the Groq word timings that came with the job, measured the SOURCE audio energy every 10 ms (`tools/speech.py`), and
  re-transcribed every ambiguous span with Groq (`tools/groq.py`): that is how two extra false starts were found that the
  brief's segment list did not show ("and to remind my bro-" and "We should be fighting.").
- Looked at: stills of the tone-map options, a contact sheet of every candidate B-roll clip and news section (2 fps), every
  rendered segment (two frames each), 1 fps sheets of each render, 15 fps strips across all 31 cuts (`_review/JSWM_V1_cuts_*.jpg`),
  and crops of the caption band at every boundary that had misbehaved. I cannot play video or hear: every sound statement is a measurement.

## Cut list (source seconds; `edit.json` has a `why` per beat)
| beat | source | film | kept |
|---|---|---|---|
| 1 | 0.00-6.97 | 0.00-6.97 | "Assalamu alaikum and shalom. This video is to my Muslim brothers and sisters from a Jew to remind you that I stand with you." |
| 2 | 7.20-17.15 | 6.97-16.90 | "Recently, a mosque was attacked ... protect his own community." |
| 3 | 18.68-24.84 | 16.90-23.07 | "I don't understand ... because of their religion." |
| 4 | 30.28-44.45 | 23.07-37.23 | "We are living in a world where disagreement has become dehumanization ... Jews are constantly being attacked because of their religion." |
| 5 | 46.90-54.29 | 37.23-44.63 | "And seeing this happening to the Muslim community breaks my heart ... because of their religion." |
| 6 | 54.74-58.74 | 44.63-48.63 | "So I'm using my social media platform to speak against all forms of hatred." |
| 7 | 62.86-69.75 | 48.63-55.53 | "And I want to remind my Muslim brothers and sisters that I stand with you. And this hatred is unacceptable." |
| 8 | 72.96-81.15 | 55.53-63.73 | "We should have the same enemy, which is extremism. And we should be fighting for a better future for our kids. And fighting for humanity together." |
| 9 | 83.44-89.20 | 63.73-69.50 | "I'm sorry with what's currently happening and I needed to make this video to remind you that you're not alone." |
| 10 | 81.56-83.25 | 69.50-71.20 | "Assalamu alaikum." (moved to the end) |

Removed: pauses 0.65 s (6.6-7.3), 1.9 s (16.9-18.8), 0.9 s (53.9-54.8), 1.6 s (61.4-63.0) and 1.0 s (69.4-71.7, around the
false start); FALSE START 28.12-30.16 "we are living in a world where this"; REPEAT 45.24-46.86 "and seeing this happening";
FALSE STARTS 58.90-60.18 "and to remind my bro-" and 60.48-61.37 "and to remind my" (his last complete take "And I want to
remind my Muslim brothers..." kept); FALSE START 71.66-72.62 "We should be fighting." `boundaries.py` on the source: every
removed gap is clean except these five intended drops. Film 71.2 s + 1 s outro.

**Ending:** "...to remind you that you're not alone." (YOU'RE NOT ALONE red box, slow push) then "Assalamu alaikum." as the
last word. He said the salaam as a sign-off (falling, after a 0.9 s pause) before the apology; moved after "not alone" it
bookends the opening greeting, and "not alone" still lands first. The music stops dead at the cut into "I'm sorry...", so
the whole close is his voice in the room. If Tal prefers ending on "not alone": drop beat 10 in `tools/beats.py`.

## Story / picture decisions (`v1.json` has a `why` on every segment, title and SFX)
- Hook: ASSALAMU ALAIKUM / & SHALOM big on his chest from frame 1, then FROM A JEW / I STAND WITH YOU in red with a punch-in.
- His face on every emotional line: the hook, "I don't understand", "disagreement has become dehumanization" (punch-in +
  three-line red box), "breaks my heart" (punch-in, music drops out), "because no one should be attacked...", "I stand with you"
  (punch-in), UNACCEPTABLE. (hard punch + boom), SAME ENEMY: / EXTREMISM, and the whole close.
- B-roll 33.9 s of 71.2 (48 %), punch-ins 12.2 s; 22 segments. Milwaukee: the Dawah Center sign (WISN), FOX6 drone under
  19-YEAR-OLD / WEARING A SWASTIKA (text only), David Alston's family photo under 21-YEAR-OLD / MURDERED, the community
  embracing (FOX6), men at prayer (NBC 26 Oshkosh, labelled). America: the US lit + Milwaukee pin + US flag. Nigeria: flag on
  the word over Iman V5's two AP cards on Reuters' emptied church. "Around the world": world map, pins BOULDER / MANCHESTER /
  SYDNEY, then the Bondi vigil (rabbis, 7NEWS) and flowers at the Boulder memorial (CBS Colorado). "Social media platform":
  hands typing (CBC). "My Muslim brothers and sisters": a Quran (NBC 26). Hope: kids on the Tel Aviv beach and Tal hugging
  the Muslim man, both Tal's own films.
- Music: Eternal Sunshine theme, voice -18 LU then side-chain ducked; out on "breaks my heart" (39.3), back on "So I'm using
  my social media platform" (44.55), stops dead at 63.73. SFX: pops on the hook text / flags / pins, impact + boom on red boxes, soft whooshes on punch-ins, paper on the AP cards, a flash into the world map, one light leak into the hope section.
- Speech: no denoise (room floor -61.7 dBFS voice band = quiet; brief said clean only if noisy). Logo top right, 1 s gold outro.

## Machine notes (found building it)
- The auto phrase captions sort words by start time; Groq's overlapping word times scrambled order ("is we're the world
  currently", "and kids", "to remind that you"). Captions are hand phrases (`tools/phrases.py`) from the Groq words.
- phrase-captions draws each cue with `between(t,at,to)`, inclusive at both ends: when a cue boundary lands exactly on a
  frame, BOTH captions draw on it (seen at 20.10, 33.90, 35.60 in the V1 strips). Fixed in this project's copy
  (`tools/phrase-captions-jswm.py`: `gte(t,at)*lt(t,to)`); **the system script and Iman V5 have the same one-frame double** (not touched).
- The Boulder fence shot carried a handwritten political sign; swapped to the next shot (woman at the flowers).

## QA (rendered file `JSWM_V1_REVIEW.mp4`, final build 2026-12-13 19:51, sha256 c564da7aac1618cd08ae6b00f1834ae70b891f2d234ce02aa35e1c6dfc207c72)
- qa-gate: **PASS**, 0 hard (flash_cuts ok on 24 cuts, -14.5 LUFS, -1.9 dBTP, logo 0.97 at w170/y190, 0 black, no freezes,
  no duplicate shots, no clicks/drop-outs). Soft: caption_sync 70 captions / 74 % on words / 4 over silence (the tails of
  "together." 0.3 s, "the world," 0.46, "or hated" 0.49, "their religion." 0.49: held into the breath after the word, never
  early); plus the legacy title heuristic.
- min-shot: only the 1 s gold outro (by design). Every planned shot is >= 1.3 s.
- blackcheck: no black frames.
- Words: Groq on the render vs the A-roll's own words: 209 of 210 exact. The one miss is "alaykum" heard as "alaikum" (same
  word, different spelling). The A-roll transcript (_review/rawwords.json) reads exactly as the intended script, with no fragment of a dropped take.
- 15 fps strips across all 31 cuts (`_review/JSWM_V1_cuts_0-2.jpg`), checked by eye. Found and fixed along the way: a political sign
  in the first Boulder shot, a FOX6 lower-third edge at the bottom of two FOX6 shots, a 1-frame double caption at three
  boundaries, scrambled auto captions, a 0.26 s caption, red boxes wider than the frame (hook text, YOU'RE NOT ALONE), and
  David's red box over his mouth.
- Judged, not measured: the opening question in 2 s (the greeting + "from a Jew ... I stand with you"), the ending payoff
  ("you're not alone" + the salaam), and music never covering a word (level measured at -18 LU + ducking; the bed is out for
  "breaks my heart" and for the whole close).

## Caveats
- **Rights:** no news shot is cleared (WISN, FOX6, ABC7 family photo, NBC 26, Reuters, AP screenshots, 7NEWS, CBS
  Colorado, CBC). The music is a commercial score with no established licence, so Instagram may mute it. Tal decides.
- The world-map labels BOULDER / MANCHESTER / SYDNEY are my choice (he names no city). The Bondi footage is from 7NEWS's
  vigil coverage (its "Bondi massacre one year on" banner is cropped out), credited "BONDI VIGIL, SYDNEY - 7NEWS".
- Typeset, not captured: the hook text, every red box, both maps and the US flag (drawn). The AP cards are real screenshots (from Iman V5).
- The men at prayer and the Quran are filmed in an Oshkosh, Wis. mosque (NBC 26) and labelled as such, not the Milwaukee center.
- The hug and kids shots come from Tal's own films. The speaker of this video is not Tal and is not named.
- selfreview.mjs and caption-sync.py against the A: cache were not run (A: offline). The word check above replaces them.
- Kept for a fast revision (~600 MB): JSWM_SDR_MEZZ.mov, JSWM_V1_RAW.mp4, JSWM_V1_BROLL_RAW.mp4. Segments + news sections stay in the session scratch folder.

---------------------------------------------------------------------------------------------------------------------------

# V2 (2026-12-13) - Tal's notes on V1

Files: `JSWM_V2_REVIEW.mp4` (+ `.qa.json`), `JSWM_V2_REVIEW_chat.mp4`. The plan is `v2.json`, written by `tools/v2make.py`; every
segment, sticker, clipping and SFX carries a `why`. Renderer: `tools/v2seg.py` (it imports Iman V5's `v5seg.py`). Assets:
`tools/v2assets.py`. Chain: `tools/chain2.sh`. Gates: `tools/qa2.sh` + `tools/facesheet.py`. V1 is untouched; its specs
are kept as `edit-v1.json`, `phrases-v1.json`, `cues-v1.json`, `inserts.resolved-v1.json` and `v1.json`.

## What changed (Tal's words -> what was built)
- **NO Social Accords branding** ("No need Social Accords logo or ending"): no logo, no gold outro. The film ends on "Assalamu
  alaikum" plus a 0.9 s natural tail. qa-gate ran without `--expect-logo`.
- **"Nothing covers my face":** his face was measured every 0.2 s (CenterFace, `tools/faces.py` -> `_review/faces_*.json`).
  - In V1 the 1.12x beats were framed at y 0.40, which pushed his chin down to y ~1390, so the captions at 0.68 sat on his chin.
  - The V2 A-roll (`JSWM_V2_RAW.mp4`) frames those beats at y 0.55, so his chin now reaches at most y ~1220 on every A-roll and snap window.
  - Captions moved to 0.73 (y 1402).
  - Red boxes on his face shots start at y >= 1338.
  - The hook title sits above his hair (bottom <= 327, crown ~350).
  - The symbols sit beside his head.
  - Proof sheet: `_review/JSWM_V2_facebox_sheet.jpg`.
- **"Put the pic of him" (the gunman):**
  - The Telegraph selfie: headline cropped off, masthead letters inpainted out, the right-edge bar cropped, lanczos x2 + light sharpen. **No name anywhere.**
  - On screen: a white print on a blurred, darkened copy of itself, a 2-frame white flash, a pop, and a sub-drop + snap.
  - On "swastika" the camera moves onto the patch and a red circle draws round it. Then the emblem pops as a ~1 s sticker beside it (drawn in code), never full screen.
- **"A mosque was attacked": better B-roll.**
  - Tal's AP photo (daylight, police SUV, worshippers in the lot) was **not found**. Web search turned up AP/Getty credits (Jeffrey Phelps, Andy Manis) but not that frame.
  - Also: `src_v2/mosque_daylight.png` was a copy of the gunman selfie, so it was never used.
  - Used instead: the daylight FOX6 drone frame of the same building, with the whole MILWAUKEE ISLAMIC DAWAH CENTER sign readable and police in the lot, as a print with a slow push.
- **David Alston:** Tal's wider family photo, by the MILWAUKEE ISLAMIC sign. Shown as a print with the shutter SFX and a push. Credit: DAVID ALSTON · FAMILY PHOTO.
- **Star of David + crescent:** Tal's blue Star of David (white keyed out) and a green #008000 star-and-crescent drawn to his spec. Both have a white outline, shadow and glow, the same size, mirrored beside his head, and pop on their words.
- **Articles (proof device):** real screenshots as torn clippings that slide in, with a gold #FACC27 highlighter on the spoken words:
  - NPR "Milwaukee mosque was targeted in shooting by a 19-year-old gunman, authorities say" (11 Dec 2026), on "a mosque was attacked".
  - PBS NewsHour/AP "British leader says 'vile' synagogue assailant 'attacked Jews because they are Jews'" (2 Oct 2025), on "Jews are constantly being attacked".
  - Iman's two AP Nigeria cards, restyled.
  - No David article: none naming him could be captured in time. That is for V3.
- **His platform:**
  - A phone with his real @talthetraveler profile. The logged-in UI (Edit profile / View archive / note bubble) is covered.
  - The grid scrolls, then his "What makes you happy?" reel (the Muslim man of "A Muslim man's message to the haters") flies out as his real footage.
  - The "Meeting a Japanese Christian" reel was tried first and dropped there, because its burned captions doubled ours.
- **The Muslim flurry:** Tal's 3 photos, the Muslim man from his own film (2 frames), and Eid on Wikimedia Commons (2). Each pops in as a print and swipes out sideways, directions alternating. 7 cards, 0.34 s each, a pop and a whoosh on each. This is a deliberate flurry under the min-shot rule.
  - The collage and the group-with-official photo were dropped (Tal).
  - **The Side Quester travel footage (Pakistan, Jordan) was deliberately NOT used:** `sidequester-kit/PRIVATE-RULES.md` keeps that persona apart from Israel content.
- **His POV meetings:** a 3-card burst before the hug: "Meeting a Japanese Christian" (handshake; group hug), cropped above its burned captions and its own SA watermark, and "Christians at the Jordan". Plus "Christians at the Jordan" on "because no one should be attacked".
- **More B-roll:** 46.2 s of 71.2 (65 %, V1 48 %). His face stays on the hook, "We are living in a world where / dehumanization", "breaks my heart", "I stand with you / unacceptable / same enemy: extremism", and the close.
- **Graphics upgrade:**
  - Red boxes: the box wipes in over 5 frames, then the text snaps in with an overshoot. Each box has a shadow and its own 1-1.5° tilt. Key words are bigger (MURDERED, EXTREMISM, NOT ALONE).
  - Maps: charcoal with a grid and a vignette, a camera move into the country, the US glowing, pins that drop with a gold pulse ring, labels typed on.
  - Credits: one dark pill in the same place every time.
  - Grain + vignette on news footage only.

## Devices taken from his references (device -> reference -> where in V2)
| device | reference | where |
|---|---|---|
| 4-frame snap zoom on the key word, slow drift between, cut on the next word | `formats/erez-fast-cut.md` (Erez flow) | "Muslim" 2.84, "Jew" 4.65, "dehumanization" 25.92, "heart" 39.80, "unacceptable" 54.24, "extremism" 57.56, "not alone" 68.44 |
| red box on the word, the number big | Juan's Iman cut (LESSONS 2026-12-13), Iman V5 | the hook, 19-YEAR-OLD, 21-YEAR-OLD / MURDERED, DISAGREEMENT..., UNACCEPTABLE., SAME ENEMY: EXTREMISM, YOU'RE NOT ALONE |
| proof: a torn clipping + gold highlighter on the spoken words | `formats/sa-story-style.md` 4.7 | NPR at 7.0, AP x2 at 29.6, PBS at 34.0 |
| places: a map that flies in, the country lit, a flag sticker on the word | `sa-story-style.md` 4.4, Iman V5 flags | US 27.26, Nigeria flag 29.68, world pins 32.34 |
| a sticker beside the head on its noun, never on it | `talking-to-camera-effects.md` (Juliet Simone stacked intro) | crescent 2.84, Star of David 4.68, emblem 11.45 |
| photo burst, fast pops on one idea | `quote-then-rich-burst.md`, `name-line-then-places-burst.md` | Muslim flurry 48.63, POV burst 60.05 |
| the creator's own profile as the CTA picture | Iman V5 SA profile ending (Tal's notes to Juan) | @talthetraveler phone 44.63 |
| transitions: light leak at chapter changes, a white flash on the one reveal, whips on moves | `sa-story-style.md` 4.11 | leaks 6.97 / 27.26 / 44.63 / 58.72; flash 8.70 (+32.34 into the world); whips at 9 B-roll entries |
| a sub-drop under the big number/reveal; a camera shake on hits | `sa-story-style.md` 4.5, `voiceover-broll.md` | gunman 8.70, MURDERED 13.94; shakes on I STAND WITH YOU, MURDERED, DEHUMANIZATION, UNACCEPTABLE, EXTREMISM |
| no text at the top and bottom at once | Tal's Dr Jonna note (LESSONS 2026-12-10) | captions off while the hook title is up (0-2.84) |
| `system/scripts/effect.mjs` (glass graph, LCD, over-the-shoulder) | - | not used: no line here is a number or a screen, and Tal said add nothing new |

## V2 QA (rendered file `JSWM_V2_REVIEW.mp4`, sha256 b133e832eee4f85571b8b9efca4d2faa0c567a5b4436e71df256f93d9fd4bfa9)
- **qa-gate: PASS**, 0 hard failures.
  - flash_cuts ok on 25 cuts; -14.5 LUFS; -1.9 dBTP; 0 black; no clicks/drop-outs; no duplicate shots. The logo check is a waived soft check (no SA logo on this video, by Tal's note: "found: false").
  - Soft warnings: caption_sync (76 % on words, 3 captions held 0.3-0.5 s into the breath after a word) and the legacy title heuristic.
  - The first V2 builds FAILED flash_cuts: the gunman reveal's white flash scored as a 0.03 s shot.
    - First fix: moving the flash into the shot as a bloom (0.6 -> 0.1). It still scored 0.37 on the second frame.
    - Final: a softer bloom (0.3 -> 0.02) passes.
- **min-shot:** no shot under 1.2 s. The flurries are cards popping/swiping on one background, so they aren't scored as cuts. They are deliberate (0.34 s and 0.52 s cards).
- **blackcheck:** clean.
- **Words:** Groq on the render heard 209 of 210 reference words exactly. The one difference is "alaykum" heard as "alaikum" (the same word, spelled differently).
- **Faces:** `_review/JSWM_V2_facebox_sheet.jpg` - 38 frames from the render with the CenterFace box drawn in green and chin + 40 px in yellow. All text (captions, every red box, the hook title, both symbols) sits below the yellow line or beside/above the head; checked by eye.
- **Checked by eye:**
  - 15 fps strips across 34 cuts (`_review/JSWM_V2_cuts_0-2.jpg`).
  - Stills of every graphic (`_review/JSWM_V2_graphics_stills.jpg`, `_review/JSWM_V2_graphics_segs.jpg`).
  - 1 fps sheets (`_review/JSWM_V2_frames_0/1.jpg`).
- **Fixed along the way:**
  - The phone screen ran past the end of the profile column (black).
  - Burned captions in his Japanese-Christian reel doubled ours: the fly-out was switched to the "What makes you happy?" reel, and the cards were cropped above the captions.
  - The reel's own SA watermark was cropped off.
  - The Muslim man was shown four times: one shot was swapped for "Christians at the Jordan".

## V2 caveats / for V3
- Tal's AP daylight mosque photo was not found; the FOX6 drone frame of the same building stands in. If Tal can send the file, it drops straight into `s01-mosque`.
- No David Alston article clipping: none naming him could be captured (search results named no guard). For V3.
- Rights: every news shot, both article screenshots and the Telegraph photo are uncleared. Tal's three flurry photos have no recorded origin (they look like stock: check the licence before posting). The music is a commercial score with no established licence.
- The gunman's photo and the drawn swastika emblem appear on Tal's instruction, with no name, and the emblem only as a ~1 s sticker. **Platforms may flag hate symbols even in a condemnation context.**
- The Side Quester footage was kept out on purpose (PRIVATE-RULES).
- The coordinator also asked for camera shakes on hits, a glow on the symbols, grain on news only, and an SFX layer. All are in. Every SFX is from the in-house library or own-synth; the Mixkit/CC0 library files are on the offline A: drive.

---------------------------------------------------------------------------------------------------------------------------

# V3 (2026-12-14) = V2 + Tal's 5 notes on V2, nothing else
Files: `JSWM_V3_REVIEW.mp4` (+ `.qa.json`), `JSWM_V3_REVIEW_chat.mp4`, plan `v3.json` (`tools/v3make.py`), chain `tools/chain3.sh`,
gates `tools/qa3.sh` + `tools/facesheet.py`. V2's files and specs are kept (`edit-v2.json`, `phrases-v2.json`, `cues-v2.json`,
`inserts.resolved-v2.json`, `v2.json`). Every V2 segment was reused; only the hook title and two credit pills were re-rendered.
1. Flurry credit: "@TALTHETRAVELER" only. The Commons authors (FroyR, CC BY-SA 4.0; Khoshhat, CC BY 4.0) go in the post caption; they stay in SOURCES.md.
2. 58.72-61.60 "and we should be fighting for a better future for our kids and fighting": the beach kids and the POV card burst are gone. His face (A-roll) runs from the EXTREMISM snap to the hug. The hug on "for humanity together" (61.60-63.73) stays. The whoosh/pops/leak/whip that belonged to the removed B-roll are gone too.
3. 63.73-end: the FOX6 police tape is gone. His face carries the whole close ("I'm sorry ... you're not alone ... Assalamu alaikum"), with the same slow push and snap on "not alone".
4. Captions from frame 1: "Assalamu alaikum" (0.00) / "and shalom." (0.70), at the normal caption line below his chin, while the title is up (Tal overrides "no text top and bottom" for this video).
5. Title: "A MESSAGE FROM A JEW / TO THE MUSLIM COMMUNITY / ATTACKED IN AMERICA" (Tal's words), three lines, type 60/54/60 so the box is 894 px (inside 980), centred y 180 and above his hair. Held 0.04-2.84 s like V2: from 2.84 the "Muslim" snap zoom enlarges his head into that space.
B-roll now 40.6 s of 71.2 (57 %).
Found while building V3: in V2's final build the `"leaks"` key had been swallowed by a comment on the `"flashes"` line of
`v2make.py`, so **V2's final render had no light leaks** (whips, flashes and everything else were in). V3 restores them at
6.97, 27.26 and 44.63; the 58.72 leak went with the removed B-roll.

## V3 QA (rendered file `JSWM_V3_REVIEW.mp4`, sha256 6a9b8493ccf0998bbcf3190a46db4b67e495c8f9884723c094b3a4c0f6540184)
- qa-gate: **PASS**, 0 hard failures (20 cuts, no flash cuts, -14.5 LUFS, -1.9 dBTP, 0 black, no clicks, no duplicate shots). The logo check is waived (no logo). Soft warnings: caption_sync (75 % on words, 3 captions held into the breath after a word) and the legacy title heuristic.
- min-shot: no shot under 1.2 s. The A-roll now runs continuously over 58.72-61.60 (2.88 s) and 63.73-66.40 (2.67 s).
- blackcheck: clean.
- Words: Groq on the render heard 209 of 210 words exactly. The one difference is "alaykum" heard as "alaikum".
- Face-box sheet `_review/JSWM_V3_facebox_sheet.jpg` (42 frames): the title sits above his hair, captions and every box sit below chin + 40 px, and the symbols are beside his head. Checked by eye.
- Strips across 33 cuts (`_review/JSWM_V3_cuts_0-2.jpg`), checked by eye. The snap zooms still land on their words (times unchanged).

---------------------------------------------------------------------------------------------------------------------------

# V4 (2026-12-14) = V3 with ONE change: the title card's style
Tal: "the title card should be like this" (`src_v2/title_reference.png`, a beach reel with "Beach video idea / for your next beach trip").
- The title: "A message from a Jew / to the Muslim community / attacked in America".
  - Plain white sentence case straight on the picture, with a soft dark shadow; no box, no outline.
  - Montserrat SemiBold 54 px, 1.15 line height, centred. The longest line is 726 px (67 % of the width).
  - The block sits at y ~120-325, above his hair (crown ~y 350).
  - A 6-frame fade-in; the three title SFX are removed.
  - Rendered by the new `plaintitle` fx kind in `tools/v2seg.py`.
- Everything else is V3: every segment reused, captions from frame 1 below his chin, same timing (0.04-2.84 s).
- Plan: `v4.json` (`tools/v4make.py`). Chain: `tools/chain4.sh`. Gates: `tools/qa4.sh`. V3's specs are kept (`edit-v3.json`, `phrases-v3.json`, `cues-v3.json`, `inserts.resolved-v3.json`).
- Title stills: `_review/JSWM_V4_title_still.png` (from the render) and `_review/JSWM_V4_title_still_prerender.png`.
- V4 QA (on the render, sha256 f95ae97b8e52c46efc3117608dc5874e6b1dd410fdbc1636ac38773a4f0ff0e1):
  - qa-gate PASS (0 hard; -14.5 LUFS, -1.8 dBTP; logo check waived).
  - min-shot: no shot under 1.2 s. blackcheck: clean.
  - Words: 209/210 (the 1 = "alaykum" heard as "alaikum").
  - Face sheet `_review/JSWM_V4_facebox_sheet.jpg` (41 frames): the title sits above his hair, captions below his chin. Checked by eye.
  - Strips: `_review/JSWM_V4_cuts_0-2.jpg`.

---------------------------------------------------------------------------------------------------------------------------

# V4 FINAL master (2026-12-15) - "make it highest quality"; the same cut, no creative change
Files: `JSWM_V4_FINAL.mp4` (+ `.qa.json`) and `JSWM_V4_FINAL_chat.mp4` (720x1280, 15.9 MB).
- The final file: 1080x1920, 30 fps CFR, H.264 High, yuv420p tv/bt709, 20.5 Mbps video + AAC 320k, 184.7 MB, 71.200 s.

## How
- **A-roll** (`tools/aroll_final.py`):
  - Built from the 4K HLG source in ONE decode through the same look chain (`tools/look.txt`, look B), cropped at 4K and scaled DOWN to 1080 with lanczos. Lossless (x264 qp 0) + PCM.
  - Per-beat input seeks drifted ±1 frame against V4, so the A-roll uses one continuous decode plus measured per-beat corrections (`_review/aroll_final_offsets.json`).
  - Verified frame-for-frame against V4's A-roll by a full decode: all 10 beats at offset 0.
  - Look: face and wall mean RGB within 1 level of V4 at 1.5 / 30 / 66 s.
  - Disk: no 4K intermediate was written (a lossless 4K mezzanine would be ~5 GB).
- **The 8 snap zooms** (`render_snap4k` in `tools/v2seg.py`): each frame is cut from the 4K source (base framing + snap + shake composed into one crop) and scaled down with lanczos.
  - The frame selection is the A-roll's (one decode, same trims). The seek-based versions landed 1 frame off on 2 snaps.
  - All 8 were checked against V4's snaps: offset 0, MSE 2-16 on 68x120 greys, i.e. the same frames, sharper.
  - A shake near the frame edge now shifts the 4K window inside the picture instead of leaving a black sliver.
- **News:** the three 720p clips (FOX6 `fx_people` / `f7_line`, NBC 26 `nb_pray`) have no better version: YouTube's best for ipu2hywXIt8, 7sEUnyYCfDk and CWYlsxrIhQE is 1280x720. They are kept as they were. Every other news clip was already 1080p.
- **Everything lossless until ONE encode:**
  - Segments: x264 qp 0 (`JSWM_LOSSLESS=1`). Composite: lossless + PCM (`v4final.json`, `"lossless": true`).
  - The caption pass is the single video encode: x264 slow, crf 14, High, capped at 25 Mbps peak (crf 14 alone gave 343 MB / 38 Mbps), then AAC 320k + the true-peak limiter.
- **Graphics, cards, clippings and captions:** rendered natively at 1080, the same code as V4.

## Proof
- **Same cut:**
  - Duration 71.200 s and 2136 frames, both equal to V4.
  - Words: 209/210 (the 1 = "alaykum" heard as "alaikum").
  - SSIM at 1 fps vs V4: mean 0.963, min 0.901, no second under 0.85. PSNR mean 41.3 dB.
- **Gain:** side-by-side crops `_review/JSWM_V4_FINAL_vs_V4_snapzoom_25.95.png`, `..._snapzoom_68.9.png`, `..._news_bondi_43.0.png`.
- **Gates:** blackcheck clean; loudness -14.4 LUFS / -2.0 dBTP; face sheet `_review/JSWM_V4FINAL_facebox_sheet.jpg`; strips `_review/JSWM_V4FINAL_cuts_0-2.jpg`.
- **qa-gate FAIL, flash_cuts.** min-shot now reads 8 "micro-shots", all inside the EXISTING transitions, each the same in V4 and FINAL frame by frame (`_review/JSWM_V4_FINAL_flashcheck.jpg`):
  - the gunman bloom (8.70)
  - the camera move onto the patch (11.27-11.37)
  - the white flash into the world map (32.27-32.57)
  - the whip into the Milwaukee community shot (37.17)
  - the EXTREMISM snap (57.67)
  - The detector's scene score crosses 0.3 there now because the frames are sharper and higher-contrast; V4's softer frames stayed under.
  - **Not hidden and not "fixed" by changing the cut.** To make the gate pass, those five transitions would need a small softening (a 1-2 frame motion blur), which is a visual change - Tal's call.
- **One frame differs** in the 32.34 flash: FINAL is fully white on 2 frames where V4 had 1 white + 1 at ~70 % over the Nigeria shot. The cause was not found in the time; same flash, same timing.
- **Kept for a fast re-encode:** `JSWM_V4F_BROLL_RAW.mov` (1.6 GB, the lossless composite). Deleted: the lossless A-roll, the lossless caption pass and the WAVs.
