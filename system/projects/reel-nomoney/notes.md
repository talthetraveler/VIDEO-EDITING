# T14 "but I have no money to travel" -> "neither did I."

Preview only. Nothing uploaded or posted. File: `preview.mp4`, 540x960, 30 fps, H.264 + AAC, 10.70 s, 3.44 MB.
Working files: `A:\CLAUDE WORK\reels\nomoney\` (`build.py`, shared `..\_tools\rb.py`, `ref\` reference study copy, `qa\` frames).

## Which entry I used

**Library entry: none exists.** `00003369-tal_reference_library.txt` has no entry for `DaPMKNYy9lW`: I searched the id and its phrases, also with whitespace stripped, and got nothing. It is in the master table (row 27) and in `00003331-Tal_Templates_Oct25g.txt`, section F, "Question -> answer swap on the drop". I used those plus the reference itself.

## The reference, as measured

Downloaded at low quality (720x1280, 10.67 s, @aagnesefontana). 7 frames looked at, 2 full size, cuts by scene detection, audio onsets, loudness -14.1 LUFS.

| measured | reference | this reel |
|---|---|---|
| cuts (s) | 2.17, 3.70, 4.97, 6.53, 7.67, 8.77 | 2.07, 3.70, 5.03, 6.67, 7.70, 8.70 |
| difference, frames | | -3, 0, +2, +4, +1, -2 |
| length | 10.67 | 10.70 |
| answer swap | at 3.70, on the first wide | at 3.70, same |
| framing | full 9:16, raw phone, no letterbox | same; no horizontal clip used |
| text | 2 lines in quotes, bold sans, 25-29% down, about 2.4% line height, one line "yes." same spot | same height and size, Segoe UI Bold. **Reference hook text is black on fog; mine is white, because my two setup skies are blue** |
| shape | grumpy selfie, empty road, then postcards | Tal on a highway thumbing a ride, Tal small on an empty road, then the proof |
| grade | looks like natural phone colour | none added. The master's "cool alpine" reading is the sky and fog in that reel, so I did not push cool onto these clips |

Why the -3 and +4: I moved those cuts onto the nearest hit in the song used here, because you hear this song, not the reference's. Every other cut is within 2 frames of the reference.

## Song

**"Amen (Official Instrumental)", Drake**, from `assets/music-library/Sound Design/Background Music/By Artist/DRAKE/`, song 13.36-24.05 s. **COMMERCIAL. Baked into the preview only; add a song in Instagram, or a baked-in copy can get the reel muted. Tal did not name this track; I picked it.** Quiet intro, then a huge hit at 17.06 s, which lands on the answer swap at 3.70.

The reference's song is "MONTAGEM DESCE" (master table, title cut off there). It is not in the local library and I did not rip it from the reel. That is the one to use in Instagram if he wants a true match.

Whisper (small) on the slice returned only "Thank you for watching!", a known false reading on music. No lyrics.

**Reference audio check:** `A:\CLAUDE WORK\reels\nomoney\refaudio_check.mp4` is my cut beside the reference with the reference's audio under both. Working file, never to be delivered. Measured only, I cannot hear it. The reference's own cuts sit 39-120 ms off its own beats, so it is not cut tightly on them.

| my cut (s) | nearest hit in the Amen preview | strength |
|---|---|---|
| 2.07 | -12 ms | 7 |
| 3.70 | +4 ms | 44 |
| 5.03 | -6 ms | 4 (weakest, a light tick) |
| 6.67 | +20 ms | 13 |
| 7.70 | -3 ms | 45 |
| 8.70 | -16 ms | 12 |

## Shot table

| reel time | len | text | clip (`A:\COPY 12\...`, bytes) | in | why it is here |
|---|---|---|---|---|---|
| 0.00-2.07 | 2.07 | "but I have no money to travel" | `Turkey\iphone clips\IMG_6814.MOV` (1,489,306) | 0.30 | thumb out on a highway, the objection made real; ends on his smile as he turns |
| 2.07-3.70 | 1.63 | same | `a. Mauritania\iCloud Photos\IMG_3540.MP4` (26,984,876) | 21.0 | tiny, alone, thumb out, nothing for miles: the "boring" beat before the drop |
| 3.70-5.03 | 1.33 | neither did I. | `Africa Tour - Ethiopia, tanz, vic falls\iCloud Photos\IMG_5840.MP4` (4,619,889) | 0.3 | the edge of the falls with a double rainbow, the biggest answer first |
| 5.03-6.67 | 1.63 | same | `Vietnam\iphone clips\IMG_7528.MP4` (3,649,711) | 1.6 | him close at a mountain pass, between two wides |
| 6.67-7.70 | 1.03 | same | `a. Mauritania\iCloud Photos\IMG_4060.MP4` (4,201,925) | 4.2 | arms out on the ore train at golden hour |
| 7.70-8.70 | 1.00 | same | `a pakistan\iCloud Photos\dji_mimo_20250806_165024_20250806165024_1754482189749_video.MOV` (23,329,892) | 7.2 | laughing with strangers on a boat: the people part of the answer |
| 8.70-10.70 | 2.00 | same | `Laos\IPHONE CLIPS\IMG_6081.MOV` (1,346,305) | 0.15 | kayak into the sunset, the place you want to be, so it ends calm |

Seven clips, six countries: Turkey, Mauritania (twice), the falls, Vietnam, Pakistan, Laos. All vertical.

## Flags

- **The answer is a claim.** "neither did I." is the format's line and his framing. A viewer can push on it: his call.
- **Shots under 1.2 s:** 1.03 and 1.00 s. The reference's matching shots are 1.14 and 1.10 s.
- **The falls:** named by eye and from the folder. I did not confirm which country, and it is a paid-tour kind of place, which sits oddly with the line.
- **Turkey clip:** two other people walk beside him, adults from behind, not identified.
- **Mauritania ore train** is also a subject of the separate Mauritania reel. A different clip, not one of its shots.
- No logo stamped; the brief did not ask for one.

## Checks run on the final file

- [x] Frames every 2 s and either side of every cut: 19 looked at, plus 3 larger of the Vietnam shot, which I re-cut because his face left the frame too early
- [x] Text never on a face: confirmed on those frames
- [x] One text layer: one caption per shot, swap at 3.70
- [x] Shot lengths: see table and flag
- [x] -14 LUFS measured on the file: -13.9 LUFS, true peak -1.0 dBTP. **A limiter caught the peaks here; the other two reels are plain gain**
- [x] Audio reaches the last frame: audio 10.700 s, video 10.700 s, 321 frames. Rendered video only, then muxed
- [x] HDR: every clip ffprobed, all bt709, no tone-map needed
- [x] Paths matched by name AND size against `harddrive-listing.csv`, all 7
- [x] No shot repeated across the three reels: 19 different clips
- [x] Under 20 MB
- [ ] `selfreview.mjs`: not run, it needs an EDIT.json from the street pipeline
- I looked at stills only. I cannot play video or hear audio, so the feel of the drop is unheard.
