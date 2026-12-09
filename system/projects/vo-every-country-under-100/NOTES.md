# vo-every-country-under-100 (batch 1117d)

Reference: `Dak91grsAJf` (Live The Dash, "Can I live on a cruise ship for less than my rent?"), section O of
`skills/tal-video-editor/formats/ig-refs-2026-11-17.md`. Tal's note: *"Can I visit every country in the world for cheaper than
100 dollars (use the shot of the 100 dollars from Ecuador)"*.

Tool: `vo_build4.py`, TAKE E voice (stability 0.22, similarity 0.8, style 0.6, speed 1.12, gap_max/gap_in 9.0), first person.
New opt-in in vo_build4 (2026-11-17, 1117d): a pop with `"png"` holds a ready-made overlay from its word, `"until"` ends it on a
phrase, `"until_end"` holds it to the end. Inert when absent. Used here for the tracker row.

## What was copied from the reference
- Question hook as bold caps title over the opener ("CAN I VISIT EVERY COUNTRY FOR UNDER $100?", $100? in yellow).
- The tracker row at the top: three icon tiles (BED / FOOD / RIDE, drawn in PIL, `gfx/mk_tracker.py`), the active one lit,
  plus a running money tile (the ref's "LAND 0-0 CRUISE" scoreboard idea): "$100 LEFT" all the way through, flipping to
  "$600 ALMOST" (yellow) on "Almost six hundred dollars". The three tiles flash in turn as they're listed, like the ref.
- Pace: the take reads at 2.87 w/s (ref 2.9). 19 shots, median about 2 s; ~49.5 s total (ref 66 s).

## Script (TAKE E, his first person; 4 live sync inserts in his own voice)
[sync 00001.MTS: "I'm only bringing $100"] Can I visit every country in the world for less than a hundred dollars? I started in
Ecuador. A trip costs money in three places. A bed, food, and getting around. The bed: a hostel gets a video, and I get the
room. Food: same deal, with a pizza place. Getting around: my skateboard. [sync IMG_5934: "I'm just holding on to the back of
these people. Vamos!"] And the hundred dollars? [sync 00083.MTS: "I still have not spent any money in Ecuador. So I still have
$100."] Then the businesses started paying me for the videos. Nearly a month later, I flew home and counted. [sync 00540.MTS:
"I went to Ecuador with $100, and I just came back with all this."] Almost six hundred dollars. So, every country for under a
hundred? Ecuador says yes.

Scriptwriting check: question hook, answered for one country at the end and left open for the rest; no fact said twice
(the $100 is spoken once by the VO as the question and once as the callback "And the hundred dollars?"); ~95 VO words; no filler.

## Facts and their source lines (all `assets/references/sidequester-kit/sources/transcripts/Ecuador.md`)
- "$100": 00001.MTS: "I'm only bringing $100. Let's see what I can do in Ecuador with $100." The bill is in his hand at 12.8-14.4.
- Bed for a video: 00006.MTS: "I was able to get the hostel for free ... I'll shoot them a promotion video and in exchange they
  provide me the room". 00385.MTS: "I just got my place to stay tonight for free".
- Pizza for a video: IMG_7349 (index: "traded filming a video for free pizza"); 00527.MTS: "I ended up making a video for some free
  pizza And I made $30 from that video."
- Skate / holding on: IMG_5934: "I'm just holding on to the back of these people."
- Still $100: 00083.MTS: "I still have not spent any money in Ecuador. So I still have $100."
- Businesses paying: 00083.MTS ("I just closed a deal ... film a video for the chocolate factory ... that right there is how you make
  money while traveling the world"); 00527.MTS (pizza place paid $30).
- "Nearly a month", "almost six hundred": 00527.MTS: "Tomorrow I'm leaving Ecuador. Been here almost a month. I made a challenge to
  come out to Ecuador with $100 and leave when it's gone. I've now almost had $600. I mean I've profited $500".
- "Flew home and counted": 00540.MTS: "I just got back home right now and I'm counting all the money I made for my trip. I went to
  Ecuador with a hundred dollars and I just came back with all this."

## Shots (clip, in, why)
0 sync `Ecuador/sony videos/00001.MTS` 12.54, layout middle (horizontal Sony shown whole so the bill and his face are both in)
1 `Ecuador/sony videos/00000.MTS` 0.8 plane window, under the question
2 `Ecuador/drone/DJI_20240624160809_0218_D.MP4` 4.0 highlands, llamas, volcano ("I started in Ecuador")
3 `Ecuador/drone/DJI_20240625131756_0234_D.MP4` 14.0 the dome hostel on the hill (the three costs listed)
4 `Ecuador/drone/DJI_20240625131211_0223_D.MP4` 0.5 inside a dome hostel room he filmed (the bed)
5 `Ecuador/iphone clips/IMG_7350.MP4` 0.2 pizza dough in the air; 6 `IMG_7370.MOV` 0.5 the pizza sliced
7 `Ecuador/iphone clips/IMG_5929.MP4` 4.0 his feet on the board beside a car
8 sync `IMG_5934.MP4` 1.76 holding on to a scooter, grinning
9 `drone/..._0218_D.MP4` 9.0 highlands ("And the hundred dollars?")
10 sync `sony videos/00083.MTS` 19.32; next shot leads 0.4 s so his mouth isn't seen after the line ends
11 `IMG_7368.MP4` 0.3 the pizza crew holding up pizzas; 12 `IMG_5586.MOV` 3.0 the chocolate factory
13 `drone/..._0218_D.MP4` 13.0 leaving; 14 `sony videos/00540.MTS` 0.3 the empty couch at home (before he sits and talks)
15 sync `00540.MTS` 9.9 the cash; 16 `00540.MTS` 16.1 cash fanned to his face (silent; he speaks again at 19.0)
17 `drone/..._0223_D.MP4` 14.0 the hills again; 18 `Ecuador/IMG_9871.MOV` 0.0 x 0.78, Tal at a viewpoint, back to camera (END)

## Caveats
- QUESTION hook only. The reel never claims he has visited or will visit every country, never states a daily budget or a
  country count. The only numbers on screen are $100 and $600, both his own words.
- "$600" is shown as "$600 / ALMOST" on the tile; he said "almost had $600" (00527.MTS, an Ecuador vlog clip, not shown on screen).
- He made money from paid videos (00527, 00083); the reel says so ("the businesses started paying me"), so "$100 LEFT" never reads
  as "spent nothing on anything". PRIVATE-RULES $0 flag respected.
- The dome hostel drone (0223) shows a woman in the room; she is an adult, not identified. Whether that hostel was one of his free
  stays is not established; the VO line is about his method, the picture is a hostel he filmed.
- Tracker tiles drawn in PIL (no HyperFrames render needed). Icons are simple shapes: check they read at phone size.
- The voice take has a few long natural pauses (gap settings 9.0 keep them), notably "So, ... every country".
- Ecuador footage is 2024 (archive). The narration is past tense, nothing says "today".
- coordinator (Tal 2026-11-17: 'the voice not to sound like AI, so maybe be fast'): speed 1.12 -> 1.16, gap_max/gap_in 9.0 -> 0.6.
