# FORMAT — GIVING THINGS (water, flowers, hugs, notes)

For: `GIVING WATER TO W`, `FLOWERS FOR STRANGERS/*`, `HUG FOR STRANGER/*`,
`NOTES TO STRANGERS`, `SHALOM/SALAM`.

The shape is always: **approach → give → their face.** The gift is the excuse;
the reaction is the video.

## MEASURED

| Reference | Dur | Cuts | /min | Avg shot |
|---|---|---|---|---|
| Roses to the train-station worker (Tal sent this for WATER) | 46s | 19 | **24.8** | 2.3s |
| *The side of Israel* (roses + Shana Tova) | 59s | 30 | 30.4 | 1.9s |
| `DS9-SeKjD6N` paying kindness forward | 52s | 47 | 54.1 | 1.09s |
| `DT_GXspgP7x` free hugs | 62s | 41 | 39.8 | 1.47s |
| `DYwzJLmoB2S` free hugs sign | 80s | 69 | 51.5 | 1.15s |
| `DWwnzm1jUTn` flowers, ONE subject | 61s | 3 | **3.0** | 15.2s |

**Two speeds, and the brief decides which:**
- **MANY people** → 25-55 cuts/min, ~1.1-2.3s each.
- **ONE person** (Old Lady, Cleaner) → 3-6 cuts/min. Hold the reaction.
  *(2026-09-28: 3-6/min came from a near-silent reel. A one-person story where
  people TALK runs 12-28/min, talk jump-cut and the reaction held:
  `kindness-test.md`, MD Motivator section.)*

---

## TWO CAMERAS — the thing that makes these work

Tal: *"a long angle shot on an iPhone, and then it switches to the VID which is
shot on the Meta glasses."*

```
WIDE / long lens  ->  lets the viewer SEE what is happening
                      (you walking up, the stranger not yet knowing)
META POV          ->  lets the viewer FEEL it
                      (the hand extending, their face filling the frame)
```

In the roses reference the pattern is literal: a wide of the approach across
the station hall, then a cut to her face as she takes the flowers, then tighter
again as she smiles. **Switch only when the change brings the viewer closer** —
never on a rhythm.

**Zoom into the face for the reaction.** Tal asked for this specifically, for
both water and hospital. A slow push-in on the smile, inside the take.

---

## CAPTIONS — much lighter here than in a Q&A

The roses reference runs almost **caption-free**. There is nothing to read
because there is nothing being said worth reading — the face is the content.

- Caption only what is actually said and actually matters ("SHANA TOVA",
  "THANK YOU", "GOD BLESS YOU").
- **Never caption an empty reaction shot.** Silence on screen is correct.
- Gold ALL-CAPS, ~72% height, as everywhere else.
- *(2026-09-28: stale. His posted kindness test carries a smaller Hebrew line
  under the English; THE STANDARD allows it when it adds context.)*
- **ENGLISH ONLY.** Tal: *"you shouldn't have captions in Hebrew, only
  English."* Hebrew and Arabic speech gets **translated** (`groqTranslate`),
  never captioned in the original script. The original transcript is kept in the
  cache; only the caption is English.

---

## CASTING

- **Deliberate visible diversity**, never two similar people in a row.
- **Alternate the greeting** where it applies: Shabbat Shalom → Salam Aleikum.
- **Everyone is happy.** Cut confusion, refusals and awkwardness even when funny.

---

## ROTATION — this footage is MIXED

Several proxies in these shoots are **640x360 landscape containing portrait
content rotated 90° (heads point left)**. Un-rotated they appear sideways.

`scripts/build-edit.mjs` auto-applies `transpose=1` when a landscape proxy
appears in a vertical project. **Always check the contact sheet** — a sideways
shot is instantly visible there and invisible in the code.

---

## VARIATIONS

Tal wants 2-3 variations per shoot. Make them genuinely different, not
reshuffled:
- change **who opens** and **who closes**
- change the **length** (a 25s fast one and a 50s one that breathes)
- change the **emphasis** — one cut built on laughter, one on the quiet
  surprised faces

## Measured: Dfu49J7I_P2, "If you want to hate the world, watch the news" (kids gift montage, 2026-11-21)

Tal: *"recreate a video exactly like this using my wholesome moments ... Philippines ... Africa, like any wholesome moments with kids."*
The source is another creator's reel (Namibia, Himba and village kids, 11K likes). Files are in `assets/references/ig-2026-11-21/`.

- **28.0 s, 720x1280 at 30 fps, 9 shots, cuts at 2.4 / 5.2 / 9.9 / 12.5 / 14.2 / 17.2 / 20.9 / 23.0 s.** That's about 17 cuts/min with a median shot of ~2.6 s. Every shot is handheld phone footage with no grade.
- **Shot content:** the traveller's hands give something, such as toys, a water bottle, a jacket or a soft toy. Kids hold it up, laugh, or crowd round. Faces are mostly MEDIUM (two kids at waist height) with a few close ones. It opens on a group with the giver in it and ends on a soft toy being handed over.
- **No voice and no captions per line.** There is one static quote that **types on letter by letter**, ~12 characters/s:
  - "If you want to hate the world," starts at ~1.8 s.
  - "watch the news." is complete by ~5 s.
  - A gap, then "If you want to love the world, / TRAVEL IT ❤️" from ~6 s to ~9 s.
  - All four lines then hold to the end.
- **Type look:** white bold SERIF (Georgia Bold matches it), small at ~0.055 of frame width per cap height and ~59 px at 1080. It has a thin dark outline and soft shadow, sits centred at **y ~0.70**, and the last two words are in CAPS with a red heart emoji.
- **Audio:** one music bed and no ambience, at -14.1 LUFS (IG normalised). The song is not identified by yt-dlp. The preview uses the reference's own audio; the final uses Tal's music.
- **Tal's version:** his own giving and playing moments with kids (Zimbabwe village, Indonesia, Philippines). Rules:
  - PRIVATE-RULES apply: a child's face in a close shot needs his clearance per clip, so build on medium and wide shots and list any close one for his OK.
  - Joy, never pity.
  - No child's name in text.
