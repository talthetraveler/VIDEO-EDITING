# STORY-CARD REEL - @lielleblinkoff, DePeEKJqUY_ (Sara, the Holocaust survivor)

Tal, 2026-12-20: "make this the most emotional video", "copy the reference". MEASURED on the 540x960 file, 87.4 s.
Built by `projects/marriage-advice/build.py` + `scripts/story-card.py`. Use for one tender meeting with one person or couple.

**The idea.** The viewer reads a story the people on camera are not telling. The real conversation plays; white cards above
it give the one fact that changes how you hear it ("a few hours later..." / "She would pass away"). Never skip that fact.

| what | measured |
|---|---|
| Opening | the strongest line of the whole film first (her blessing), card already on frame 0; the same scene returns in order later |
| Cuts | 30 hard cuts in 87 s, about 21 a minute. Long takes (6-8 s) on a blessing or a message, 1-2 s on small talk. No transitions |
| Cards | 12 of them, each 3-6 s, on screen ~60 % of the film, next card replaces the last on the same frame |
| Card look | black condensed high-contrast serif, tight, two centred lines, each line in a white rounded box, the boxes fused. Top at y 0.20 |
| Card motion | the white box is there at once; only the WORDS fade in, 0.2 s later over ~0.4 s |
| Card moves | when the faces are high (selfie shots) the card drops to y 0.70 and the caption rises to 0.56. A face is never covered |
| Captions | small white sans, semi-bold, sentence case, thin dark edge, ~46 px at 1080, one or two short lines, y 0.645, no animation. Translated to English |
| Zooms | a few hard punch-ins on one face (43 s, 57 s); no slow pushes |
| Sound | her real voice, a soft sustained tonal bed under everything (read off the spectrogram, not listened to); the room sound stops on the still photo so only music is left |
| Ending | the hug, a last card with a red heart, picture and sound fade to black over 1 s |

**Rules we add:** every card must be a fact said on camera or known to Tal - never invent one. Speech through DPDFNet. The
last card sits on a slowed smile with the room sound off. Read every caption as English.

**Learned on the first build (marriage-advice, 2026-12-20):**
- Our card sits at y 0.145, size 94, not 0.20: it clears a head that rises in frame AND the SA logo. If the person sits up
  under a card, delay the card (`delay`) until they lean back; check a strip of 6 frames a second, not three stills.
- Clips that arrive already cut carry cuts INSIDE them. Scan them first; a shot that runs past one leaves a 0.1 s flash.
- Never trim the pause inside a line of faith or grief: closing it made "Hashem will take care of you" unhearable.
- `emotional-piano.mp3` fades to nothing over its last 12 s: land the ending on its 42-47 s mark.
- Only this one reel of the account was studied, not the rest of the page.

**V2 notes from Tal (2026-12-20), they win over the table above:**
- Captions on this video are the KARAOKE look of his own reel Dgy4x3aIomh, not the small white ones. Settings: font
  `segoe-bold` sheared italic, size 80 at 1080 wide, lowercase (capital only on a name / I / He for God), no punctuation,
  black outline 0.115 of the size, spoken word yellow (252,254,0), centre y 0.62, 2-3 words a line. In edit.json:
  `"captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": true, "karaokeOutline": 0.115, "capFont": "segoe-bold", "capSize": 80, "capY": 0.62`.
- Line breaks are set by hand at the phrase ("feed him / what he wants / to eat"); an automatic 3-word chunk left
  "around" and "say" alone on screen. Lower it to 0.70-0.735 on a close-up: at 0.62 it sits on the chin.
- Open on the question the film answers ("How are you able to smile...") over a picture of the smile itself.
- Cards state the fact plainly: "But she's had a tumor for 9 years", "They've been married for 55 years". No teasing question cards.
- When the line of the film is his ("I wouldn't trade her in"), punch in on HIM and follow his face (`track` in build.py).
- The last card is "Follow for more kindness and positivity" - not "Follow if you smiled".
