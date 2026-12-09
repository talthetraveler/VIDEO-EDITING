# PORTRAITS OF STRANGERS ("POV: you photograph people across the world", the ask-and-photo reel, the faces reel)

Tal, 2026-11-12: photograph-a-stranger interactions with the finished picture at the end; Tal pointing the camera at someone as the intro; cinematic slow faces from around the world; the "best pics" folder graded nicely; "POV you photograph people across the world" as the template.
Three references, all MEASURED 2026-11-12 from 480p downloads (`assets/references/<id>/`): `C8Ijt77Mliq`, `DfEKzdHCNNu`, `DdOzBfCoUN1`. The reposted song is analysed only, never reused (rights rule).

## Measured

### DdOzBfCoUN1 and DfEKzdHCNNu (Laurin Strele, 15.53 s each, 360x640, 30 fps) - the template
Same cut, two versions: DdOz is "around the world", DfEK is "the people of Mongolia". Caption on both: "I've photographed thousands of people around the world. Some encounters lasted hours. Others, only a few seconds. But these are some of the faces that stayed with me. Which portrait stays with you?"
- **Shape (identical in both):** 0-6.4 s a real clip of the photographer's point of view: a subject sitting for the portrait (Cuban woman with a cigar and white turban in DdOz; a Mongolian shaman in blue with feathered headdress in DfEK) with the camera lens and hands in the bottom of frame. Then 6 stills, hard cuts, no dissolves.
- **Cuts (s):** 6.43 7.73 9.10 10.30 11.60 12.90, last hold to 15.4 then black. So 5 stills of 1.2-1.37 s and a final hold of 2.5 s. 7 cuts in 15.5 s = 27 cuts/min overall, but the stills run at **46 cuts/min (1.3 s each)**.
- **Beat grid:** librosa tempo 143.5 BPM (beat 0.418 s). A still is **3 beats (1.25-1.37 s)**; the cuts land within a beat of the detected beats. Not listened to; beat times are from onset analysis.
- **Text:** two white lowercase-sentence-case lines in the lower third of the opener only: "I photographed thousands of people around the world." (0-3.4 s) then "These are some of them:" (3.4-6.4 s). Small, thin dark shadow, centred at about 0.52 H. **No text on the stills.**
- **Stills:** all portraits of ONE face, eyes to lens or near it, tight, shallow depth. Mostly vertical frames that fill 9:16; the two landscape stills sit letterboxed on black (full width), not cropped. Subjects: elderly man smoking, young people, a woman with face paint, a face with piercings, a hunter in fur. It is a dramatic photo look, not a street-snap look.
- **Grade (photo files untouched by the reel):** Y mean 48-100, p1 6-9 (**deep blacks, nothing lifted**), p99 155-226, **0% pixels at or above 250**, saturation 0.19-0.60 (varies by photo: warm skin R-G +8 to +56). No overlay grade, no film grain. Each photo carries its own colour.
- **Audio:** a music-only bed, -14.1 LUFS (platform normalisation, LESSONS 58, not the mix). No voice, no SFX on the cuts.
- **No handheld motion on the stills:** they are static. A slow push-in is our addition, not in the reference (frame diff inside a still shows none).

### C8Ijt77Mliq (Phoenix, "Beautiful Strangers part 11 ft Anne", 89.6 s, 360x640, 29.97 fps) - the approach-and-ask
- **Not edited much:** scene detect at 0.25 finds NO cuts; at 0.12 only the last 10 s (80.0, 80.2, 80.4, 83.3, 85.9). So it is ONE continuous approach shot of ~80 s, then the photo.
- **Shape:** 0-80 s a POV (camera held low) walk-up to a woman on a boardwalk bench. The photographer talks to her the whole time (introduce, "I take pictures of strangers", series name, "may I show you some of my work", "they're all yours if you want them"). Her answers are the story ("no, definitely not" turning into "Phoenix, pleasure", "I'm always disappointed these days", "show it to you and you'll be pleasantly surprised"). 80-83 s dissolve to him shooting her from the front, holding the camera up on a bench, "big smile", "you look wonderful". 83-90 s the finished portraits, 4 stills, as the payoff.
- **Burned captions** on the dialogue, small lowercase, bottom-centre, the speech verbatim (including the stranger's lines). No other text.
- **Where the value is:** a resistant person who warms up. The portraits at the end land because the viewer watched "no, definitely not" first. 80 s is too long for Tal; compress the ask to 25-40 s and keep her turn.
- **Grade:** the video part is flat phone look, Y 119-125, p1 11-27, sat 0.13-0.24 (a grey-sky boardwalk). The portraits at the end are warmer and sharper, Y 120, sat 0.55, R-G +76: **the stills are the reward and look better than the video that precedes them.**
- **Audio:** live voices throughout, a faint music bed at -14.2 LUFS overall (tempo 123 BPM is a weak estimate over speech; ignore).

## Recipes for Tal's three reels

1. **POV photograph people across the world** (`mont-pov-photograph-people`): DdOz shape. Open on a real clip of Tal's hands raising the camera to a subject (0-6 s, two short lines of text), then 8-10 portraits from many countries, 3 beats each, last one held 2-2.5 s. Music only.
2. **Approach-and-ask interaction** (`int-photo-*`): C8 shape. Real ask with his voice (one clean "can I make a picture of you"), her yes, a beat of the camera lifting, then the **actual photo he took** held 2 s with a slow push-in. If no matching still can be found, end on the best frame of the clip and say so.
3. **Faces of the world** (`mont-faces-of-the-world`): the life-in-taiwan shape (letterbox band, one face per beat, no text) with slow video faces, graded together. Slow motion: use `speed` on beats (0.5 = half speed) and only on clips shot at 50 fps or more.

## Rules that came out of the measurement
- Deep blacks kept (p1 under 10): never lift a dark portrait; DROP it (LESSONS 185).
- Stills 1.2-1.4 s on a 3-beat count; hold the LAST one twice as long.
- No text on the portraits. Text only on the opening clip, max two short lines.
- Landscape stills letterboxed, never cropped to fill. Vertical stills fill the frame; check the eye line is above 45% of frame height.
- Every portrait: an adult, looking calm or happy, not vulnerable, no children (PRIVATE-RULES). Skip tribal and ceremonial subjects unless Tal clears them.
- Same subject never twice in a row; vary age, country, skin tone and frame colour from still to still.
4. **Instant-print walk-ups** (`inst-polaroid`, Tal 2026-11-15, Frame.io SHOT IN ISRAEL / NEEDS TO BE EDITED / INST). Tal walks the Tel Aviv promenade at sunset into night with an instant camera that PRINTS, and hands each stranger their photo. **His shape, per person, in his words:** the ask ("can I get a picture of you?") -> his countdown "3, 2, 1" (in their language when he can: "wahid, itnein", "uno, dos, tres") -> **the snap: a camera shutter sound + flash and the photo popping up on screen for about 2 s** -> "now I'm printing it for you" -> the hand-over -> **their smile in slow motion**. "Some parts are not so interesting... you choose the most interesting parts." Fast-paced, 2-2.5 min, 9:16, brightened (shot in the dark), background noise reduced, English captions for Arabic and Spanish. He chose the ORDER himself (a person he names first opens, not the best line).
   - **Footage facts:** Insta360 "singular display" exports, **3:4, 120 fps, HLG HDR** (build-edit tone-maps). The file number is NOT shooting order (it rises with file size). One person = 2-6 short clips (ask / count / print / hand-over), so match pieces to people on contact sheets, never by number.
   - **Tools:** `"exposure": "lift"` in edit.json brightens only the dark shots (curve, black point held, no colour change). `push.speed` 0.5 on a 120 fps source now uses the REAL frames (no interpolation). `scripts/polaroid-fx.py <slug> <in> <out>` runs after phrase-captions and draws, for each beat with `push.pop = "photos/N.jpg"`: a 2-frame white flash, a synthesised shutter (no licensed sound), the photo as a tilted white instant print popping in over a dimmed picture, and it ducks the sound under the snap and under every slow-mo beat (build-edit plays real-time audio under slowed picture).
   - **The photos Tal sends are the stills of the same night** - use them for the pop-ups, matched person by person. A person in a photo may have no footage at all (the older couple, INST): say so, never fake it.
   - **Leave out:** anything negative even when it is true and moving (the Nigerian woman's "they are killing Christians", her family in hiding), refusals (the bench couple, the teenagers' "no"), and a guest's swearing.
   - **What his notes changed, V1 -> V6 (LESSONS 226-228):**
     - **Every person goes in one film**, each one shorter.
     - **No slow-mo on this film.** He asked for it in the brief and then took it out twice. Each smile plays at normal speed, with its own sound.
     - **His hair** comes into the top of the frame on head-mounted shots. Crop it out with a low zoom; don't drop the shot.
     - **A soft-spoken guest's answer** keeps Tal's repeat of it ("My husband." / "Your husband?").
     - **Captions in the "classic" look** (sentence case, Segoe UI Black, white, no outline; `assets/references/caption-classic-what-makes-you-happy/`).
     - **End line in his words:** "Follow my journey as I spread more kindness around the world."
