# vo-slow-boat-thailand-laos: NOTES

**Reference:** `DfW4Q65ycOT` (Omar Nok, Amazon riverboat diary), `assets/references/ig-2026-11-17/m/DfW4Q65ycOT/`.
Measured on the reference: 73.2 s, 3.4 words/s, 30 shots, median shot 2.25 s, 24.6 cuts/min; calm first-person past tense; small
lowercase captions, two short lines, centred around 0.68 H; river and boat life shots, no music hits.

**What was copied:** the diary voice (past tense, one action per sentence, no hype), the shot length (one shot per action, held about
2 s, cut on the word that names the thing), small lowercase captions at about 0.70 H (`cap_lower`, a new opt-in key added to
vo_build4 today: `if S.get('cap_lower'): t = t.lower()`, inert for every other spec), no title, no pops, no SFX, no music.
Not copied: the reference's slower read (TAKE E is the house voice, 3.65 words/s here against 3.4).

**Voice:** TAKE E (eleven_multilingual_v2, stability 0.22, similarity 0.8, style 0.6, speaker boost, speed 1.12), gap_max/gap_in 9.0.

**Script:** the coordinator's text, word for word (written from Tal's transcript).

## Facts, each against Tal's own words
Source: `Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` (Groq transcript of the whole file, 2026-11-17) and
`assets/references/sidequester-kit/sources/transcripts/Laos.md` line 2186 (the same file's transcript).
- "two-day slow boat from Thailand to Laos": "I'll be going on a two day boat ride all the way to Laos" (118 s). OK.
- "ticket was around fifty dollars": "the ticket is around 50 US dollars" (60-65 s). OK.
- "offered a tourist agency the videos I'd made ... the ticket and the immigration form": the pitch (75-99 s) and "This is the ticket and the immigration form for the slow boat tomorrow" (100 s). OK.
- "At five in the morning I grabbed my skateboard": "So it's 5:15 in the morning ... Grabbing my skateboard" (125-134 s). He says 5:15; the script rounds to five. OK.
- "I was out of Thailand": "And I'm officially out of Thailand" (141 s). OK.
- "sailed for seven hours down the Mekong": "sailing on today for 7 hours" (147 s). He never says "Mekong" on this file; the Huay Xai to Luang Prabang slow boat is the Mekong (geography, not his words).
- "stopped for the night in a small village ... guesthouse to guesthouse ... sleep for free": 167-198 s. OK.
- "first place was fully booked ... video of their restaurant ... dinner and breakfast": 228-249 s. OK.
- "four dollar motel": "I stayed in this like motel for like four dollars" (253-268 s). OK.
- "another seven hours on the river ... five PM ... Luang Prabang": 268-299 s. OK.
- "that same night, a hostel gave me three nights for free": "I was just able to secure the room for free for three nights" (335-341 s). "That same night" is inferred: he arrives at 5 PM and the hostel deal is the next thing on the file. UNVERIFIED as to the exact night.

## Footage note
No raw clips of this trip exist on A: (the Laos phone clips of early January are 960x720 saved copies, and the 360 originals in
`Laos/360 videos` start on Jan 13). Every story shot comes from Tal's own edited long-form `youtube - slow boat entering laos.mov`
(3840x2160 HEVC, reframed Insta360). It has his yellow captions burned in at about 0.83-0.89 H, so those shots use zoom 1.3 with y 0
(the crop shows the top 77% of the frame, the burned caption falls outside). The two shots without burned text (the boat window,
the river) use zoom 1.0. The Insta360 watermark sits in the bottom-right corner and is cropped off the same way.

## v2 (after the coordinator's review of v1, 2026-11-17)
v1 (`edit.v1.json`) was mostly Tal talking to camera from the long-form, with his lips moving under the VO, in a heavy grade, ending
on a dark dorm frame. v2:
- **Trip B-roll replaces the selfies.** The Laos.md scene 5/9/13 ids are on A: (`Laos/IPHONE CLIPS`). By capture time they are this
  trip: the ticket (IMG_5476), the boat (5483, 5518, 5546), river and hills (5485, 5489, 5534), getting off at the village (5530),
  the village guesthouse, menu board and cabins on the evening of Jan 7 (5496, 5497, 5499, 5501), dinner that night (5506, roti),
  the next morning on the boat roof (5537), evening on the river (5562). The "guesthouse / dinner = the halfway village" link is by
  capture time, not by Tal saying so. DJI_0877-0884 are the Nong Khiaw viewpoint (another place): not used. IMG_6035 is a different
  boat with other travellers: not used.
- **Faces: 3** (5:15 am with the skateboard, the next morning on the boat roof, grinning in Luang Prabang). The long-form is still used
  for the agency desk, ticket, form, Thai pier, $4 room and the hostel dorm, none of them a talking face.
- **No grade** (`look` removed): the lightest option, which also skips vo_build4's exposure matching.
- **Last shot readable:** "a hostel gave me three nights for free" is the bright dorm at long-form 340.3 s (v1 used the dark 337 s).

## v3 after my look at the v2 preview
- v2 read well (trip B-roll, 3 faces, no grade), except the last shot: long-form 340.3 s is a camera swing (blurred), and the
  long-form's CapCut end card starts at about 343.2 s. v3: "And that same night, a hostel gave me" stays on the Luang Prabang skate
  (326.6 s), and "three nights for free" is the sharp dorm stretch, 341.35-343.04 s.

## Measured on the build (vo_build4 metrics.json)

- duration 42.53 s, voice 3.65 words/s (live holds excluded)
- shots 23, median 1.79 s, longest 2.9 s, 32.4 cuts/min, first cut 1.98 s
- dark pass: nothing dropped

## Every clip used (spec order; `at` = the spoken phrase the shot starts on)

| # | at | clip | in (s) | framing | why |
|---|---|---|---|---|---|
| 0 | (opener) | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5546.MOV` | 0.5 | x 0.57 y 0.5 zoom 1.0 | opener: a long slow boat on the Mekong under green hills |
| 1 | from Thailand to Laos | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5518.MP4` | 0.3 | x 0.5 y 0.5 zoom 1.0 | looking out from the slow boat at the river and hills |
| 2 | The ticket was | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5476.MOV` | 0.0 | x 0.5 y 0.5 zoom 1.0 | his hand holding the slow boat ticket |
| 3 | so I offered | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 104.2 | x 0.5 y 0.0 zoom 1.3 | the tour agency owner at her desk (Tal's long-form, burned caption cropped) |
| 4 | and they gave me the ticket | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 100.6 | x 0.5 y 0.0 zoom 1.3 | the ticket on the agency desk (Tal's long-form, burned caption cropped) |
| 5 | and the immigration form | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 102.3 | x 0.45 y 0.0 zoom 1.3 | the immigration form on the desk (Tal's long-form, burned caption cropped) |
| 6 | At five in the morning | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 133.6 | x 0.61 y 0.0 zoom 1.3 | FACE 1: 5:15 am, grabbing the skateboard in the hotel room (Tal's long-form, burned caption cropped) |
| 7 | and just like that | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 147.3 | x 0.5 y 0.0 zoom 1.3 | the slow boats at the Thai pier (Tal's long-form, burned caption cropped) |
| 8 | The boat sailed | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5483.MP4` | 0.5 | x 0.5 y 0.5 zoom 1.0 | the boat's bow on the river |
| 9 | down the Mekong | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5489.MP4` | 3.0 | x 0.5 y 0.5 zoom 1.0 | river panorama from the boat |
| 10 | and the views were unreal | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5485.MP4` | 3.0 | x 0.5 y 0.5 zoom 1.0 | the hills going by |
| 11 | Then we stopped | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5530.MP4` | 1.0 | x 0.5 y 0.5 zoom 1.0 | passengers getting off on the rocky shore |
| 12 | and I went from guesthouse | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5496.MOV` | 0.5 | x 0.5 y 0.5 zoom 1.0 | a wooden guesthouse's front steps in the village (capture time: that evening) |
| 13 | trying to sleep for free | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5501.MOV` | 0.3 | x 0.5 y 0.5 zoom 1.0 | guesthouse cabins |
| 14 | The first place | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5499.MOV` | 1.0 | x 0.5 y 0.5 zoom 1.0 | the guesthouse path under the palms |
| 15 | so I made a video | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5497.MOV` | 1.5 | x 0.5 y 0.5 zoom 1.0 | the restaurant's menu board |
| 16 | and they gave me dinner | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5506.MOV` | 1.0 | x 0.5 y 0.5 zoom 1.0 | the dinner on the table (roti; capture time that night) |
| 17 | I ended up | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 261.4 | x 0.5 y 0.0 zoom 1.3 | the four dollar room (Tal's long-form, burned caption cropped) |
| 18 | The next morning | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5537.MOV` | 0.5 | x 0.5 y 0.5 zoom 1.0 | FACE 2: Tal on the boat roof the next morning, wrapped in a blanket |
| 19 | another seven hours on the river | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5534.MOV` | 2.0 | x 0.5 y 0.5 zoom 1.0 | wide river panorama |
| 20 | and at five PM | `A:/COPY 12/Laos/IPHONE CLIPS/IMG_5562.MP4` | 0.5 | x 0.4 y 0.5 zoom 1.0 | evening on the river, boats lined up at the bank |
| 21 | And that same night | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 326.6 | x 0.24 y 0.0 zoom 1.3 | FACE 3: Tal grinning, skating behind a motorbike in Luang Prabang to find a hostel |
| 22 | three nights for free | `A:/COPY 12/Laos/LONG FORM CONTENT/youtube - slow boat entering laos.mov` | 341.35 | x 0.5 y 0.0 zoom 1.3 | the dorm he got for three nights free, sharp stretch 341.3-343.1 s before the long-form's CapCut end card at about 343.2 s (burned caption cropped) |
