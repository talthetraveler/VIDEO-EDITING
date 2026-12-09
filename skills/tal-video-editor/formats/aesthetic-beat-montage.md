# AESTHETIC BEAT MONTAGE (Jordan: "POV: ..." line, hand-cover turn, cuts on the beat)

Tal, 2026-11-12: hotel promo "should be more aesthetic, like DUJUIrwkpvX"; C-0yIm-ykQo "a nice example of a video we can make for Jordan ... if there's videos with me covering my face over my mouth, and then you can turn it [a transition] ... use this little music ... all the cuts so it's really viral"; DCJ9miNxCxz "this is the text you should do for the POV"; DH579seyGPO "I like how all the cuts are on [the beat]".
Four references, all MEASURED 2026-11-12 from low-res downloads in `assets/references/<id>/` (scene detect threshold 14-18, librosa beat analysis, contact sheets viewed). Not listened to. Specs: `system/projects/mont-jordan-aesthetic/`, `system/projects/mont-jordan-camp-aesthetic/`.

## Measured

### C-0yIm-ykQo (Petra, 10.27 s, 720x1280, 30 fps)
- **11 shots, cuts (s):** 1.73 2.10 2.70 3.57 5.10 5.97 6.77 8.10 8.57 9.27. Shot lengths 6,1,2,3,5,3,3,4,2,2,3 half-beats of 0.30 s.
- **Beat honesty:** librosa's tracker says 92 or 144 BPM and puts only 3/10 cuts on its beats (chance 3.2), so the tracker is unusable here. A direct grid fit (0.1 BPM step, cuts within 40 ms) finds a **100 BPM half-beat grid of 0.30 s, offset 0.26 s, 8/10 cuts on it**, and the audio's onset strength is higher on that grid than half a step off it (0.51 vs 0.33). Treat as about 100 BPM with a 0.26 s offset: the song needs `atrim=start=0.26` to put a beat at t=0. A silence-then-hit at 2.0-2.5 s is the song's drop; it sits just before the reveal cut (2.7 s).
- **The turn is NOT a hand cover.** 0-1.0 s the two men look up, one hand to his chin in a gasp. 1.4-2.7 s the camera whips right off them, tilts DOWN to the sand, then tilts back UP as the picture slides to the Treasury; the cut (2.7 s) hides in that tilt-up. Handheld whip and tilt, hidden cut, no VFX. Tal's idea is the same move with a hand: a hand covering the lens (or his face) is the hidden-cut frame.
- **Text:** "POV: you made it to a wonder of the world": ONE white rectangular label (Instagram "Classic" text background), black serif text, two lines, centred at ~0.20 H, small (~3.5% of H). On 0-3 s, gone at the reveal.
- **Content:** 2 reaction shots, wide architecture, a figure walking toward it, a tilting close detail, a dolly-in wide with a tiny person, a seated silhouette in a cave arch framing the monument (the ending). The place is the hero; people are small. Grade: natural phone, warm orange rock, deep blue sky, high contrast, no lift.
- **10.3 s, 58 cuts/min.**

### DCJ9miNxCxz (Jordan train through the desert, 5.53 s, 360x640)
- ONE shot, 0 cuts. The text is the point: **"pov:" on its own line, then the sentence on two lines, all lowercase, thin light serif (Cormorant-like), white, faint soft shadow, no box, centred, top third (~0.12-0.20 H), ~4% of H.** On for the whole clip. (Spanish in the reference; ours is English.)

### DH579seyGPO (Jordan cinematic, 23.13 s, 540x960)
- The 540x960 picture is the film rotated 90 degrees (content and title are sideways), so take timing and colour from it, not framing. 64 raw detections, ~12 of them 0.1 s strobe bursts (7.4-8.5 s, 12.5-13.2 s), so ~38 real cuts, ~99/min.
- **Beat honesty:** tracker 112 BPM (period 0.534 s); **20 of 38 cuts on the beat (chance 9.5)**, 47/64 on onsets within 80 ms. The one genuinely beat-cut reference. The cut rate rises with the music (audio rms 0.05 for 5 s, 0.09-0.2 after 8 s; onset density peaks ~17 s).
- **Text:** gold gothic-serif "Jordan" title with dark outline (sideways in this file), pops on beat for the first ~3 s, tiny "welcome to" above. Grade: teal-orange, lifted blacks, warm skin, fashion-film look; flags and arches as cutaways.

### DUJUIrwkpvX (Wadi Rum camp, 26.33 s, 720x1280, 24 fps)
- 18 cuts, none beat-locked (4/11 vs chance 3.3), tempo estimate 92 or 129 BPM, so no usable grid. Structure: label hook, 12 s of people making tea at golden hour (7 shots of 1-1.7 s), then **11 s of calm sunset holds with the music off (rms 0.02)**. Music plays 0-14 s only.
- **Text:** two labels. "This is real travel..." is a **black rounded label with white bold sans**, ~0.11 H, 0-4 s; later "In 2026, choose experiences over luxury stays" in a smaller black pill at ~0.22 H. No caption on the calm end.
- **Grade:** golden hour, strong natural saturation, glowing sky: the light is the aesthetic, not an overlay. Tal's camp was filmed at midday, so do not fake it; hold on calm shots instead.

## Recipe (what the two specs do)
1. **Montage on the song's grid:** 100 BPM -> half-beat 0.30 s = 9 frames; hook 6 half-beats, quick shots 2-3, final hold 3-5. Song laid from t=0, trimmed by its grid offset.
2. **Text:** C-0y's label or DCJ9's thin lowercase "pov:" serif, held 3.6 s, then gone.
3. **Turn:** hand over the lens (GX011990 ~0.9 s, skin fills the frame, 0.6 s), then a reveal shot in another place.
4. **Nothing lifted by gamma;** shots under luma 40 are dropped (make.py).

## What the shared builders cannot do (not edited)
- **DCJ9 text** (thin lowercase serif, no box): `title_png()` only draws the Poppins white pill. Needs Cormorant Garamond Light (OFL, not installed; Georgia is the fallback), 4% H, white, shadow `0 2px 6px 35%`, "pov:" on line 1.
- **C-0y and DUJUI labels** (white label/black serif; black rounded label/white sans): same gap; add a PIL rounded rectangle layer under the text.
- **Whip transition:** make.py hard-cuts. The hand-over-lens works as a cut on a covered frame; a true whip needs an animated crop x-offset in the last 0.3 s of shot A (`crop=1080:1920:'(iw-1080)*0.5+t*K':0`) with a `gblur` ramp, and a tilt on shot B's first 0.3 s.
- **Song offset:** `refsong.sh` lays the song unshifted; add `-ss 0.26` to the song input.
- Sony clips are sideways without rotation metadata (`transpose=1` or `2`); GoPro is 16:9, so a 9:16 crop shows 31% of the width (use `x`).
