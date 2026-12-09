# Split-screen debate / stream clip (two people, one exchange)

Tal, 2026-12-04, on the Myron Gaines x rabbi cut: *"We want to do like this - sometimes it zooms in ... pop in Jewish star,
and for Myron the crescent ... put a title card ... show for 3 seconds"*, then *"watch and listen to the sound effects
... when you pop in ... I like that editing style."*

Use for: a livestream, podcast or debate clip where two people talk from two cameras (or a side-by-side stream).
Build: `system/projects/myron-shabbat-reel/build2.py` (the first one, read it as the template).

## References (MEASURED 2026-12-04, files in `assets/references/pov-zoom-emoji-pops/`)
| | **Dfzp3JcqWK3** (@taliayoseph collab, Israeli woman vs a hooded streamer) | **Dghqs0VKheP** (Tal Oran, Iraqi Christian x Israeli on a call) |
|---|---|---|
| frame | 720x1280, 97.5 s; top half / bottom half, each a full-width panel, no band | 1080x1920, 100.9 s; same stack |
| full-screen inserts | hard cut to ONE person full-frame on a laugh or a punch line: her 2.3-3.6 s, him 7.0, 10.5-12 s; 14 scene changes in the first 45 s | fewer: ~12 changes in 100 s (one full-screen at 36 s, one at 68 s, a B&W insert at 48 s) |
| badges | round FLAG badges (Israel by her, Poland by him) pop in together at 0.5 s, slide out at ~2.3 s | a waving flag sticker by each person (Iraq, Israel), first 10 s |
| captions | heavy condensed ITALIC caps, white, 1-3 words, on the SEAM, small Hebrew line under | condensed caps (Bebas/Anton class), white, 2-4 words, on the seam, no outline, soft shadow |
| sound | a short tonal POP at 0.04 s (low+mid, ~0.4 s decay, no hiss) as the badges land; short transients on the cuts to full screen (6.6 s, 10.3 s) | not measured |

Audio was MEASURED (band energies, spectrogram), not heard: the pop is certain, what plays on each cut is a short transient
of some kind - matched here with a short whoosh.

## Tal's correction on V2 (2026-12-04) - overrides steps 2, 4 and 5 below
"Take out the Muslim and Jew emoji ... make the caption similar to my style ... [the title] doesn't look so good there,
take out that." So: NO identity emoji, NO title card over the footage, captions in his classic look (`render-caption.py`
style "classic", sentence case, on the seam). Kept: the stack, the full-screen cuts, the whoosh on each cut.

## The recipe (as built for V2)
1. Stack: guest half on top, the other below, each 1080x960. Crop OFF any stream overlay (chat, stats bar) - never paint it
   out (LESSONS, 2026-12-04: the camera reframes and a plate leaks text).
2. Title card 0-3 s in HIS plain Montserrat look (`make-title.py "<l1>\n<l2>\n*<gold line>*" out.png 62 montserrat plain`),
   upper half, clear of the seam: "A Rabbi Invited Myron Gaines / To Shabbat / *And This Happened...*".
3. Hard cuts to one person full-screen (9:16 crop of their half) on the punch lines and the laughs, ~1.5-6 s each, ~25% of
   the runtime; back to the stack after. A short whoosh (kit `whoosh-short`, -9 dB) lands ON each cut to full screen.
4. Identity emoji pop beside each person the first time they matter (star of David by the rabbi, star and crescent by Myron):
   0 -> 118% in 0.12 s -> 96% -> 100%, hold ~2 s, shrink out 0.15 s, kit `pop` sound on the landing.
5. Captions: Anton caps, white, dark outline + soft shadow, 2-7 words, centred ON the seam; split only inside a sentence.
6. Social Accords logo top right + the 1 s outro (`stamp-logo.py --width 170 --y 190`). Dialogue -14 LUFS, SFX under it.
