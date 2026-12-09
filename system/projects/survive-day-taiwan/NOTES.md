# survive-day-taiwan — "Can I survive a day in Taiwan by trading my videos for food?"

Series: "Can I survive ___" (Tal's own concept, 2026-11-17). Grammar copied from alena's art **DccHBfIKiUv** (Fort Worth, 131 s,
the one Tal loves) with the NYC setback idea from **Dc15VVpKVNy**. Section L of `skills/tal-video-editor/formats/ig-refs-2026-11-17.md`.
One real day: Hualien, Taiwan, the evening of 14 Feb 2024 (IMG_9013 ... IMG_9141, one continuous IMG run; Taiwan.md Scene 19).
Built by `gen.py` (edit the beat table there, then run it; it rewrites edit.json). Expected length **99.4 s**.

## What was copied from the reference (ref time -> ours)
| Reference | Ours |
|---|---|
| 0-3.7 s: the question word-chunked, cream serif, top third, over her / the city / the food | 0-3.9 s: "can I / survive / a day / in taiwan / by trading / my videos / for food?" (Cooper Black cream, dark outline, y 300) over him at the sushi counter / the east coast / the chef slicing fish / the nigiri. His live line runs under it ("This is insane. I cannot believe I'm eating here right now for free. Check this out.") instead of a spoken title: he never said the title |
| 3.7-12.8 s: the rule + "I don't know, but we're about to find out" | 3.9-14.4 s: "I hitchhiked, I survived," + "Now I'm gonna go to the best restaurant in town and offer to make them a video. Let's see if I can eat for free. I don't know, but let's go!" |
| 12.8-31.3 s: stop 1, the ask kept whole and long, awkward bits kept | 14.4-42.3 s: the owner of the best restaurant: "should I pay you or what?", "I don't have time", his one-meal offer, "Okay, no problem" ... then "we are fully booked tonight, maybe tomorrow night" |
| 62.6-70 s: stop 2 build-up ("it's okay if they say no", checking her pulse) | "second most famous restaurant, minimum spending here is $100", the ask to the hostess, "she's gonna go ask the chef" (over the chef) |
| 85.6-99.8 s: the BIG yes on her face | "9 o'clock I come back? Yes. He say okay? Yes. I make the video free and he give the food free." |
| 100.8-104 s: her reaction walking out | "Oh my god, I can't believe that I'm eating sushi for free at the fanciest restaurant. Oh my god." |
| 115-121 s: the food close-up + verdict, end on the success | the bluefin tuna plate, then END on "This is literally the best sushi I've ever had in my life and I'm eating it for free." |
| captions: small white lowercase 2-4 words at y 0.55-0.70 | build.py `cap_size` 46 (new option), `cap_y` 1300 (0.68; under the landscape band in the middle layout), 1-3 words, lowercase except I; none under the hook title |
| no music under the asks | live sound only; the coordinator adds the light bed |

Extra vs the reference: a short third stop while waiting for 9 pm ("an hour to kill... maybe I can get something here for free" -> "a maximum spend of 800").
Pace: hook shots ~1 s each like the reference; the asks run long and unbroken (8-10 s pieces), as in the reference.

## Every clip (sources read-only; in/out in source seconds)
| # | Clip | In-out | Why |
|---|---|---|---|
| 1-4 | `A:/COPY 12/taiwan/iphone clips/IMG_9107.MP4` | 0.12-4.02 (split in 4) | hook audio; shot 1 its own picture (him grinning at the counter) |
| 2 | picture `IMG_9013.MP4` @2.0 | fill crop x .55 | the east coast, mountains into the sea (same IMG run, his road to Hualien) |
| 3 | picture `IMG_9105.MOV` @1.2 (HLG, tone-mapped) | | the chef slicing the fish, no face |
| 4 | picture `IMG_9099.MOV` @1.0 (HLG) | | nigiri on the blue plate |
| 5 | `A:/COPY 12/taiwan/45A7AAE1-507C-4368-B48A-4311C4CD8CE1.MP4` | 0.01-2.22 | "Alright, so I hitchhiked, I survived," (portrait, helmet, thumbs up) |
| 6 | same | 15.48-23.75 | the plan, "I don't know, but let's go!" |
| 7 | `IMG_9058.MP4` | 26.00-34.13 | the ask, owner close (masked) |
| 8 | `IMG_9058.MP4` | 36.55-46.19 | the one-meal offer, "Okay, no problem" |
| 9 | `IMG_9058.MP4` | 50.45-60.60 | fully booked tonight, maybe tomorrow night |
| 10 | `IMG_9059.MP4` | 2.21-7.77 | "a place to eat tomorrow night for free at least... a more fancy restaurant" |
| 11 | `IMG_9060.MP4` | 0.95-7.08 | second most famous restaurant, minimum spend $100 (stops before the camera drops to a wall) |
| 12 | `IMG_9062.MP4` | 0.01-8.49 | the ask to the hostess |
| 13 | `IMG_9064.MP4` audio 0.09-2.56, picture `IMG_9095.MOV` @0.3 (HLG) | | "she's gonna go ask the chef" over the chef (9064's own picture is a whip pan) |
| 14 | `IMG_9065.MP4` | 0.00-7.92 | THE YES |
| 15 | `IMG_9068.MP4` | 0.04-4.55 | reaction outside, to the last frame |
| 16 | `IMG_9069.MP4` | 1.55-8.59 | an hour to kill, third restaurant (portrait) |
| 17 | `IMG_9075.MP4` | 0.23-3.71 | "a maximum spend of 800" |
| 18 | `IMG_9112.MP4` | 0.10-5.92 | the bluefin tuna, his grin |
| 19 | `IMG_9141.MP4` | 12.94-18.60 | END verdict (same in/out as the approved sushi reel) |

Cut points: Groq word times (`A:/CLAUDE WORK/reels/shorts/work/survive-day-taiwan/*.json`) + measured energy dips (20 ms RMS) at every edge.
Restaurants are noisy, so several dips are shallow (-11 to -14 dB re speech): edges 45A7 2.22, 9107 4.02, 9060 7.08, 9062 8.49, 9075 3.71 need a listen.

## Facts and their sources (all his words, Groq, checked against Taiwan.md)
- "I hitchhiked, I survived" — 45A7AAE1 0.0-2.1.
- "best restaurant in town ... offer to make them a video ... eat for free" — 45A7AAE1 15.6-20.8; IMG_9055.
- one meal free for a free video, then fully booked tonight, maybe tomorrow night — IMG_9058 36.6-60.5 (owner's voice).
- "second most famous restaurant in town. Minimum spending here is $100" — IMG_9060 1.6-7.0.
- "I make the video free and he give the food free" + "Yes" — IMG_9065 3.4-5.8.
- "a maximum spend of $800" — IMG_9075 (Taiwan dollars per IMG_9076 / Taiwan.md: "eat for free up to eight hundred Taiwan dollars"). Caption says "eight hundred", no currency sign.
- "best sushi I've ever had in my life and I'm eating it for free" — IMG_9141.

## Caveats
- **Money:** that same day he was paid for the scooter video and by the hostel (45A7AAE1 3.7-13.3: "they're paying me 100 bucks", "I made $200 today"). That part is cut out; the reel only claims free food, which is true for these meals. Nothing on screen says zero money. Flag for Tal.
- **Overlap:** IMG_9107, 9112 and 9141 are also in the delivered sushi reel ("Taiwan - This is literally the best sushi..."), which ends on the same line. The story here (two restaurants, the no, the 9 pm yes) is new; the asks 9058-9075 were never used.
- **Faces:** the restaurant owner (9058) and the hostess (9062/9065) are on camera wearing masks; nobody's face is close except Tal's.
- **The day order** follows the IMG numbers (the clips' own creation_time tags are scrambled in this folder).
- Captions: Groq only, wording "as heard"; the owner's and Tal's lines overlap in 9058 52-58 s, so a few captions are repeated phrases ("tonight we are fully booked" / "tonight you are fully booked?"), which is what is said.
- Landscape iPhone clips use the middle layout (blurred fill), like the earlier Taiwan reels; portrait clips fill the frame.
- **1080 final:** the coordinator's `REEL_FULL_OUT=... python build.py edit.json` writes the 1080 file without the hook title. Run `python survive_overlay.py edit.json <that.mp4> <out.mp4>` on it too (the PNGs in `overlay/` are drawn at 1080).
