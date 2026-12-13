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
