# T50 Mauritania, "The sudden urge to disappear to Mauritania…"

Preview only. Not uploaded, not posted. `preview.mp4`, 540x960, 30 fps, H.264 + AAC, 43.87 s, 6.9 MB.
Working files: `A:\CLAUDE WORK\reels\mauritania\` (`plan.py` has every in-point and `why`, `build.py`, `qa.py`, `shots/`, 1080x1920 graded master `master_v.mp4`).

## Reference and what it rests on

- T50 family, measured in `00003333-Tal_Grades_Framing_Oct25e.txt`, reel 2 (`DezsabyPkos`). Tab's numbers, not re-measured. I did not see the reference itself.
- **`00003369-tal_reference_library.txt` has no entry for `DezsabyPkos` or `Ddk0c5-KnGG`** (searched by id, by partial id, by hook words, by handle). In the master, `Ddk0c5-KnGG` is logged as a 12.4 s "Purple Rain" reel, so it is a family member, not the source of this cut.
- What I did take from the library: its two "No Church in the Wild" reels (`De0y0sTqC5Q`, `Deo_KeNxCSF`) both use **the song's opening**, "the opening drum loop drives the cuts". The cut was first built on the 21 s section and was moved to the opening for this reason.

## Song

"No Church in the Wild", JAY-Z & Kanye West ft. Frank Ocean (`assets/music-library/.../KANYE/no church in the wild.mp3`). From 0.31 s, the first drum hit, on frame 1. 93 BPM, beat 0.6452 s measured (139 beats, 0.31 s to 89.99 s). The 9:16 -> 4:3 cut lands on beat 8, where the opening loop changes. A cut lands on beat 32, where the hats enter, and on beat 56 where they leave. Closer starts on beat 64.

## Shots

| # | time | sec | beats | clip (A:\COPY 12\a. Mauritania\...) | in | what | why |
|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 5.17 | 8 | iCloud Photos\DJI_20250316102731_0540_D.MOV | 10.0 | Tal on the ore wagon, arms out, full 9:16, hook text | the hook: he is on the train |
| 1 | 5.17 | 2.57 | 4 | Iron train GoPro\DJI_20250316102259_0535_D.MP4 | 6.0 | riders on one wagon | the hard cut into the window |
| 2 | 7.73 | 2.60 | 4 | ...CLIP\C0406 clips and after\C2806.MP4 | 2.35 | Tal's eyes open in the wrap | his "eyes open" shot |
| 3 | 10.33 | 2.57 | 4 | iCloud Photos\DJI_0100.MP4 | 13.0 | drone, rock domes on sand | scale |
| 4 | 12.90 | 3.23 | 5 | ...CLIP\C0843.MP4 | 1.6 | man pouring tea | a person and a ritual after the wide |
| 5 | 16.13 | 1.93 | 3 | Sd  atar\C0029.MP4 | 0.1 | stone minaret | icon of the place |
| 6 | 18.07 | 2.57 | 4 | Sd  atar\C0025.MP4 | 5.0 | man, arms out, orange walls | best colour for the grade |
| 7 | 20.63 | 2.60 | 4 | ...CLIP\C0751.MP4 | 3.6 | camels, blue robes, low sun | a crowd, on the hats entering |
| 8 | 23.23 | 1.93 | 3 | ...C0406 clips and after\C2807.MP4 | 4.0 | Tal's eyes | close-up between wides |
| 9 | 25.17 | 1.93 | 3 | ...C0406 clips and after\C2781.MP4 | 13.8 | Tal tiny on the road, waving | tiny human |
| 10 | 27.10 | 2.57 | 4 | Sd  atar\C0068.MP4 | 0.3 | man on a donkey | robed figure tableau |
| 11 | 29.67 | 1.93 | 3 | Sd iron ore\C0170.MP4 | 12.0 | Tal, goggles, blue wrap | close-up |
| 12 | 31.60 | 1.97 | 3 | Iron train GoPro\DJI_20250316110021_0569_D.mp4 | 5.0 | ore pyramid on a wagon | graphic, empty |
| 13 | 33.57 | 2.57 | 4 | ...CLIP\C0329.MP4 | 6.6 | figure on a dune ridge | small under the sky |
| 14 | 36.13 | 1.93 | 3 | Sd iron ore\C0171.MP4 | 15.0 | Tal, scarf streaming | last close-up |
| 15 | 38.07 | 1.93 | 3 | Sd iron ore\C0087.MP4 | 1.0 | lone robed figure on the road | stillness |
| 16 | 40.00 | 1.30 | 2 | Sd iron ore\C0133.MP4 | 15.0 | dusk silhouette | fastest cut, run-in to the close |
| 17 | 41.30 | 2.57 | 4 | Sd iron ore\C0130.MP4 | 13.6 | arms rise into the sun | hero closer |

Tableaux average 2.28 s, against Tab's 2.3. They tighten from about 2.6 s to 1.9 s.

Every clip's path was matched to `harddrive-listing.csv` by name AND size. The train is one thread among others: no boarding, no stopped-train moment, no story told.

## Grade

Amber filter from `no-money-grades.md`, with its black lift removed, because this reference has deep blacks. Then a per-clip curve from `grade_match.py` (strength 0.75) against a target written from Tab's numbers, then a small cool-hue drain LUT I generated (`cooldrain.cube`), a shoulder capping at 236, and grain. `huesaturation` barely moved the skies, so the LUT replaced it. The two eye close-ups use a lighter amber so skin does not burn. The reel's own LUT (`DezsabyPkos.cube`) is not on this machine, so this is a look built from the written numbers, not that file.

Grain is `c0s=24` at 1080 because the preview halves it. The brief's reference value is 14; re-check it on the HD final.

## Checks that ran

- Frames every 2 s and both sides of every cut: looked at on contact sheets at 216x384. Three frames looked at full size. Not every one at full size.
- Cuts: 17 detected in the pixels, exactly the 17 planned. No flash frames.
- Each cut within 0.026 s of a strong onset in the delivered audio (under one frame).
- Shortest shot 1.30 s (floor 1.2). No burst used, so no exception was needed.
- No shot used twice: 18 different source clips. The two pairs from one scene are C2806/C2807 and C0170/C0171, different takes, different moments.
- Text on the opener only, gone at the cut, sits at about 63-70% height, on his body and the ore, never on his face (checked across the opener).
- Loudness measured on the file: -14.1 LUFS, true peak -4.1 dBFS. Plain gain, no limiter.
- Audio stream 43.867 s, video 43.867 s, audio reaches the last frame. 0.12 s fade at the very end to avoid a click.
- Bars: maximum 3/255 on a downscaled decode, which is encoder noise on black.
- Stability measured frame to frame. C0170 and C0029 have the most movement (0.35 and 0.21 px at 270 wide), slight, and only the wind or a gentle handheld drift.
- Not run: listening. I cannot hear this. Beats are measured, not heard. Captions check does not apply, there are no spoken captions.

## Flags

1. **Song in the reel.** Commercial track baked into the preview; add it in Instagram on posting. Whisper found no words in the first 75 s of this file, so it may be an instrumental rip, or the vocal was missed. Not confirmed by ear.
2. **Opening section means no big drop.** The hats enter at 20.6 s, on the camels, not at the hard cut. Earlier version put the hard cut on that entry and the closer on the second one. It is a real alternative if the opening feels too flat: set `SONG_IN = 15.79` and restore the old timing.
3. **Index wrong on who.** C0025 is listed as Tal and is another man. C0375/C0376 are listed as Tal and do not look like him, so they were dropped. C0909 is listed as a local and looks like it may be Tal. Not used.
4. **Tal's mouth moves in the opener** with no live sound under the music: he is talking on the wagon.
5. **Strangers on camera:** the tea man, the man on the donkey, the man in the alley, the camel men. All adults. No kids in any shot.
6. **Colour on the action-cam skies** (0535, 0569): dark grey band at the top from the lens. It survives the grade.
7. **HD final:** 0569 is only 1280x720, so it will be soft at 1080.
8. **Song choice:** Kanye West's name is on the track. Tal named it through the reference, so this is only a heads-up.

---

# V2: shot for shot on the real reference (2026-10-30)

Preview only. Not uploaded, not posted. `preview-v2.mp4`, check file `side-by-side.mp4` (reference left with its own audio, ours right, frame number burned in), alternates `picks.jpg`. Working files: `A:\CLAUDE WORK\reels\mauritania-v2\` (`plan2.py`, `build2.py`, `gradefit.py`, `audio.py`, `mix.py`, `sbs.py`, `qa2.py`). V1 above is kept as it was and stands corrected by what follows.

## What I did to study it

Downloaded `DezsabyPkos` at 720x1280, 24 fps, 49.375 s. Cuts come from a frame-to-frame difference over all 1185 frames, not from a contact sheet. Each shot was looked at as 8 frames, each shot's camera move was measured by phase correlation, and each shot's colour on the grid below. The song section was measured against the library file. I inspect stills, I cannot play video or hear audio.

**V1 was wrong in five ways it could not have known:**
- 20 shots, not 18. After the opener they average 2.33 s, from 1.25 to 4.17 s, and the pace does not tighten steadily. V1's smooth 2.6 to 1.9 s was invented.
- The first 5.08 s is live sound, a "three, two, one" countdown, with NO music.
- The song starts at 5.083 s from the song's **5.30 s**, not its opening. Measured: song time = 0.99773 x reel time + 0.225. The reel runs 0.227% slow (44000/44100), so the song is resampled by the same ratio.
- The hook is five lines and says more: "The sudden urge to disappear to Egypt and come back With videos like this....", centred at x = 304/720, not 360.
- V1's grade was built from the written numbers and was too yellow and contrasty.

## The reference, shot by shot

| # | ref in-out f@24 | t in s | len s | ours f@30 | shows | move | ref Y / sat | our clip | in |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0-122 | 0.000 | 5.083 | 0-153 | BTS phone: camera + monitor on tripod, two men on a ledge in a block building, sand. Natural colour. Text on | locked | 0.41 / 0.29 | IMG_4082.MP4 (Tal) | 38.29 |
| 1 | 122-194 | 5.083 | 3.000 | 153-243 | Two riders on two camels walking, pyramids, big sky. Wide | moving, subject motion | 0.59 / 0.28 | DJI_20250316072831_0509_D.mp4 (Tal) | 13.33 |
| 2 | 194-246 | 8.083 | 2.167 | 243-308 | Same two riders, closer, profile | moving, tilt -1.2%h/s | 0.53 / 0.28 | DJI_20250316072921_0510_D.MP4 (Tal) | 3.97 |
| 3 | 246-337 | 10.250 | 3.792 | 308-422 | Two men bowing to each other, mosque domes and minarets behind | locked | 0.63 / 0.28 | C0931.MP4 (Tal + friend) | 38.45 |
| 4 | 337-379 | 14.042 | 1.750 | 422-474 | Both on camels lying down, pyramids. Wide | locked | 0.56 / 0.36 | C0757.MP4 (no people, camels) | 2.07 |
| 5 | 379-409 | 15.792 | 1.250 | 474-512 | Two men walking past a huge cracked stone wall, side-on | locked | 0.52 / 0.46 | C0407.MP4 (Tal) | 11.35 |
| 6 | 409-468 | 17.042 | 2.458 | 512-585 | Same location as 3, the two men in a mirrored fighting dance | locked (subjects move) | 0.61 / 0.31 | C0931.MP4 (Tal + friend) | 85.60 |
| 7 | 468-545 | 19.500 | 3.208 | 585-682 | Man arms out centred in a dark arch, second man leaping | locked | 0.28 / 0.47 | C0871.MP4 (Tal) | 8.30 |
| 8 | 545-645 | 22.708 | 4.167 | 682-807 | Tiny figures in doorways of a block building, long hold | locked | 0.46 / 0.35 | C0428.MP4 (Tal) | 13.20 |
| 9 | 645-698 | 26.875 | 2.208 | 807-873 | From above: two men on a white car in an alley | locked | 0.41 / 0.41 | DJI_20250316104023_0561_D.mp4 (Tal) | 2.40 |
| 10 | 698-786 | 29.083 | 3.667 | 873-983 | Slow sideways move through a dark concrete skeleton, figures inside | pan +10%w/s | 0.25 / 0.52 | IMG_1349.MP4 (no people) | 6.50 |
| 11 | 786-826 | 32.750 | 1.667 | 983-1033 | Dark concrete skeleton, tiny figures on levels | locked | 0.23 / 0.57 | C2806.MP4 (Tal) | 13.07 |
| 12 | 826-871 | 34.417 | 1.875 | 1033-1089 | Three pyramids, plain, one tiny rider. Extreme wide | push 2% | 0.53 / 0.32 | DJI_20250316103811_0557_D.MP4 (figure on wagon, not confirmed) | 29.77 |
| 13 | 871-913 | 36.292 | 1.750 | 1089-1142 | Two men back to back before a hung carpet | locked | 0.39 / 0.45 | C0872.MP4 (Tal) | 86.00 |
| 14 | 913-957 | 38.042 | 1.833 | 1142-1197 | Two men and a dog, full figure, alley | locked | 0.49 / 0.47 | C0661.MP4 (strangers, adults) | 0.13 |
| 15 | 957-994 | 39.875 | 1.542 | 1197-1243 | Two men each by a covered car, long wall | locked | 0.44 / 0.47 | C0034.MP4 (guide, not Tal) | 8.13 |
| 16 | 994-1046 | 41.417 | 2.167 | 1243-1308 | Two riders, camels side by side, low | moving -1.8%w/s | 0.55 / 0.29 | C0673.MP4 (stranger, adult) | 6.27 |
| 17 | 1046-1098 | 43.583 | 2.167 | 1308-1373 | Two men seated, silhouettes pointing, dark foreground | locked | 0.42 / 0.42 | C0159.MP4 (friend, not Tal) | 10.40 |
| 18 | 1098-1148 | 45.750 | 2.083 | 1373-1435 | Two men standing, camels lying between, pyramids | push 1% | 0.54 / 0.35 | C0753.MP4 (stranger, adult) | 49.00 |
| 19 | 1148-1185 | 47.833 | 1.542 | 1435-1482 | Two men, medium, looking at lens, one pyramid, shallow focus | push 2% | 0.49 / 0.31 | DJI_20250316103551_0555_D.mp4 (Tal) | 8.95 |

Window: rows 370-909 of 1280, every shot from the first cut on, bars pure black. At 1080 that is 1080x810 at y 555, as V1 had it.

Hook: 5.08 s, frames 0-121, no fade in or out, gone exactly at the cut. Ink sizes measured: line 1 445 px wide at 720, line step 55 px, first ink row 728. Ours: Inter Bold, the closest font on this machine (line 1 443 px against 445), 69 px at 1080, same five-line block, same left-of-centre position. "Mauritania" is longer than "Egypt", so the lines re-break ("Mauritania and / come back With / videos like this....") to stay inside the frame at the same centre. Wording otherwise exact, including the capital W and four dots.

## Grade: measure both on one grid

Reference over the 19 window shots: warm pixels hue 26-41, sat .44; sky hue 194, sat .12; blacks 4-22, top of range 167-238. Per-clip fit in `gradefit.py`, luma curve plus warm and sky hue and saturation, baked to a 33-point cube, then grain. Measured on the rendered files, table in `qa2.py` output.

My first fit matched mean mid tint per slot. That number depends on how much sky is in frame, and it wrecked skies and skin: Tal went olive, skies banded pink and cyan. It was thrown out. Keep the warm/sky grid; do not fit mean mid tint across different scenes.

The opener is natural colour on purpose. In the reference it is the "real life" half and carries no film grade.

## Checks on the delivered files

- Cuts: 19 detected in the left column of `side-by-side.mp4`, 19 in the right, identical frames, no extras. Reference cuts at 24 fps map to the first 30 fps frame showing the new shot, so every cut is within one frame (33 ms) of the reference's time.
- Song alignment: reference audio against ours, onset correlation at 0.000 s lag overall and in all 5 windows. Control: ours delayed 100 ms was recovered as +104 ms, so the check can fail.
- Looked at: both sides of all 19 cuts, 3 frames of every shot, hook frames full size, ends of shots 13 and 19 full size. No flash frames, text gone at the cut, no text on a face.
- Grade on the same grid, window mean, reference / ours: luma .468/.508, blacks 12/9, top 210/215, warm hue 35.0/31.6, warm sat .444/.369, sky hue 186/196, sky sat .157/.124. Per shot in `qa2.py`.
- 1482 frames, 49.400 s, video and audio equal, H.264 + AAC, 540x960, 30 fps, 6.5 MB. -14.1 LUFS, true peak -3.8 dBFS. Bars max 2/255, encoder noise.
- All 20 source paths match `harddrive-listing.csv` by name and size.
- Not run: listening. I cannot hear this.

## What cannot match, and why

- **Frame rate:** 24 against 30. Cuts land within one frame, not on the same frame number.
- **Shot 19 is one man, not two.** The pair selfie (0568, on the sheet as A) is 720p and reads nearly black and white: grey hoodie, grey ore. The reel ends on his grin instead. Also the one shot that moves where the reference is locked.
- **Two men in matching costume** run through the reference. Ours is Tal, alone or with his friend. No such pair exists.
- **Dark interiors in 10 and 11:** the reference is a dark concrete skeleton, luma .25. I found no steady dark interior with a figure, so these are daylight (.54 and .48). Shot 7 is also brighter than its arch (.43 against .28), and 16 and 17 stay below warm saturation because pale beach and a backlit sky hold less colour.
- **Font:** the original is not on this machine. Inter Bold is a measured match, not the same font.
- **Vocal:** see flag 4. The library file may lack it.
- **Opener sky:** natural blue, sat .46, the reference has almost no sky.

## Flags

1. **Who is on screen.** Tal: 0, 1, 2, 3, 5, 6, 7, 8, 9, 11, 13, 19. NOT Tal: 15 (guide, climbing the pickup), 17 (his friend in silhouette), 14, 16, 18 (strangers, adults). No people: 4, 10. **Shot 12: the tiny figure on the wagon is not confirmed as him.** 1, 2, 9 are him by the clothes and the index; 2 has goggles on.
2. **The index is wrong on C0172** (and very likely C0170, C0171, C0173). It says Tal; the indigo scarf and grey shirt match his friend in the 0568 and 0594 selfies. V1 used C0170 and C0171 as Tal, so that claim in the table above is suspect. Dropped here. C0172 is on the picks sheet marked as probably his friend, because it is striking if he clears it. His call.
3. **Shots 1, 2, 9, 10, 12, 19 and the opener are the train.** Seven of 20. No text, no boarding, no story, per the note.
4. **Song.** Commercial track baked into the preview. The reference has the vocal. Whisper found no words in the library file, so it may be an instrumental; not confirmed by ear. Timing matches, the voice may not.
5. **Canary footage: all 46 drone clips sampled on one frame each, none used.** Green mountains, ocean, white towns. Wrong country under this hook. The Canary Sony and phone folders were not reviewed.
6. **Not every clip was seen.** Of 1022 horizontal clips in the pool, 223 night, indoor or too-dark clips were left out. Of the 799 others, 670 reached the main contact sheets, 122 more only as a later partial sheet or not at all, and 7 have no frame. Insta360 and most vertical phone clips were not reviewed (vertical only for the opener). Two frames per clip at best on the sheets, so a great moment inside a long take can be missed. Slots with only two alternates are where the search ran out, not where nothing else exists.
7. **HD final:** 0509, 0561, IMG_1349 are only 1280x720.
8. **Toyota logo** is large in shot 15. C0033 and C0042 are on the sheet if he minds it.
9. **Tal's voice in the opener is directing someone off camera**, "When I say three, two, one". Kept for the countdown; the words before it are held down 17 dB. Not heard by ear.
10. **Locked vs moving.** Control test of the stability measure: tripod 0.006 px per frame at 320 wide, handheld 0.70. Medians on the rendered shots are under 0.15 on 16 of the 18 shots measured after the final picks; 13 is about 0.2 from its source. Shot 10 moves on purpose (mirrored, 0.5x, interpolated). Shot 18 at 0.36 is handheld drift. Shot 19 moves: he is on a selfie stick. The reference's last shot is locked with a 2% push. Picked anyway, the moment is the point.
11. **Shot 10 is mirrored** so the pan runs the reference's way, and slowed to half with interpolated frames. There is no text or logo in it.
