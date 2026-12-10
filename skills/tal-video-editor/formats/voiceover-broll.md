# FORMAT — VOICEOVER + B-ROLL (his voice drives, the picture illustrates)

## TOP LESSONS (read before building; from LESSONS.md, 2026-12-09)

Also read `../LESSONS-CORE.md`. Line numbers are LESSONS.md's. Add one line here whenever a correction changes this format.

1. Gather B-roll from the words actually spoken, not from a pasted script. — L5186
2. Say it, see it: each named thing (money, a plan, a camera) is on screen; copy a reference's device, never its shot type. — L5120-5122
3. Every B-roll shot illustrates the word under it; a place gets a map or real footage. — L4722-4723
4. A line about going somewhere shows the arrival and life there, not the speaker's photo. — L4983-4986
5. A photo of the speaker while he speaks goes in SMALL (`inset`), never full screen. — L4725
6. A country named gets its flag; a key name gets the big gold word. — L5363
7. "I moved to Israel because..." pattern: the hook is the decision, then credentials with a flag on each country; his own live lines beat VO lines. — L4598-4599
8. Never add a country he did not say. — L4600
9. Check every bite's out-point against the next speaker's first word. — L5364
10. A picture appears once; a bite cut lands in silence. — L4817-4825
11. In a cut-out or host style, background pictures say the story's point, never the institution's building; kindness pictures pop in FRONT. — L5206-5209
12. No mid-sentence zoom jumps: one framing per scene, a 12 ms fade on every voice join. — L5210-5211
13. SFX 5-9 dB under the voice. — L5230
14. Never a top text AND a bottom caption on one frame ("No need text in top and bottom", Dr Jonna V6 note). — LESSONS 2026-12-10 Iman
15. An AI stand-in for someone who "can't show his face": whole head blurred + NAME WITHHELD + "AI ILLUSTRATION" label. — LESSONS 2026-12-10 Iman
16. Gaps get real online footage (YouTube allowed, Tal's link list first), seconds only, every URL logged, no violence. — LESSONS 2026-12-10 Iman



## PRODUCTION WORKFLOW (2026-12-09)

Script method (when there is a script) and the plan table: `../SCRIPT-TO-SCREEN.md`. INDEX.md = `system/projects/<slug>/index/INDEX.md` from `tools/footage-index.py`: per clip `shot_kind`, capture time, language, `speakers` (with `--diarize`), moments tagged `[question] [reveal] [emotion] [stat] [place] [date] [hook] [laugh] [audio]`, `flags`.

- **Inputs:** one take of him (or someone) to camera, selfie or studio - that sync sound IS the voiceover - plus his B-roll
  archive and any receipts (posts, headlines) he supplies.
- **Footage selection:** the INDEX.md clip with `shot_kind` "talking, mostly continuous speech" is the A-roll. Tag every
  phrase PIVOT / NOUN / LIST / ABSTRACT / QUOTE / SUBJECT from its words (recipe 1); search B-roll by the noun
  (`npm run search`, `toolbox/find-broll`); `[place]` / `[stat]` moments owe a flag or a number graphic (recipe 3).
- **Script / VO:** his own take only; the voice never stops (recipe 7). **TAL VOICE only to patch a missing bridge line, with
  consent and his yes; it never replaces the take.** A QUOTE is the other side's own clip, uncut (recipe 5).
- **Inserts:** jump-cut zooms 1.0x / 1.15x on PIVOT (recipe 2); `push.audio` for B-roll over the take; the 16:9 band over blur
  + `push.nocap` until the receipt card over blurred A-roll is built (recipe "Pipeline"); a flag per country, a graphic per
  number.
- **Captions:** `"captionStyle": "nas"`, `"captionKeys": []`, `"capY": 0.61` (his films); no gold key word, one CAPS word at
  most (recipe 8).
- **Music / SFX:** a cleared bed ~18 dB under the voice, ducked 9-14 dB under quote clips, faded over the last 4 s; a low boom
  on each section turn, no whooshes; -14 LUFS, -1 dBTP (recipe 9).
- **Pace:** ~40-42 cuts/min, median shot ~1 s, 193-199 wpm, A-roll ~30 % (Montana `Ddg_B1-gXCf` 42/min; his films ~40 and ~28).
- **QA extras:** qa-gate; `min-shot.mjs` fails ~1 s shots by design here (AUDIT finding 7): read it, don't obey it; captions
  OFF on every quote clip; every NOUN has its literal picture.
- **Done =** hook in ~1 s on the strongest picture, ends on his face with the thesis line, then (SA) the brand line + 1 s outro.
- **KEY DIFFERENCES:** vs `nas-explainer` - one continuous take, faster (40 vs 19-34 cuts/min), no title words or flags-as-
  design, receipts carry the proof. vs `talking-head` - talking-head holds the take with few cutaways. vs `ai-explainer` -
  his own voice and archive, never an AI narrator.

## CURRENT RECIPE (2026-12-05) — Talking to camera + B-roll. Read this first; the evidence is below it.

**Input:** him (or someone) talking to camera in one take, selfie or studio; that sync sound IS the voiceover
(ROUTING.md section 0). Reference: `Ddg_B1-gXCf` (@montanatucker, measured 2026-12-05, box below) + his own two films
(sections 1-7). A held take with few cutaways is `talking-head.md`; a script + his own B-roll explainer is `nas-explainer.md`.

1. **Tag every phrase** PIVOT / NOUN / LIST / ABSTRACT / QUOTE / SUBJECT (section 1) in `SCENE-PLAN.md`. The job decides
   the shot; the picture changes when the thing named changes, never by mood or on a timer.
2. **PIVOT = his face**: jump cuts alternating ~1.0x / 1.15x every 1-2 s (A-roll ~30 %, median visit ~1.4 s).
3. **NOUN = literal B-roll** of exactly that thing, from his own archive first; **LIST** = one clip per item (~1 s);
   inside an abstract clause a new clip every 1-2 words. **A country named = its flag; a number = its own graphic**
   (Tal's notes on Birhan / NVIDIA / Flight 1073, 2026-12-05).
4. **ABSTRACT or "they said" = a receipt**: the real tweet / post / headline as a card (~90-95 % width) over his blurred
   A-roll, an article punched in by steps to a highlighted quote. Never a white caption over a white card (`nocap`).
5. **QUOTE = the other side's own clip with its own audio**, uncut, his captions OFF, the bed ducked 9-14 dB.
6. **Hook in ~1 s on the strongest picture** ("Imagine doing **this**" with the receipt landing on "this"); the most
   surprising picture of the story goes in the hook (LESSONS 2026-12-05).
7. **Pace:** ~40-42 cuts/min, median shot ~1 s, 193-199 wpm, the voice never stops (every pause and breath cut).
8. **Captions:** white, sentence case with punctuation, soft shadow, no outline or box, 1-3 words, one line, hard swap.
   His own films: `"captionStyle": "nas"`, `"captionKeys": []`, `"capY": 0.61` (section 5); the Montana reference sits
   bigger (~95 px) and higher (y 0.57). No gold key word; emphasis = one CAPS word at most.
9. **Sound:** a bed ~18 dB under the voice, ducked under quote clips, faded over the last 4 s; a low boom on each section
   turn, no whooshes; DPDFNet cleanup; -14 LUFS, -1 dBTP.
10. **End on his face with the thesis line.** On a Social Accords post: the brand line ("...the headlines will not show
    you"), then the 1 s gold SA outro. Keep her gore register out: structure only (claim -> receipt -> their words ->
    answer -> identity -> thesis). Third-party clips only when Tal supplies them.

> **2026-12-10: "Tal x Dr Jonna V6" (TAL'S OWN edit, private) = THE LEVEL for this format.** Tal: *"This is the level of
> editing we should be doing."* Outranks Human Right (below) on structure. Measured (`assets/references/tal-x-dr-jonna-v6/STUDY.md`):
> 79.5 s, **33.2 cuts/min, median shot 1.50 s, face on screen <= 32 %**, 169 wpm, continuous bed. The speaker is a CUT-OUT
> in front of the picture the words name (photos, her own flag on "I'm Ethiopian"), or a print sits behind her head;
> photos are **tilted white-border prints** sliding onto a blurred backdrop; captions in **two tiers** (small white
> sentence case, then the key words in **big Anton caps**, gold for a name / the payoff); a **yellow box date stamp**;
> small flag emoji under a country; one logo card, one memorial card; one leak, one zoom-blur; SA wordmark top right,
> gold outro. **His notes on it: "Act of" (a typo in a headline) and "No need text in top and bottom" -> never a top
> headline and a bottom caption on the same frame.**
>
> **2026-12-10: "Levels of editing" (ig-DgvEPcqhCms, public) = the FINISH reference** (`assets/references/ig-DgvEPcqhCms/STUDY.md`):
> cut-out people on gradient / parchment, paper-collage scenes, framed photo AND video cards on paper, highlighter on
> screenshots, circle portraits, italic serif + bold sans, one light leak. Iman used paper prints, a framed video, mixed type.
>
> **2026-12-10: "Human Right v3" (Montana, Social Accords, private) = the SFX / VFX / ENERGY reference** (Tal: use it for
> energy only, not structure). Measured locally (`assets/references/montana-human-right-v3/STUDY.md`): 135.4 s, **34.1
> cuts/min, median shot 1.20 s**, screen time **A-roll <= 43 % / B-roll 32 % / full-bleed web pages 25 %**, a continuous
> bed (0 % silent frames), captions white sentence case 1-3 words at **y ~0.66**. Devices: a warm **light-leak bloom
> (~0.5 s) on section turns** into B-roll; receipts as **full-bleed white pages that drop in (scale, ~6 frames), a yellow
> marker on the key sentence, slow push, out through white**; alternate A-roll set-ups; a clip on every noun. Her SFX
> could NOT be measured (the transient detector failed its no-SFX control). First build on it: Iman (2026-12-10),
> `system/projects/iman-social-accords/` - `tools/render-seg.py` (page / image / video / glitch segments with the marker
> sweep measured from the live page) + `tools/broll-comp.py` (B-roll track over ONE continuous A-roll audio, leaks,
> SFX at voice -7 dB, a ducked music bed): the "B-roll track laid over one continuous A-roll audio", "receipt page with a
> highlight" and "SFX placed on cuts" listed as NOT BUILT below now exist there, project-local, not yet in build-edit.

**Pipeline:** `build-edit.mjs` has `push.audio` (one beat's picture over another beat's sound), `push.nocap`, jump-cut
zooms, the 16:9 band over blur and `"hit"` on a cut. The receipt card over blurred A-roll and stepped punch-ins with a
highlight were NOT built on 2026-12-05: check `IMPLEMENTATION-AUDIT.md` before promising them.

---

> **2026-12-05: THE "TALKING TO CAMERA + B-ROLL" REFERENCE, MEASURED.** Tal sent
> `instagram.com/reel/Ddg_B1-gXCf` (@montanatucker, 165 s, 35.7K likes; views
> unknown). It is his 5th style (ROUTING.md §0): **one person talks into a
> selfie camera, and HER sync sound is the voiceover.** It belongs in this
> preset, not a new one. The numbers match his own two films here (195 wpm vs
> 193-199; 42 cuts/min vs ~40), and so does the rule that the script decides
> each shot (§1). It differs in four ways: **selfie A-roll instead of the
> studio**, **receipt cards over her own blurred A-roll**, **the opponent's own
> words as uncut quote clips**, and the cut rate *inside* B-roll.
> Full study: `assets/references/ig-Ddg_B1-gXCf-2026-12-05/NOTES.md`.
>
> | | measured |
> |---|---|
> | pace | **117 shots, 42 cuts/min (51 without the quote clips), median 0.97 s**; 54 % of shots < 1 s |
> | screen time | A-roll 32 % · full-bleed B-roll 37 % · quote clips 19 % · cards over blurred A-roll 6 % · 16:9 band over blurred fill 5 % |
> | A-roll | selfie at arm's length, chest-up, plain wall, ungraded. 29 visits, **median 1.4 s**; jump cuts alternate **~1.0x / 1.15x**; one accent punch-in on a gesture |
> | B-roll | runs of **~3 shots / 2.8 s** between face visits. On a LIST, one clip per item (~1 s). Inside an abstract clause a **new clip every 1-2 words** (5 war clips on "one of the most serious accusations under international law") |
> | receipts | tweet / IG post / article / 3 headlines as **cards (~90-95 % width, centred) over her heavily blurred A-roll**, 4-frame fade+scale in, slow push; article **punched in by steps to a yellow-highlighted quote** |
> | quotes | the opponent's OWN audio, 2-13.5 s uncut, 3 times + a 2 s callback later; **her captions switch off**, the source's subtitles stay |
> | captions | white #FCFCFC, **Helvetica-Neue-Bold-like, sentence case with punctuation, soft drop shadow, no outline/box, ~95 px (0.088 W), centre y ≈ 0.57, 1-3 words (mean ~2), one line, hard swap, no animation**; emphasis is a single CAPS word ("The QUEEN") |
> | sound | voice never stops (0 gaps ≥ 0.3 s); bed ~18 dB under, **ducked 9-14 dB under the quote clips**, faded over the last 4 s; **~6 low "boom" hits on section turns** (0.7 / 8.0 / 32.7 / 80.1 / 100.9 / 158.3 s), no whooshes; war clips keep their own sound under her voice |
> | open / close | hook in 1.2 s: "Imagine doing **this**" with the receipt photo landing on "this". She ends on her own face with the thesis line: **no CTA, no logo, no end card, no made graphics** |
>
> **Recipe for Tal:** film the take in one go into the phone (or the studio),
> then: (1) tag every phrase PIVOT / NOUN / LIST / ABSTRACT / QUOTE (§1);
> (2) PIVOT = his face, with a jump cut every 1-2 s; (3) ABSTRACT or "they
> said" = a real screenshot as a card over his blurred A-roll; (4) the other
> side's own clip with its own audio, captions off, the bed ducked;
> (5) B-roll on each noun, from his own archive first (as she uses her Gaza
> and family footage); (6) a low hit on each section turn; (7) end on his face.
> **His positioning differs from hers:** the "who did you forget" list montage
> of Oct-7 violence and the face-blurred atrocity footage are *her* register.
> For "Israel beyond headlines" keep the structure (claim -> receipt -> their
> words -> answer -> identity -> thesis) and leave the gore out. Third-party
> clips only when Tal supplies them (§4).
>
> **NOT BUILT YET** (build-edit.mjs cuts beats that each carry their own audio):
> a B-roll track laid over one continuous A-roll audio; the receipt card over
> blurred A-roll; stepped punch-ins and a highlight on a screenshot; SFX hits
> placed on cuts; ducking the bed under chosen beats (the bed is one fixed
> level today). Already there: captions off per beat (`push.nocap`), the
> 16:9-band-over-blur (build-edit's square path) and jump-cut zooms.

Tal, 2026-09-28, handing over a zip of his own cuts: *"see like how I did that
video where it showed the references ... 'For two years, I traveled the whole
world hiding that I was Jewish.' You can see the script and how I wrote it and
then how the B-rolls align with that ... you should be able to know how to do
voiceover videos. I could just give you my voice and then you do the
B-rolls."*

**Measured from two of his own finished films.** Every detected shot was put on
a contact sheet and looked at, both were transcribed with word timings, and the
sound was measured. Sheets, shot lists and transcripts:
`assets/analysis/voiceover-broll/` (not in git: it holds transcripts).
Originals: `assets/references/voiceover-broll-drive-2026-09-28/`.
Rebuild any of it with `node system/scripts/reference-shots.mjs <video> --out <dir>`.

**Every shot of both films, in words, next to the line spoken over it:
`voiceover-broll-breakdown.md`.** Read it before cutting a VO film: it is the
closest thing to watching him cut one.

| | **"Hiding that I was Jewish"** (`Tal Dooreck.mp4`) | **Julius / Save a Child's Heart** (`Tal Dooreck-Julius.mp4`) |
|---|---|---|
| kind | **personal manifesto**: his life story -> a mission -> CTA | **subject story**: one person's story, told by Tal, with the subject's own voice |
| runtime | 127.4s | 160.9s |
| real shots (by eye) | **~85** (the detector fired 174 times; scrolling screen recordings and whip moves fire every frame) | **~75** (115 detector hits) |
| cuts/min | **~40** | **~28** |
| speech rate | **193 wpm** | **199 wpm** |
| A-roll share | ~21 shots, ~28% of runtime | ~12 studio shots, plus the sit-down interview |
| loudness | −14.5 LUFS, peak +0.3 dBFS | −13.3 LUFS, peak +0.2 dBFS |
| ending | CTA: "comment the word, peace" | brand shout + tagline |

**Faster than the Social Accords NAS pair** (`nas-explainer.md`: 175-183 wpm,
29-39 cuts/min). This is the fastest-talking, fastest-cutting format in the
system. The manifesto is the fastest of all.

---

## 1. THE RULE THAT MAKES IT WORK: the script decides what's on screen

Every line of the script gets one of five jobs, and the job decides the shot.
This is the whole method; the rest is detail.

| the line is... | on screen | from his film |
|---|---|---|
| **a PIVOT**: "But", "So", "And then", "And today", an opinion, a question to the viewer | **Tal to camera** (A-roll) | "And today, social media can make that even worse" · "So I started traveling to help people back" · "And then I stopped hiding" · "But honestly, this is not enough" · "Do you believe that too?" |
| **a concrete NOUN or EVENT** | **literal B-roll of exactly that thing**, cut on the phrase | "traveled the whole world" -> volcano crater · "hitchhiked" -> in the back of a desert truck · "lived with a tribe in the Amazon" -> tribe dancing · "crossed Cuba on a horse" -> on a horse · "built homes in Jamaica" -> hurricane rubble · "about Israel" -> an Israeli flag |
| **a LIST** | **one shot per item**, ~0.7-1.2s each | "fed me / drove me / let me sleep" -> food on the floor / on a motorbike / asleep · "Palestinian / Israeli / black / white" -> a different person on every word |
| **an ABSTRACT claim** | **a receipt**: proof it's real | "fuel antisemitism" -> protest sign "ANTISEMITISME = VIOLENCES + CRIMES" · "Islamophobia" -> "WE STAND WITH MUSLIMS" · "so much hate online" -> **real hateful tweets floated over his A-roll**, background blurred · "nearly a billion views" -> screen recording scrolling his IG grid · "The Social Accords" -> screen recording of the website |
| **the SUBJECT's own words** | **the subject on camera**, their own audio | "Hi, I'm Julius and this is my story" · the sit-down: "Of course, I was so lonely" · "they should not give up" |

**The failure this prevents:** B-roll picked by mood ("something warm here")
instead of by the noun. In his films the picture changes **when the thing
named changes**, not on a timer. Read a shot list of either film and every
shot's words describe what is in it.

> **Measured, and NOT provable by timing.** Cut times vs word starts: median
> offset 0.07-0.11s, but a random-time control scores the same (56-89%
> within 0.1-0.2s), because at ~195 wpm a word starts every ~0.3s. So the
> evidence that cuts follow the words is **the contact sheets** (picture
> matches noun), not a timing statistic. Do not cite a timing % as proof.

## 2. A-ROLL — where his face goes, and how it's cut

- **White seamless studio, black tee, lav mic visible, chest-up.** It is the
  home base: 0.7-3.8s per visit.
- **Jump cuts between framings** inside A-roll (wide / punched-in, alternating
  every 1-2.5s). The CTA at the end is 8 jump cuts in 12s. The punch-in IS
  the energy; there is no other effect on A-roll.
- **Open on a face within the first second.** The manifesto opens on him ("For
  two"), and is in B-roll by the 4th word. Julius opens on Tal *with* Julius.
- **A-roll ≈ 25-30% of the film, spent on the turns.** B-roll on the story;
  his face when the story changes direction or he talks straight to you.
- **Overlays sit ON the A-roll**, not instead of it: tweet screenshots
  floated over his blurred studio shot while he speaks.

## 3. THE TWO SHAPES

**Personal manifesto** ("hiding that I was Jewish"), 127s:

```
HOOK (0-3.5s)      the surprising personal fact      "For two years... hiding that I was Jewish"
COST (3.5-15s)     what it made him do               hide religion, change name, lie about his mother
STAKES NOW (15-27) why it matters today              social media -> labels, antisemitism, Islamophobia
THE TURN (27-35)   what saved him                    "the kindness of strangers" -> fed / drove / sleep
PAYING BACK (35-52) proof, a LIST of real deeds      Amazon $10,000 · Cuba horse · Jamaica homes
STOPPED HIDING (52-67) the present + scale           moved to Israel · "nearly a billion views"
NOT ENOUGH (67-78) the want                          more untold stories · different religions together
THE MISSION (78-88) the initiative                   Social Accords, website screen recording
THE VALUE (88-115) the belief, as an identity montage "it does not matter where your mother is born"
CTA (115-127)      direct address, jump cuts          "comment the word, peace"
```

The callback: "where my mother was born" at 0:10 comes back as "it does not
matter where your mother is born" at 1:46. **Plant a phrase early, pay it off
in the values section.**

**Subject story** (Julius), 161s. This is the Social Accords NAS arc
(`nas-explainer.md` §"The story arc") with three additions:

1. **The subject introduces himself in his own voice in the first 8s:** "Hi,
   I'm Julius and this is my story." Same device as "I am Matthew".
2. **A sit-down interview, Tal listening in frame**, for the emotional lines:
   the loneliness, the fainting, the father's prayer, the message to children.
   Tal's question stays in ("Did he feel lonely?"): the question and its
   answer are one unit.
3. **The organisation's name is SHOUTED to camera, twice**: Tal with the
   families and babies, "Save a Child's Heart!" when it's introduced (1:26)
   and again in the last line (2:32).

It closes on the channel's own line: **"And this is something happening in
Israel that the headlines will not show you."** That is his positioning
("SHOWING YOU ISRAEL BEYOND HEADLINES"), used as the brand sign-off.

A second child, Miracle, turns up at 1:43, "the 9,000th child". **One more
face widens one story into the scale**, then "if you train one doctor, that
doctor can save thousands" is the idea it all lands on.

## 4. WHERE THE B-ROLL COMES FROM

| source | used for | note |
|---|---|---|
| **his own travel archive** (POV, selfie, Insta360) | nearly all of the manifesto | the library is his life. Ask for it, index it (`npm run index`), search it (`npm run search`) |
| **his own past reels, burned captions and all** | "LOOK HOW HAPPY", "SHANA TOVA" appear inside shots | fine in HIS work, because it's his own content. Never do it with anyone else's |
| **screen recordings** | his IG grid (scale), the initiative's website (the mission), tweets (the hate) | the receipt. Record at 1080 wide; a scroll plays ~3-4s |
| **the organisation's archive** | Julius as a child, the surgeons | supplied by the org |
| **news footage** | CTV / Africa Live clips of the Tanzanian surgeon | **16:9, letterboxed in 9:16 with black bars, source bug left on.** Third-party material: **only when Tal supplies it and confirms he can use it** (CLAUDE.md §1 Rights). Never fetch it ourselves |

`toolbox/find-broll/` owns the method for EXTERNAL receipts (classify the
beat, source, place on the word). Its "the user picks every clip" rule is
**relaxed for his own archive**: pick, cut, show him the result. Keep it
for third-party material, which he has to supply and clear anyway.

## 5. CAPTIONS — measured on full-size frames

| | manifesto | Julius |
|---|---|---|
| colour | **white**, no gold key word seen | white, none seen |
| case | **sentence case**, with punctuation | sentence case |
| edge | soft shadow, **no outline** | soft shadow |
| height | block centre **y ≈ 0.61** | **y ≈ 0.61** |
| amount | **builds word by word** into a 1-2 line phrase (~2-6 words), then clears | **1-3 words, one line**, replaced |
| type | bold, tightly tracked grotesque, ~78px at 1920 | same family, smaller (~60px) |

**Closest built look is `"captionStyle": "nas"`** (sentence case, white,
shadow, no stroke). Use it with **`captionKeys: []`** (no gold: neither film
lifts a word) and **`capY: 0.61`**.

> **GAP, not yet built:** the manifesto's word-by-word *build-up* (each word
> appears as it's spoken, the line accumulating to ~2 lines, then clearing).
> `render-caption.py` shows each caption beat whole. Julius's 1-3 word
> replacement IS reproducible today. Until the build-up exists, use the Julius
> style and say so.

## 6. SOUND

- **Voiceover never stops.** No gap below −32 dB of ≥0.3s anywhere in either
  film (silencedetect; the control, one of his dialogue films, found 18 gaps
  in 60s with the same settings). Breaths and pauses are cut out.
- **A stereo music bed under everything**, ~17-19 dB under the voice: side
  channel −33 to −35 dB RMS vs mid −16 to −17. It holds level across the whole
  film: no drop-outs, no swells were measured in 4s windows. (A mono VO has no
  side energy, so the side channel is the bed.) What the music is: unknown,
  and never lift it.
- **Subject audio** (the interview, "Hi, I'm Julius") plays at voice level,
  the bed continues under it.
- **Loudness: −13 to −15 LUFS.** Both peak slightly over 0 dBFS (+0.2 / +0.3):
  **do not copy the clipping, hold −1 dBTP.** Normalise to −14 as everywhere.

## 7. MAKING ONE FROM HIS VOICE — the workflow

```
1. VO in          his recording (+ A-roll video if he filmed himself)
                  -> transcribe-local.mjs --words (Groq, cached)
2. Tag the script  every phrase: PIVOT / NOUN / LIST / ABSTRACT / SUBJECT (§1)
                  -> write it as SCENE-PLAN.md, one row per phrase
3. Source          NOUN/LIST  -> his archive (library search), then Frame.io
                  ABSTRACT   -> a receipt: screen recording, sign, headline
                  (third-party only if he supplies it)
                  PIVOT      -> his A-roll, alternating wide/tight
                  missing shot -> say so in the plan; never fill with a
                  mood shot that doesn't match the noun
4. Cut on the phrase  each B-roll starts on the first word of the phrase it
                  illustrates and holds until the next phrase changes the noun
5. Captions       nas look, white, no gold, capY 0.61, 1-3 words
6. Sound          VO continuous; bed ~18 dB under; −14 LUFS, −1 dBTP
7. Verify         contact sheet of EVERY shot next to its words (reference-shots.mjs
                  on the render): does each picture show what's being said?
```

> **PIPELINE GAP:** `build-edit.mjs` cuts dialogue clips. It does not yet
> lay B-roll under a separate VO track. The one VO+B-roll build that exists
> (`build-social-accords-hyperframes.mjs`) is hardcoded to one Montana
> project. A general `vo + broll[]` edit spec is the next thing to build: the
> first real VO job should build it and test it against these two films'
> shot lists.

## Honest limits

- "Watched" = one frame per detected shot (259 frames across both), transcripts
  with word timings, audio measurement. Not continuous playback.
- Real shot counts are by eye from the sheets; the detector over-counts
  screen recordings and whip moves 2-3×.
- Caption sizes and heights are measured off 540px-wide frames: ±2%.
- The music was measured, not identified.

---

## Measured from aija, 2026-09-28: the founder arc

`skills/toolbox/tal-reference-library/instagram-2026-09-28/aija.md`. Her numbers (median 25 shots/min, 178 wpm, a bed 12-19 dB
under, VO that never stops) sit inside this format's ranges. What she adds is
structure; her two best (933K, 663K) are founder reveals:

1. Cold open on a two-shot, host + subject **already mid-action**, with a
   **~0.3 s pull-back zoom** (1.3x -> 1x) on frame 0 (7/9 of her reels).
2. One-sentence claim; **the payoff word lands at 3-6 s as one oversized
   ALL-CAPS card (~2x)**, the only emphasis in the video.
3. "This is <Name>" at ~7 s -> **the subject in their own voice**.
4. Origin as a mini-arc; the problem made visible; numbers as **animated counters**.
5. **End back on the opening frame with a contrarian thesis, acted out**
   (she drops her phone and walks off). For Tal: "The headlines show you X.
   But on this street..." over the opening two-shot.

Her "come with me to meet X" (Kitty, 53K) is the closest to Tal's subject story
and did worst: 139 s, a hook without a twist, a 19 s static close. **Keep the
"come with me" frame at 90 s or less and cut the closing answer to its best
line.** **Do not** borrow her AI recreations of real people or history: a
credibility risk for "Israel beyond headlines".
Not built: the pull-back open, the 2x single-word card, animated counters.
