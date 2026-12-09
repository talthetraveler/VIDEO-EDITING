# vo-cuba-donations: NOTES

**Reference:** `DfP9yI7tWGi` (charity VO). Measured: 54.1 s, 3.29 words/s, 10 shots, median 5.5 s (long takes where the moment plays
out), white bold caps title on the opener only (top third), small white sentence-case captions at about 0.75 H, ends on the
presenter to camera.

**What was copied:** title on the opener only ("MEDICINE THEY CAN'T GET", white caps, `hook_y` 330), long takes (dry run: 13 shots,
median 3.24 s, longest 4.9 s), small white sentence-case captions (`cap_y` 1440, 42 px, 4 words), the "this is what X does" opening
and a closing ask ("Next time you travel, bring something with you").

**Added on the coordinator's note:** two live-sound moments under a VO pause, chained: her "We don't have this here." then "Of course
I'm happy. I have my medicine." (vo_build4 `inserts`, the second `chain`ed to the first). The shot before them uses `"in": "RUNIN:0"`
so the take runs straight into her line with no jump.

**Deviation:** the reference ends on the presenter talking to camera. Tal's to-camera takes from that day have him saying other
words, which would put his moving lips under the VO, so the reel ends on the grandmother's smile ("how beautiful").

**Voice:** TAKE E, gap 9.0. **Script:** the coordinator's text, word for word.

## Facts (interaction-cuba-giving, -2, -3 captions.json; transcripts/Cuba.md)
- Power off randomly, day and night: IMG_8430 "the government just turns off the light and the power randomly throughout the day or
  throughout the night" (the script leaves out "the government").
- Bag of donations from the US: Cuba.md summary (bought in Miami with fundraiser money), C0339 "a bag full of donations".
- Type one diabetic, nothing to take for the pain: C0338 "And I'm diabetic, type one", C0337 "to have a pain in your stomach and have nothing to take".
- Sixty tablets, batteries for her glucose meter: C0337 "Here are 60 tablets"; the batteries from the interaction-cuba-giving brief.
- Mountains, a farm family visited earlier: C0339 "give it to this guy that I visited earlier. And then I'm going to the other guy in
  the mountains". He names two stops; the reel shows the farm one.
- Batteries, shirts, backpack for the hospital: C0339 52-105 s.
- Ten at night, no power, lights door to door: IMG_8430 "it's like 10 p.m. No one has power ... donations of lights ... give them out
  to people in need"; IMG_8431 (Javi gets a solar light). The daylight doorway clips (IMG_8308, IMG_7829) are left out.
- "a lot of people can't get basic medicine": a summary of her "We don't have this here", not a statistic.
- Translations come from the earlier interaction specs' "orig" fields (Spanish). Her two live lines are captioned in English as in
  interaction-cuba-giving; not re-verified here.

## Coordinator decision (2026-11-17)
- Ending on the grandmother's smile confirmed.

## v2 after my look at preview v1 (12-frame sheet)
- "Here, the power gets turned off" was an unreadable blue blur (C0065 @1). Now C0063 @8.5: a man holding up a light on a dark street.
- "And at ten at night": IMG_8430 (his face in the dark) measured luma 27, and the builder swapped it for IMG_8431, the same doorway
  as the next shot, so the doorway played twice. Now C0065 @5.5: a flashlight in a dark home.
- "a lot of people can't get basic medicine": the woman's face was cut off at the top (C0337 @14.2); now C0337 @18.6, her full face with the medicine box.

## Measured on the build (vo_build4 metrics.json)

- duration 40.93 s, voice 3.58 words/s (live holds excluded)
- shots 13, median 3.24 s, longest 4.9 s, 19.1 cuts/min, first cut 1.84 s
- dark pass: nothing dropped

## Every clip used (spec order; `at` = the spoken phrase the shot starts on)

| # | at | clip | in (s) | framing | why |
|---|---|---|---|---|---|
| 0 | (opener) | `A:/COPY 12/cuba/sony clips/C0337.MP4` | 26.3 | x 0.55 y 0.5 zoom 1.0 | opener under the title: the medicine handed to her |
| 1 | Here, the power gets turned off | `A:/COPY 12/cuba/sony clips/C0063.MP4` | 8.5 | x 0.28 y 0.5 zoom 1.0 | blackout at night: a man holding up a light on a dark street |
| 2 | and a lot of people | `A:/COPY 12/cuba/sony clips/C0337.MP4` | 18.6 | x 0.5 y 0.5 zoom 1.0 | the woman holding up the medicine box (picture only) |
| 3 | So I brought a bag | `A:/COPY 12/cuba/sony clips/C0339.MP4` | 9.3 | x 0.45 y 0.5 zoom 1.0 | Tal in the field: 'now we got a bag full of donations' (his own words, picture only) |
| 4 | First, a woman | `A:/COPY 12/cuba/sony clips/C0338.MP4` | 5.6 | x 0.55 y 0.5 zoom 1.0 | she tells him she's type one diabetic |
| 5 | I gave her sixty tablets | `A:/COPY 12/cuba/sony clips/C0337.MP4` | RUNIN:0 | x 0.55 y 0.5 zoom 1.0 | his hand passing her the tablets: one continuous take that runs straight into her live line |
| 6 | LIVE insert 0 | `A:/COPY 12/cuba/sony clips/C0337.MP4` | 31.6 | x 0.55 y 0.5 zoom 1.0 | live: 'We don't have this here.' |
| 7 | LIVE insert 1 | `A:/COPY 12/cuba/sony clips/C0338.MP4` | 11.3 | x 0.55 y 0.5 zoom 1.0 | live: 'Of course I'm happy. I have my medicine.' |
| 8 | Then I went up into the mountains | `A:/COPY 12/cuba/sony clips/C0339.MP4` | 33.5 | x 0.5 y 0.5 zoom 1.0 | walking up to the farmhouse under the mountain |
| 9 | with batteries | `A:/COPY 12/cuba/sony clips/C0339.MP4` | 52.6 | x 0.5 y 0.5 zoom 1.0 | the batteries and shirts coming out of the bag (one take) |
| 10 | And at ten at night | `A:/COPY 12/cuba/sony clips/C0065.MP4` | 5.5 | x 0.3 y 0.5 zoom 1.0 | a flashlight in a dark home during the blackout |
| 11 | I went door to door | `A:/COPY 12/cuba/iphone clips/IMG_8431.MP4` | 13.5 | x 0.5 y 0.5 zoom 1.0 | giving Javi a solar light in his doorway, lit by a phone |
| 12 | Next time you travel | `A:/COPY 12/cuba/sony clips/C0339.MP4` | 104.0 | x 0.45 y 0.5 zoom 1.0 | the grandmother with the shirts and the backpack, to her smile ('how beautiful'): the warmest second, held to the end |

## Live-sound inserts

- 0: `A:/COPY 12/cuba/sony clips/C0337.MP4` in 31.6 s, 3.45 s, after "her glucose meter". SYNC: she looks at the box, 'We don't have this here.' (Spanish: 'Eso no lo hay aqui.') Original: "Eso no lo hay aqui.". Captions: We don't have this here.
- 1: `A:/COPY 12/cuba/sony clips/C0338.MP4` in 11.3 s, 2.6 s, chained. SYNC: 'Of course I'm happy. I have my medicine.' (Claro que estoy feliz. Estoy con medicamentos.) Original: "Claro que estoy feliz. Estoy con medicamentos.". Captions: Of course I'm happy. / I have my medicine.
