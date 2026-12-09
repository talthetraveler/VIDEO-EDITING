# vo-wadi-rum-mars: NOTES

**Reference:** `C-wtC14P9_0` (Kieran Brown, "I went to a country that doesn't actually exist", Transnistria, 60.1 s, G3).
Measured on the reference: grey map with the place glowing for the first ~5 s while the VO makes the claim, then footage at
~30 cuts/min (median 1.6 s), 3.4 words/s, ALL-CAPS bold captions 1-3 words with RED key words at y 0.55-0.73, a "most
interesting place" close and a question CTA.

**What was copied:** the claim about the place said over a map in the first sentence ("a desert in Jordan where they film
movies about Mars"), the HyperFrames `map-route` kit graphic as frame 0 (dotted land, title JORDAN, pin PETRA, route draws
south to WADI RUM, with its own SFX stem at -6 dB), ALL-CAPS captions, 3 words, red key words (`cap_keys`, red 235/50/45),
fast B-roll between the live moments, a one-line close that pays off the hook. **Not copied:** the stock inserts and the
explainer facts (he is the story here, not the country's history), the question CTA.

**Numbers (dry run on the real take):** 51.6 s, 19 shots, median 2.0 s, 22 cuts/min (the reference is ~30/min; four live
holds of 3.9-7.5 s pull it down), VO 3.9 words/s.

**Voice:** TAKE E, gap_max/gap_in 9.0, breaths 0.35 s before "red canyons" and "and a cliff over" (so each picture word holds
>= 0.8 s).

## Script
VO: I hitchhiked into a desert in Jordan where they film movies about Mars. That morning, I had a hotel waiting, but I didn't
want to stay there alone. So I kept hitchhiking, and the man who picked me up took me to his brother's Bedouin tent.
LIVE (the brother, GX012120): "Yalla habibi, come to Wadi Rum. Try Bedouin tea and enjoy with us."
VO: Over tea, I told his cousin about the videos I make, and he took me out on his jeep.
LIVE (GX012123): "It's crazy how life just works out, from a moment of sitting at the Bedouin tent to now being on a Jeep."
VO: Sand dunes, red canyons, and a cliff over the whole valley.
LIVE (GX012169): "It looks like Mars, man. I cannot believe that this is Jordan."
VO: So I messaged the hotel I'd turned down, and offered them a video instead. And they gave me a dome in the middle of the desert.
LIVE (GX012195): "Alright, so I just woke up right now. Check out this view. Look at where I'm staying. This is crazy."
VO: Mars doesn't have Bedouin tea.

Chain: a plan he drops (goes wrong on purpose) -> a stranger's ride -> the brother's tent -> the cousin's jeep -> the hotel
he turned down says yes to a video -> waking up in a dome in the desert.

## Facts
- **"Where they film movies about Mars": COMMON KNOWLEDGE, NOT HIS WORDS. FLAG.** Wadi Rum was a filming location for The
  Martian (2015) and Red Planet (2000); widely reported. His own words say it looks like Mars (GX012132 "Wadi Rum is literally
  a place from Mars", GX012169 "It looks like Mars, man").
- Map: PETRA -> WADI RUM. He woke in a Bedouin tent on 2025-06-01 after the Petra days (Jordan.md Scenes 52-55) and
  "hitchhike[d] down to Wadi Rum" (GX012091, GX012110). **The exact start point is unverified**; Petra is the region. Dotted land
  only (Natural Earth 110m), no borders, no other labels.
- Hotel he didn't want alone: GX012102 (06:01) "I was planning on staying at that hotel that I reached out to, but just
  spontaneously decided that I don't want to stay there alone". OK.
- The man who picked him up took him to his brother's place, Bedouin hospitality: GX012120 (07:06). OK.
- Told the cousin about the videos, "let's go on a tour": GX012121 (08:29). Jeep: GX012122/GX012123. OK.
- Dunes, canyons: GX012127-GX012130, GX012151, GX012162, GX012170 (same day). Cliff: IMG_0143/0144 (CINEMATIC, same day).
- Messaged the hotel he was supposed to stay at, offered a video, they said okay: GX012182 (18:30). Dome camp: GX012189-0192
  ("which one the best bubble? number five"), GX012195-0196 (next morning, "these are the dome camps"), GX012198 (making the
  hotel video). OK.
- "Mars doesn't have Bedouin tea": a closing line, not a fact claim; "Bedouin tea" is the brother's own phrase.

## Clips
Map: `A:/CLAUDE WORK/reels/shorts/gfx-kit/map-route/out/wadirum-map.mp4` (rendered in the same queue line, params
`gfx/kit/wadirum-map.json`, 4.8 s). GoPro: `A:/COPY 12/Jordan q/goprp VLOG/`. iPhone: `A:/CLAUDE WORK/frameio-only-dl/Jordan q/
iCloud missing originals (Tab, Oct 23 2026)/`.
GX012107 in 3.0 (road to the rock towers) | IMG_0129 in 0.8 (empty road, jagged rocks) | IMG_0128 in 2.0 (skateboard, his
shadow) | GX012105 in 19.0 (pickup stopping) | IMG_0150 in 1.0 (tent under the cliff) | LIVE GX012120 in 26.42, 3.85 s |
IMG_0136 in 4.5 (laughing in the striped tent) | GX012124 in 1.5 (man waving the Jordanian flag by the jeep) | LIVE GX012123 in
0.55, 5.55 s | GX012128 in 1.0 (shadow on the dune) | GX012170 in 2.0 (red rock through the window) | IMG_0143 in 0.3 (on the
rock) | LIVE GX012169 in 0.0, 6.1 s | GX012199 in 2.0 (phone + dome) | GX012196 in 8.5 (pointing at the domes) and in 1.5 (domes
wide) | LIVE GX012195 in 0.0, 7.4 s | END IMG_0144 in 0.8 (small in the wide valley, arms out).
Word timings: Groq, `A:/CLAUDE WORK/reels/shorts/work/vo-wadi-rum-mars/GX0121*.json`.

## Faces under VO
One: IMG_0136 (grinning with the family, not mid-sentence). Others are places, a pickup, a flag, his shadow, a hand.

## Caveats
- **GX012195 keeps going into a line about crossing back over a border for a wedding (16.4 s). The insert stops at 7.4 s.**
  Never extend it.
- GX012120 earlier has the host calling him by a name (11.5 s and 23.1 s); the insert is 26.42-30.27 only.
- IMG_0136: Tal's face is visible (laughing). If it reads as talking on the preview, swap to IMG_0151.
- GX012195 last frames are a close, partly cut-off face at the dome window; the reel then ends on IMG_0144 (VO), sharp.
- The map graphic is rendered in the same queue line before the reel; if kit.py fails, the reel fails too (log
  `A:/CLAUDE WORK/reels/shorts/work/_queue/c-gfx-wadirum-map.log`). Fallback: shot 0 = IMG_0129 and drop the sfx entry.
  `kit.py --lint` was started here and cut off by my own 100 s timeout (rc 143), not by a lint error; the HTML build step passed.
- Caption timings on live lines are hand-set from Groq; verify after the build.
