# vo-3-things-hadzabe: NOTES

**Reference:** `C3RMfpzr-vB` (Drew Binsky, "There is a tribe in Zimbabwe... here are three things I learned"),
`assets/references/ig-2026-11-17/m/C3RMfpzr-vB/` (shots.md, words.json, both contact sheets looked at) and the per-reel note in
`skills/tal-video-editor/formats/ig-refs-2026-11-17.md` (G1). Measured: 23.4 s, 4.1 words/s, ~77 cuts/min in the first 14 s then slower;
white bold sentence-case captions with a soft shadow at y ~0.62, one key word gold ("Zimbabwe"), big gold "#1" "#2" "#3" in the lower half,
a "2 TOES" pop with a glitch frame, a map card at 2.9 s.

**What was copied (technique only):**
- The skeleton word for word in shape: "There's a tribe in Tanzania that..." / "So I [did X], and here are three things I learned." /
  "Number one... Number two... Number three...".
- `#1` `#2` `#3`: vo_build4 has no lower-third feature, so they are **pops** (Poppins ExtraBold, yellow, 1.0 s each, at y 1000 = 0.52 H,
  `pop_hide_caps` so the small caption steps aside while the number is up). Said here as asked by the brief.
- Captions: Poppins Bold 54 px, sentence case, 3 words max, soft shadow, no stroke, y 1190 (0.62 H), key words in gold
  (`cap_keys` + `cap_key_color` [255,196,30], the new opt-in in vo_build4, see the Pakistan NOTES): Tanzania, Hadzabe, Datoga, hellos,
  metal, blacksmiths, beehive, honey, arrows, craziest.
- Fast opener: the hook is auto-cut into two 1.0-1.2 s shots, then 0.8-1.5 s shots. Dry run: 24 shots in 44.1 s, 33 cuts/min overall,
  median 1.44 s (the three live syncs are long by nature; the reference has no syncs).
- Not copied: the map card and the glitch "2 TOES" frame (no fact here needs a number pop), the reference's 23 s length (this is 44 s
  because of the three syncs; the brief allowed 25-45 s).
- **Three live syncs** (the reference is pure VO): each lesson that the guide teaches on camera is played in his own voice, so nothing
  is put in his mouth. The end is Tal asking "Am I the craziest tourist you've ever met?" and the guide's answer (a human reaction to end on).

**Voice:** TAKE E (stability 0.22, similarity 0.8, style 0.6, speaker boost, speed 1.12), gap_max/gap_in 9.0. 3.47 words/s on the VO parts.

## Only lessons Tal says or shows: each fact against the footage
Clips: `A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/` (the 2025 visit with his family, guide Alex, friend Roshan).
Transcript source: `assets/references/sidequester-kit/sources/transcripts/Africa.md`; word times: Groq whisper-large-v3-turbo, 2026-11-17.
- "There's a tribe in Tanzania that still hunts for its food with bows and arrows": IMG_6206 "around two minutes ago, we caught this
  with a bow and arrow. And right now the Hadzabe, the local people from Africa, hunter-gatherer tribe..."; IMG_6171 "heading deep into the
  jungle right now in hopes of finding some food with this tribe". OK.
- "So I put on their clothes and went hunting with them": IMG_6155 "I'm right now in the middle of Africa, in Tanzania, hunting with a remote
  tribe. I put on their clothes, and we're gonna go look for some food." OK.
- #1 "men and women get different hellos": IMG_6980 (guide in the car): "Ana bawa [hello to the men]... and for women we say ana aya";
  IMG_6132 "Anabawa is how to say hello to the men". Played as SYNC A in the guide's voice. The spellings "ana bawa / ana aya" are a
  transcription of spoken Hadzabe: UNVERIFIED spelling.
- #2 "the metal on their arrows comes from another tribe, the Datoga. They're blacksmiths, and the Hadzabe are the hunters": IMG_6979-1
  (guide): "Those arrows are the metals... they are getting from the Datoga tribe... No, Datoga tribe don't hunt. They are the pastoralist
  people but also they are the blacksmiths people... So Hatzabe tribe are the hunters". SYNC B plays "No, Datoga tribe don't hunt." OK.
- #3 "when they find a beehive, they climb the tree, put a hand right into it, and eat the honey on the spot": IMG_6184/IMG_7053 "the honey
  from the tree... they're eating the honey... He's not scared, he puts his hand right in"; IMG_7046-1 "beehive. Honey will come out of the
  tree in a minute"; IMG_6181 "It's a beehive... The honey is gonna come out of there". OK.
- End, SYNC C: IMG_6191 "Am I the craziest tourist you've ever met? Yeah. Why? They said so because the way you dress." (guide's answer,
  his own voice). The clip is filmed sideways: `rot: transpose=1` on that shot.
- Not used: the bush-baby/monkey cooking (IMG_6222), the "naked" line, Hebrew lines with his mother, any child in close-up.

## Clips
| line | clip | in | why |
|---|---|---|---|
| hook "There's a tribe in Tanzania that still hunts for its food" | IMG_6186.MP4 | 26.0 | Tal crouched in skins among dozens of hunters with bows and dogs (wide) |
| "with bows and arrows" | IMG_6202.MOV | 2.5 | a hunter with his bow in the bush |
| "So I put on their clothes" | IMG_6204.MP4 | 15.5 | Tal in the skins holding a bow, far from the camera |
| "and went hunting with them" | `africa drone/DJI_0055.MP4` | 4.0 | the drone over the bush trail, the hunting day |
| "and here are three things I learned" | IMG_6186.MP4 | 99.0 | the whole group with bows |
| "Number one, men and women get different hellos" (#1) | IMG_6137.MP4 | 9.5 | walking up to the Hadzabe men (POV) |
| SYNC A | IMG_6980.MP4 | 5.4 (5.8 s) | the guide: ana bawa... and for women we say ana aya |
| "Number two, the metal on their arrows" (#2) | IMG_6202.MOV | 18.0 | a hunter coming back with a bird and his bow |
| "comes from another tribe, the Datoga" | IMG_6979-1.MP4 | RUNIN to 13.45 | the guide, run straight into his sync |
| SYNC B | IMG_6979-1.MP4 | 13.45 (1.55 s) | "No, Datoga tribe don't hunt." |
| "They're blacksmiths, and the Hadzabe are the hunters" | IMG_6202.MOV | 4.5 | the hunter in the bush |
| "Number three, when they find a beehive" (#3) | IMG_7046-1.MP4 | 0.3 | a man climbing to the hive |
| "they climb the tree" | IMG_6184.MP4 | 9.0 | men in the tree at the hive |
| "put a hand right into it" | IMG_7053.MP4 | 13.0 | the men in the tree working the hive |
| "and eat the honey on the spot" | IMG_7053.MP4 | 4.0 | the group below eating the honey |
| "Oh, and I asked our guide one more thing" | IMG_6192.MP4 | 9.5 | Tal in skins walking with the guide, side-on |
| SYNC C (end) | IMG_6191.MP4 | 0.15 (4.35 s) | Tal's question and the guide's answer, rotated upright |

## Caveats
- Hadzabe words are spelled from a machine transcript (unverified).
- The guide's lips move for about 1 s under the VO before SYNC B (RUNIN shot); it is the guide, not Tal.
- IMG_6137 holds 3.3 s with `nosplit`; it was chosen for the men at 9.5 s, children appear elsewhere in the clip: checked on the render.
- SYNC C's out-point (4.5 s) sits right after "dress" (Groq glues word ends): checked on the render for a clipped word.
- 44 s, longer than the reference's 23 s, because each lesson plays in the guide's own words.
- coordinator: tail 5.0 -> 4.5; v1 ended on 0.6 s of camera swing onto empty bush after the guide's 'because the way you dress'.
