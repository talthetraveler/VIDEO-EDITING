# FORMAT - POV kindness, MD Motivator style (Sivan V2, 2026-12-20)

Tal, rejecting Sivan V1: *"copy exactly like how it starts. Like the video, not hi, how are you? ... copy the music ...
look how it zooms in, and like how the camera moves in the intro ... see how when I give her the money, look how emotional
this is ... It's the MD motivator style, POV style for kindness."* This preset sits on top of `pov-kindness.md` and wins
where they differ. It is for ONE stranger helped on camera, shot on the glasses (plus a second camera if there is one).

References (copies, transcripts, contact sheets): `assets/references/md-kindness-2026-12-20/<id>/`
| id | what | Tal pointed at |
|---|---|---|
| C8wuIGZOgBX | fruit cups for a sick mom, 58 s | **how it starts**: mid-ask, the price first |
| DhHAahfCiNw | Santa, $150 ticket, 169 s | **the music and how it changes** (song: "Mile Marker", Amy Seeley, Shazam at 77/137/152 s) |
| DbB3QufCDSN | cake / manifestation, crowdfund | the edit style (third person, not POV) |
| DIbgjrNObxf | $1000 or a mystery box -> shoes -> tickets -> hug | **the captions**, the intro zoom and camera move |
| DHFKJhWPu1W | kicked out, $1000 refused, he cooks for 70-80 | **the money moment** |
| DGszM6zOJ1j | 1000 shawarmas -> $50,000 | the opening camera, the storyline, the storytelling |

## The recipe

1. **Open mid-ask, no greeting.** The first sound is the question that starts the deal ("How much are you selling a
   flower for?"), the hook caption in YELLOW from frame 0. "Hi, how are you?" is cut. The price answer comes inside 2 s.
2. **Intro camera:** a whip-pan lands on the person in ~0.3 s, motion-blurred, then a fast 2-3 frame punch-in (~1.2x)
   on the first reaction. After the intro the camera is left alone except for punch-ins on the turn lines.
3. **Story by jump cuts**, ~1.5-3 s a shot: what they sell -> why (their story in their words) -> the turn line.
4. **The money moment is ONE unbroken shot, held 10-20 s** - the number said out loud, the refusal or the laugh, the
   face. No cut inside it. A slow creep-in (1.0 -> ~1.25) is the only move. A stage note in yellow asterisks
   (`*Speechless*`, `*Crying*`) marks it.
5. **The message**: the person's line about the world (peace, love, "people are people") runs as a YELLOW voice-over
   across a hand-out montage, every line yellow.
6. **Time jumps** = a black card ("24 hours later...") or a stage note, never an unexplained cut.
7. **End on the hug / joy**, held, then the outro.

## Captions (measured off DIbgjrNObxf)
Condensed bold sans in sentence case (Arial Narrow Bold is the closest installed match, compared side by side),
white, thin dark outline + soft shadow, ~0.62 of frame height, a phrase at a time, one or two balanced lines.
Hook, payoff and message lines in yellow (250,200,10). Stage notes in asterisks.
Pipeline: `"captionStyle": "md"` (capSize 70, capY 0.62); a phrase with `"yellow": true` in phrases.json is drawn yellow.

## Music (measured on demucs stems, music dB / voice dB, 4 s windows)
| ref | open | body | money / turn | end |
|---|---|---|---|---|
| DhHAahfCiNw | -23 under -14 (in from frame 0) | -25..-33, ~12 dB under the voices | dips to -30..-33 while they talk | **rises to -19 at 136 s, ~3 dB under the voices, to the end** |
| DHFKJhWPu1W | **-40..-49 = nothing for the first ~20 s** | enters at 24 s, ~15 dB under | -29 at the turn (44 s) | -26 at the end |
| C8wuIGZOgBX | -22 under -14 | ~8 dB under | **the thank-you montage puts music ABOVE the voice (-17 vs -20)** | -18 |

So: soft and well under the voices while people talk (8-15 dB), the montage and the ending are where the music comes up
level. One emotional piano/strings bed, no beat drops. The song is theirs - for a preview use a track from Tal's own
library and tell him the reference's song so he can attach it in Instagram.

## Failure state (Sivan V1, rejected 2026-12-20)
Opened on "Hi, how are you?", no music, the money moment cut up into short shots. LESSONS has the entry.

## Asking strangers, with a title and a rejection counter (Tal, 2026-12-29)

Reference: `assets/references/yair-rejection-counter-DZDYFawi9Np/` (yairbmotivation, 78 s, 720x1280, measured). Tal: *"copy a title ... copy the
captions and copy the rejection counter"*, then *"I like the captions that you did. You could choose the same font ... just put it in the same place"*.

| part | what the reel does | our build |
|---|---|---|
| title | two centred lines, Title Case, white then yellow, thin black edge, y .20 / .24, only over the FIRST person (0 to 3.5 s) | Inter 700, 57 px, y 330 / 406 of 1920 (under the logo), flag picture after the country name |
| captions | 1 to 4 words, one line, always at y .50; WHITE = the host, YELLOW = the other person | Inter 600, 62 px, soft shadow (his choice over the reel's heavy font) |
| counter | "Rejections: N", white, about 70% of the caption size, right under the caption (y .532), starts at 0, stays through the yes and the handshake, then gone | Inter 600, 44 px, 62 px under the caption; the number changes the moment the no is said, while the person is still on screen |
| pace | three no's in 12.7 s, then the yes; no greeting between people, hard cuts | same |

- Captions fit mid-frame only if the face is above them. Move or zoom the shot a little first (1.0 to 1.45, chin above .455); only when that would
  cut a head or show the wrong thing does the caption leave the line. Never on a face, a beard, a necklace or a phone.
- **Count only a real no.** Hear each answer several ways and look at the face; if it could be a yes, that person is cut, not counted.
- Quiet answers far from the microphone: lift that voice and dip the song 8 dB under it, or the no is lost.
Build script pattern: one text layer (title + caption + counter) drawn per change and laid over the clean shots in a single render.

## "Would you cook for me?" - one stranger, one paid favour, her whole life (Tal, 2026-12-30)
Tal sent two reels by David Long (@davidmunchiess) with the raw footage of the first: *"re-edit it in a kind of my way ... with my captions ... no title card ... with music"*, and about the second *"I love this edit with the sound effects ... the sound design ... the storytelling."*
**The shape (measured, reel 1: 177 s, about 86 cuts):** the paid offer and her doubts 0-30 s, her name 30-38, husband and age 38-50, the shop 51-58, walk 59-72, the small house 72-94, children far away 95-103, what the storm took 103-128, faith 129-154, food 155-168, money and her prayer 168-177.
**The sound design (measured, reel 2: 179.5 s, 43 cuts):** soft rising music only under the hook (0-11 s); a cash "ching" exactly when the amount appears on screen; a rise at 9.5 s; the music stops DEAD on the cut into the house; after that nearly no music, a clean voice and the real kitchen (pans, knife, pot); a deep boom on the one-word joke answer; crickets on the awkward pause; claps at the end.
**What our version does:**
- Opens on the ask with the amount in it ("Would you cook for me for ...?"), nothing before it, not even "are you Filipino?" (Tal, version 2). On the amount: cut in to her face with a slow push, the amount in gold at three times the caption size, popping in over 6 frames, with the ching (Tal: *"make that 100 pounds bigger and then zoom in a bit on her"*).
- Effects only on the light beats. Tears, children, the storm: no comic sound, at most a very low distant rumble.
- **When she cries the music is a sad, quiet piano** (Tal), and every song sits low: 13 to 16 dB under the voice, a little up only where nobody talks.
- If the person or the family really sings on the footage, that recording IS the ending music, in one unbroken take: line the words up with the pictures (the food line on the food), duck it under the thank-you, bring it up on the chorus, end on the last chord with the singer on screen.
- The ask that hurts most (what is your dream) goes right before the offer that answers it.
- The music does NOT stop dead at the front door in our version: Tal heard that as "cut off". It carries on softly under the house and changes song at the next scene.
- Under 3 minutes, so it also fits YouTube Shorts.
- Leave out: the sponsor part, a line the host asked the person to say for the camera, and everything that shows where the person lives (house front, street signs, plates, a file name with the street in it) when they asked for that.
