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
