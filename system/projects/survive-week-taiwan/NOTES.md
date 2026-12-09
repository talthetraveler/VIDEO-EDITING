# survive-week-taiwan — "Can I survive a week in Taiwan with no money?"

Series "Can I survive ___" (Tal, 2026-11-17). Grammar from **DccHBfIKiUv** (hook, to-camera line, asks with live sound, the yes,
the food, end on a high) and **Dc15VVpKVNy** (a setback early: NYC's two hours of parking -> here, five hostels fully booked).
Section L of `skills/tal-video-editor/formats/ig-refs-2026-11-17.md`. Built by `gen.py` (beat table there; it rewrites edit.json).
Expected length **76.7 s**. One run of his Taiwan trip in IMG order (IMG_8681 ... IMG_9847), one yes per stop.
**No new footage overlaps the day reel** (survive-day-taiwan is the Hualien evening, IMG_9058-9141; this reel skips Hualien).

## Copied from the reference
- Hook 0-3.6 s: "can I / survive / a week / in taiwan / with no / money?" (Cooper Black cream, `survive_overlay.py`) over him at the
  tent he got for a video / the mountains / his free dinner plates, his own live line underneath ("So I'm in Taiwan right now. I'm
  staying in this tent for free by making them a promotional video").
- Setback early (NYC): "We've arrived at five hostels. Everything has been fully booked." -> "one more woman just said that I can live at her house".
- Then one stop per beat, ask + yes in his live sound, food/bed shown as it is named: breakfast, the glamping tent + dinner,
  go-karting, a restaurant spread, a Jiufen hostel, the mountain farm stay.
- End on the success line, like "challenge complete": "we got a free place to stay. We got free dinner tonight and free breakfast tomorrow. Let's go."
- Captions small white lowercase (build.py `cap_size` 46, `cap_y` 1300), none under the title. Live sound only.

## Day counter: deliberately NOT used
The coordinator asked for "Day 1, Day 2..." labels. The clips' creation_time tags in `A:/COPY 12/taiwan/iphone clips` are scrambled
(IMG_8812 says 17 Feb, IMG_8951 says 13 Feb, IMG_8681 says 12 Feb, out of IMG order), and PRIVATE-RULES says never invent a day
counter. So the beats run in IMG order with no numbers. If Tal confirms the days, add `"style": "counter"` states to `overlays`.

## Every clip (sources read-only, `A:/COPY 12/taiwan/iphone clips/`)
| Clip | In-out | Why |
|---|---|---|
| IMG_8891 | 0.21-5.84 (4 parts) | hook line + his face at the tent; parts 2-3 picture IMG_9847 @20.6 (mountains) and IMG_8951 @4.0 (plates) |
| IMG_8690 | 0.07-8.62 | five hostels fully booked (night, with a friend) |
| IMG_8681 | 27.86-34.12 | a woman offers her house |
| IMG_8815 | 0.08-4.48 | "first stop for today is breakfast" |
| IMG_8812 audio 32.68-36.70, picture IMG_8831 @5.0 | | the offer; his phone hung on his chest, so the picture is the food that came out (no face) |
| IMG_8831 | 0.62-4.87 | "got all this food for free by making them a promotional video" |
| IMG_8890 | 0.30-7.26 | inside the tent, "staying in this tent for free with the food... the seaside view" |
| IMG_8951 | 0.07-3.50 | "having my free dinner right now" |
| IMG_9306 | 0.09-2.51 | "just got go-karting for free" |
| IMG_9363 | 0.02-3.91 | "They just brought out all this food for free for me" |
| IMG_9518 | 1.16-8.01 | Jiufen hostel deal (the man on screen, Tal's voice) |
| IMG_9520 | 0.73-3.18 | "Got a place to stay for free tonight" (out before the camera swings) |
| IMG_9845 | 0.40-6.45 | the last deal, on the phone in the mountains |
| IMG_9847 | 8.37-19.90 | END walking out to the view, the summary line |

Cuts: Groq word times (`A:/CLAUDE WORK/reels/shorts/work/survive-week-taiwan/*.json`) + 20 ms energy dips. Shallow edges to listen to:
8681 34.12 (-14 dB), 8831 4.87 (-16), 9363 3.91 (-14), 9520 3.18.

## Facts and sources (his words)
- five hostels fully booked; a woman said he can live at her house — IMG_8690, IMG_8681 (Taiwan.md Scene 9).
- breakfast for a video — IMG_8815, IMG_8812, IMG_8831. tent + food for a video — IMG_8891, IMG_8890, IMG_8951.
- go-karting for free — IMG_9306. food for free — IMG_9363. Jiufen one night free for a video — IMG_9518/9520.
- free room, dinner and breakfast for a video — IMG_9844/9845/9847.

## Caveats
- **Money:** he was paid on parts of this trip (IMG_9363 ends "for free and getting paid", cut at 3.9; IMG_9424 "1000 Taiwan dollars";
  the scooter/hostel $200 day). The reel never says zero money; "with no money" is only the series question. Flag for Tal.
- **"A week"** is the series title; the clips span more than a week of his Taiwan trip and the exact days are unverified.
- IMG_8681/8690 are also in the delivered "Taiwan - no hotel at 11pm, a stranger takes you in" (here 15 s of it as the setback).
- Friends on camera: the women at breakfast and at the go-kart track, and his friend at night (8690) are adults, faces visible as in his
  own earlier reels. No kids.
- Captions Groq-only, wording as heard.
- **1080 final:** run `survive_overlay.py edit.json <REEL_FULL_OUT file> <out>` after the 1080 build (the title is not in build.py).
