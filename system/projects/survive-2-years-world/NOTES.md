# survive-2-years-world — "Can I survive 2 years traveling the world with no money?"

Series: The Side Quester, Tal's own "can I survive ___" plan (ig-refs-2026-11-17.md section L+).
Format: section L grammar (refs `DccHBfIKiUv` Fort Worth, the one Tal loves, and `Dc15VVpKVNy` NYC).
Spec: `edit.json` (build.py live-sound beats + `overlays` for survive_overlay.py). Expected length 45.6 s.

## What was copied from the reference, with timings

| Reference (DccHBfIKiUv) | This reel |
|---|---|
| Hook 0-2.9 s: question word-chunked over 3 quick shots (her / the city / the food), cream serif, top third | 0-3.4 s: "can I" -> "can I / survive" (him, 1.1 s), "2 years" -> "2 years / traveling" (Attabad Lake, 1.1 s), "the world" -> "the world / with no money?" (Lahore table of food, 1.2 s). Cooper Black cream with brown edge via survive_overlay.py, lowercase like the ref |
| Spoken over the hook | His own rule line runs underneath (picture swaps keep the audio continuous; his face is only on screen in shot 1, in sync) |
| Setup 3-11 s, to camera, the rule of the day | 3.4-8.7 s, to camera: "instead of arriving to a restaurant and ordering, I have to arrive to a restaurant and offer to make them a video in exchange for free food" |
| The ask/yes with live sound kept whole, yes on the face | one real yes per country, live sound, 2.1-5.9 s each (ref median shot ~1.1 s under talk; the asks run 3-9 s) |
| Small white lowercase captions 2-4 words at y ~0.55-0.70 | build.py `cap_size` 46, `cap_y` 1180 (y 0.61), lowercase, 1-4 words |
| Ends on the best reaction | ends on his sharp grin in the Porsche: "it's like one of the biggest deals I've made in my travels" |
| A label per stop | small "counter" country label at the top per yes (greece, philippines, taiwan, india, oman, thailand, jordan, albania) |

No music (coordinator adds a light bed). build.py's own title is off (`title_lines: [" "]`, `flag: none`, `title_hold: 0.001`).

## Timeline (timeline s | source clip | in-out | why)

| t | clip (alias) | in-out | why |
|---|---|---|---|
| 0.00-1.10 | `0580` A:/COPY 12/a pakistan/gopro 1 vlog/DJI_20250807140220_0580_D.MP4 | 0.5-1.6 | hook shot 1, his face; his line starts 0.65 s by energy |
| 1.10-2.20 | audio 0580 1.6-2.7, picture `0456` DJI_20250806164634_0456_D.MP4 @2.0 | | hook shot 2, Attabad Lake from the boat |
| 2.20-3.40 | audio 0580 2.7-3.9, picture `0778` DJI_20250808222702_0778_D.MP4 @6.4 | | hook shot 3, the Lahore table filling with food |
| 3.40-8.73 | `0580` | 3.9-9.25 | setup, the rule (out 0.45 s after "food", before "or make some money") |
| 8.73-11.27 | `ferry` A:/COPY 12/Greece/360 vids/temp_video_1697333289709.mp4 | 10.62-13.15 | GREECE: "Okay, yes. Is this okay with you? Deal, man." handshake (interaction-greece-two-deals) |
| 11.27-15.33 | `4488` A:/COPY 12/PHILLIPINES/phone clips/IMG_4488.MP4 | 12.12-16.2 | PHILIPPINES: "I make you the video and you give me the food. Yes, sir. It works? Yes." |
| 15.33-18.07 | `9044` A:/COPY 12/taiwan/iphone clips/IMG_9044.MP4 (middle) | 0.48-3.2 | TAIWAN: "Perfect. Two days. Done." after two no's (interaction-taiwan-two-nos) |
| 18.07-21.33 | `9049` IMG_9049.MP4 (middle) | 0.2-3.45 | his grin: "I can't believe I was able to convince her to let me stay two nights" |
| 21.33-23.43 | `jeep` A:/CLAUDE WORK/reels/shorts/work/insv/VID_20231027_171629_00_533/aim7.mp4 (z1.25) | 13.86-15.95 | INDIA: "This is deal? Deal. Let's do it, bro." handshake |
| 23.43-28.03 | `0332` A:/COPY 12/oman/gopro vlog/DJI_20250815101630_0332_D.MP4 | 161.88-166.48 | OMAN: owner on the phone, "the meal being free, it's not an issue" |
| 28.03-31.17 | `5239` A:/COPY 12/Thailamd/iphone clips/IMG_5239.MP4 | 0.42-3.55 | THAILAND: hotel desk, "that I don't pay, correct? Yes. Okay. Perfect." |
| 31.17-35.93 | `0238` A:/COPY 12/Jordan q/goprp VLOG/GX012238.MP4 | 10.08-14.85 | JORDAN: "Okay, no problem. It's not the reason of the free. You can ride without picture." |
| 35.93-41.80 | `0109` A:/COPY 12/albania/gopro vlog/DJI_20250926002245_0109_D.MP4 (z1.2) | 0.38-6.25 | ALBANIA: "I'm in a Porsche that I just got by creating content for this guy" |
| 41.80-45.60 | `0109` | 12.0-15.8 | END: "It's like one of the biggest deals I've made in my travels." |

Cut points: from the earlier interaction-* specs plus Groq word times (A:/CLAUDE WORK/reels/shorts/work/<project>/<clip>.json) and a 50 ms energy read of each edge. 0580 was transcribed for this reel (Groq, work/survive-2-years-world/).

Frames looked at before keeping (from the earlier projects' previews, and a source still for 0580): Greece handshake, Philippines profile, India driver, Taiwan owner + Tal grin, Oman face on phone, Jordan owner (small, red cap), Albania both grinning, lake, Lahore food. Dropped after looking: Sri Lanka "win-win" (face cut at the edge, soft), Mongolia "this hotel room?" (a back, no face), Egypt "Deal" (blurred chairs on the yes).

## Facts and their sources

- "2 years traveling the world with no money": Tal's own series title (ig-refs L+), shown ONLY as the question. No on-screen claim of zero money.
- Rule line: his words, DJI_20250807140220_0580_D (Pakistan transcript, key quote 6). The clip starts "Since I traveled the world with a zero dollar budget": that phrase is spoken under the hook and deliberately NOT captioned (PRIVATE-RULES $0 flag; he was paid in places, e.g. Oman, Albania 400 euros).
- Every yes line: spoken on camera in that clip (captions from the earlier projects' captions.json/Groq words).
- Albania "got paid 400 euros" is cut out; the kept line says "got by creating content", which is true.

## Caveats

- UNVERIFIED render until the contact sheet below is filled in.
- Caption timing: Groq word times + energy, not WhisperX-aligned. Wording: Jordan owner's lines are as the earlier project's hand-checked captions; Philippines "Yes" is smeared over 14.9-16.1 s in Groq. Wording otherwise as heard; translated wording none.
- "Perfect. Two days. Done." (Taiwan): speaker not certain (owner or Tal confirming); caption is the words only.
- Thailand yes (5239) is the same beat that ends survive-month-thailand.
- Jordan / Egypt border-crossing rule: this is the stable, not a border. Western Sahara deliberately not used (disputed; nothing political).
- Pakistan appears only as the setup (no Pakistan yes beat); the hook B-roll is Pakistan too.
- 1080 final: run build.py with `REEL_FULL_OUT=<out.mp4>`, then `survive_overlay.py edit.json <out.mp4> <out_o.mp4>` on that REEL_FULL_OUT file too (the overlay PNGs are drawn at 1080 in `overlay/`), then the coordinator's music bed.

## Render check

NOT RENDERED YET (2026-11-17 22:16). Queued in A14.txt at 21:31/21:33; the dispatcher had not re-read A14 because its pass through EXTRA.txt (20 undone lines) was still running. Preview unverified: after it renders, make a <=12-frame sheet at the hook states, each yes, and the last frame, and check text off faces, no black/blurred frames, a sharp last frame.
