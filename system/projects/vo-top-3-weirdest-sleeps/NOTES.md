# vo-top-3-weirdest-sleeps

Tal's request (2026-11-17): "these are the top 3 weirdest places I slept while skateboarding across the world. While in the
Philippines, I slept on a bench. Explain the story ... If there is a picture of the bench [use it] ..."

Countdown VO reel, TAKE E voice, Tal first person, with three of his own live lines inserted (sound on, captioned).
Spec source: `mk.py` (writes `edit.json`). Template for the countdown + pops: `vo-five-meals-one-video`.
Voice per coordinator 2026-11-17 ("not sound like AI ... be fast"): speed **1.16**, stability 0.22, similarity 0.8,
style 0.6, speaker boost; `gap_max`/`gap_in` **0.6**; comma-chain sentences, present tense in the Oman/Philippines beats.

Dry run (VO_DRY, `.v4building` deleted after each): voice 57.75 s, **total ~58.4 s**, 167 words, **4.2 w/s** on the VO
(live holds excluded), ~35 shots, median ~1.08 s, ~37 cuts/min, first cut 1.82 s (face opener), no shot under 0.6 s.
Split pieces were checked frame by frame; the ones that landed on Tal talking (0074@11.2, 0098@7.6) were removed with
`nosplit`, and "a couple times" got its own shot (0069@38.6, Tal lying on the floor, mouth closed).

Queued (A14.txt, 2026-11-18 00:11): gfx map render, then vo_build4 -> `preview.mp4` here, log `build.log`, `gfx-map.log`.
NOT YET LOOKED AT: the preview had not rendered at hand-back. Check: the map graphic (route is short, 171 px, on a
16.8-degree-wide frame), the night live insert's exposure, and the "uh" in the bench line.

## The three stories (facts and their sources)

### #3 China: a train station floor (Beijing, 27-28 Jul 2025)
| Line | Source (his words) |
|---|---|
| "We missed our train in Beijing" | DJI_20250727221328_0065_D "We missed the train"; scene 11 is Beijing (0058 "when I arrived here to Beijing") |
| "we had no plan" | DJI_20250727230122_0069_D "now we don't have much of a plan" |
| LIVE: "So we found our bed for tonight. Looks like we're gonna be sleeping on this floor." | DJI_20250728014227_0075_D (Groq 0.45-5.6) |
| "The police woke us up a couple times" | DJI_20250728114751_0076_D "We got woken up by the Chinese police a couple times because they told us that we couldn't sleep there" |
| "in the morning we booked a twenty hour train to Xi'an" | 0076 "We just booked a ticket to Xi'an ... around like twenty hours" |

### #2 Oman: an abandoned house (16 Aug 2025)
| Line | Source |
|---|---|
| "I'm hitchhiking at night, this guy picks me up, says he knows where I can sleep, and he brings me here" | IMG_5481 "I was hitchhiking. Some guy picked me up. He told me that he knows where I can sleep, and now he brought me to this abandoned house"; DJI_20250816014325_0485_D "this random dude that just picked me up just brought me to this, like, abandoned house"; night = the 0479-0485 GoPro takes, filmed in the dark |
| LIVE: "I slept here, and I'm eating some breakfast that he brought me from a five-star hotel that he works at." | IMG_5481 (Groq 10.56-15.88) |

### #1 Philippines: a bench (Palawan, on the way to Balabac, early Mar 2024)
| Line | Source |
|---|---|
| "I hitchhiked ten hours" | 83E03178 "In order to get here, I had to hitchhike ten hours" (book p90 says "Fourteen rides"; IMG_1112 says "seven hours" earlier that evening) |
| "to the very bottom of the country, trying to get to the islands of Balabac" | book p89-90: Puerto Princesa, "the road south", Balabac "at the very edge of the Philippines"; 83E03178 "I'm gonna be getting to a[n] island that no tourists are on" |
| "Wi-Fi from a coin box" | 83E03178 "if you want Wi-Fi, you just have to buy it right here and put in coins" (price left out on purpose: the clip says 10 cents an hour, the book says 5 pesos for 5 minutes) |
| "a stranger in a pickup takes me to a village wedding" | book p90 (pickup, the wedding); his photos IMG_1114-1117 are that wedding |
| "then says, sleep there, it's safe" | book p90: the driver, "You can sleep there. It's safe." |
| LIVE: "So I'm sleeping on a bench tonight in the police, uh, office because that's the only safe place to sleep around here." | 83E03178 (Groq 29.98-36.62) |
| "This was the bench." | his photo IMG_1124.JPEG that night (wooden bench, his bags on the floor) |
| "The next morning, a tour guide had one spot left on his boat, and he let me on for a video." | book p90-91: "We actually have one spot left" ... "I showed him my drone footage, explained what I could make, and minutes later I was standing on the deck" |

## Clips (in order)
| Beat | Clip | In | Why |
|---|---|---|---|
| hook | A:/COPY 12/china/gopro vlog/DJI_20250728014227_0075_D.MP4 | 18.3 | face: Tal lying on his bags on the station floor, after "good night" (not talking) |
| skateboarding | A:/COPY 12/a pakistan/sony videos/C0037.MP4 | 9.0 (+split) | skating under the Passu cones (today's India/Pakistan reel used 5.0) |
| #3 | china/gopro vlog/DJI_20250728000336_0072_D.MP4 | 14.3 (+split) | the huge empty hall at night (vo-china-kung-fu-master used 8 and 11) |
| missed train | DJI_20250727223655_0067_D.MP4 | 5.5 | his phone translation at the ticket office |
| no plan | DJI_20250728001304_0074_D.MP4 | 0.4 | Tal from behind, bags along the wall |
| lay down | DJI_20250727230122_0069_D.MP4 | 41.0 (x .4) | friends sitting on the floor |
| LIVE | DJI_20250728014227_0075_D.MP4 | 0.3, 5.7 s | his line |
| police | DJI_20250728001304_0074_D.MP4 | 13.6 (+split) | hall at night, people sleeping on the floor |
| Xi'an train | DJI_20250728151324_0098_D.MP4 | 5.0 (+split) | inside the slow train |
| #2 | A:/COPY 12/oman/iCloud Photos/IMG_5484.MP4 | 0.6 | the house from outside |
| abandoned house | oman/iCloud Photos/IMG_5480.MP4 | 2.3 (+split) | the room with the mattress |
| hitchhiking at night | oman/gopro vlog/DJI_20250816013607_0481_D.MP4 | 2.0 (x .45) | the stranger driving at night |
| picks me up | DJI_20250816013700_0482_D.MP4 | 4.0 | pulling up to the houses |
| knows where | DJI_20250816013700_0482_D.MP4 | 90.0 (+split) | the man unlocking the carved door |
| brings me here | IMG_5480.MP4 | 0.3 | empty rooms, rubble |
| LIVE | oman/iCloud Photos/IMG_5481.MP4 | 10.45, 5.5 s | his line, morning, daylight |
| #1 | A:/COPY 12/PHILLIPINES/phone clips/IMG_1090.JPEG | still | face: grinning in the back of a truck that day |
| ten hours | PHILLIPINES/phone clips/IMG_1092.MP4 | 2.5 | hitchhiked tricycle ride that day |
| bottom of the country | **GRAPHIC** gfx-kit map-route `weird-sleeps-balabac-map` | 0 | Puerto Princesa -> Balabac, title "10 HOURS OF HITCHHIKING" |
| coin Wi-Fi | PHILLIPINES/phone clips/83E03178-1B35-4D9B-A428-37AEC61B2422.MP4 | 19.4 | the lit coin Wi-Fi box that night |
| pickup | IMG_1091.JPEG | still | Tal in the back of a pickup (DAYTIME, same day: not the night pickup) |
| wedding | IMG_1115.JPEG | still | the wedding that night |
| "sleep there" | IMG_1116.JPEG | still | face: Tal grinning at the wedding |
| LIVE | 83E03178 | 29.85, 6.77 s | his line |
| the bench | IMG_1124.JPEG | still | PAYOFF: the real bench (its live-photo video is black, luma 1, so the photo is used) |
| next morning | IMG_1131.JPEG | still | face: grinning outside the same building in the morning |
| one spot left | IMG_1136.JPEG | still | the pier, boats being loaded |
| let me on | IMG_1138.MOV | 0 | on the boat over turquoise water (live photo, 1.37 s) |
| end | PHILLIPINES/drone/DJI_0176.MP4 | 6.5 (+split) | drone over the clear reef (not in vo-balabac-bluest-water) |

Face shots under the VO: 4 (hook, #1 truck grin, wedding grin, morning grin), none mid-sentence (photos or a silent moment).

## Graphics
One: the map-route (Natural Earth 110m, public domain). Palawan at 110m is a crude polygon, so the BALABAC pin sits in the
sea just off it, which is roughly true (Balabac is an island group off the south tip). It is his real route
(Puerto Princesa -> south), per the book. The bench itself is REAL (his photo IMG_1124), so no bench graphic was made.
No AI shots, no web images.

## Caveats (for the coordinator / Tal)
1. **The Coast Guard trick is left out.** The book (p90) says the bench was in a Coast Guard office and that he got in by
   showing "a photo ... of a random Coast Guard chief" ("I'm here to visit him"). That is "the fake Coast Guard visit" on
   the PRIVATE-RULES ask-first list, so the reel never says how he got in. It says the driver told him it was safe
   (book p90), then plays his own line, which names it the **police** office. Book and clip disagree on which office;
   his on-camera word is used. The Coast Guard breakfast clips (IMG_1127/1128) are not used.
2. **"He let me on for a video"** is from the book only (no clip of that morning's deal). Check against the $0 framing.
3. The night pickup ride has no footage; IMG_1091 is a daytime pickup from the same hitchhike day. Illustrative.
4. Live line audio: "police, uh, office" keeps the "uh" (captioned "in the police office"). The live take is dark and his
   face is close (night selfie), sound is the real take.
5. Strong language in 83E03178 ("shithole", "fucking island") is outside the used window (29.85-36.62).
6. Carmen does not appear (the end drone's swimmer is a dot; the Balabac tour is where the book says he met her).
7. "Twenty hour train" is his estimate ("around like twenty hours").
8. Total ~58.4 s: at the top of the 40-60 s ask, because three live lines (18 s) carry the three stories.
- coordinator: first render died on a transient ffprobe read (empty output); all 30 clips probe fine; re-queued 2026-11-18 00:45.
