# ig-DeKdfwTIlWS - study (2026-12-27)

Tal, 2026-12-27, about `@thesocialaccords` reel DeKdfwTIlWS (6 Oct 2026, 27.6K likes): *"Watch this video frame by frame, every
single caption, color grading, sound effects, every single sound design ... Literally recreate it."*
It is his own interview (IMG 9268-9276), cut by another editor. Every number below was MEASURED: each shot was found in our own
clips by sound, its zoom by matching picture points, the colour by comparing the same pixels before and after.
Use it for: two people of different faiths walking side by side, one phone, chest-up, a warm Q&A. Build kit: section 8.

## 1. Shape (80.5 s of film + the gold ending)
Hook = the walk-up itself ("Excuse me" twice, no title, no logo) -> "are you Jewish?" "No, I'm Muslim." by 3 s -> the question of the film at
4.8 s ("Do you think Jews and Muslims are similar?") -> payoff line at 6.8 s ("WE'RE COUSINS") -> three quick things in common (God,
fasting, charity) -> shared prophets -> the hard question ("can't live together PEACEFULLY?") -> full silence, a joke, both laugh ->
light flash -> the serious half ("we're human beings") -> his mission -> "Thank you, brother." -> flash -> gold logo.

## 2. Cuts
31 shots, 0.47-8.9 s, median 1.8 s; first half 1.6 s, second half slower (up to 8.9 s) as it turns serious. All hard cuts. Words run on
unbroken across a cut: only the framing jumps. NO moving zooms: every shot is one fixed crop. Sound and picture always cut together.

## 3. Framing: three sizes from one phone clip
Wide 1.0-1.3x (both), single 1.4-1.6x, tight face 2.0-2.9x (one 3.6x). Whoever speaks gets the tight face; go wide for laughs, a question
to both, or a touch. The face stays in the upper middle (eyes at 35-42% of the height) so captions sit on the chest. Straighten 1-2 degrees where the phone was tilted.
Needs 4K originals: a 2.9x crop of a 720p copy is soft.

## 4. Captions
- English: Helvetica-type BOLD, white, sentence case with punctuation, 1-5 words, centred, capital height 61 px on 1080x1920, letters on a
  line at y 1219 (63%). Soft dark shadow down-right (5,6 blur 14), NO outline, NO box. Pops on with the first word, off with the last; no animation.
- Gold #FFBA00 on the word that matters: Muslim, Jewish, Christian, GOD, COUSINS, Moses, Abraham, Quran, Torah, Muhammad, together, positivity.
  CAPS only for the punch (GOD, COUSINS, PEACEFULLY).
- Foreign term = a big gold word in caps: TZEDAKA 101 px, ZAKAH 122 px, HAVE? 82 px (white).
- Arabic line underneath, always: yellow #F3F719, medium sans, about 40 px letters, y 1314-1363 (70%). It holds the WHOLE sentence while the English chunks change.
- "EXCUSE ME": bold ITALIC caps, 101 px, 780 px wide; first one high (y 503-608), second one low (y 1170-1274).
- "Screw them" has NO caption: the joke lands on the faces.
- We use Inter weight 850, tracking -0.013 em (closest free face here; same width within 2%) and Segoe UI Bold 59 px for the Arabic.

## 5. Big words behind the heads (one place only: 12.4-15.2 s, on the widest shot)
"WE DO / RAMADAN" -> "DAYS / 30" -> "YOU HAVE / YOM KIPPUR". Small gold serif italic line over a huge white bold word (113-134 px capitals); the
30 is 436 px, gold, fading to nothing at the bottom. Each rises about 150 px and fades in over 10 frames, slowing at the end; out in 5-10 frames.
People are cut out so the words sit behind them. No normal English caption while they are up; the Arabic stays.

## 6. Colour
One look on all shots: blues lifted, shadows teal-navy, reds a little down in the shadows, greens a touch muted, skin warm, highlights clean, a bit brighter.
`look.cube` in the kit is the measured look (typical miss 1.5 levels of 255). It was made on a sunny phone clip: check skin before using it elsewhere.
Two light flashes only (38.7-39.5 s, 80.2-81.1 s): magenta from the right -> white-green -> clear. First = joke to serious. Second = into the logo.

## 7. Sound
| time | what |
|---|---|
| 0-1.9 | low hit + rising whoosh with a bright shimmer, peak as he turns round |
| 3.5-7.5 | no music: only voices, for "are we similar?" "we're cousins" |
| 7.5-32.5 | light plucked beat, about 60 a minute with clicks between, 12-14 dB under the voice |
| 32.5-36.2 | beat drops out, two held chords under the hard question |
| 36.28 | one comic "huh" sound, 0.35 s, as loud as the voice, then full silence for "Screw them" |
| 37.6-39.1 | the same riser into the light flash |
| 39.3-50.8 | very soft single notes |
| 50.8-80 | warm strings, slow swell, fading under the logo |
Voices stay natural (street left in, everything about 5 dB louder and even). The whole reel sits at -14 LUFS.

## 8. Build kit
`system/social-accords/two-faiths-walk-talk/`: `plan.py` (cuts + captions), `shots.py` (crops, frame-exact), `letters.py` (all lettering, drawn in Edge),
`film.py` (words behind heads, captions, flashes, ending), `sound.py`, `compare.py` (side by side with a reference). For a new interview: write a new
`plan.py` + `zoom.json`; leave REF out unless recreating (it is only used for the flashes and frame matching).

## 9. Where it breaks the house rules, on purpose
Shots under 1.2 s, a colour look, no corner logo, music with strings. That holds when Tal asks for THIS style; the house rules stay for everything else.
The music in the reel is someone else's: use our own songs in the same places.

## Every shot (start frame at 30 fps, clip, clip second, zoom / centre x / centre y / tilt)
1. 0 (0.00-1.00 s) clip a 0.43 : 1.12 / 0.55 / 0.5 / 0
2. 30 (1.00-1.80 s) clip a 1.43 : 3.6 / 0.414 / 0.52 / 0
3. 54 (1.80-2.97 s) clip a 2.23 : 2.19 / 0.515 / 0.524 / 0
4. 89 (2.97-3.73 s) clip a 3.40 : 2.9 / 0.41 / 0.518 / 0
5. 112 (3.73-7.47 s) clip a 4.16 : 2.19 / 0.484 / 0.523 / 0
6. 224 (7.47-8.30 s) clip a 9.49 : 2.8 / 0.594 / 0.536 / 0
7. 249 (8.30-10.13 s) clip a 17.06 : 1.14 / 0.494 / 0.555 / -2
8. 304 (10.13-11.87 s) clip a 22.76 : 1.77 / 0.522 / 0.551 / 0
9. 356 (11.87-15.17 s) clip a 24.50 : 1 / 0.5 / 0.5 / 0
10. 455 (15.17-15.63 s) clip a 27.80 : 2.15 / 0.5 / 0.558 / 0
11. 469 (15.63-19.23 s) clip a 50.73 : 1.46 / 0.41 / 0.581 / 0
12. 577 (19.23-20.37 s) clip a 54.33 : 2.3 / 0.238 / 0.551 / 0
13. 611 (20.37-21.90 s) clip a 55.46 : 1.46 / 0.41 / 0.581 / 0
14. 657 (21.90-25.13 s) clip f 0.63 : 1.44 / 0.382 / 0.573 / 0
15. 754 (25.13-29.87 s) clip f 3.86 : 2.91 / 0.242 / 0.493 / 0
16. 896 (29.87-32.53 s) clip e 9.36 : 1.62 / 0.313 / 0.488 / 0
17. 976 (32.53-36.43 s) clip a 59.73 : 1.26 / 0.427 / 0.585 / 0
18. 1093 (36.43-37.77 s) clip a 63.63 : 2.9 / 0.311 / 0.537 / 0
19. 1133 (37.77-39.13 s) clip a 64.96 : 1.24 / 0.429 / 0.586 / 0
20. 1174 (39.13-43.00 s) clip a 79.50 : 2 / 0.258 / 0.529 / 0
21. 1290 (43.00-45.10 s) clip a 83.36 : 1.3 / 0.394 / 0.545 / 0
22. 1353 (45.10-48.80 s) clip a 87.00 : 2.35 / 0.211 / 0.499 / 0
23. 1464 (48.80-50.67 s) clip a 92.93 : 1.23 / 0.416 / 0.527 / 0
24. 1520 (50.67-52.03 s) clip g 0.00 : 1.1 / 0.462 / 0.5 / 0
25. 1561 (52.03-53.40 s) clip g 2.13 : 2.35 / 0.578 / 0.497 / -1.05
26. 1602 (53.40-57.93 s) clip g 4.89 : 1.19 / 0.466 / 0.54 / 1.3
27. 1738 (57.93-59.40 s) clip g 9.73 : 1.62 / 0.373 / 0.541 / 0
28. 1782 (59.40-60.67 s) clip g 11.73 : 2.3 / 0.229 / 0.485 / 0
29. 1820 (60.67-64.13 s) clip g 17.30 : 1 / 0.5 / 0.5 / 0
30. 1924 (64.13-73.03 s) clip g 22.43 : 1.53 / 0.376 / 0.502 / 1.2
31. 2191 (73.03-80.53 s) clip h 0.23 : 1.38 / 0.383 / 0.573 / 0
