# Imam Abubakar Abdullahi: "I did not allow them to harm my guests". V2 script

Format: AI-voice story in the corrected DeployTLV look (`LOOK = "deploy"`; AGENT-BRIEF-2026-11-23.md,
ai-story-reel.md 0c + RE-STUDIED box). Built 2026-11-23: index.html only, NOT rendered.
Length **59.14 s** (voice 57.44 s + 1.7 s logo card). 17 shots, shortest 1.10 s. His own bites: 26.2 s (46%).
SFX: pop, impact, stamp (name tag), click (end card) only. Hard cuts, no whip. Music: `sfx/music_lo.wav`, a flat bed.

## What changed from v1, and why
| v1 | v2 |
|---|---|
| AI paper-collage images (9 `g_*.jpg`) | none. Real frames, real village footage, a real CNN page |
| A-roll in a `tall50` window under a dark band | every bite full-bleed: 608x1080 9:16 crop cut in prep, x = 50 |
| whips on most cuts | hard cuts only |
| 52 SFX | 4 |
| narrator over about half | narrator 31 s, his voice 26 s |
| 73.5 s, struck-through moral end card | 59.1 s, callback over the first picture, 1.7 s typed logo card |
| no outlet on screen | every fact carries its outlet (CNN headline photo, highlighted, or a credit) |

## Sources of picture and sound
- **E** = "Chatting with a Hero - Imam Abdulahi", U.S. Embassy Nigeria, YouTube aHvr8BFHVA4. Its end slate says
  "COPYRIGHT (c) THE UNITED STATES EMBASSY, ABUJA, NIGERIA", so it is NOT simply public domain (v1 assumed it likely was).
  **The English voice is the Embassy's as published. Whether it is his own voice or an interpreter's is not established**
  (v1 could not tell; a 4 fps strip around 395-407 s was inconclusive). Treat "his own voice" as unverified.
- **T** = Trust TV, 24 Oct 2022, YouTube 5RAeOP3cV-w. Used for three silent village/landscape shots only. Not cleared;
  a faint centred TRUST TV watermark shows.
  **Do not use T 146-183 s as the imam:** Trust TV labels that speaker "ABUBAKAR ABDULLAHI", but the same man is first
  labelled "ABDULLAHI UMAR, Deputy Imam Of The Village", and he is visibly much younger than the imam in E. His line
  "if they wanted to kill them they should kill me first" is therefore NOT attributed to the imam here.
- **CNN** = "Muslim cleric who hid Christians during attacks honored in the US", Bukola Adebayo, 18 Jul 2019,
  cnn.com/2019/07/18/africa/nigeria-cleric-honored-intl. Screenshot taken 2026-11-23 (headless Chrome, 540 px wide at 2x),
  the ad above the nav bar cropped off, yellow highlighter added by us: `cnn_262.jpg` (lede: "hid 262 Christians in his home
  and mosque"), `cnn_award.jpg` (headline: "honored in the US"). Nothing else on the page altered.
- Rejected: State Dept ceremony e8UWlGTuZnM (the man on stage beside Pompeo is not the imam; also no politicians on screen),
  BBC reupload UWEo16sqRiM (faces blurred, burned subtitles), the Trust TV "imam" (above).

## Script
| seg | who | line | source | picture |
|---|---|---|---|---|
| b0 | IMAM (cold open, name tag) | "It was a tense moment. But I did not give up, or allow them to harm my guests." | E 253.55-259.30 | his bite |
| n1 | narrator | That's Imam Abubakar Abdullahi. His guests that day? 262 people, most of them Christian. | | E frame, E frame, CNN lede highlighted |
| n2 | narrator | June 2018, Plateau State, Nigeria. Gunmen attacked the villages around his, and people ran for their lives. | | T hills, T village x2 |
| b1 | IMAM | "I beckoned everyone fleeing, both Muslims and Christians, to come in there for protection." | E 216.55-222.75 | his bite |
| n3 | narrator | He hid them in his mosque and in his own home. When the gunmen came asking for them, he refused to give them up. | | E clip 240.5 (him talking), E frame |
| b2 | IMAM | "I prostrated in front of the armed men, pleading for the lives of those being sheltered. I even began to cry, wailing and rolling on the ground, asking them to leave. And after a while, they left." | E 306.68-318.05 | his bite, 11.7 s hold |
| n5 | narrator | In 2019, America gave him its International Religious Freedom Award. He died in January 2026. | | E "Chatting with a HERO" title card, CNN headline highlighted, E frame |
| b5 | IMAM | "God wants us to live together in peace." | E 766.95-769.85 | his bite |
| n6 | narrator (callback) | He called them his guests. All 262 of them survived. | | **the first picture again** (b_b0_0 @0.04) |
| end | | gold card, THE SOCIAL ACCORDS typed, 1.7 s | | |

Narration pauses over 0.3 s were shortened to 0.2 s and end silences cut to 0.12 s (originals kept as `vo/orig_n*.wav`).
If `vo/n*.wav` are deleted, voice.py makes fresh takes WITH the pauses (about 3 s longer, over 60 s).

## Fact ledger (each fact -> where it shows on screen)
- **Name, imam, central Nigeria:** CNN 2019 ("Imam Abubakar Abdullahi"); Embassy lower third "Abdullahi Abubakar, Imam,
  Nyar village mosque". On screen: name tag; credits "U.S. EMBASSY NIGERIA".
- **262 people, most of them Christian:** CNN lede "hid 262 Christians in his home and mosque"; Wikipedia "262 non-Muslims,
  predominantly Christian". His own bite says Muslims came in too, hence "most". On screen: CNN lede highlighted, credit
  "SOURCE: CNN, 18 JULY 2019".
- **June 2018 (23 June), Plateau State, gunmen attacked villages, people fled:** CNN ("on June 23, 2018", Plateau State);
  Wikipedia (Yelwan Gindi Akwati, Swei, Nghar attacked); his own account E 181-214. On screen: credit
  "23 JUNE 2018: CNN · PLATEAU STATE, TRUST TV, 2022". The Trust TV pictures are 2022, not the attack; the credit says 2022.
- **Hid them in his mosque and his home:** CNN lede; his own words E 228-236. On screen: credit "SOURCE: CNN, 18 JULY 2019".
- **Gunmen asked for them, he refused to give them up:** CNN, quoting Amb. Sam Brownback ("refused to give them up when
  their attackers asked about their whereabouts"). On screen: credit "SOURCE: CNN, QUOTING AMB. SAM BROWNBACK".
- **Prostrated, cried, they left:** his own words, E 306.7-317.7. Credit "U.S. EMBASSY NIGERIA".
- **2019 International Religious Freedom Award, from the US:** CNN headline and paragraph 2; Wikipedia (July 2019). On screen:
  CNN headline highlighted "honored in the US", credit "SOURCE: CNN, 18 JULY 2019".
- **Died January 2026:** ThePointNG, "Plateau Imam who sheltered Christians during attack dies", published 16 Jan 2026
  (fetched 2026-11-23); Wikipedia gives 15 Jan 2026. No age stated: ThePointNG gives none, and Wikipedia's 90 vs CNN's
  "83" in July 2019 leave 89 or 90. On screen: "DIED JANUARY 2026 · SOURCE: THEPOINTNG, 16 JAN 2026".
- **All 262 survived:** Wikipedia ("saving the lives of 262"); CNN headline/lede. Not claimed: that all are alive today.
  On screen: "262 SAVED · SOURCE: CNN, 2019 · WIKIPEDIA".
- **Left out on purpose:** who the attackers were (CNN names their faith and ethnicity; nothing negative about any people or
  faith), the ~80 dead, the churches burned afterwards, the 2022 national honour, the women/men split (v1's BBC Pidgin source
  was not re-checked).

## Photo and footage credits
- imam_smile / imam_852 / imam_think / imam_listen.jpg: frames from E (U.S. Embassy Nigeria).
- v_imam_c, v_hero, b_*: E. v_hills, v_walk, v_vil: T (Trust TV 2022).
- cnn_262.jpg, cnn_award.jpg: CNN page screenshot (CNN's own photo on it is an E frame).
- jos_hills.jpg, vom.jpg (Commons, CC BY-SA) are in photos/ from new.sh but NOT used.
