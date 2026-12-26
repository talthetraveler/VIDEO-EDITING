# ig-Dez7Jh-smFp — "The whole internet is at risk right now" (PHP vulnerabilities, chef analogy) (@saasflash / saasflash studio, 22 Oct 2026)

Measured 2026-12-05. **Done:** download (720x1280, **24 fps**), 2 fps sheet in full, 12 detail frames (`g1`, `g2`), 24 fps strips of
the kinetic type (`s1`), the waffle chart build (`s2`), the glitch open (`s3`), the login diagram (`s4`), the plate scene (`s5`);
Groq words; demucs split + `spec_music.png` + `audio.txt`.

## Numbers
| | |
|---|---|
| length | 86.2 s |
| likes / comments | 10,163 / 47 |
| cuts | only 13 hard cuts (**9/min**, median 4.4 s) — because it is ONE continuous motion-graphics world: the camera drifts and new elements animate in. Visual events (a new element, word or scene change) run at roughly one every 0.5-1 s |
| speech | 283 words, **197 wpm**, no gap over 0.35 s |
| loudness | -14.1 LUFS |
| voice | one male voice with a non-native English accent and grammar ("problem is in cook, aka PHP", "the cook gets a really large order"). Reads as the creator's own (or a clone of it), not a stock AI voice — unverified |

## Structure
1. 0.0 HOOK, alarm: "The whole internet is at risk right now." over a **glitching collage of real headlines** ("Government Websites Go Dark After AI-Discovered Flaw Sparks Security Scramble", "...affecting 70% of the internet", "World leaders warn of security flaws found in PHP") on a dark plexus/network background with orange nodes; RGB split, slice glitches, a fast zoom-out through the stack.
2. 2.5 escalation, proof per clause: "Japan's PM is tweeting" (dark tweet card), "the FBI issued an emergency warning" (FBI seal, then a black **alert card** "CRITICAL VULNERABILITY ALERT / CVE-2026-109618 / CVE-2026-109619 / PHP Core / CVSS 9.2" with an orange rim), "countries are switching off their websites" (stacked web pages).
3. 8.6 the cause: "All because of two massive vulnerabilities in PHP" — the PHP elephant logo, two black tiles "1" "2" joined by orange dashed lines to an orange chip "9.1 Critical".
4. 12.1 scale: "70% of the internet runs on PHP" — a **10x10 waffle chart** builds in a diagonal wave (s2), fills orange to "65%"/"70%", label "Runs on PHP".
5. 16.8 the pivot question, kinetic type: "So what the f**k is happening?" (s1).
6. 18.4 the basics, UI diagrams: "Website" chip -> "Dynamic" -> a Log in card -> "Welcome back, Olivia" -> a payment form -> the request/response chain Login -> php -> Welcome (s4).
7. 30.0 THE ANALOGY (music restarts): a flat 2.5D kitchen, a **stick-figure chef** with a hat; a hooded hacker with binoculars peeks in; numbered orange circles "1" "2" mark the two problems; an order ticket; pizza with the wrong toppings ("cooks whatever's put in front of him"); dirty plates in the sink ("forgets whether it was washed"); a grey top-down figure eating off the dirty plate ("same dirty plate").
8. 50.2 the mapping: "Now that kitchen is memory, and cook is PHP" — icons labelled Memory / PHP / Requests on one row.
9. 53.2 the attack, inside the analogy: giant order, a fake "Pay with Stride" checkout, the hacker's own order, the plate now labelled "olivia@gmail.com" with a dashed orange leader line ("your email ID and passwords left behind").
10. 76.2 the reassurance + the twist: a "Recipe / Your website" card with three ticks (Clean code / Secure / tested) and "Perfect" — "your recipe can be perfect, but problem is in cook".
11. 83.9 end: the opening headline collage returns, blurred, behind "Which is why all this **panic**." Music stops ≈ 82 s; the reel ends on the line (no outro card).

## Look (measured)
- **World:** a warm grey paper backdrop with a strong vignette (centre **#E0D8D0**, edges **#A09890**), soft long drop shadows under every element (light from top-left), so flat graphics read as paper cut-outs on a table.
- **Palette:** orange **#E07818 to #F08828** (accent, numbers, chips), near-black **#1E1E1E** tiles, white cards; nothing else. The PHP logo keeps its own purple.
- **Two caption systems at once:**
  1. **Subtitle chip:** the current 1-2 spoken words in white on a small black rounded chip (**#181818**), **≈ 1.5% cap height, centred at y ≈ 86.5%**, swapped hard on each word or pair. Always on.
  2. **Kinetic type:** the key phrase typeset in the scene, **Inter / Satoshi-style grotesk regular**, each word on its own line, offset like a staircase (each line indented ≈ 1 word right of the last), words cut on in sync with speech (≈ 1 word per 3-5 frames at 24 fps), the key word **bold italic orange, ≈ 1.3x bigger** ("f**k", "whatever's", "Dirty", "panic").
- **Motion:** a constant slow camera drift / push-in (≈ 1-2 px a frame), elements arrive with short eased moves and scale-ins (the waffle squares grow in a diagonal wave, ≈ 1 frame of delay per diagonal, s2), illustrations "boil" slightly (re-drawn every 2 frames). Scene changes are mostly camera moves across the same paper world, not cuts.
- **Illustration style:** flat 2.5D vector props with soft gradients (stove, pot, sink, monitor), stick-figure chef with a big smile, a half-realistic grey top-down person; very likely AI-assisted stills animated in After Effects-type software.
- **Glitch open (s3):** headline screenshots stacked in depth, RGB channel split (red/cyan fringes), horizontal slice offsets, a quick zoom out, on a dark network graph.

## Sound (`spec_music.png`)
- A melodic, mid-tempo electronic bed (≈ 123 BPM, plucks and pads 600-2700 Hz), **≈ 13.5 dB under the voice**, steady.
- **Music stops dead at 29.4-30.3 s** and restarts with the analogy — the silence marks "now listen to this simpler version".
- Music ends ≈ 82 s, before the last line; the closer is voice over silence.
- Very few SFX: a glitch burst at 0-1 s and one broadband transient ≈ 6.5-7 s (the alert card).

## What makes it work
Alarm hook backed by real headlines, then a single everyday ANALOGY (a cook, an order, a dirty plate) carries a technical idea; every abstract noun becomes a labelled object. Two caption layers: the chip makes every word readable; the kinetic phrase makes the key line a picture. One accent colour, one backdrop, so 86 s holds together.

## Files
`ref.mp4` (13.3 MB), `ref.info.json`, `words.*`, `cuts.txt`, `sheet.jpg`, `g1-g2.jpg`, `s1-s5.jpg`, `spec_music.png`, `audio.txt`. Stems: `A:/CLAUDE WORK/explainer-refs/Dez7Jh-smFp/`.
