# ONE-TAKE REVEAL PAN (face reacts, camera swings to the view)

Reference `DKfol4cvifn` (Instagram @carrie solo travel, "the craziest sunrise i've EVER seen", Moraine Lake). Tal, 2026-11-09: "you can do this with Victoria Falls, like this type of video." Files: `assets/references/DKfol4cvifn/` (480p download, contact sheet is rebuilt with `ffmpeg -vf fps=4,scale=180:-1,tile=8x5`). MEASURED 2026-11-09.

## Measured
- 8.63 s, 540x960 (downloaded low-res), 30 fps, -14.1 LUFS (IG normalisation, LESSONS 58, not her mix), LRA 0.4.
- ONE continuous handheld shot. Scene detect at 0.15 and at 0.02 finds nothing past frame 0/1. Instrument check: a control file made by joining two 3 s slices of this same reel was flagged at exactly 3.0 s by the 0.15 detector, so a miss is real.
- Cuts/min: 0. The motion is the edit.
- Camera: selfie-style hold on her face (0-1.1 s, jaw open, looking off right), then the phone is swung away/right in a smooth pan: rock -> scree path (1.5-3 s) -> pine and first flash of turquoise (3-4.5 s) -> full lake with the sunrise clouds (5-6 s) -> slow tilt DOWN-and-settle on the mirrored reflection (6-8.6 s). Rhythm: 1 s face, 3 s transit, 4.5 s payoff held. No zoom, no speed ramp, no 360 reframe, no cut.
- Text: one static 2-line white lowercase caption, small, mid-frame (about 40% of height), present the whole 8.6 s, thin shadow, no animation: "yeah texting is cool, but what if we sat here & talked for 3 hours". It is the hook line and it reads as her thought.
- Grade: untouched phone look, cool and hazy in the first half, warm pink-orange sky and saturated teal water in the payoff. No LUT.
- Audio: no cuts to hide; natural sound plus (likely) a music bed, not separable at 480p. Not measured further.
- Open: a human face reacting, mouth open. End: held on the view, no outro, loops.

## Recipe (what to copy)
1. Frame 1 is the person reacting, close, so the viewer asks "what is she looking at".
2. One move reveals the thing: the transit is slow and smooth, the payoff holds longer than the transit.
3. One static caption line from frame 1 to the end, the hook, no karaoke.
4. Length 8-15 s, loop-friendly end on the view.

## For Tal's 360 footage (Victoria Falls)
The 360 reframe makes this possible by keyframing the camera yaw/pitch: start on Tal at the lip (his face), whip-free slow yaw from him to the drop, then tilt down into the plunge, hold on the falls. Keep moves smooth (ease in/out), single take where the source allows. Audio: keep the real guide line and wind, music added later at delivery. Spec and build in `A:/CLAUDE WORK/reels/victoria-falls-360/`.
