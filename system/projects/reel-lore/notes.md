# T27 "type of lore I'm creating while everyone my age is in college"

Preview only. Nothing uploaded or posted. File: `preview.mp4`, 540x960, 30 fps, H.264 + AAC, 12.87 s, 5.32 MB.
Working files: `A:\CLAUDE WORK\reels\lore\` (`build.py`, shared `..\_tools\rb.py`, `ref\`, `ref2\` reference study copies, `qa\` frames).

## Which entry I used

**Library entry: none exists.** `00003369-tal_reference_library.txt` has no entry for `DcJOFcFyLHM`: I searched the id and its phrases, also with whitespace stripped. It is in the master table (row 76) and in `00003331-Tal_Templates_Oct25g.txt`, section E, "Relatable one-caption reel". I used those plus the reference itself.

## The biggest decision: this is two shots, not a flicker

Queue and master say "over jumps and rides", 0.45 s flicker, letterboxed. **The actual reference does not do that.** It is two raw 9:16 shots. Under the rule that a recreate matches its reference, I matched the reference: a ride, then a jump.

The flicker comes from a sibling, `DbWtttKPNuq`, which I also downloaded: 13 cuts in 6.9 s, about 0.45 s each. If Tal wants the flicker version it is a different reel and needs a letterboxed set of horizontal clips. Not built.

## The reference, as measured

Downloaded at low quality (720x1280, 12.87 s, @sawyershawd). 2 frames on the sheet plus 1 full size, a 6-frame strip, cuts by scene detection, audio onsets, loudness -14.6 LUFS.

| measured | reference | this reel |
|---|---|---|
| cuts (s) | 6.07 | 6.07, 0 frames off |
| length | 12.87 | 12.87 |
| framing | full 9:16, raw, selfie then action | same |
| text | white medium sans, 3 lines, 29-38% down, about 3.1% line height, one line of text held to the end | same size and height, Segoe UI Semibold, **2 lines** because the master's line breaks there. The reference's text sits on his helmet; mine never touches a face |
| shape | smiling mid-climb selfie, then the payoff | smiling on a tractor trailer, then the jump |
| grade | raw phone | none added |

## Song

**"American Boy (Karaoke Version)", Estelle ft. Kanye West**, from `assets/music-library/Sound Design/Background Music/By Artist/KANYE/`, song 27.99-40.86 s. **COMMERCIAL. Baked into the preview only; add a song in Instagram, or a baked-in copy can get the reel muted. Tal did not name this track; I picked it.** Steady 117.5 BPM, ironic and upbeat, the kind the template asks for.

The reference's song is "Adventure of a Lifetime" (a VIBES remix per the templates; the master table's title is cut off). It is not local and I did not rip it. That is the one to use in Instagram for a true match.

Whisper (small) on the slice returned only "Music". No lyrics. It is a karaoke track, so a backing vocal I cannot hear is possible.

**Reference audio check:** `A:\CLAUDE WORK\reels\lore\refaudio_check.mp4`, my cut beside the reference with its audio under both. Working file, never to be delivered. Measured only, I cannot hear it. My cut at 6.07 is +5 ms from a strong downbeat in the preview's song (strength 38). In the reference the cut sits in a break and its beat enters at about 7.0 s, so the feel at the cut differs.

## Shot table

| reel time | len | text | clip (`A:\COPY 12\...`, bytes) | in | why it is here |
|---|---|---|---|---|---|
| 0.00-6.07 | 6.07 | the line | `a pakistan\iCloud Photos\IMG_4709.MP4` (5,190,322) | 0.30 | he is laughing into the lens on the back of a tractor trailer, mountains behind: the ride, and the reel's face |
| 6.07-12.87 | 6.80 | same | `indonesia\phone clips\IMG_2752.MP4` (20,891,231) | 24.0 | on the edge of a sea cliff in a bungee harness. He leaves the platform at about 9.0 s and the camera follows him down to the waves. It needs the full hold to pay off |

## Flags

- **The line.** "while everyone my age is in college": his age is an open question in `no-money-travel.md`, and this clip order is not chronological. It is the format's line, not a dated claim. His call.
- **Handheld selfie:** the index marks the first clip "handheld-ok", not locked. It held up in the frames, but it is the one to watch. His mouth moves with no sound under it, as in the reference.
- **Bungee:** no face shows, only the red helmet and his back. The index says it is him.
- A plain 2-shot reel is much simpler than the rest of the queue. If he finds it thin, the flicker version is the alternative above.
- No logo stamped; the brief did not ask for one.

## Checks run on the final file

- [x] Frames every 2 s and either side of the cut: 10 looked at, plus 9 through the jump, 8.9-9.8 s, because his body crosses the text there
- [x] Text never on a face: confirmed; through the jump it sits on his shorts and legs
- [x] One text layer: one caption, held
- [x] Shots at least 1.2 s: shortest 6.07 s
- [x] -14 LUFS measured on the file: -13.9 LUFS, true peak -3.8 dBTP, LRA 0.4
- [x] Audio reaches the last frame: audio 12.867 s, video 12.867 s, 386 frames. Rendered video only, then muxed
- [x] HDR: both clips ffprobed, bt709, no tone-map needed
- [x] Paths matched by name AND size against `harddrive-listing.csv`
- [x] No shot repeated across the three reels
- [x] Under 20 MB
- [ ] `selfreview.mjs`: not run, it needs an EDIT.json from the street pipeline
- I looked at stills only. I cannot play video or hear audio.
