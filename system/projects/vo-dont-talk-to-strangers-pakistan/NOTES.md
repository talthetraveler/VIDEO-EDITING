# vo-dont-talk-to-strangers-pakistan: NOTES

**Reference:** `DeNY94KzZ4h` (GoWithCole, "Do not talk to strangers in New Zealand... but if you do"), measured in
`assets/references/ig-2026-11-17/m/DeNY94KzZ4h/` and `skills/tal-video-editor/formats/ig-refs-2026-11-17.md` (G1, per-reel note).

**What was copied (technique only, no reference footage):**
- The hook words' shape: "Do not talk to strangers in Pakistan." then "But if you..." and a chain where each stranger leads to the next.
- The refrain as the hinge, three times: "But remember, don't talk to strangers." / "But talking to people you don't know is bad, right?" /
  "So maybe the rule is wrong." (the reference also asks "...is bad, right?"). Each refrain gets a staged 0.45 s breath before it.
- Live sync inserts for the human moments (the reference cuts to the woman and to his own on-camera lines): the host's
  "I especially asked my mother to make it for you guys" and Tal's own "A stranger is just a friend you haven't met before" as the last word.
- Captions: condensed ALL-CAPS white with a black outline (Impact), 1-3 words, key words yellow (new opt-in `cap_keys` in vo_build4,
  see below). Big title "DO NOT TALK TO STRANGERS" with STRANGERS in yellow over the first shot.
- Pacing target ~22 cuts/min, median 2.6 s (reference). Dry run on this spec: 21 shots in 46.1 s = 27 cuts/min, median 2.2 s (a bit
  faster than the reference because the read is shorter). Voice 4.23 words/s (reference 3.8; TAKE E at speed 1.12 is the house voice).
- Not copied: the reference's 94 s length (brief: 45-70 s; this is 46 s), its cold-weather grade (no grade here).

**Voice:** TAKE E (stability 0.22, similarity 0.8, style 0.6, speaker boost, speed 1.12), gap_max/gap_in 9.0, two staged breaths.

**vo_build4 change (opt-in, inert for every other spec):** `cap_keys` (list of words) + `cap_key_color` (default [255,214,10]):
caption words whose normalised text is in the list are drawn in the key colour, the rest in `cap_color`. Backup of the tool before the
edit: scratchpad `tb/vo_build4.bak.py`. `py_compile` passes; a sample caption was rendered and looked at.

## Script (155 words) and every fact against Tal's own words
Source: `assets/references/sidequester-kit/sources/transcripts/Pakistan.md` (clip transcripts, capture order), clips in
`A:/COPY 12/a pakistan/gopro 1 vlog/`.
- "Do not talk to strangers in Pakistan." The format's ironic rule, not a fact.
- "if you message one on WhatsApp, he might drive forty-five minutes to pick you up at the airport": 0017 (Aug 2) "this guy that I never
  met before, that I've just been speaking on through WhatsApp, just drove forty-five minutes to come pick me up from the airport". OK.
- "take you out to eat": 0023 "now he brought me to this Pakistani restaurant. We're gonna have some food together"; 0025 "He paid for my meal". OK.
- "and pay for your hotel": 0025 "So he's paying for my hotel"; 0027 "This guy literally is paying for everything for me. Literally just got me a room". OK.
  **CAVEAT:** the man has a tour agency and Tal agreed to make videos for it in return (0025: "I'm gonna give back to him by making videos";
  0030: "the deal we made basically is that I'm gonna be making videos for him. He's covered my driver, my hotel"). The VO presents it as
  pure kindness, as the reference does. The coordinator may want "...and all he asks for is a video" if this reads as misleading.
- "if you skate down a mountain road in the north, a truck might let you jump on the back": 0056 "skateboarding down this road... Jumping on
  the back of this truck"; 0057 "This guy just, like, signaled me to jump in, so I ran in, jumped on the back" (Skardu, Aug 2). OK.
- "Another stranger invites you for chai": 0061 (Aug 2) "This guy just invited me for some chai right now". OK. The picture is 0182 (Aug 3,
  "the people that we're hitchhiking with, they brought us to have some chai with them"), because 0061 is Tal talking to camera.
  Same kind of moment, one day later: flagged.
- "eight people squeeze into one car to make room for you": 0082 "They're squeezing in the car, like around like eight people in this car.
  They moved around for me." OK.
- "Fifteen hours of rides later": 0136 "Ryan Sharp, the man that I traveled 15 hours of hitchhiking to meet". OK.
- "a man from your last car takes you to dinner, and won't let you pay": 0129 "the guy that I met in the car... wants to take me to eat";
  0130 "This stranger I just met in the car, he just brought me out all this food right now. He won't even let me pay for it." OK
  ("dinner": it was night in Gilgit; the camera clock reads 00:57).
- "Then he finds you a motorbike to meet your friend": 0132 "He's staying at a hotel next to where my friend Ryan is. So he got us a moto
  taxi." OK.
- "a guy your friend met at a restaurant invites you to sleep at his house, you go": 0138 "this guy that Ryan met at the restaurant, he's
  taking us to his house. I think we're gonna sleep there tonight"; 0143 "just invited us to sleep at his house". OK.
- "in the morning, he brings out a whole meal": 0150 "we just woke up right now in this guy's home, and he just brought us out a full meal". OK.
- SYNC 1 (host, his own voice): 0150 "chicken pulao. I have especially asked my mother to make it for you guys." Word times from
  `interaction-pak-stranger-home/captions.json`.
- SYNC 2 (Tal, his own voice): 0023 "A stranger is just a friend you haven't met before." Word times: Groq (whisper-large-v3-turbo)
  on the clip's audio, 2026-11-17. Groq glues word ends, so the out-point (2.35 s) is checked on the render.
- Nothing about Israel, nothing political: the "Pakistan zindabad" chants in 0082/0118 are not in any used window (0082 used 12.5-15.5 s,
  the chant is earlier in the clip; checked on the render), no fare dodging.

## Clips (all `A:/COPY 12/a pakistan/gopro 1 vlog/`, 4:3 DJI 3840x2880, centre 9:16 crop with x)
| line | clip | in | why |
|---|---|---|---|
| hook "Do not talk to strangers in Pakistan" | DJI_20250802023616_0018_D | 84.0 | Lahore arrivals hall packed with people, POV, no face |
| "But if you message one on WhatsApp" | 0018 | 19.0 | POV skating through the terminal, phone in hand |
| "he might drive forty-five minutes..." | DJI_20250802023756_0019_D | 1.2 | following the man who picked him up out through the crowd |
| "take you out to eat" | DJI_20250802034857_0023_D | 17.3 | FACE 1: the restaurant; the host talks, Tal listens grinning |
| "and pay for your hotel" | DJI_20250802051054_0026_D | 9.5 | the room he paid for |
| "But remember, don't talk to strangers" | DJI_20250802181333_0062_D | 9.0 | the road north through the mountains from a car |
| "Because if you skate down..." | DJI_20250802172703_0056_D | 1.0 | POV skating the road, arm out |
| "a truck might let you jump on the back" | 0056 | 24.3 | the truck ahead, his hand grabbing the rail |
| "Another stranger invites you for chai" | DJI_20250803202147_0182_D | 12.0 | the chai table with the men who picked them up |
| "and eight people squeeze..." | DJI_20250802192807_0082_D | 12.5 | the packed car, Tal cropped out |
| "Fifteen hours of rides later..." | DJI_20250803005114_0129_D | 5.0 | the Gilgit restaurant at night |
| "and won't let you pay" | DJI_20250803011809_0131_D | 1.5 | the food and the man who paid (x 0.9, Tal cropped out) |
| "Then he finds you a motorbike..." | DJI_20250803013220_0132_D | 3.0 | the moto taxi at night |
| "But talking to people you don't know is bad, right?" | DJI_20250802200900_0095_D | 27.0 | another truck pulling over |
| "So when a guy your friend met at a restaurant" | DJI_20250803033053_0136_D | 13.5 | the Pakistani friends Ryan met, on the floor (Tal cropped out) |
| "invites you to sleep" | DJI_20250803050617_0147_D | 0.3 | the hallway of the house |
| "at his house, you go" | DJI_20250803050931_0148_D | 0.3 | the room with the mattresses |
| "And in the morning, he brings out a whole meal" | DJI_20250803171308_0150_D | 9.5 | the pot of pulao, the host behind |
| SYNC 1 | 0150 | 14.5 (4.4 s) | the host on camera, x 0.95 |
| "So maybe the rule is wrong" | 0018 | 48.0 | bookend: the arrivals hall full of strangers |
| SYNC 2 | 0023 | 0.25 (2.1 s) | Tal's own line, x 0.36 |

Faces of Tal under the voice: one (0023, listening, not speaking). The two syncs are his/the host's own sound.

## Caveats
- The hotel was part of a video deal (see above).
- The chai picture is from the next day.
- Groq word times on SYNC 2: the cut after "before" must be checked on the render (no clipped "This").
- The money-free framing is the series' own; nothing here claims "$0".
- 2026-11-17 coordinator: added 'all for a few videos' after the hotel line (the airport host runs a tour agency and Tal made him videos; honest per the premise).
