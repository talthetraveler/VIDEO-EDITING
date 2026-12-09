# Save a Child's Heart: "Born in Gaza. A Jewish doctor saved his life." (V1, NOT RENDERED)

REAL-IMAGE STORY (format B), `LOOK = "deploy"`, George (`JBFqnCBsd6RMkjVDRZzb`, speed 1.1) plus three real voices.
Series: HUMANITY WITHOUT BORDERS. Built with `engine.py`: **70.07 s** (voice ends 69.67; the gold SA outro joins after render),
26 shots, 77 captions, jscheck passes. **No AI shots.** Real voices 31.3 s of 70 (45%).

Story: one named child, Adam Abu Galion (5 months, Gaza, Down syndrome, AV canal), filmed by ISRAEL21c in 2020.
Hook on the paradox (Tal's carousel line) -> fall (the diagnosis, his mother) -> the crossing and the free clinic -> the turn
(open-heart surgery, a Gaza doctor calls the Israelis brothers) -> Covid, second surgery, his mother's thank-you ->
proof (founder, 8,500+ children, half Palestinian, Amir the 3,000th) -> ending on Dr. Sasson: "a child is a child is a child".

## Sources of sound and picture
- **S** = ISRAEL21c, "Save a Child's Heart", uploaded 24 Dec 2020, YouTube `zx-jUUYFkf4`, 1920x1080 (Producer/Director Haim
  Silberstein, story Nicky Blackburn, camera Ari Amit). Saved at `A:/CLAUDE WORK/sach/`. Third-party footage, **not cleared**.
  It has burned-in English subtitles (y 905-1075) and name boxes (y 810-900, x 45-620): every crop is 506x900 from y 0, x chosen
  to keep both out (checked on a crop sheet, `A:/CLAUDE WORK/sach/ccsheet.jpg`).
- Photos from `carousels/gaza-hearts/` (SACH courtesy photos via ISRAEL21c; SACH's own site) and two of Dr. Ami Cohen from
  saveachildsheart.org/about-us/ami-cohen. None are free-licensed.
- Rejected: i24NEWS 2022 studio interview about Amir (`to3ZlEJPl1M`, a PR spokesperson, no Amir footage); UN "Mending Hearts" /
  "One Heart, One Life" (`HmCn5CgBE-A`, `FeGhITQj6lQ`: a West Bank baby, not Gaza); AIJAC `thTmATmBbd4` (negative framing).

## Script
| seg | who | line | source time | picture |
|---|---|---|---|---|
| h1 | narrator | Born in Gaza. | | Adam asleep (S 151.6) |
| h2 | narrator | A Jewish doctor saved his life. | | Dr. Sasson's face (S 322.4) |
| n1 | narrator | This is Adam, five months old. He has Down syndrome, and two holes in his heart. | | Adam asleep; Adam on the ward, echo probe (S 132) |
| b1 | ADAM'S MOTHER, Fatma Abu Galion (English, tag) | "I was shocked. It was hard, very hard for me to have a baby with this disease." | S 140.75-146.95 | her bite |
| n2 | narrator | Every week, kids like him cross into Israel, to a free heart clinic run by Save a Child's Heart. | | Erez crossing, a mother with a baby (S 23); `geo:GAZA` map, GAZA + HOLON, on "Israel"; families entering Wolfson (S 44.5) |
| n3 | narrator | The charity pays for everything. Dr. Lior Sasson's team had to stop Adam's heart, and let a machine pump his blood. | | grandfather with papers (S 147.2); Sasson still + tag; operating room (S 299.8); heart-lung tubing (S 342.2) |
| b3 | DR. BASSHIR ABU JARAD, Gaza (ARABIC, English captions = ISRAEL21c's translation) | "Me and my colleague doctors here are brothers, working as a team." | S 406.08-412.85 | his face still (S 396.4) + tag, then the source's own picture |
| n4 | narrator | Then Covid closed the borders. Months later, Adam came back for a second surgery. | | Erez turnstiles (S 10.5); Adam in the crib (S 282); his hand holding a finger (S 284.2) |
| b4 | ADAM'S MOTHER (her own phone video, English) | "Adam is okay. His heart is beating better. I'd like to thank every single person." | S 434.72-442.14 | her selfie video |
| n5 | narrator | Founded by Dr. Ami Cohen in 1995, the charity has treated more than eight thousand five hundred children from seventy-five countries. About half are Palestinian. | | Ami Cohen x2 (SACH); clinic children + `num:8,500+`; Amir (credit names him the 3,000th) |
| b2 | DR. LIOR SASSON (English, tag) — the ending, music should be silent | "We are treating patients from Gaza since Save a Child's Heart was incepted. For us, it's very normal to treat a child, because we consider a child is a child is a child." | S 310.10-320.98 | Sasson with a young patient (SACH photo), then the source in sync: his face, the OR, the team |
| end | | 0.4 s | | the FIRST picture again (Adam asleep) |

Cuts: bite boundaries measured on 50 ms RMS (speech above 70 dB, music bed 57-62); none mid-word. b4 stops at "person." (442.10 is
a clean gap): she goes on "who shared in... [false start, 2 s pause] ...and getting Adam to ordinary life", which has no clean join.
Every bite's picture runs past its sound so the gap after it is not empty (b1 only 0.1 s: the source cuts to the grandfather at 147.08).

**b3 caption timing:** Groq turbo heard the Arabic as nonsense, so `words.json` b3 is replaced by `fix_b3_words.py`
(large-v3 timings, one entry per English caption word). **Any engine run that re-makes words.json undoes it** (it happens whenever
story.py or vo/*.wav is newer than voice.wav): run `python fix_b3_words.py`, then engine again. Words of b1/b2/b4 were heard
correctly apart from "Sassen" / "singer soon" / "seven child's heart" (caption text comes from TEXT, timing only from words).

## Fact ledger
| fact | source |
|---|---|
| Adam, 5 months old, boy from Gaza, Down syndrome + a heart defect he was born with | ISRAEL21c video 2:01-2:12 (spoken + its name box "Adam Abu Galion, 5 months old") |
| "two holes in his heart" (AV canal, valves misplaced) | Dr. Sasson in the same video, 4:44-5:03: "on top of that, there are two holes inside of the heart" |
| Mother's name Fatma Abu Galion | ISRAEL21c name box at 2:24 (not "Fatma" in any article; spelling as the video gives it) |
| Weekly free clinic for children from Gaza and the West Bank, 20-30 kids every Tuesday, at Wolfson | ISRAEL21c video 0:45-1:00 (Tamar Shapira, SACH deputy director); i24NEWS 27 Nov 2022 (`to3ZlEJPl1M`, same words) |
| The charity pays for everything (for patients from Gaza and the West Bank) | Dr. Abu Jarad, ISRAEL21c 6:34-6:45: "SACH are responsible for complete financial coverage for all patients coming from Gaza ... and the West Bank"; ISRAEL21c 0:18 "free heart operations" |
| Stop his heart, blood through a machine | ISRAEL21c card at 5:36: "To operate on Adam, doctors must stop his heart and transfer his blood through a machine" |
| Dr. Lior Sasson's team operated | ISRAEL21c 4:39-4:57: Sasson (name box "Head of Pediatric Cardiac Surgery, Wolfson Medical Center, Save a Child's Heart"): "We're operating today on a child 5 months of age with Down syndrome", under "Adam's surgery day" |
| Sasson is Jewish ("A Jewish doctor") | **confirmed by Tal 2026-11-23** (carousels/gaza-hearts/SOURCES.md); not stated in any cited article |
| Dr. Basshir Abu Jarad, pediatric cardiologist, Gaza, SACH partner | ISRAEL21c name box 6:37 |
| Covid closed the borders; months later, permission for a second life-saving surgery | ISRAEL21c card at 7:03 |
| Founded by Dr. Amram "Ami" Cohen in 1995; he died climbing Kilimanjaro, August 2001 | saveachildsheart.org/about-us/ami-cohen ("came into being in 1995"; "died ... climbing Mount Kilimanjaro in August of 2001"); Wikipedia "Save a Child's Heart" |
| More than 8,500 children from 75 countries | Ynet (ynetnews.com/health_science/article/bjecqahbgx, photos dated 28 Jul 2026) and Jewish News 4 Aug 2026; SACH's own impact page now says 9,000+ / 75 (used the cautious number) |
| About half are Palestinian | ISRAEL21c end card 2020 ("Half of them are Palestinian children from Gaza and the Palestinian Authority"); i24NEWS 2022 (Shapira: "about 50%"); JNS Dec 2021 per SOURCES.md |
| Amir, 5, from Jabalia, Gaza, the 3,000th Palestinian child, Nov 2022 (credit line only) | ISRAEL21c 30 Nov 2022; Jewish News 25 Nov 2022; i24NEWS 27 Nov 2022 |

## Unverified / honest notes
- **"Jewish"** for Dr. Sasson rests on Tal's confirmation only.
- **The mother speaks English** in b1 and b4 by Whisper's language detection (large-v3 returned "English" for both clips); I could
  not listen. If it is an interpreter's voice, the tag should change.
- **b3's English is ISRAEL21c's translation** of Abu Jarad's Arabic, not mine; large-v3's own Arabic transcript is partly garbled.
- The two Ami Cohen photos are identified only by SACH's file names/alt text ("ami-cohen-with-mother-and-babies",
  "Dr. Ami Cohen with smiling children"). The credit says "(DIED 2001)".
- "Second surgery" is the ISRAEL21c card; that the selfie video was made after it is implied by the edit, so the credit does not claim it.
- Hook says "saved his life": ISRAEL21c and SACH call the operations life-saving; there is no explicit prognosis for Adam.

## Rights
- ISRAEL21c footage (about 45 s of the film, all four bites and 12 clips): third-party, not cleared; their "21" bug (x 1820+) is outside
  every crop (max x 1443). Credited on screen as ISRAEL21C, 2020.
- Amir and Sasson photos: "Photo courtesy of SACH" via ISRAEL21c / SACH's own site. Ami Cohen photos: SACH's site. None free-licensed.
- Map: Natural Earth (public domain).
