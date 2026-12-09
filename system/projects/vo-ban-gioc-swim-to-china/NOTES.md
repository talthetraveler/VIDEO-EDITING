# vo-ban-gioc-swim-to-china
Reference: G3 map-hook explainers. DcO47ZOu8uN (map at frame 0 while the claim is said, then footage) + C-wtC14P9_0 (caps captions, red key words). DHNBJnjo3C5 only in spirit (the hook map draws his real ride).

## Structure
- 0-5.6 s MAP HOOK: gfx-kit `map-route` (`gfx/kit/bangioc-map.json`: pin HA GIANG, route to pin BAN GIOC, 5.8 s; its sfx stem at -6 dB) under his own live voice from IMG_8481 19.9-25.45 (riding there): "I'm going to a waterfall right now, and the waterfall is half in China, half in Vietnam."
- VO (TAKE E): "It's called Ban Gioc. And the river under it is the border."
- LIVE IMG_8500 3.82-8.95: "Right there, that's China. You can see the flag. It is like swimming distance."
- VO: "Even the boats are split in two."
- LIVE IMG_8497 10.38-16.25: "Those boats that you can take, that's on the Vietnamese side. Those boats you can take are on the Chinese side."
- VO: "And then," then LIVE IMG_8497 16.3-18.7: "And now check this out. The moment you've been waiting for."
- IMG_8502.MOV 2.0-6.2: the whole falls with its own water sound, no caption, ends on the wide.
Captions UPPERCASE 52 px at 0.70 H, key words red, like C-wtC.

## Facts
- Half in China, half in Vietnam: his words (8481) + common knowledge (Ban Gioc-Detian Falls straddle the border).
- The river is the border: common knowledge, NOT his words. Check.
- Flag across the river, swimming distance, boats on each side: his words, live.
- Map order Ha Giang -> Ban Gioc follows the Vietnam transcript (Ha Giang loop Feb 1-8, Ban Gioc Feb 9); the start pin is the Ha Giang region, exact start unverified. Dotted land only (Natural Earth 110m), no borders drawn.

## Clips (`A:/COPY 12/Vietnam/iphone clips/`)
IMG_8481 (audio only, the picture is the map) | IMG_8506.MOV in 6.0 (pan onto the falls) | IMG_8508 in 1.0 (river) | IMG_8500 insert | IMG_8501.MOV in 2.0 (static wide) | IMG_8497 inserts | IMG_8502.MOV (vertical, locked).

## Caveats
- The map render (kit.py) is chained in the SAME queue line before the reel; if it fails the reel fails too (log `A:/CLAUDE WORK/reels/shorts/work/_queue/c-gfx-bangioc-map.log`). Fallback: set shot 0's clip to IMG_8506.MOV (strongest wide), drop the sfx entry, note "map skipped".
- Short (~30 s), mostly his live voice. Overcast day: grey-green, not turquoise.
- G3 C-wtC14P9_0 and DHNBJnjo3C5 as their own reels: NOT built.
- coordinator: tail 0.3 -> 7.1 so the two closing live inserts after 'And then,' (2.4 s + 4.2 s) are not clipped (vo_build4 ends at last VO word + tail).

---

# V2 (2026-11-17): cold open, then "wait, let me explain how I got here"
V1 spec: `edit.v1.json`, V1 preview: `preview.v1.mp4` (+ `build.v1.log`). LESSONS 234.

## Tal's notes, verbatim (typos fixed by the coordinator)
1. "I think we should start right there, 'that's China', where I just explain, and then no voiceover there, and then I say 'check this out', then I do like explaining: welcome to Ban Gioc, and I arrived here as I'm biking across Vietnam, but wait, let me explain how I got here, hi, my name is Tal and I'm on a challenge to travel the world with no money."
2. "then you can explain what happened with the free motorbike, which you know the story"
3. "explaining fast with the Ha Giang loop, and like the story, and then the free motorbike, you decide to go alone again, stopping by a funeral or locals, or sleeping every night, then like after the waterfall, you explain 'but now I've got nowhere to sleep, follow to see how I end up sleeping for free in a hotel', and then like exploring a hidden cave in the most beautiful region (I think)"
4. "the voice not to sound like AI, so maybe be fast, and like good" -> take E at speed 1.16, gap_max/gap_in 0.6 (coordinator).
5. On the story order: "I think based on the story that's a good idea".

## Structure (VO_DRY: 26 shots, total 50.7 s, median shot 1.81 s, ~31 cuts/min)
- 0-5.1 LIVE IMG_8500 3.82+5.13: "Right there, that's China. You can see the flag. It is like swimming distance." No VO, no map.
- 5.1-7.5 LIVE IMG_8497 16.3+2.4: "And now check this out. The moment you've been waiting for."
- 7.5-11.5 IMG_8502.MOV 2.0+3.6: the whole falls, its own water sound.
- 11.5 VO (take E, speed 1.16): "Welcome to Ban Gioc. I arrived here riding a motorbike across Vietnam, but wait, let me explain how I got here. Hi, my name is Tal, and I'm on a challenge to travel the world with no money. A few days ago, I did the Ha Giang Loop on a tour, for free, by making videos for the company. But I wanted to go off on my own, so I walked into a motorbike shop, and offered them all my drone videos."
- 27.7-33.0 LIVE the deal, `long form content/ha giang solo part2.MP4` 35.8+2.9 (his ask, crop on him) chained to 38.7+2.14 (the owner's yes, crop on the owner).
- VO: "And just like that, I had a free motorbike for seven days. Every night, I found a place to sleep for free, and someone to eat dinner with. And one day, I stopped at a village funeral, and they still invited me in to eat. And now, I've got nowhere to sleep. So follow, to see how I end up sleeping in a hotel for free, and exploring a hidden cave in the most beautiful place in Vietnam."
- Ends on IMG_8412 (the green Cao Bang valley under the karst peaks), VO end + 0.5 s. The map hook and its sfx are gone.

## Clips (A:/COPY 12/Vietnam/)
| line | clip @ in | why |
|---|---|---|
| Welcome to Ban Gioc | iphone clips/IMG_8506.MOV @6.0 | pan onto the falls |
| I arrived here riding | drone clips/DJI_0985 (2).MP4 @1.0 | him on the loaded motorbike, meadow |
| but wait, let me explain | long form content/ha giang solo part2.MP4 @50.0 | his finger on the shop's wall map, Ha Giang down to "Ban Gioc Waterfall" (~52 s) |
| Hi, my name is Tal | drone clips/DJI_0987 (2).MP4 @1.0 | face 1/2, waving at the drone, not speaking |
| and I'm on a challenge | iphone clips/IMG_8115.MP4 @4.0 | face 2/2, arms out on the cliff, not speaking |
| A few days ago | drone clips/DJI_0068 (2).MP4 @0.3 | the tour's bikes with the flag |
| on a tour, for free | drone clips/DJI_0062 (2).MP4 @2.0 | tour bikes on the cliff road |
| But I wanted to go off on my own | drone clips/DJI_0983 (2).MP4 @1.0 | one bike, huge field |
| so I walked into a motorbike shop | ha giang solo part2.MP4 @23.5 | STYLE MOTORBIKES shop front |
| and offered them all my drone videos | drone clips/DJI_0979 (2).MP4 @1.0 | a drone shot: the mountain with the hole |
| SYNC deal | ha giang solo part2.MP4 @35.8 / @38.7 | x 0.0 on Tal, x 0.85 on the owner |
| And just like that | ha giang solo part2.MP4 @66.0 | the bikes outside the shop |
| for seven days | drone clips/DJI_0985 (2).MP4 @8.0 | riding off, red bag |
| Every night | ha giang solo part2.MP4 @86.0 | the village homestay |
| and someone to eat dinner with | ha giang solo part2.MP4 @116.0 | dinner on the floor with the family |
| village funeral | iphone clips/IMG_8301.MOV @0.5 | WIDE only, nobody in close-up |
| they still invited me in | iphone clips/IMG_8279.MOV @12.3 | the woman cooking at the back, waving |
| And now, I've got nowhere to sleep | iphone clips/IMG_8501.MOV @2.0 | back at the falls |
| So follow, to see | drone clips/DJI_0983 (2).MP4 @11.0 | him tiny in an empty valley |
| sleeping in a hotel | iphone clips/IMG_8517.JPEG (still) | the room he got that night |
| exploring a hidden cave | iphone clips/IMG_8362.MOV @1.5 (alt IMG_8404 @7.0) | inside the cave |
| the most beautiful place in Vietnam | iphone clips/IMG_8412.MP4 @0.3 | the valley; last shot |

## Facts and sources (Vietnam.md)
- Ha Giang Loop on a tour for free by making videos: "For the past few days, I have been doing the Ha Giang Loop on an organized tour for free by making content for a company" (CAO BANG ALONE HA GIANG NEW.mp4, his own long-form VO).
- Go off on my own: same file, "I wanted to go off on my own, explore Northern Vietnam on a motorbike".
- Drone videos for the motorbike, seven days: live in ha giang solo part2.MP4 ("I'm gonna give him all the clips of the drone videos ... in exchange, you'll give me the motorbike for seven days"). Shop = Style Motorbikes (sign at 18-24 s; IMG_8637 "the shop that gave me the motorbike for one week").
- Riding, not biking: every source says motorbike, so "riding a motorbike" replaces Tal's "biking".
- Every night a free place to sleep and someone to eat with: CAO BANG ALONE (night 1 the Hmong owner's dinner and bed, night 2 Black Tribe village dinner + a free hotel room for a video, night 3 a closed hotel whose owner let him stay and shared his food).
- Funeral: IMG_8268 ("locals celebrating Tet"), IMG_8272 ("I actually was wrong. This is actually a funeral"), IMG_8279 ("they took me to the back where they're making the food"), long-form ("they invited me to sit down with them ... invited me to have some food").
- Nowhere to sleep after the falls: IMG_8514 ("Got no idea where I'm gonna sleep") + long-form ("all the hotels in the area were closed because of the Vietnamese New Year ... I had nowhere to sleep").
- Hotel for free: IMG_8518 ("he ended up giving me up his room ... I'm staying here for free"), the hotel employee's own room.
- Hidden cave in Cao Bang: IMG_8349 ("No tourists coming here"), see vo-cao-bang-cave-with-a-stranger.
- "The most beautiful place in Vietnam": HIS words on camera (IMG_8416 "I just arrived in the most beautiful place in Vietnam", IMG_8409 "I think I found the most beautiful place in Vietnam"), about the Cao Bang valley the stranger took him to after the cave. Tal's note said "region"; the VO says "place", as he did.

## Caveats
- CHRONOLOGY: the cave (IMG_8346-8404) and the valley came the SAME DAY, BEFORE the falls (IMG_8481+). The CTA "follow to see how I end up ... exploring a hidden cave" reads as what comes next. Tal asked for it. The hotel half is a true sequel; the cave half teases an earlier episode. Flag to him.
- The owner's yes: Groq hears "Yeah, I can give you the fee for that thing"; the two indexed transcripts say "for free for that" / "for you for that time". Captioned only "Yeah, I can give it" + "for that". Wording unverified.
- The shop, map, bikes, homestay and dinner come from his own edited long-form (`ha giang solo part2.MP4`, 1280x720): soft at 1080, and its sound may carry a music bed under the deal (not checked). A burned-in subtitle ("Providing Videos To Get A Free Motorbike") sits bottom centre at ~33-40 s; the crops at x 0.0 / 0.85 should keep it out. Check the preview.
- "Every night" = the three nights of the solo ride, from his long-form; not a claim about the whole trip.
- vo_build4's printed WPS (5.8) double-subtracts the two chained pre-VO inserts; the real rate is ~4.75 w/s on ElevenLabs timings (fast, as Tal asked).
- Funeral: wide shot only, no mourner's face in close-up; IMG_8279 is the cooking woman smiling and waving.
