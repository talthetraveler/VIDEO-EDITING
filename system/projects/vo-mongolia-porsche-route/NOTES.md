# vo-mongolia-porsche-route: NOTES

**Reference:** `DHNBJnjo3C5` (Luke Deakin, England -> Vietnam on foot, 60.2 s, G3/G4). Measured: 7 s of him on camera stating
the journey ("Right now I'm walking from England to Vietnam, and this is the route"), then a long animated route map while the
VO names the stops, then a short outro. Bold white caps, the key word in a BLUE box, 3.4 words/s.

**What was copied:** the "this is the route" sentence in the first seconds, the HyperFrames `map-route` kit graphic right after
it (dotted land, title MONGOLIA, pin ULAANBAATAR, the route draws west to OLGII while the VO names the route, its own SFX stem
at -6 dB), ALL-CAPS captions with key words in BLUE (`cap_key_color` 60/140/255; the kit cannot draw a box behind a word, so
the blue is on the letters). **Not copied:** the 47 s map hold (one 4.9 s map, then the journey itself in footage, because the
journey happened and the footage exists), "right now" (PRIVATE-RULES: never present old footage as now; everything is past tense).

**Numbers (dry run):** 67.4 s, 16 shots, median 4.2 s, 14 cuts/min, six live moments.

## Script
VO: A company in Mongolia offered us a free Porsche for our road trip, and this is the route we drove. [MAP] From Ulaanbaatar,
all the way west to Ölgii, and back. But before we even picked it up, it broke down.
LIVE GX012167: "It was unfortunate. We were supposed to have a car, like a Porsche, for free for like a week. And now we're
hitchhiking, a big difference."
VO: The next morning, it was fixed.
LIVE GX012239: "The Porsche is going to be here in around 10 minutes, and we're starting the adventure of the road trip."
VO: We drove west for days, past rivers and lakes, to the eagle hunters, and into the Altai mountains.
LIVE GX012609: "Alright, now I'm being serious. I think this is the most beautiful view I've seen maybe in my life, but
definitely in Mongolia."
VO: On the way back, it broke down again.
LIVE GX012694: "But as we were driving right now, the car broke down. So we're on the side of the highway in the middle of
nowhere. Car's broken." + "We're like a thousand kilometers away from the capital."
VO: We made it back to the capital anyway, and the videos paid off.
LIVE GX012785 (END): "And just like that, I got all this cash, almost half a million in the local currency, so I'm almost a
millionaire in this country. It's around 150 US dollars for all the videos I made them."

Chain: a free Porsche -> it breaks before pickup (goes wrong) -> hitchhiking -> fixed the next morning -> west to the eagle
hunters and the Altai -> breaks down 1,000 km out -> back anyway -> paid for the videos.

## Facts (Mongolia.md, first Porsche trip, July 2025, GoPro GX0121xx-GX0127xx)
- Free Porsche offered by a rental company: GX012147 (Jul 8 03:56) "this company ... they have Porsche rentals and car rentals,
  and they offered us a free car rental for our trip ... it broke down and it's around four hours away". OK.
- "Before we even picked it up, it broke down": same clip. OK.
- "The next morning, it was fixed": GX012239, Jul 9 05:37, "The Porsche is going to be here in around 10 minutes". OK.
- West to Ölgii and the eagle hunters: Scene 69, Jul 12 ("Arriving in Ölgii to meet eagle hunters"), GX012430 (the eagle). OK.
- Rivers and lakes: GX012599 (river ford), GX012603/0604 (lake); exact days unchecked, same trip.
- Altai: GX012609, Jul 15 (Scene 82); the summary places it in the Altai ("drives into the Altai Mountains, calling the scenery
  the most beautiful he's seen"). OK.
- Broke down again on the way back, ~1,000 km from the capital: GX012694, Jul 17. OK. "Made it back anyway": Mongolia.md beats
  ("police and a rescue vehicle eventually help them back toward the capital"); he is in Ulaanbaatar by Jul 19 (Scene 105).
- Paid for the videos: GX012785, ~$150 "for all the videos I made them". **Who "them" is (the rental company or the hostel) is
  not clear in the clip; the trip summary says the rental company. The VO says only "the videos paid off".** FLAG (small).
- Map: ULAANBAATAR -> ÖLGII, his real direction; "and back" is said, not drawn. Dotted land only, no borders, no other labels.
- "Free Porsche" is his word ("for free for like a week"); it was a deal around videos. Not claimed as a gift.

## Clips (`A:/COPY 12/a mongolia/gopro vlogf/`, 3840x3360 GoPro)
HOOK GX012255 in 8.5 (the Porsche's rear, Cayenne badge) | MAP `A:/CLAUDE WORK/reels/shorts/gfx-kit/map-route/out/mongolia-route.mp4`
(4.9 s, params `gfx/kit/mongolia-route.json`) | GX012204 in 0.3 (steppe at dusk) | LIVE GX012167 in 35.0, 6.2 s | GX012648 in 4.0
(inside the Porsche) | LIVE GX012239 in 2.6, 6.05 s | GX012405 in 4.0 (car-mounted, desert road) | GX012599 in 7.0 (river ford) |
GX012430 in 4.5 (eagle on a cairn) | GX012351 in 2.5 (mountains through the window) | LIVE GX012609 in 0.05, 6.95 s | GX012408 in
4.0 (car door open on the steppe) | LIVE GX012694 in 14.86, 8.1 s + chained 41.25, 4.05 s, **rot transpose=1** | GX012414 in 20.0
(wide steppe) | LIVE GX012785 in 3.2, 10.4 s, **rot hflip,vflip**.
Word timings: Groq, `A:/CLAUDE WORK/reels/shorts/work/vo-mongolia-porsche-route/` (GX012785 copied from interaction-mongolia-cash).

## Faces under VO
None. The VO shots are the car, roads, a river, an eagle, mountains, the steppe.

## Caveats
- **Two takes are not upright in the raw file:** GX012694 is sideways (rotated 90 deg clockwise here, judged from stills: sky on
  the left = up), GX012785 is upside down (rotated 180). CHECK both on the preview (~41-53 s and ~57-67 s).
- Mongolia is already in today's batch (vo-mongolia-underrated, vo-ward-hitchhiker); this is a different story (the Porsche
  road trip), which the coordinator listed as untouched. The Altai "most beautiful view" idea also appears in
  vo-mongolia-underrated's VO; here it is his live line.
- Many GoPro clips of this trip carry another language in their own audio; only the six live inserts' audio is used, all English.
- No kids: the eagle hunters' children and the young riders are not in any shot used.
- The map is rendered in the same queue line before the reel (log `A:/CLAUDE WORK/reels/shorts/work/_queue/c-gfx-mongolia-route.log`).
  Fallback if kit.py fails: shot 1 = GX012405 and drop the sfx entry.
- `tail` 10.85 s on purpose (the reel ends on a live insert after the last VO word).
- Later Porsche trip (IMG_2xxx, fuel pump) is a different trip and is not used.
- coordinator (Tal 2026-11-17: 'the voice not to sound like AI, so maybe be fast'): speed 1.12 -> 1.16, gap_max/gap_in 9.0 -> 0.6.
