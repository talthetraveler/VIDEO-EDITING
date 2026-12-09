# vo-this-is-tal-strangers (batch 1117d)

Reference: `Df0hhgTH1my` (Gregory J Williams, "This is Gregory and nothing makes him happier than..."), section M of
`skills/tal-video-editor/formats/ig-refs-2026-11-17.md`. Tal's note: *"this with an AI voice: this is Tal and nothing makes him
happier than meeting strangers and traveling around the world"*.

Different from the older `system/projects/vo-this-is-tal` (Miami at 17, Albania Porsche, Ecuador blowgun, grandpa, cheetah,
Victoria Falls): none of those moments or clips are used here. This one is the Gregory structure: subject + name label, then
the strangers and their reactions held long, live lines from them, a warm joke to close.

Tool: `vo_build4.py`, TAKE E voice, third person about Tal. Small white sentence-case captions at y 1440 (ref ~0.75 H).
Name label: `gfx/mk_label.py` -> `gfx/label_tal.png` (white caps TAL + red arrow onto his head), shown from "This is Tal" to
"meeting strangers" via the new opt-in `png` pop (see vo-every-country-under-100/NOTES.md).

## Script (TAKE E, 109 words; 4 live inserts)
This is Tal, and nothing makes him happier than meeting strangers and traveling around the world. In Greece, he put his thumb out
on a beach road, and a van full of Italian grandparents stopped. Nobody spoke the same language, so they did this. [live: ciao
bello, Bella Ciao, 7.2 s] In China, a shop worker he'd met minutes earlier came back with bags of drinks for him. He asked her
why. [live: "Why did you buy all this for us?" "I just wanted to share with you"] At a train station, he asked a police officer to
say hi to his friends in America. [live: "Good journey to you." "I love you." "I love you too."] And in Pakistan, the man who picked
him up found out he was twenty, and made a decision. [live: "You Pakistan papa?" "Me. Pakistan father."] Which is how Tal got a
dad in Pakistan.

Pacing vs ref: ref 66.7 s, 2.6 w/s, reactions held 5-6 s; ours ~52.8 s, 3.72 w/s on the VO, live holds 7.2 / 3.5 / 6.7 / 4.9 s.

## Facts and sources
- Greece: `system/projects/interaction-greece-italian-grandparents` (Rhodes, 2025-09-22): thumb out on the beach road, a van of
  Italian grandparents, and his recap (DJI_20250922130157_0005_D): "Just hitchhiked with a bunch of grandparents from Italy ...
  We didn't speak a single of the same language ... They were singing Bella Ciao with me."
- China shop worker: `interaction-china-decathlon` (2025-07-28): she turns up at his table with drinks she bought; 0089: "a random
  girl that I just met at Decathlon ... just bought for me and my friend tea and coffee". "Minutes earlier" is from that spec's
  why_this_one ("a shop worker he met minutes earlier").
- Police officer: `interaction-china-police` (train station, 2025-07-27): "What do you want to say to my friends in the USA?"
- Pakistan: `interaction-pak-father` (2025-08-06): "We are 20 years old ... You Pakistan papa? Me. Pakistan father."

## Shots
0 Greece van `RHODES GREECE/GOPRO VLOG/DJI_20250922125235_0003_D.MP4` 49.4 x 0.6: Tal grinning, TAL label (laughing, not mid-sentence)
1 `indonesia/phone clips/IMG_5438.MP4` 4.6: a woman by her Eid feast calling him in
2 `Laos/IPHONE CLIPS/IMG_6061.MOV` 0.2: Tal at a viewpoint over the river, Laos
3-5 Greece 0003: 6.6 thumb out from behind; 11.2 the road by the tower; RUNIN into the van singing (insert 54.3-61.5)
7-9 China `gopro vlog/DJI_20250728134232_0088_D.MP4` 8.0, RUNIN, insert 17.45-20.95
10-12 China `gopro vlog/DJI_20250727220111_0064_D.MP4` 11.6 (officer waving), RUNIN, insert 15.36-22.06
13-15 Pakistan `a pakistan/gopro 1 vlog/DJI_20250806175315_0475_D.MP4` 9.2 (Tal laughing with the driver), RUNIN, insert 23.3-28.2
16 Pakistan 0475 28.4: END, the two of them smiling

## Caveats
- Police insert caption times are from Groq large (`work/interaction-china-police/*.groq.json`); the older aligned words
  (al.json) put "I love you" about 2 s earlier. Check the captions land on the words in the preview audio.
- "Ni hao ma" is before the insert window; nothing in Chinese is captioned. The officer's English lines are heard as English.
- The Greece "ciao bello" lines overlap two voices (Tal and a grandparent); captions show the words, not who.
- Tal's face under the VO: shot 0 (laughing), shot 3 (from behind), shot 13 (laughing, listening), shot 16 (end, smiling). The
  RUNIN shots show strangers talking before their sync line, which is their own scene running into its sound.
- The final shot 0475 28.4-31.7 may show someone saying "Acha, acha / thank you" without sound under the last VO line: look at it.
- Mongolia birthday (too dark) and the Maasai three lions (the man is not in frame) were considered and dropped.
- coordinator (Tal 2026-11-17: 'the voice not to sound like AI, so maybe be fast'): speed 1.12 -> 1.16, gap_max/gap_in 9.0 -> 0.6.
