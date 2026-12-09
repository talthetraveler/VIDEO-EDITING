# COUNTRY TEMPLATE REELS (people of the world, urge to disappear, welcome to <country>, one-take reveal, drone-only)

Tal, 2026-11-12 evening, 11 references, all downloaded at 480p to `assets/references/<id>/` and MEASURED 2026-11-12 (scene detect at 0.3 on 240 px frames, librosa tempo is only a hint, frames read from contact sheets; music and voices not listened to). Builder: `system/projects/_template-reels/make_t.py` (copy of `_v5mont/make.py` plus stills, 3:2 band, per-beat caption, frame-exact flash shots, rot, kept clip audio, the title styles below). Dry run: `MAKE_DRY=1 python make_t.py edit.json`.

## Measured
- **DRw49dUDE2N** (Danyel and Joia, "The people of Morocco", 17.8 s, true 16:9, 13.8k plays): flash opener of 12 shots at 0.12-0.16 s (0-1.76 s), then 9 shots of 1.24-1.56 s (about 3 beats at 143.6 BPM), then two 1 s shots. Tiny white sentence-case caption on each shot describing the action ("saying hi to the camera", "playing football on the ground"); "the people" over the first big shot; "Let's go." at the end. Graded warm cinematic, shot FX3. Many shots are children: ours use adults only.
- **DYk_VCsshJA** (Elijah, 12.3 s, 540x960): 5.5 s of video (car bonnet at dusk, then a selfie) under a small 3-line white sentence-case hook "The urge to disappear in Jordan and come back with photos like these" at ~25% H; then 8 stills at 0.5 s, then 0.57-0.63 s, landscape stills letterboxed on black; 103-120 BPM.
- **DCB2GfbsCFZ** (Aure and Ysee, "Welcome to Jordan", 12.1 s): 4 shots of 0.8 s then 17 shots of 0.43-0.47 s (about 139 BPM); static small white letter-spaced serif caps "WELCOME TO" / "JORDAN", centred at ~46% H, whole video; a sung hook in the song.
- **DeyXUv9uY4k** (Madie Poullet, Ha Long Bay, 25.4 s, 3:2 letterbox, 28 cuts): 8 slow shots 0.9-2 s, then ~20 shots of ~0.5 s from 11 s. No text. Teal-cream film grade.
- **Dfl6Fw9Mt5a** (Peter Maier, Petra Ad-Deir, 13.4 s): ONE drone shot, a person with arms out on the roof then a pull-back to the whole monument, no cuts, no text.
- **tiktok aidan.cottar 7693943349891304717** (15.1 s, 576x1024, 0 cuts): one-take selfie, small white text "POV: you set a goal to see all 7 wonders in 1 year" at ~27% H, he says name, age, dream, date, place, then the camera swings to the Taj Mahal. Slowed sad song ("win again - slowed", ~96 BPM). Tal: "you can do this, like for skateboarding or traveling".
- **DexOwL-CtJa** (I'm on holiday, 66 s, 194 wpm = 3.2 w/s, own male VO): hook "I saw this bed on TikTok and immediately flew to Jordan to find it", 23 phrases, ~16 cuts/min, karaoke caption 1-2 words bold white with black outline at ~67% H with key words yellow/green, tiny price tag on the first shots. Structure: hook, route, the place, the twist ("now it's time to reveal the secret behind this bed"), what it costs you, "and that's exactly what I came all this way for".
- **DVi6-vOCPwc** (Lotta, 56 s, 211 wpm, own female VO): "How I would start traveling the Middle East... start with Jordan"; one word at a time, small lowercase white, ~75% H; a small flag + country label; ~24 cuts/min; safe, friendly, easy-to-navigate argument, ends "love you Jordan".
- **DRXzUQdkpYA** (Brittney, 6.2 s, one shot): tea at sunset, small white 2-line text "In your 20s, Bedouins will ask you if you want to have tea on top of the mountains at sunset in Petra. It's very important that you say yes".
- **DR7WUo_iAAh** (Florian Brioude, 73.7 s): 6 s drone catch/launch opener with a white serif pill "POV: You take the risk to bring your drone to Jordan" + "Wait for it", then drone shots ~2.5 s then ~0.9 s bursts; no speech (Tal's "why would I go to Indonesia?" is not in the reference).
- **DY9xrzPoJST** (Josie Stoffan, 39 s, tent room tour): 3 cuts, talking selfie walk-through, tiny label "tent tour!".

## The three text presets (Tal's screenshot) and how make_t.py draws them
- `pov_small`: small lowercase white, centred, soft shadow. Poppins SemiBold 38 px on 1080 W.
- `serif_big`: big white serif. Georgia Bold 96 px, line height 112, soft shadow. (Playfair would be closer; not installed.)
- `cond_stroke`: bold condensed caps with a stroke. Impact 104 px, 8 px black stroke.
- `welcome`: Georgia 34 px, 7 px tracking, white caps.
Honesty: Tal has Petra only, so never print "I visited the 7 wonders"; use "one of".

## Specs (system/projects/)
mont-people-of-the-world (DRw49, 16.9 s), mont-jordan-urge-photos (DYk, 12.5 s), mont-welcome-to-indonesia (DCB2, 10.6 s), mont-drone-only-indonesia (DeyX/Dfl6, 22.4 s), mont-reveal-tumpak-sewu (Aidan one-take, 15 s). All dry-run clean (no soft, no dark).
Not built: the drone-pickup then "why would I go to Indonesia?" (no clip of Tal saying it exists in the transcripts), and a country VO (four Indonesia VOs already exist; DexOwL/DVi6 skeleton above).
