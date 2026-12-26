# "The level" - three podcast reels Tal sent (2026-11-26)

Tal: *"you see the level, copy this."* We copy the LEVEL and the technique, in HIS caption style. None of their assets
(the Weapon of Choice music video, their stock, their music, their logos) is reused.

| # | Reel | Account | Likes | Comments | Length | Posted |
|---|---|---|---|---|---|---|
| R1 | DF9yw4iJQez | @morechrisgriffin (Chris Griffin, clip of his own @thepocketpodcast ep 22) | **124,962** | 712 | 60.37 s | 2025-02-12 |
| R2 | DRU02LVElei | @extproduction (motion-design agency; clip credit @thebrettway.eth; Cal AI founder, 17) | 1,364 | 42 | 30.20 s (**18.05 s of content** + logo + 12 s black tail) | 2025-11-21 |
| R3 | DNArQJmOnvT | @jackhneel (Jack Neel podcast, guest Chris Camillo per hashtags) | 2,379 | 364 | 38.63 s | 2025-08-06 |

All numbers in that table are MEASURED (`<id>.info.json`, ffprobe). **None of the three is DiploAct.** They are three
different levels of the same idea, and they should be read that way:

- **R1 is the level.** A hand-built motion-design edit: ~70% of the runtime is moving B-roll or typography, the picture
  changes every 1.1 s (median), text is placed INTO the scenes (on floors, carved in rock, behind objects, around heads).
- **R2 is an agency showreel piece** (16:9 letterboxed into 9:16, so not a format to copy as is): product-UI mock graphics,
  VFX money, white-flash speaker changes.
- **R3 is the "clean" end:** zero B-roll, two cameras, punch-ins, and very good kinetic captions (counters, colour on the
  money word, weight morphs). This is the floor for a podcast clip with no footage to illustrate it.

## What I actually did (honesty)

- Downloaded 360x640 copies (one at a time, ~10 s apart). Transcribed each with **Groq whisper-large-v3, word timestamps**
  (`_work/<id>/<id>.words.json`). Large-v3 hallucinated one "you" in a silent tail on R1 (58.50) and R2 (30.00): ignore.
- Ran `reference-shots.mjs` (sheets in `_work/`). Detector: R1 44 hits vs **40 real shots** (it fired 4 times inside a
  stuttered car shot), R2 10 vs **11**, R3 12 vs **13** (it missed 3 hard punch-ins on the same camera). Real counts below are BY EYE.
- Looked at: 2 fps overviews of every reel (`_strips/r1_ov_*`, `r2_ov`, `r3_ov`), **10 fps strips over the whole of R1**
  (`_strips/r1_10fps_*`, 600 frames), 10 fps over all of R2's content and 18 s of R3, **30 fps strips of every hook**
  (`r1_hook_*`, `r2_hook_30fps`, `r3_hook_30fps`), framing comparison of R1's closing hold.
- Sound: full spectrograms (`_sound/<id>_spec.png`), 4-8 zoomed spectrograms per reel at transitions (`_sound/r1_spec_*`,
  `r2_spec_ev1/2`, `r3_spec_events`), RMS of gaps vs speech, a tempo estimate. I **cannot listen**; every SFX below is
  read off a spectrogram and labelled with my confidence.
- Colours: pixel samples from decoded frames (360 px copies, so +-5 in each channel).
- **Not done: the accounts' other reels.** `instagram.com/<account>/embed/` returned a JS shell with no shortcodes for all
  three accounts (with and without cookies, and via WebFetch). I did not scroll profiles. So "is the style consistent
  across the account" is **unanswered** for all three.

---

## R1 - @morechrisgriffin "Be, Do, Have" (60.4 s, 125K likes) - THE LEVEL

### 1. Transcript (whisper-large-v3, word start times in s)

```
The[0.00] thing[0.10] that[0.36] completely[0.52] switched[1.10] my[1.50] mindset[1.68] when[2.10] I[2.32] was[2.42] a[2.48]
young[2.58] lad[2.80] and[3.04] I[3.28] was[3.40] driving[3.50] to[3.84] the[4.06] gym[4.18] at[4.44] 3.30[4.88] a.m.[5.62]
Every[6.10] single[6.52] drive,[6.90] every[7.22] single[7.34] morning,[7.56] the[7.82] gym[7.96] was[8.04] 20[8.20]
minutes[8.44] away.[8.68] Every[9.16] single[9.30] morning,[9.58] I'd[9.92] play[10.16] a[10.40] podcast[10.54] by[11.08]
Jim[11.50] Fortin[11.82] called[12.20] Transform[12.82] Your[13.30] Life[13.48] from[13.74] the[13.86] Inside[14.04] Out.[14.20]
And[14.70] he[14.84] taught[14.96] me[15.26] this[15.40] concept[15.58] called[16.04] Be,[16.34] Do,[16.74] Have.[16.88]
It's[17.52] a[17.70] completely[17.86] switching[18.16] mindset[18.48] for[18.94] me[19.10] because[19.22] I[19.48] used[19.78]
to[19.94] live[20.10] in[20.24] the[20.36] have,[20.50] do,[20.80] be.[20.98] And[21.38] most[21.54] people[21.74] do.[21.98]
And[22.38] that's[22.44] when[22.66] I[22.84] have[23.00] these[23.40] things,[23.64] I'm[24.08] going[24.54] to[24.76] be[24.90]
able[25.00] to[25.08] do[25.22] these[25.44] things.[25.78] And[26.66] then[26.88] I'm[27.02] going[27.14] to[27.24] be[27.38]
able[27.44] to[27.52] be[27.62] this[27.78] person.[28.04] The[28.48] problem[28.72] there[28.98] is[29.30] like[29.46] you[29.62]
need[29.78] to[30.10] have[30.26] those[30.58] things[30.86] before[31.14] you[31.46] can[31.62] start[31.76] doing[32.12]
the[32.38] things[32.60] to[32.78] be[32.96] that[33.06] person.[33.20] So[33.96] you're[34.08] constantly[34.18] waiting.[34.70]
So[35.22] it's[35.38] like[35.48] when[35.66] I[35.98] have[36.18] that[36.62] job,[37.22] when[37.90] I[38.00] live[38.16]
here,[38.58] I[39.10] can[39.28] do[39.42] this.[39.62] When[40.26] I[40.38] earn[40.54] this[40.82] amount[41.06] of[41.30]
money,[41.46] I[41.74] can[41.84] do[42.00] this.[42.20] And[42.66] you're[42.78] constantly[42.88] waiting.[43.28]
Whereas[43.96] he[44.16] said[44.38] flip[44.66] that[45.24] to[45.64] be,[46.36] do,[46.70] have.[46.84] You[47.54] need[47.64]
to[47.82] be[47.96] the[48.30] person[48.54] that[48.92] you[49.12] want[49.24] to[49.40] become[49.52] and[49.80] do[50.58]
the[50.92] things[51.14] that[51.46] that[51.68] person[51.88] does.[52.36] And[53.50] by[53.62] doing[53.80] so,[54.28]
you'll[54.58] have[55.02] the[55.44] life[56.14] that[56.32] that[56.42] person[56.58] has.[56.84]
```
208 real words. One speaker (Chris). One archival voice-less clip of Jim Fortin (picture only; Chris keeps talking).

### 2. Storytelling - beat map (timestamps measured, roles judged)

| t | beat | what it does |
|---|---|---|
| 0.00-3.10 | **HOOK**: "The thing that completely switched my mindset when I was a young lad" | a promise of a life lesson, said mid-thought; 3 picture changes in 2.3 s |
| 3.10-11.47 | SETUP: 3:30 a.m., every single drive, 20 minutes, a podcast | concrete, sensory, numeric; repetition ("every single") is visualised by REPEATING the same paper card |
| 11.47-17.47 | NAME + CONCEPT: Jim Fortin, "Be, Do, Have" | the named person is SHOWN (archive clip); the concept gets its visual motif (elevator: be/do/have around a door) |
| 17.47-28.57 | TURN: "I used to live in the have, do, be. And most people do." | the motif reverses (3 cards stacked have/do/be), then each word gets its own Walken shot: sitting = have, dancing = do, flying = be |
| 28.57-43.77 | PROBLEM: "you're constantly waiting ... when I have that job, when I live here, when I earn this amount" | the longest B-roll run: aspirational stock, one shot per "when I ..." clause, a ROTATING RING of text on both "constantly waiting" lines (callback) |
| 43.77-47.37 | THE FLIP: "Whereas he said flip that to be, do, have" | the 3-card motif comes back and physically FLIPS order |
| 47.37-55.70 | **PAYOFF**: "You need to be the person that you want to become ... you'll have" | 8.3 s of untouched A-roll, the only long hold; key words go BIG |
| 55.70-60.37 | ENDING: "the life that that person has" | dissolve to paper, a type lock-up builds, then strips back to one word: **has**; fade to black. No CTA, no logo. |

Strongest line sits at 47.4-52.4 ("be the person you want to become"): it gets the face and the biggest type. **The ending
is the payoff word alone**, held ~2 s after speech ends.

### 3. A-roll
- Full-bleed 9:16 crop of one podcast camera (measured: no bars). Eyes at ~30-35% of frame height, mic centre-frame.
- No punch-ins and no second angle anywhere (measured: R1 closing hold framing identical at 47.5/49/51/53/55 s,
  `_strips/r1_closing_framing.jpg`; no scene hit above 0.11 inside it).
- A-roll is only **~28% of runtime** (16.7 s of 60.4: 0-1.3, 7.8-9.1, 14.6-16.2, 18.9-19.6, 22.3-22.9, 32.1-33.7, 35.8-37.0,
  47.4-55.7). Every A-roll return is 0.6-1.6 s: a "check-in" with the face, then away again. Only the payoff holds.
- A-roll is also used AS A GRAPHIC: it shrinks into a rounded-corner card on paper (0.63-1.23), and appears in **black
  and white in a rounded card with a camcorder "TCR" timecode tag** (14.57-16.17, "he taught me this concept").

### 4. B-roll - every shot (real shots by eye from 10 fps strips; type and literalness JUDGED)

| # | in-out (s) | words under it | what it shows | type | how literal |
|---|---|---|---|---|---|
| 1 | 0.00-0.63 | The thing that | Chris, full-bleed | A-roll | - |
| 2 | 0.63-1.30 | completely | same A-roll shrinking into a rounded card on paper, whips off left | A-roll as card | transition |
| 3 | 1.30-2.27 | switched my mindset | rotating MRI brain slices on paper | graphic / medical | noun-literal (mindset = brain) |
| 4 | 2.27-3.10 | when I was a young lad | paper card, one dark word at a time | typography | breath |
| 5 | 3.10-4.97 | and I was driving to the gym | night windshield POV, green traffic light | stock/UGC | literal |
| 6 | 4.97-5.57 | at 3:30 | dashboard clock 2:59 -> 3:00 | stock macro | literal (time) |
| 7 | 5.57-6.27 | a.m. | big glowing "2" -> "3" digit | stock macro | literal (number) |
| 8 | 6.27-7.17 | every single drive | daytime car hood, stuttered/speed-ramped (4 micro-cuts) | stock | literal + rhythm |
| 9 | 7.17-7.77 | every single morning | paper card, word-swaps | typography | repetition |
| 10 | 7.77-9.07 | the gym was 20 minutes away | A-roll + rolling counter 15 -> 18 -> 20, serif italic "minutes" / "away" | A-roll + counter | number |
| 11 | 9.07-9.77 | every single morning | **the same paper card again** | typography | repetition made visible |
| 12 | 9.77-11.47 | I'd play a podcast by | night street bokeh | stock | mood |
| 13 | 11.47-14.57 | Jim Fortin called Transform Your Life from the Inside Out | Jim Fortin talking (his own video), CRT scanlines + magenta cast | archive | proof (the named person) |
| 14 | 14.57-16.17 | and he taught me this concept called | Chris B&W in a rounded card on grey, "TCR" timecode tag | A-roll as flashback card | framing device |
| 15 | 16.17-17.47 | Be, Do, Have | elevator doors open on a man in a suit; "be" top, "do"/"have" rotated 90 deg up the door frame | film/MV | metaphor (a door opening) |
| 16 | 17.47-18.00 | completely switching | hand flipping a light switch | stock | **pun-literal** |
| 17 | 18.00-18.87 | switch ... mindset | black (lights off), white word swaps | typography on black | consequence of #16 |
| 18 | 18.87-19.57 | for me because | A-roll | A-roll | - |
| 19 | 19.57-20.47 | I used to live | paper card | typography | - |
| 20 | 20.47-21.57 | in the have, do, be | three rounded video cards stack in order have / do / be | MV clips in cards | **motif, literal order** |
| 21 | 21.57-22.27 | and most people do | paper card | typography | - |
| 22 | 22.27-22.87 | and that's when I | A-roll | A-roll | - |
| 23 | 22.87-24.27 | have these things | man seated in a chair; arc text over his head | MV | literal (have = sitting) |
| 24 | 24.27-26.67 | I'm going to be able to do these things | man dancing through a hotel lobby; "do these things" passes BEHIND a lamp | MV | literal (do = moving) |
| 25 | 26.67-28.57 | and then ... be this person | man floating in front of a painted sea | MV | metaphor (be = free) |
| 26 | 28.57-30.27 | the problem there is like you need to | top-down artist's studio; text lies on the floor in perspective | cinematic stock | mood |
| 27 | 30.27-32.07 | have those things before you can start | back of a head against an orange wall; orange words partly behind the hair | cinematic stock | mood + text-behind-subject |
| 28 | 32.07-33.67 | doing the things to be that person | A-roll, captions glow orange (palette carried over) | A-roll | - |
| 29 | 33.67-35.77 | so you're constantly waiting | close-up face resting, eyes closing; **text in a rotating ring** | cinematic stock | literal (waiting) |
| 30 | 35.77-36.97 | so it's like when I have | A-roll | A-roll | - |
| 31 | 36.97-37.77 | that job | empty loft office; "that job" lies on the floor in 3D | stock | noun-literal |
| 32 | 37.77-39.17 | when I live here | person on a cliff; "when I live" carved into the rock, "here" in the sky | stock | literal |
| 33 | 39.17-40.27 | I can do this | couple on a scooter at the Colosseum, banknotes in the air | stock (+ VFX?) | metaphor (freedom) |
| 34 | 40.27-41.57 | when I earn this amount of money | top-down yacht deck on rough sea; text runs along the railing | stock | literal (money) |
| 35 | 41.57-42.67 | I can do this | man from behind facing the sea; arc text over his head | stock | mood |
| 36 | 42.67-43.77 | and you're constantly waiting | man sitting at a window in silhouette; **the rotating ring again** | stock | callback of #29 |
| 37 | 43.77-44.77 | whereas he said flip | paper card | typography | - |
| 38 | 44.77-47.37 | that to be, do, have | the 3 cards return, rotate in 3D and re-stack as be / do / have | MV clips in cards | **literal "flip"**, motif payoff |
| 39 | 47.37-55.70 | You need to be the person ... you'll have | A-roll, 8.3 s, no cuts | A-roll | the face does the work |
| 40 | 55.70-56.00 | (the life) | dissolve A-roll -> paper, 9 frames | transition | - |
| 41 | 56.00-59.20 | the life that that person has | paper card, type lock-up that builds and then strips to "has" | typography | payoff word |
| - | 59.20-60.37 | (silence) | paper fades to black, ~35 frames | ending | - |

B-roll / graphics share: **~72% of runtime** (43.7 s of 60.4). Typography-only paper cards: 7 of them, ~9.6 s (16%).
B-roll treatment: cinematic stock graded warm teal-orange with soft (lifted) blacks; the archive clip gets a CRT/VHS
treatment; the flashback A-roll goes B&W in a card. No halftone, no grain I could see at 360 px.

### 5. On-screen text beyond captions
- No name tag, no lower third, no source tag, no title, no logo, no handle (checked every 0.1 s). Jim Fortin is named only by the caption word on his own clip.
- Counter: "15 -> 18 -> 20" rolls over ~0.35 s (8.1-8.45, ~3 frames per step), then blurs out.
- Clock digits as real footage (2:59 -> 3:00, "2" -> "3").

### 6. Captions (measured on 360x640 frames, scaled to 1080x1920 equivalents)
- Font: a geometric sans, bold (Gilroy / Proxima-like, JUDGED), **all lower-case**; accent words in a **serif italic**
  ("minutes", "away", "mindset"). Two families, exactly as the rulebook says.
- Small words: ~3.5% of frame height (x-height + descender 22 px of 640 -> ~66 px at 1920), centred at **y ~ 48-49%**
  (dead centre, over chest/mic), white on footage, near-black on paper.
- **Big key words are fitted to a fixed WIDTH, not a fixed size:** "be" and "does" both measured ~146 px wide of 360
  (**~41% of frame width**), so "be" is 95 px tall (15% of height) and "does" 48 px (7.5%). Short words become enormous.
- Words per screen: on paper cards **one word at a time** (swap per word). On A-roll a small phrase builds word by word
  (1-6 small words), and the key word replaces it alone, BIG. On B-roll 1-6 words, set INTO the scene.
- Key-word rule (judged): the verb/noun the line is about: be, person, become, does, have, job, live, here, those, things.
- **How it appears** (30 fps strips): new word cuts or fades in within **1-3 frames** (with a slight blur); old text leaves
  by a **blur-out over 5-6 frames** (2.03-2.23); a word that will be replaced shrinks/greys first (end lock-up:
  earlier words go grey and drift up while the new line lands).
- Placement styles (judged from frames): flat centred; **arc over a head** (23.1, 41.8); **ring rotating around a face**
  (~30-40 deg/s); **lying on a floor in perspective** (28.7, 37.0); **carved/embossed into rock** (37.8); **in the sky with
  low opacity** (38.5); **along a railing** (40.3); **behind an object/subject** (lamp 26.1-26.3, hair 30.3); rotated 90
  deg up a door frame (16.6); colour-matched orange (#F9A32F measured) on the orange shot.

### 7. Animations and transitions (frame counts from 30 fps and 10 fps strips)
| effect | frames | where |
|---|---|---|
| A-roll scales down into a rounded card (to ~0.77) | ~10 (0.63-0.93), ease-out | 0.63 |
| card whips off left while the next scene pushes in from the right | **4** (1.23-1.37) | 1.23 |
| object slides out | 2 | 2.27 |
| hard cut | 1 | most changes |
| stutter / speed-ramp micro-cuts | 4 cuts in 0.6 s | car hood 6.3-6.9 |
| number counter | ~3 per step | 8.1-8.45 |
| blur-out of a word | 5-6 | everywhere |
| light switch -> black | cut | 18.00 |
| cards stack in (staggered) | ~3 per card | 20.5-20.9, 44.8 |
| 3-card 3D flip/re-order | ~45 (1.5 s) | 45.0-46.4 |
| dissolve A-roll -> paper | **9** | 55.70-56.00 |
| end lock-up build / strip | words every 3-6 frames; strip over 1.7 s | 56.0-58.8 |
| "has" fades | 4 | 58.9-59.1 |
| paper -> black | **~35** | 59.2-60.37 |

### 8. Sound (spectrogram-read; I cannot listen)
- **Music bed throughout** (horizontal tonal lines ~700 Hz and ~1.2 kHz plus a continuous bass floor under every gap;
  `_sound/DF9yw4iJQez_spec.png`). Bass-heavy, sustained pad. In word gaps the mix sits at -13 to -18 dBFS RMS vs -12 to
  -20 dBFS during speech, so the bed is LOUD for a talk clip (estimate: 8-12 dB under the voice, JUDGED; IG normalises
  loudness so the absolute numbers mean little).
- **Outro**: the moment speech ends (~57.1) everything above ~2 kHz disappears at once and the bed's low end decays over
  ~3 s to silence at 60.3 (`r1_spec_52-60.png`): a **low-pass + fade** outro under the final lock-up.
- SFX (zoomed spectrograms, `r1_spec_events.png`, `r1_spec_14-20.png`):
  - **whoosh** 1.20-1.35 on the card whip (HF burst 4-10 kHz) - high confidence.
  - **elevator "ding"** ~16.2-16.5: steady tonal partials at ~2.1/3.5/5/7.5 kHz exactly when the doors open - high confidence.
  - **click** at 18.05 (sharp broadband line to 15 kHz) as the switch flips and the picture goes black - high confidence.
  - **UI blips / pops** at 44.88 and 45.50 (broadband ticks) + tonal dashes 45.6-45.9 as the cards arrive and flip - medium.
  - Nothing obvious on most hard cuts: SFX are reserved for events that have a physical sound (door, switch, card).

### 9. Pacing (measured)
- **40 real shots in 59.2 s = 40.5 shots/min. Median shot 1.1 s.** Excluding the payoff hold, nothing runs past 3.1 s
  (the Jim Fortin clip). Longest hold: **8.3 s A-roll at the payoff** - the one place the face carries it.
- 208 words / 56.84 s of speech = **219 wpm** (fast talker; pauses already tightened, the longest gap is ~1.1 s at 52.4).

### 10. How it is made (judged)
Hand-built in After Effects or similar: camera-tracked/planar-tracked text (floor, rock, railing), rotoscoped mattes
(text behind lamp/hair), custom 3D card flip. Not a template, not automated, no AI imagery or voice. Assets: premium
cinematic stock (Artgrid/Envato-type), clips from Spike Jonze's *Weapon of Choice* music video (copyrighted; we never
use it), Jim Fortin's own video.

---

## R2 - @extproduction, Cal AI founder (30.2 s; content 18.05 s)

### 1. Transcript (whisper-large-v3)
```
How[0.00] much[0.18] money[0.30] do[0.48] you[0.62] make?[0.70] I[1.42] make $1[1.54] million[1.98] every[2.16] month.[2.96]
And[3.60] how[3.76] old[3.86] are[3.98] you?[4.08] I'm[4.40] 17.[4.54] Okay,[5.14] what[5.28] do[5.58] you[5.70] do?[5.76]
What[5.94] is[6.06] it?[6.28] I[6.72] build[6.84] mobile[7.10] consumer[7.52] apps.[8.00] Specifically,[8.74] this[9.38] one[9.50]
is[9.72] CalAI.[10.12] It's[11.32] an[11.68] app[11.84] where[12.04] you[12.22] take[12.32] a[12.54] picture[12.66] of[12.92]
your[13.06] food,[13.10] and[13.56] it[13.60] will[13.66] tell[13.76] you[13.98] how[14.12] many[14.26] calories[14.44] it[14.72]
is.[14.90] Much[15.46] simpler[15.72] than[16.08] any[16.26] other[16.54] app[16.72] like[16.92] MyFitnessPal.[17.14]
```
65 words, two speakers (host asks, 17-year-old founder answers).

### 2. Storytelling
Hook 0-4.85: **Q -> shocking A -> Q -> shocking A** ("How much money do you make?" "$1 million every month." "How old are
you?" "17."). Setup 5.1-11.5 (what is it -> Cal AI). Demo 11.5-15.5 (picture of food -> 310 calories). Ending 15.5-18.05
on a comparison line ("much simpler than MyFitnessPal") - flat, then the agency logo. The hook IS the reel.

### 3/4. Shots (by eye) and B-roll
| # | in-out | words | shows | type | literal |
|---|---|---|---|---|---|
| 1 | 0.00-1.10 | How much money do you make? | host, slow push-in, text in the empty space beside his head | A-roll | - |
| - | 1.10-1.33 | | **white flash** (2-frame ramp, ~5 frames hold, ~3 frames back) | transition | - |
| 2 | 1.33-3.50 | I make $1 million every month | founder; "$1,000,000" types on digit by digit, **3D banknotes fall** through frame, "per month" small | A-roll + VFX | literal |
| - | 3.40-3.55 | | a banknote passes the lens = wipe | transition | - |
| 3 | 3.55-4.15 | And how old are you? | host, "are you?" big | A-roll | - |
| 4 | 4.15-4.85 | I'm 17 | founder; counter "I'm 16" -> "I'm 17" | A-roll + counter | literal |
| - | 4.87-5.15 | | white flash | transition | - |
| 5 | 5.15-6.57 | What do you do? What is it? | host; "What / do you / do?" then "what is IT?" | A-roll | - |
| - | 6.57-6.67 | | white flash (2 frames) | transition | - |
| 6 | 6.67-9.75 | I build mobile consumer apps. Specifically, this one | founder; "mobile consumer apps" in a **frosted-glass pill with a purple glow** | A-roll | - |
| 7 | 9.80-11.55 | is Cal AI | white card, Cal AI logo blur-fades in (~20 frames) | logo graphic | proof |
| 8 | 11.57-12.37 | It's an app where | founder + two **3D phone mock-ups** floating right | A-roll + UI | literal |
| - | 12.37-12.50 | | burger **bursts out of the frame** (particle/scatter, ~4 frames) | transition | - |
| 9 | 12.50-14.25 | you take a picture of your food | burger on white, **scan-corner brackets** close in, "Calculating..." + progress bar | UI mock | literal demo |
| 10 | 14.30-15.45 | it will tell you how many calories it is | white card "this burger has / **310 calories**" typing on | typography | literal result |
| 11 | 15.50-18.05 | Much simpler than ... MyFitnessPal | founder, plain small captions | A-roll | - |
| - | 18.05-21.0 | | black; "extproduction" wordmark types on with purple glow | agency logo | - |
| - | 21.0-30.2 | | black, faint "@extproduction" | dead tail | - |

B-roll/graphics share of the 18 s: ~30% full-screen (logo, UI, result card) + overlays on most A-roll shots.

### 5/6. Text and captions
- Host lines: words placed in the **empty space beside the head**, mixed sizes (key word 2x: "money", "make?", "you?",
  "it?"), "money" in a warm pink-orange gradient (#C1795F sampled) with glow. Founder lines: small white sentence-case
  1-3 words under the face; numbers big. Font: SF Pro / Inter-like (judged). Words fade/slide in over ~3 frames with blur;
  the previous line fades as the next arrives.
- No lower thirds. Agency logo outro + watermark in the tail only.

### 7. Transitions
white flash between speakers (3 times; 2-frame ramp, 5-7 frames total), banknote wipe, particle burst into the product,
blur-fade logo reveal (~20 frames), slow push-in on the host (~1.0 -> 1.1 over 1 s).

### 8. Sound
- Music: **~120 BPM** beat (autocorrelation on the music-only tail, measured), continues under the logo; music-only tail
  -25.5 dBFS RMS vs -12.6 for the speech section, i.e. roughly 13 dB under (if it was not ducked; judged).
- SFX (spectrogram): low **sub swell** under the first white flash (0.8-1.45); bright tonal "sparkle" 2.4-2.9 on the
  $1,000,000 (cash-like, medium); **big sub impact** 3.25-3.55 on the banknote wipe (RMS -6.7 dBFS, the loudest moment,
  high); shimmer at 9.8 on the logo reveal (medium); **rising sweep** 12.37 on the burger burst and 14.2-14.45 into the result
  card (high); kick on the logo at ~18.45.

### 9. Pacing
11 shots in 18.05 s = **36.6 shots/min, median 1.42 s**; 65 words / 17.9 s = **218 wpm**.

### 10. How it is made
Agency motion-design (After Effects, 3D phone mock-ups, particle money). Built for a 16:9 feed and letterboxed into 9:16
(`crop=360:204:0:218` measured): the 9:16 frame is 68% black. Not a format to copy; the product-UI language is.

---

## R3 - @jackhneel, Chris Camillo (38.6 s)

### 1. Transcript (whisper-large-v3)
```
How[0.00] did[0.16] you[0.32] turn[0.48] 20K[0.84] into $80[1.48] million?[2.26] I'm[3.16] reading[3.40] all[3.86] of[4.46]
the[4.62] world's[4.70] communications[5.14] in[5.70] real[6.28] time.[6.56] And[7.02] almost[7.14] all[7.60] of[7.88] it[7.96]
is[8.04] comments[8.16] on[8.56] TikTok.[8.78] How[9.24] many[9.36] comments[9.54] have[9.98] you[10.16] read[10.28] on[10.42]
TikTok?[10.54] Eight[11.22] or[11.36] nine[11.48] years[11.70] worth,[12.12] four[12.66] hours[12.76] a[13.12] night,[13.26]
each[13.90] night,[14.12] thousands.[14.76] Wall[15.66] Street[15.94] hates[16.06] it.[16.36] They[16.66] hate[16.76] it[17.02]
because[17.16] I[17.50] believe[17.98] I'm[18.24] at[18.44] roughly[18.56] 70%[18.88] annualized[19.28] returns[20.40]
average[20.96] over[21.42] the[21.74] past[21.86] 17[22.06] years.[22.46] I[22.38] still[23.32] feel[23.54] like[23.76] my[23.88]
biggest[24.04] trades[24.48] are[24.82] probably[24.96] ahead[25.54] of[25.84] me[26.02] because[26.00] of[26.80] what[26.98]
AI[27.12] is[27.40] gonna[27.58] do.[27.68] But[28.10] OpenAI[28.24] and[28.78] Meta[29.20] and[29.52] Apple[29.80] and[30.16]
Amazon,[30.52] obviously[31.80] Tesla,[31.82] are[32.64] all[32.72] developing[33.18] humanoids.[33.78] Who[34.82] would[34.92]
you[35.04] bet[35.16] on?[35.28]
```
106 words.

### 2. Storytelling
Hook 0-3.1: **the host asks the money question** ("How did you turn 20K into $80 million?"). The answer is deliberately
oblique ("I'm reading all of the world's communications in real time") - a curiosity gap, not an answer. Proof 9.3-23.2
(years, hours a night, 70% annualised over 17 years). Turn 23.2-34.8 (AI, humanoids). **Ending: an open question**
("Who would you bet on?") answered by **2 s of the guest silently thinking**, no captions, then black. Caption on the post:
"COMMENT 'CHRIS' FOR THE EP" - the open ending feeds the comment bait (364 comments on 2.4K likes, 15%, measured).

### 3. A-roll (by eye; cut list measured at scene>0.08)
Two cameras, both full-bleed: host (teal wall #283C40 sampled) and guest (charcoal). 13 shots:
0-1.03 host wide | 1.03-3.13 host **punch-in ~1.3x** (glitch transition) | 3.17-7.03 guest medium | 7.03-9.27 guest
**close (hard punch-in on "And almost")** | 9.27-11.20 host | 11.20-15.60 guest | 15.60-17.93 host (on "Wall Street hates
it"; could be a listening cutaway - speaker not verified) | 17.93-23.23 guest close | 23.23-28.13 guest medium
(**zoom-blur out, ~3 frames**) | 28.13-32.53 guest close | 32.53-34.77 guest medium | 34.77-36.00 host "Who would you
bet on?" | 36.00-38.07 guest, silent reaction | 38.07-38.63 black.
**Punch-ins are hard cuts at sentence starts** (7.03, 17.93, 28.13), alternating medium/close every 4-5 s.

### 4. B-roll
**None.** 0% of runtime. Every bit of "illustration" is done by the captions.

### 5/6. Captions (the whole show here)
- Sentence case, white, a neo-grotesk (Inter / SF-like, judged), soft drop shadow; 1-3 words at a time at **~55-62% of
  frame height** (chest). One word per group is **2x size** with its helper word small above or below ("in / REAL TIME",
  "4 hours / WORTH", "BIGGEST / trades", "developing / HUMANOIDS", "and / APPLE").
- Money in **neon green #5CE64F** (sampled), bold italic with glow ("$80,000,000"); "$20,000" white above it, which fades
  and drifts up as the green line lands (2.13-2.40).
- **Counters**: 8 -> 9 ("9 or years"), 13 -> 14 -> 15 -> 16 -> 17 one step per ~3 frames (22.1-22.7), "1000's".
- **Weight/style morph**: "humanoids" arrives thin regular (34.1) and morphs into heavy italic in ~3 frames.
- **Letter-scramble** reveal: "o t" -> "wor h" -> "worth" (12.2-12.4, ~3 frames).
- In: fade + blur over **2-3 frames** (0.53-0.63 "turn"). Out: fade over 2-3 frames as the next arrives.

### 7. Transitions
digital **glitch / datamosh** 0.90-1.20 (**9 frames**, RGB blocks) into the first punch-in; **push-slide left**
2.97-3.13 (**~5 frames**) from host to guest; hard punch-in cuts; **zoom-blur** 23.20-23.30 (3 frames); cut to black 38.07.

### 8. Sound
- No clear music bed under the speech (no tonal lines in the word gaps I zoomed, JUDGED, low confidence).
- **Closing tension bed**: from ~35.5 (right after the question) a sustained tone ~0.6 / 1.4 kHz + rumble under the
  silent reaction (-29.8 dBFS RMS), ending with a **low boom on the cut to black at 38.07** (high confidence).
- Glitch noise burst on the 0.9 s glitch (medium); HF tonal glitter 2.5-3.0 under "$80,000,000" (medium).

### 9. Pacing
**13 shots / 38.07 s = 20.5 shots/min, median 2.24 s**, longest 5.3 s (guest close, explaining 70%). 106 words / 35.3 s =
**180 wpm**. Captions change every ~0.4 s.

### 10. How it is made
A podcast house template: consistent caption system with per-word rules (numbers big, money green, punch-ins at sentence
starts). Could be AE or a high-end caption tool with manual keys; the counters and morphs are hand-keyed. Nothing AI.

---

## Hooks, first 3 s, frame by frame

**R1** (30 fps, `_strips/r1_hook_0-2.jpg`, `r1_hook_2-3.5.jpg`)
- f0 (0.00): Chris full-bleed, eyes down, no text.
- f2 (0.07): "the" fades in at ~45% height, right of centre; f7 "thing" lands one line below, offset right (a staircase);
  f12 "that" a third line. Small white bold lower-case.
- f17-19 (0.57-0.63): the stack blurs out.
- f19-28 (0.63-0.93): the whole A-roll scales down into a **rounded-corner card** on #DEDCDD paper (ease-out); "completely"
  fades in on the card over 3 frames.
- f37-41 (1.23-1.37): the card **whips off left in 4 frames** while "switched" and an **MRI brain** push in from the right
  (whoosh in the spectrogram here).
- f41-59: brain slices rotate; dark small words swap one at a time above it: "switched", "my", "mindset".
- f60-67: "mindset" blurs out; f68-69 the brain slides off left in 2 frames.
- 2.30-3.10: plain paper, one word at a time: "when", "I was", "a young", "lad". 3.13: hard cut to a night windshield.
- Sound: voice from frame 0 over the bed; whoosh at 1.2.
- **Why it works (judged):** the line promises a life lesson; by 1.3 s the picture has changed 3 times and the A-roll
  itself became an object. The viewer reads "premium edit" before the sentence ends.

**R2** (30 fps, `_strips/r2_hook_30fps.jpg`, 16:9 area only)
- 0.00-0.10: host, slow push-in begins; "How" fades in (blur) beside his head at f3.
- 0.13-0.40: "much" small, then "money" big with pink-orange glow under it; 0.63-0.77 "do you" and big "make?" arrive while
  "How much money" fades left.
- 1.07-1.33: **white flash** (f32-33 ramp up, hold to f39, f40 back).
- 1.33-1.70: founder, "I make" small; 1.77-2.10 "$1,000,000" types on digit by digit; **2.17-3.40 banknotes fall** across
  frame; 2.93 "per month" small below.
- Sound: sub swell 0.8-1.45 into the flash; sparkle on the money.
- **Why:** an absurd number answered in one line, then "I'm 17".

**R3** (30 fps, `_strips/r3_hook_30fps.jpg`)
- 0.00-0.47: host wide; "How" f2, "How did" f7, "How did you" f11 (fade-in per word, ~2 frames).
- 0.50-0.53: line clears; "turn" fades in big over f16-19.
- 0.90-1.20: **glitch/datamosh, 9 frames**, into a ~1.3x punch-in; "$20,000" appears inside the glitch.
- 1.60: "into" small under it; 2.13-2.40: **"$80,000,000" neon-green italic** rises in, "$20,000" fades and drifts up.
- 2.97-3.13: frame **pushes off left (5 frames)** onto the guest.
- **Why:** two numbers on screen tell the story before the answer; green = money.

## Endings, last 5 s

- **R1** 55.4-60.37 (`_strips/r1_10fps_55.jpg`, `r1_10fps_56end.jpg`): A-roll with big "have" -> "have" blurs (55.5-55.7)
  -> A-roll dissolves to paper in 9 frames -> "the", "life" (big), "of", "that", "person", "has" (big) build a stacked
  lock-up, the frame drifting down as lines are added and older lines greying out -> lines leave top-first until only
  **"has"** is left (58.7) -> "has" fades in 4 frames -> paper fades to black over ~35 frames. Music low-passed and fading
  from 57.1. No CTA, no logo, no handle.
- **R2** 13.05-18.05 then tail: burger scan -> "this burger has 310 calories" -> founder plain captions -> hard cut to
  black at 18.05 -> agency wordmark 18.3-21 -> 9 s of black with a faint handle. (A bad ending to copy.)
- **R3** 33.6-38.63: "developing HUMANOIDS" -> host "Who would you bet on?" -> guest looks away, thinking, 2.07 s, **no
  captions** (the question text fades 36.2-36.4), tension tone -> boom on the cut to black at 38.07, 0.57 s of black.

## Colour and grade

| reel | palette (sampled) | grade (judged) |
|---|---|---|
| R1 | paper **#DEDCDD**, near-black text, white text on footage, orange accent **#F9A32F** on one shot and the glow after it | warm filmic teal-orange, soft blacks on stock; archive with CRT scanlines + magenta; flashback B&W |
| R2 | studio near-black, white, money gradient **#C1795F**, purple glow pill **~#9085AF**, product cards pure white | moody dark studio, high contrast |
| R3 | host teal **#283C40**, guest charcoal, white captions, money green **#5CE64F** | natural, slightly desaturated, crisp |

---

## RECIPE - "the level" in numbers

**Structure**
1. Hook in the first 1.5 s = the most promising line, mid-thought, PLUS at least 2 picture changes before 2.5 s (R1: A-roll
   -> card -> graphic by 1.3 s). If the line has a number, the number is the hook graphic (R2, R3).
2. Picture change every **~1.1 s median** through setup and problem (R1 40.5 shots/min). Floor for a no-footage clip:
   **20 shots/min** from 2 cameras + punch-ins (R3).
3. Return to the face for **0.6-1.6 s** between B-roll runs (~every 3-6 s). Hold the face **only at the payoff**, 6-9 s, no
   cuts, big key words.
4. A concept with parts gets a **visual motif** (R1: 3 cards be/do/have), shown at setup and **physically transformed at
   the turn** (the cards flip). Repeated words get the **same** visual each time (R1: same paper card for "every single
   morning", same rotating ring for "constantly waiting").
5. End on the payoff word alone (R1 "has") or on an unanswered question + silent reaction (R3). Last word held ~2 s,
   then a fade to black of ~1 s. No CTA card.

**B-roll**
6. ~70% of runtime off the A-roll in a story clip; every shot under 3.1 s except the payoff A-roll.
7. Literalness ladder, used in this order: noun-literal (job -> empty office) > pun-literal (switching -> light switch) >
   number (3:30 -> clock) > proof (the named person's own video) > metaphor (be -> flying man) > mood (stock of a
   person looking out). Mood is allowed only between literal shots.
8. Breath cards: a flat paper colour (#DEDCDD) with ONE small dark word at a time, 0.6-1.0 s, between B-roll runs.
9. Flashback / quoted-person treatment: B&W in a rounded card + timecode tag; archive with CRT scanlines.

**Type**
10. Two families: a geometric bold sans + a serif italic for 1-2 accent words per clip.
11. Small words ~3.5% of frame height; key word fitted to **~41% of frame width** (short word = huge). One key word at a time.
12. Word in: 1-3 frames (fade + slight blur). Word out: blur-out 5-6 frames. Swaps: one word replaces the last on cards.
13. Text lives IN the shot: on the floor in perspective, along a line in the picture, arched over a head, as a rotating ring,
    behind a subject/object (matte), colour-matched to the shot's accent.
14. Counters for every number (3 frames per step); money in one accent colour (R3 green).

**Motion**
15. Transitions in frames: whip/push 4-5, glitch 9, white flash 5-7 (speaker changes in Q/A), zoom-blur 3, dissolve 9,
    end fade 30-35. Hard cuts are still the majority.
16. Punch-ins on the A-roll as hard cuts at sentence starts, ~1.3-1.4x, alternating every 4-5 s (when there is no B-roll).

**Sound**
17. A music bed under everything (R1) or none + a closing tension tone (R3); **low-pass and fade the bed over ~3 s after the
    last word**; a boom on the cut to black.
18. SFX only where the picture has a physical event: whoosh on a whip, ding on doors, click on a switch, blips on cards,
    sub impact on a wipe, riser into a reveal. Most hard cuts have no SFX.

---

## What our engine (`system/projects/ai-story-kit/podcast.py`) lacks to reach this level

Read in full 2026-11-26. It is a stills-and-overlays engine on top of one full-bleed cut: `photo/still/inset/kinetic/
punch/map/geo/sides/flag` overlays, a FLASH montage, light leak, whip blur, OPEN zoom, name tag, optional HEADLINE,
an always-on SOCIAL ACCORDS wordmark, captions (80 px Helvetica sentence case at y=1150 + one Anton key word, max one per
3.5 s), one music file with gain keyframes, ~12 generic SFX. Concretely missing:

1. **No video B-roll at all.** Every OVER kind takes an image (`img`). R1 is ~70% MOVING footage (stock, archive, film).
   Needed: an `OVER` kind `("video", {"src", "in", "pos", "speed"})` cut to word times, plus a stock/archive search step.
2. **No pacing target.** B-roll exists only where a human wrote an OVER entry; nothing drives a picture change every ~1.1 s
   or checks shots/min. Needed: a planner that assigns a visual to every 0.6-3 s span and reports shots/min and median shot.
3. **No text-in-scene.** Missing: perspective text on a plane (CSS 3D transform per shot, `perspective` + `rotateX/Y` from
   a hand-set 4-point corner pin), text **behind a subject** (needs a per-shot matte; `makecut.py` cut-outs exist for
   stills only - none for video), **arc text** and a **rotating text ring** (SVG `textPath`, trivial in HyperFrames).
4. **No paper "breath" card** (#DEDCDD, one dark word at a time) and no A-roll-as-object: shrinking the speaker into a
   rounded card, a B&W card with a timecode tag, stacked rounded VIDEO cards that shuffle/flip (inset is a still polaroid).
5. **No motif / callback mechanism.** Nothing lets a visual be defined once and reused/transformed at the turn
   (R1's 3 cards, the repeated paper card, the repeated rotating ring).
6. **No number counters.** Rulebook section 8 type 2 asks for them; R1/R2/R3 all use them (15->18->20, 16->17, 13->17,
   $1,000,000 type-on). Needed: a `count` caption kind keyed to the spoken number, 3 frames per step.
7. **Caption motion is a 1-frame cut-on only.** Missing: per-word build within a phrase, blur-in 2-3 frames, **blur-out
   5-6 frames**, word-swap on cards, weight morph (thin -> heavy italic), letter-scramble, the previous line greying and
   drifting up as the new one lands.
8. **Key-word sizing caps at 230 px.** The references size the key word to ~41% of frame WIDTH (a 2-letter word ~290 px
   tall at 1920). In Tal's Anton uppercase that means `fs = fit(width 440 px)` with no 230 cap for short words.
9. **One accent colour (gold #FACC27), one sans + Anton.** Missing: a per-video 4-colour palette from the footage
   (rulebook section 3), colour-matched captions on a shot, a money/number accent, and a serif-italic accent face (rulebook
   section 4; R1 "minutes / away / mindset").
10. **Transitions missing:** card shrink, whip-off/push-slide (4-5 frames, the scene moves, not a blur overlay), glitch
    (9 frames), white flash between speakers (we only flash at frame 0), zoom-blur (3 frames), particle/scatter burst,
    object wipe, dissolve to paper (9 frames), fade to black (30-35 frames). We have light leak, whip-blur overlay and wash.
11. **No punch-in logic on the A-roll.** `CROPS` allows several crops, but nothing cuts 1.3-1.4x at sentence starts or
    alternates medium/close every 4-5 s (R3), and OPEN zooms only once at frame 0.
12. **Sound design is generic.** SFX names are whoosh/thud/pop/riser/shutter/swish/marker/shimmer/impact, and captions add a
    `thud` on every big word. Missing: picture-literal foley (ding, click, card blip, cash), a bed that **low-passes and
    fades ~3 s after the last word**, a tension tone under a silent reaction, a boom on the final cut. And there is one
    music file (`music_lo.wav`) for every clip; rulebook section 15 wants 10 candidates.
13. **No ending device.** The engine stops at the cut with the wordmark still up. Missing: end-on-the-payoff-word lock-up
    (build then strip to one word), the silent-reaction ending, fade to black. (Tal's top-right logo rule stays; the refs
    carry none.)
14. **No product/UI mock component** (R2: scan brackets, progress bar, 3D phone mock-ups, glass pill caption, logo reveal) -
    the language for "it's an app where..." lines.
15. **No VFX layer** (falling banknotes, particles) and no archive treatments (CRT scanlines, B&W + timecode); we have
    halftone only.

### Where the references disagree with the rulebook (`formats/podcast-rulebook.md`)
- **Lower third / name tag (rulebook section 5): none of the three uses one.** R1 names the quoted person by putting his
  name as the caption on his own footage. Keep the rulebook's lower third for unknown speakers, but it is not part of "the level".
- **Words per caption (rulebook section 6: 6-8 words): the references show 1-3** (R1 often one word at a time). Tal's own
  caption style decides; the refs argue for fewer.
- **Hook layout (rulebook section 5: speaker in the upper half, hook type in the lower half):** R1 does not do this, it turns
  the A-roll into a card; R2 puts type beside the head; R3 puts it on the chest. None splits the frame.
- Everything else lines up: two type families, accent colour, B-roll tied to the words, counters for numbers, clean A-roll
  for the payoff, SFX on events not on every word, music under the voice.

## Files
- `DF9yw4iJQez.mp4`, `DRU02LVElei.mp4`, `DNArQJmOnvT.mp4` + `.info.json` (360x640 references - analysis only)
- `_work/<id>/` - large-v3 words.json, shots.md, sheets
- `_strips/` - 2/10/30 fps strips, closing-framing comparison
- `_sound/` - spectrograms (full and zoomed), `r1_bands.npy`
- `_accounts/` - the empty embed pages (why the account study is missing)
