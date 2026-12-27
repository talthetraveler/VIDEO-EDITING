# The cousins look, for any finished street interview

Takes an older cut (`shots.py` + `words.json`) and makes a new version in the look of the "Jews and Muslims are cousins" reel.
Tal asked for this on all his past street interviews (27 Dec 2026). The style itself: `skills/tal-video-editor/formats/two-faiths-walk-talk.md`.

1. Add an entry to `specs.py`. `python checkspec.py` tells you if it does not match the old cut.
2. `python faces.py <key>` finds the faces, `python plan.py` prints the framings, captions and big words.
3. `python stills.py <key>` and `--big`: **look at these before rendering.**
4. `bash one.sh <key>` makes the letters, picture and sound, then a 1080p file and a phone preview under 28 MB.
5. `python check.py <key>` looks for captions on faces, dark or stuck frames, and compares what is heard with the planned lines.

Rules inside: **no Arabic captions**, soft swell at the start (never a boom), captions drop lower when a chin is low, big words go behind heads
only (not poles or flags), voices are cleaned only where they are used, music sits 13 dB under the voice.

`nograde=True` in a spec keeps the phone's own colours (use it for clips filmed indoors). `flagfx.py` holds the white POV title card (`title`), the flat
flag picture above a head (`picture`) and the two flags with an arrow (`pair`); it needs `flags/lb.png` and `flags/il.png`, and you call it from `film.py`.

Not included: footage, songs, interview text, `leak.npz` (the light flash) and `swell.wav` (`python swell.py` makes it).
Paths point at `A:/CLAUDE WORK/The_Social_Accords/`: change them for another computer. Needs ffmpeg, OpenCV, Edge, DPDFNet, and the
YuNet face and person cut-out models. The transcript check needs a `GROQ_API_KEY` in `system/.env`.
