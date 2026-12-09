# "THIS IS TAL" — THE THIRD-PERSON DAY-ONE INTRO (anyway.julia, DZ8Jt1fA6ji)

Tal, 2026-11-27, pasting `instagram.com/reel/DZ8Jt1fA6ji`: *"can u recreate this exact video with my story, this is tal
and he has 0 followers, but he is on a mission to travel the world with 0 dollars, no plan."*

**When:** the series intro / "day 1" post of a page that starts from nothing. The creator narrates HERSELF in the third
person ("This is Julia. She started this blog from scratch"), lists what she doesn't have, then what she does, then the
plan, then "no idea how this ends, but she's going to try anyway". 51.9K likes, 752 comments (2026-06-23 post, caption
"day 2/365 of becoming an influencer so I can move to London"). Travel builds still follow `no-money-travel.md`.

Reference files: `assets/references/ig-2026-11-27/` (reel + info.json, `study/` = shots.md, words.json, demucs stems,
`look/` = 0.5 s contact sheets and full-res text frames, `account/` = 4 more of her reels with transcripts).
First build: `system/projects/zero-dollar-recreate/` (`build.py`, `shots.json`, `script.txt`).

## Measured

| | |
|---|---|
| length | 38.52 s, 720x1280 IG copy, 30 fps |
| shots | 19 real (the detector's 24 include two 0.1-0.2 s artifacts and three in-shot moves). **29.6 cuts/min, median ~1.9 s**, longest 3.43 s (the opener) |
| cut rule | **every cut is on a phrase onset of the voice**, never on a beat (there is no music). Shot = one phrase of 1-9 words |
| voice | her own voice, third person, calm, 110 words = 2.86 w/s overall, almost no pauses between sentences |
| music | **none.** Demucs leaves a near-silent stem (mean -39 dB): voice + a few SFX only |
| SFX | sparse and real: soft pops when a sticker/card appears (~-30 dB), a click on the goofy selfie (7.0 s, -20 dB), the loudest is the body landing on the bed (13.1 s, -16 dB), a pop on "a plan:" (30.0 s), two footsteps on the POV walk (33.3 s), a tap on the Follow button (37.2 s). Her own tutorial (`DfwTTR2gL5A`): "unexpected sounds instead of the usual clicks", and she splits breaths out of the VO so it sounds like one breath |
| grade | natural phone colour; one shot goes B&W -> colour on "a dream" |

## The layout devices (in order of appearance)

1. **Name behind the subject.** 0-1.5 s: she stands in the middle of a street; "this is" small blue, then **"Julia" huge
   white BEHIND her body**. Her tutorial `DfMbDEogOLh` explains it: duplicate the layer, remove the background, text between.
2. **Profile card pop** (her real IG header: avatar, "4 posts 14 followers 8 following", bio) at 2.5 s, again at 10.5 s
   ("just 14 followers"), and at the END over the last shot, where the **Follow button turns to Following** (37.2 s, tap SFX).
3. **White page + object**: a silver CRT TV whose screen is black for ~0.9 s then switches on with a clip (3.4 s); a
   rounded-corner photo card (9.1 s, 29.2 s, always a slightly funny animal/lonely shot); a blue folder icon with a star and
   a tiny serif label (20.3 s). White is (253,250,254).
4. **Black page + letterbox panels**: one full-width panel ~600 px tall (22.6, 24.9, 34.7 s), or two stacked panels where
   the second appears on the next phrase and both shrink ~15 % on the last word (17.7 s).
5. **Full-bleed shots** for the rest: an upside-down goofy selfie, hands taking a book, lying on grass with the phone, a
   bed jump with an **echo trail** (frame blending), plane window, the landmark with **sparkles** on the city name, a
   static shot with **month names flipping** top-left (time passing), POV feet, walking away.
6. **Stickers**: a yellow star on a key word, a white tilted bubble ("146K followers", the dream number), sparkles.

## Type

- Two faces only: a **bold geometric sans** (Montserrat/Poppins Bold) and a **serif italic** (Playfair-like). Colours:
  **blue (119,170,225)** and white. No outline; a soft shadow only on footage.
- **Word-by-word, on the voice**: each word or 2-word group pops in at its onset (~4-frame pop) and the line BUILDS into
  a stacked composition; a new sentence clears the page. Sizes vary per word: the key word is huge (200-330 px on 1080),
  connectors are small serif (65-90 px). Lowercase throughout except names.
- Text sits mid-frame (y 400-1300 of 1920), around the subject, never a subtitle strip.

## The script shape (keep the structure, swap the facts)

"This is X. X started this page from scratch. / Having heard somewhere you need A and B to make it, whatever that means,
X has none of that. / Just N followers and an internet full of people who've apparently already done it. / What X does
have is a dream to ... / ... and one day ... PLACE. / And X's got a plan: ... posting the whole thing here, and see where it
takes X. / No idea how this ends, but X's going to try anyway."

## The account (studied 2026-11-27, 4 more reels in `account/`)

`DgIQe9LAaJE` (Japan day 1, first person, same type system, stacked panels, emoji stickers), and a 3-part CapCut tutorial
series on her own tricks: freeze-frame hook (`DfMbDEogOLh`), pop-out box (`DfedsMTguHD`), sound (`DfwTTR2gL5A`). Same look
on every reel: blue + white, sans + serif italic, panels on black, cards on white.

## Built for Tal (2026-11-27, V1 preview, not yet approved)

`zero-dollar-recreate`: his TAL VOICE (take E settings, speed 1.0, pauses trimmed) runs 31.8 s against her 38.5 s; every
cut lands on the same line as hers, so the edit is the same, just tighter. Shot map and reasons per shot: `shots.json`.
"0 followers" and "no money / no plan" are Tal's own framing (PRIVATE-RULES "$0" note: never a catchable figure).
