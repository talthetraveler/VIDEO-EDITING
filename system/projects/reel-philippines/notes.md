# T13 Philippines: "You must be so rich!" -> "Cost: $0"

Preview only. Nothing uploaded or posted. File: `preview.mp4`, 540x960, 30 fps, H.264 + AAC, 31.13 s, 17.1 MB.
Working files: `A:\CLAUDE WORK\reels\philippines\` (`build.py` rebuilds the reel, `ref\` holds the reference study copy).

Lead reference: `DeMtzO8oEae` (Will Bailey, 32.4 s). Downloaded at low res, a contact sheet (one frame every 2 s) plus 1 full frame looked at, cuts and loudness measured.
What was copied: the TYPE. Selfie hold with the quote in the sky, 5.07 s, then a hard cut on the drop into a letterbox with a
2-line white caption above the picture, about 3.6 s per line. No content, no audio from it.

## Song

**"First Person Shooter (Instrumental)", Drake feat. J. Cole**, from
`assets/music-library/Sound Design/Background Music/By Artist/DRAKE/`. **COMMERCIAL. Baked into the preview only. Add it in
Instagram, or a baked-in copy can get the reel muted.** Tal has not named this track; I picked it. It is a hard flex-rap beat for
the irony, and it has a 23 s quiet intro with a bass drop, which is the hold-then-burst. Slice starts at song 18.44 s, so the bass
lands exactly on the first list cut at 5.07 s. Plays to the last frame. Whisper scan of the final audio returned only "Music", no
lyrics. (`No More Parties in L.A. (Instrumental)` was rejected: it has vocal samples, and whisper heard them.)

Cuts sit on the track's strong bar hits, 1.96 s apart. Offset of each cut from the nearest onset in the render: 1, 17, 14, 12, 9,
14, 21, 10 ms (all within a frame).

## Shot table

| reel time | len | caption | layout | clip (`A:\COPY 12\PHILLIPINES\...`) | source in | why it is here | fact source |
|---|---|---|---|---|---|---|---|
| 0.00-5.07 | 5.07 | "Traveling again? You must be so rich!" | full frame | `good videos\temp_video_1709605738090.mp4` (49,260,626 b) | 0.00 | he is laughing with his hand over his mouth while the line sits in the sky: the joke lands on his face | hook line is the format's, see flags |
| 5.07-8.00 | 2.93 | Swimming with whale sharks / Cost: $0 | letterbox 16:9 | `gopro vlog\GH010945.MP4` (201,623,438 b) | 6.80 | biggest wow, first thing after the drop | IMG_0367 on camera: "I don't pay for canyoneering or whale sharks, and I make you the video"; book p83 |
| 8.00-11.97 | 3.97 | Jumping off cliffs / Cost: $0 | full frame | `phone clips\IMG_0467.MOV` (28,842,469 b) | 0.50, played at 0.8x | it is him, mid-air on the cut, then the splash. GPS 9.79, 123.38 = Kawasan | IMG_0478 on camera: "I'm jumping off cliffs ... all for free"; book p83-84 |
| 11.97-15.90 | 3.93 | 35 rides around Siargao / Cost: $0 | full frame | `phone clips\IMG_1020.MP4` (3,837,800 b) | 0.35 | his real laugh, on the truck. Clip GPS 9.81, 126.01 = Siargao; a neighbouring truck MOV is dated Feb 29 2024 | number: book p90. IMG_1018 on camera: "hitchhiking right now in the Philippines on the back of this truck" |
| 15.90-19.83 | 3.93 | Riding a "bison" / Cost: $0 | full frame | `phone clips\IMG_1125.MP4` (8,639,163 b) | 7.00 | the laugh of the list; his own wrong word, in quotes the way the reference quotes "locals" | "I'm just riding a bison right now in the middle of the Philippines" (360 clip, Feb 28). Cost: see flags |
| 19.83-21.80 | 1.97 | A night on a houseboat / Cost: $0 | full frame | `phone clips\IMG_2418.MOV` (1,258,562 b) | 0.10 | the wide. 3:4 source, side-cropped to 9:16 (vertical to vertical). GPS 11.94, 120.20 = Coron | IMG_2411: "our personal houseboat where we're gonna be spending the night"; IMG_2431: "two days on the houseboat making videos, eating for free in exchange"; book p93-94 |
| 21.80-23.73 | 1.93 | (same caption, no change) | full frame | `phone clips\IMG_2417.MP4` (2,338,396 b) | 3.20 | second half of the same line, arriving on the red bow, cut on the bar hit | same |
| 23.73-27.70 | 3.97 | Diving with thresher sharks / Cost: $0 (they paid me) | letterbox 16:9 | `gopro vlog\GH011291.MP4` (141,612,670 b) | 4.00 | the twist before the total; the tail is unmistakable | book p85-86: paid $85, "getting paid to go scuba diving with thresher sharks" |
| 27.70-31.13 | 3.43 | Total: $0 | full frame | `drone\DJI_0058.MP4` (106,512,805 b) | 1.00 | arms wide on a white beach, as rich as anyone ever looked. Dated Mar 4 2024 (Balabac days in his transcript) | sum of the list above |

All paths matched by name AND size against `harddrive-listing.csv`. Each list item is the literal thing the caption names.

## Decisions Tal may want to change

- **Colour, not black-and-white.** The recipe says "near black-and-white" (preset `noir_desaturated`, sat 0.14, mean 0.19). The
  reference is not. On 4 of its frames saturation is 0.09-0.16 on the whole frame but 0.27-0.49 inside the picture: those numbers
  were diluted by the black bars. The list picture is full colour, so I matched that and added no grade (his note: "don't add
  colors"). The preset entry in `no-money-grades.md` probably needs correcting; I did not touch it.
- **Mostly full frame.** The reference letterboxes every list clip. Here the literal shots for jump, truck, buffalo and houseboat
  exist vertically only, so per the brief they run full frame with the caption over the sky at the same height; only the two
  horizontal GoPro sharks are letterboxed.
- Six list items, cut from nine candidates for length. Confirmed and ready if he wants a swap: zipline, ATVs, Balabac island tour,
  eating for free.
- The jump is slowed to 0.8x. The source is 240 fps, so it is clean. Needed so the caption clears his helmet.
- Font is Century Gothic Bold (his caption pick, close to the reference's geometric sans), 33 px on 960 = 3.4% of frame height.
- No logo stamped on this preview; the brief did not ask for one.

## Flags

- **"Riding a bison, Cost: $0" is unconfirmed.** He says the line on camera, but no source says what it cost. The shot used has no
  GPS and is not the clip he says it in. Drop it if anyone paid.
- **"35 rides" comes from the book only.** No clip has him saying it.
- **"Total: $0" adds up this list only**, not the trip. The book has him paying for a $20 flight (p90) and a $3 bus (p81), and earning
  money from videos on the same trip. A viewer could push on it: his call.
- **Hook line is the format's joke.** Nobody on record said it to him.
- **Reference praise:** sources disagree on whether "Great" was for this reel or `Dd91OHvolzZ`.
- **Steadiness:** the index marks the hook selfie and the truck clip as shaky. Both are on moving vehicles and looked fine in the
  frames, but they are the two to watch.
- Houseboat: his on-camera words say "personal houseboat", the book says an empty staff boat. The caption fits both.
- Master file error, not used here: it calls `IMG_0627` a Siargao ride, but the transcript has that clip in the Malapascua hitchhike.
- Whale sharks and thresher sharks are named by eye from the frames, plus the transcript and book. The GoPro files carry no location.

## Checks run on the final file

- [x] Frame every 2 s and at every cut: 25 frames looked at, plus every 0.5 s over the text zone (62 frames), plus 2 at full size
- [x] Shots at least 1.2 s: shortest 1.93 s
- [x] No shot used twice: 9 different source clips
- [x] Text never on a face: confirmed on those frames; one early build had it on the helmet, fixed by moving the in-point
- [x] One text layer: one caption image per shot, hook text gone at the first cut
- [x] -14 LUFS measured on the file: -14.0 LUFS, true peak -1.2 dBTP, LRA 7.1 (ffmpeg ebur128). Plain gain, no limiter
- [x] Audio stream reaches the last frame: audio 31.133 s, video 31.133 s, 934 frames. Rendered video only, then muxed
- [x] HDR: every used clip ffprobed, all bt709, none HDR, so no tone-map was needed
- [x] Range: file tagged limited (tv), bars read Y=16. Hook luma spans 5-245 and truck 11-241, slight scaler overshoot
- [x] Mute test: each caption names what is in its shot
- [ ] Caption re-transcription: not applicable, there is no speech
- [ ] `selfreview.mjs`: not run, it needs an EDIT.json from the street pipeline and this reel was built by `build.py`
- I looked at stills only. I cannot play video or hear the song, so the feel of the cut and the drop are unheard.
