# vo-vietnam-hung-hmong-host

**Status: SPEC ONLY (2026-11-18). Not rendered, not voiced, not looked at as a video.** The
laptop is low on RAM; the caller asked for the spec, not a build.

- Format: `skills/tal-video-editor/formats/narrated-stranger-story.md`, from reference
  `yt-XNfhCDX_aQE` (Nas Daily, "He never eats after 12 pm").
- Spec: `edit.json`, written by `mk.py`, which also checks that every anchor is unique.
- Builder: `A:/CLAUDE WORK/reels/shorts/tools/vo_build4.py`.
- Country folder: **Vietnam**. The coordinator files it under the travel series' Vietnam
  folder on Frame.io after Tal approves; nothing is uploaded from here.

## Who and why

**Hung**, a Hmong man who runs a homestay in a village in northern Vietnam (Ha Giang trip,
early Feb 2024). He plays the khèn and the mouth harp. He explained both in Vietnamese,
recorded through Tal's Google-Translate interview: IMG_8038-8047 (day) and IMG_8001-8009
(the night before).

Why him, over the others checked:
- **Unused as a story.** His only appearance is one 6 s beat (IMG_8047 75.5-81.55, "No money
  because I very happy") inside the 4-person compilation `interaction-happy-around-the-world`.
- **Already used and so not chosen:**
  - Peter (China): `people-peter`, `interaction-china-peter-cycling`, `vo-face-then-vo`
  - the Cao Bang man: `vo-cao-bang-the-man-with-nothing`
  - the eagle hunter: `interaction-mongolia-eagle-hunter`
  - Damian (Jamaica): `interaction-jamaica-giving`
  - Tan (Vietnam): `interaction-vietnam-tan-happy`
- **The Malapascua fisherman** (Philippines IMG_0700-0708) has the strongest *words* left in
  the corpus: "island life is hard life", "if we don't eat, we die", "I'm happy because I
  have my family". He was rejected on the *picture*, after I looked at 70 frames:
  - night footage
  - mostly a shirtless torso
  - face out of frame in IMG_0701
  - most shots under the builder's luma-40 dark pass
- **Hung matches the reference's shape exactly:** one person, one surprising thing (an
  instrument for the dead, another for love), his own reason on camera. The picture is good:
  4K HLG, in focus, face visible, and a night set of him actually playing both instruments.

## The script (117 VO words, 8 live inserts = 25.9 s, about 60 s total, estimated)

Lines marked [LIVE] are his own voice with an English caption; lines marked [SOUND] are the
real instrument.

> The guy you see here plays an instrument for funerals, and another one for falling in love.
> [SOUND: the khèn, 1.2 s]
> He's a farmer, with cows and chickens, way up in the mountains of northern Vietnam, and two
> years before I showed up, he turned his house into a homestay. He's Hmong, and he's really
> proud of it.
> [LIVE: "The Hmong have their own writing / their own language / their own music"]
> Like this one, he told me it carries the dead up to heaven, and this tiny one?
> [SOUND: the mouth harp, 1.0 s]
> [LIVE: "The mouth harp / known as the messenger of love"]
> It's how two people who are far apart get closer. At first, it wasn't easy.
> [LIVE: "My family didn't understand / what tourism was / and the village didn't know either"]
> But he kept going, and today?
> [LIVE: "People from almost 34 countries / have come here"]
> And when I asked him about his purpose in life, he said this.
> [LIVE: "My goal / is to carry Hmong culture / all over the world"]
> So, my friend, I think you just reached a few more countries.
> [LIVE, English: "I'm very happy"]

How it maps onto the reference skeleton:

| reference | this reel |
|---|---|
| hook: person + rule | face at frame 0 + two instruments |
| "who he is" + boom | "He's Hmong" + thud + big word |
| his own line + the loudest hit | the writing / language / music insert + the loudest thud |
| widen it | the instruments, his obstacle, his proof |
| the lesson | his purpose |
| sign-off on the subject | his "I'm very happy" |

Voice settings: TAKE E (voice `3s5Mlp2AkrifV1ZooVYY`, eleven_multilingual_v2, stability 0.22,
similarity 0.8, style 0.6, speaker boost) with Tal's 2026-11-18 flow rule: speed 1.2,
`gap_max` 0.1, `gap_in` 0.04, `breaths` {}.

## Every fact and its source line

Translations are mine, from the Groq Vietnamese transcripts. They were cross-checked against
Groq's own translate endpoint, which agreed on meaning but mangled names (it said "piano"
for khèn and "drum" for mouth harp). **No native speaker has checked any caption.**

| claim | source |
|---|---|
| plays an instrument | IMG_8003 / 8001 / 8002 (night): he plays the khèn while dancing, seen in frames |
| "for funerals" / "carries the dead up to heaven" | IMG_8047 28.42-34.10: "kết nối giữa cuộc sống người chết cũng giống như người sống, để đưa người chết lên thiên đàng" (connects the dead as with the living, to bring the dead to heaven). He does not say the word "funeral"; that is my inference from "bring the dead to heaven", and it matches the khèn's widely documented funeral role. Flagged |
| "another one for falling in love" / "messenger of love" / "two people far apart get closer" | IMG_8047 36.5-45.9: "nhạc cụ thứ hai chính là cái đàn môi, là mệnh danh sứ giả tình yêu, để đưa hai người xa nhau về gần nhau hơn" |
| farmer, cows, chickens | IMG_8041 27.6-42.8 (his English): "I am also a farmer, homestead ... I have cows, I have chicken, everything" |
| homestay, two years | IMG_8045 9.4-10.9 "trước khi làm homestay" (before making a homestay); 28.2-30.9 "tôi đã làm du lịch được hai năm" (I've been doing tourism for two years). "Two years before I showed up" = two years as of Tal's visit |
| northern Vietnam mountains | the Ha Giang trip clips around it (IMG_8036-8119); exact village name unknown |
| Hmong, proud | IMG_8046 8.5-10.5: "tôi rất tự hào tôi sinh ra là một người Mông" (I'm very proud I was born Hmong) |
| own writing, language, music | IMG_8046 31.26-35.02 |
| family and village didn't know tourism | IMG_8045 14.38-19.64 |
| almost 34 countries | IMG_8045 32.98-36.82: "mọi người trên hầu như 34 nước trên thế giới đã tới đây". **Tense disputed:** "đã tới" reads as "have come", but Groq's translation made it a hope ("will come"). Kept in his mouth, never in the VO |
| his goal | IMG_8046 24.56-30.18: "tôi có mục đích rằng tôi sẽ sống và mang cái nền văn hóa của người Mông ... đi khắp thế giới" |
| "purpose in life" (Tal's question) | IMG_8046 0-10.8 (Tal): "what are you most proud of ... and what do you think a human's purpose is in life" |
| "I'm very happy" | IMG_8047 62.46-62.90 (his English) |
| his name "Hung" | `story-read/Vietnam.md` and the index transcript say "Hung"; Groq heard "Hom" (IMG_8041 7.88). **Not said in the VO** because the two disagree |

## Every shot (25: 17 VO shots + 8 inserts) and why

Luma = the builder's own measure (96x96 grey mean at in+0.3); the dark pass drops anything
under 40. Framings were checked on single frames run through the builder's own filter chain
(HDR tone-map, scale, crop); no video was rendered.

| # | anchor | clip @ in | why |
|---|---|---|---|
| 0 | (start) | IMG_8004.MOV @0.5, x .35 | frame 0 = his face, warm night close-up, luma 92 |
| 1 | "plays an instrument for" | IMG_8003.MOV @4.2 | him playing the khèn, luma 52 (alt 8002 @1.0) |
| 2 | "and another one for" | IMG_8009.MOV @4.8 | mouth-harp close-up, luma 53 |
| 3 | insert 0 | IMG_8002.MP4 @4.9, 1.2 s | khèn natural sound, the loudest stretch of the dance |
| 4 | "He's a farmer" | IMG_8041.MOV @30.6, zoom 1.5 | him at his table, silent between words (no lip-flap). No livestock shot: the only "cows" clip, IMG_8408, is water buffalo somewhere else |
| 5 | "way up in the" | drone DJI_0024 @1.0 | stone-house village from the air, luma 91. **Not confirmed as his village** |
| 6 | "and two years before" | IMG_8052.MP4 @0.3 | karst valley shot the same day (it follows 8047) |
| 7 | "he turned his house" | IMG_8006.MOV @3.4 | travelers at his table that night while he dances. Blurry; adults only |
| 8 | "He's Hmong" | IMG_8045.MOV @1.0, zoom 1.6, y .55 | his face while Tal asks the question (Tal is cropped out) |
| 9 | insert 1 | IMG_8046.MOV @31.15, 4.3 s | LIVE own writing / language / music, with the loudest thud |
| 10 | "Like this one" | IMG_8003.MOV @6.4 | the khèn, luma 44 (alt @1.4 = 55) |
| 11 | "it carries the dead" | IMG_8119.MOV @1.0 | cloud pouring over a mountain road, for "up to heaven". Generic |
| 12 | "and this tiny one" | IMG_8008.MOV @7.0 | mouth harp at his lips, luma 62 (alt 8007 @2.5) |
| 13 | insert 2 | IMG_8007.MOV @2.4, 1.0 s | mouth-harp natural sound |
| 14 | insert 3 (chain) | IMG_8047.MOV @38.1, 2.95 s | LIVE "messenger of love" |
| 15 | "It's how two people" | IMG_8009.MOV @1.0 | mouth harp again (no courtship footage exists), luma 45 |
| 16 | "At first, it" | IMG_8045.MOV RUNIN:4 | his take runs straight into his line |
| 17 | insert 4 | IMG_8045.MOV @14.3, 5.55 s | LIVE family / village didn't know tourism |
| 18 | "But he kept going" | IMG_8002.MP4 @9.0 | the khèn dance, luma 57 (720p SDR copy, soft) |
| 19 | insert 5 | IMG_8045.MOV @32.9, 4.05 s | LIVE "almost 34 countries", with a thud |
| 20 | "And when I asked" | drone DJI_0983 @1.0 | mountain road under cloud, luma 76. Generic |
| 21 | "he said this" | IMG_8046.MOV RUNIN:6 | his take runs into the goal line |
| 22 | insert 6 | IMG_8046.MOV @24.45, 5.9 s | LIVE his goal |
| 23 | "So, my friend" | IMG_8047.MOV RUNIN:7 | he laughs and gestures, running into his last line |
| 24 | insert 7 | IMG_8047.MOV @62.1, 0.95 s | END "I'm very happy" |

**SFX** (synthesised in the builder; the reference's pattern is in the format file section 4):

| where | kind | db | reference model |
|---|---|---|---|
| "He's a farmer" | thud | -10 | first cut after the hook, ref 8.52 |
| "He's Hmong" | thud | -8 | identity reveal, ref 15.84 |
| cut 9 (insert 1) | thud | -4 | subject's own voice, ref 28.76 |
| "Like this one" | whoosh | 0 | section change |
| "it carries the dead" | whoosh | -4 | |
| "But he kept going" | whoosh | -2 | |
| cut 19 (insert 5) | thud | -8 | proof, ref 21.68 |

7 SFX on 24 transitions = 29 %. The reference has 58 %; the two natural-sound beats make up
part of the difference.

**Pops:** FUNERALS (white), LOVE (yellow), HMONG (white), HEAVEN (yellow), with `pop_hide_caps`.

**Captions:** Poppins Bold 56, white, stroke 3, yellow key words, cap_y 1230 (0.64 H, the
reference's ~0.62), 3 words per card (the reference averages 3.2).

## Build (for the coordinator's queue; I did NOT queue or run it)

1. Optional dry run. It generates the ElevenLabs take (an API call) and prints every shot's
   length; the builder asserts no shot is under 0.6 s:
   ```
   cd "A:/CLAUDE WORK/reels/shorts/tools" && VO_DRY=1 python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-vietnam-hung-hmong-host/edit.json"
   ```
   **Then delete `system/projects/vo-vietnam-hung-hmong-host/.v4building`.** A dry run writes
   that claim file and exits without the `.v4built` stamp, so a queued build within 3 hours
   would print "SKIP: another lane is building".
2. Queue line (one line, coordinator lane):
   ```
   c|/a/CLAUDE WORK/reels/shorts/tools::python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-vietnam-hung-hmong-host/edit.json" > "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-vietnam-hung-hmong-host/build.log" 2>&1 && touch "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-vietnam-hung-hmong-host/.v4built" # 1118 vo-vietnam-hung-hmong-host
   ```
3. Full 1080 after approval: `REEL_FULL_OUT="<final dir>/raw.mp4" python vo_build4.py "<project>/edit.json"`.

## What the builder cannot do (written down, not hacked)

1. **Music bed.** The reference sits ~12.5 dB under the voice; a light plucked intro gives
   way to bass entering on the first cut after the hook (here "He's a farmer"); the music
   ends ~1.4 s before the last frame. vo_build4 is voice + SFX only, so the coordinator adds
   it.
2. **Riser** into a transition: no `kind: "riser"`.
3. **Flash / light-leak / whip transitions and the glow outline:** hard cuts only. Wanted:
   - the reference's single white flash, on "and this tiny one"
   - one light leak, into "And when I asked"
   - a glow on his face at frame 0
4. **Tone curve on HDR.** `look` is skipped for HLG sources (18 of 25 shots here), and A/B/C
   all raise contrast and saturation, the opposite of the reference. So `look` is "" (natural,
   THE STANDARD). Wanted: `curves=m='0/0.06 0.25/0.25 0.5/0.5 0.85/0.83 1/0.93'` after the
   tone-map on every shot. Tested on two stills: p1 3 -> 15, p99 251 -> 233. The reference's
   saturated orange is the monk's robe; Hung wears black, and a hue boost moved hero
   saturation 0.50 -> 0.50 on his frames. Not transferable.
5. **A red big word**: pops are white or yellow only.
6. **One key word per caption card**: `cap_keys` lights every match.

## Caveats, check on the preview

- **No native check of any Vietnamese caption.** The 34-countries tense matters most.
- **The two natural-sound inserts were not heard.** Both are loudnormed to the voice and then
  attenuated by `db`. The mouth harp is a quiet source (-31 to -40 dB RMS), so room tone may
  come up with it. If it sounds wrong, cut insert 2 and the reel still reads.
- **The `cut: 9` and `cut: 19` SFX indices** assume the dark pass drops nothing (every
  low-luma shot has an `alt`). Check the DROPLOG in `build.log` and `sfx_log.json`.
- **Shot 12** (IMG_8008 @7.0) has only 1.7 s of clip. If the VO makes it longer, SLIDE moves
  the in-point into 33-luma frames. Check that frame.
- **"Funerals"** is my inference from his "bring the dead to heaven". If Tal wants zero
  inference, change the hook to "plays an instrument for the dead".
- **Generic shots** (DJI_0024, DJI_0983, IMG_8119) are northern Vietnam but not proven to be
  his village.
- **Children:** none in any chosen frame. Excluded on purpose: IMG_8012 (a girl, close),
  IMG_8036 (a child behind a toy truck), IMG_8057 (a boy on the road).
- **Rules:** nothing political, nothing about Israel, no money claims, no AI shots. Travel only.

- coordinator: removed too-short shots [('he said this', 0.51)] (final voice timing differed from the dry run); previous shot spans those words.
