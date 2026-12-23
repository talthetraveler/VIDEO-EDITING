# HOST + CHARITY DAY (Cassie / toy drive) - measured from the editor's cut Tal liked

Reference: `assets/references/cassie-editor-v1/` ("Cassie Reel v1 GRADED_1", 360x640 copy, 88.4 s incl. outro). Tal, 2026-12-23:
*"Watch the Cassie video an editor made, I like the sound effects and the captions."* MEASURED: scene cuts, 2 fps sheet of the
whole film, caption crops, whisper transcript, demucs (voice removed) + level/onset scan.

**Pace:** 42 cuts in 85.6 s = 29 a minute, median shot 1.7 s, longest ~4.5 s. No silence between voiceover and live lines.

**Captions (what he likes):** white tight sans (Helvetica/Inter bold, negative tracking), sentence case, almost no punctuation,
1-3 words, soft blurred shadow and NO hard outline, centre of frame (y ~0.50). The key words go on their OWN line, ~1.6-1.8x
bigger: "My name is / **Cassie**", "incredible / **students**", "valuable time / **with your family**", "your time / your kindness".
Ours: `_tools/assemble.py` cfg `"capStyle": "editor"`, `"big": [regex...]`, `"capWords": 3`; beat `"capY"` keeps a line off a face.

**Sound:** short bright clicks (shutter-like, ~1.8 kHz) exactly on each show picture (13.47, 13.99, 14.49 s); a soft pulse bed
under the voiceover that DROPS OUT for the interviews; one swell on the hug (69.3 s, the loudest effect in the film).
Ours: cfg `sfx: [{at, offset, file, gain}]`. No music bed unless Tal asks (2026-12-22 "we don't need the music").

**His notes the same day (these win over the reference):**
- Open on the most emotional shot (the hug), not on walking with bags.
- No "you might recognize me from..." list. On "Yes, I am an actress" the pictures of her shows POP IN over her with the title
  under each one, with a sound; they fly off on "but my purpose". (`beat.cards`)
- Short emotional intro: actress -> purpose is giving back -> that's why today. No charity name unless he wants it.
- A live line at the microphone plays whole, on her, with her real sound; never buried under voiceover.
- Interviews: punch in on the face when they answer, cut to the LISTENER's reaction from the same clip while the voice runs on,
  big key words, a slow push. (`angles()` in make_timeline_v8.py = one unbroken sound under several framings.)
