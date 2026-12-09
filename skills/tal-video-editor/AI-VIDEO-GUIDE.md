# HOW TO MAKE TAL'S AI STORY VIDEOS — the one guide (Social Accords)

Written 2026-11-24 at Tal's request: *"I should have a document ... that explains how to create my AI videos based on all the
references you studied."* This page is the summary. The measurements behind every rule live in the files it links.

---

## 1. What we make, and why it works

**Two series** (Tal, 2026-11-24):
- **FROM HATE TO HUMANITY:** former neo-Nazis and jihadists, and people raised to hate who changed.
  Examples: Frank Meeink, Arno, Mubin Shaikh, Derek Black, Mosab.
- **HUMANITY WITHOUT BORDERS:** Jews, Israelis and others who give their lives to helping strangers.
  Examples: Rick Hodes, Yuval Roth, Nathan Straus, Winton.

**What the numbers say:**
- Likes follow a **human face and a human turn**, not production cost. In the 2026-11-24 study:
  - a woman on a green screen telling SZA's kindness story got **442K**;
  - the most expensive 3D reels got 2.7–8.4K.
- Mosab's podcast clip in his own voice is doing best on our trials. **Real voices first.**
- **Famous names pull views** (Dr. Phil, will.i.am, Meryl Streep). Put the name in the hook.

**Tone:** warm, curious, human. Never a lecture, never a gotcha. Nothing negative or hateful toward any people or faith.

---

## 2. The five formats — pick one per video

| Format | When | Engine | Worked example |
|---|---|---|---|
| **A. PODCAST CLIP** | A real interview exists. The person's own voice, no narrator | `system/projects/ai-story-kit/podcast.py` (`clip.py`) | `podcast-mosab/v2`, `podcast-william/v2` (top title card) |
| **B. REAL-IMAGE STORY** (Yahunda / Oasis) | Their real bites + narrator + real photos, maps, archive | `engine.py`, `LOOK = "deploy"` (`story.py`) | `ai-story-imam-abubakar/v3`, `ai-story-wasi-mohamed/v2` |
| **C. AI STORYTELLING** | The past nobody filmed. Narrator + AI recreation shots + real photos | `engine.py` + OpenArt shots | Tal's own *Dr. Yahunda V3* (13 AI shots, 27% of the film) |
| **D. BLENDER / 3D EXPLAINER** | Objects, machines, planes, places explained in 3D (Drakon, Entebbe look) | Blender headless, then `engine.py` | `system/tools/blender/` (proof only so far) |
| **E. FILM IT** | Needs Tal on location (Shalva, BlackOut, Rabbi Machlis, Global Kindness) | his camera, then `build-edit.mjs` | — |

**Mixing is good.** A Red Sea Diving Resort film can be narrator (C) + archive photos (B) + a Blender map and plane (D).

---

## 3. THE HOUSE LOOK (from Tal's own *Oasis of Peace* and *Dr. Yahunda V3*)

Full measurements: `assets/references/refs-2026-11-23b/ANALYSIS-house-style.md`. Built into both engines by default.

- **Captions:**
  - a small white sentence-case phrase (Helvetica/Arial 80 px, top 1150) that **cuts on**, with no pop;
  - **one big white Anton key word** stacked under it (≤230 px, top 1262), cut on its own word with a low thud;
  - at most one key word every 3.5 s, and a phrase ends on its key word.
- **Titles:** white Anton with a hard 6 px gold `#D2AE6E` offset shadow, at x 150 / y 360, with a 0.12 s blur-in and a swoosh.
- **Logo:** THE / SOCIAL / ACCORDS, left-aligned at x 722, top 88; ACCORDS in gold `#CD9F3C`. Off during the outro.
- **Transitions:**
  - light leak (white burn + orange fringe, 0.36 s) at act changes and into maps;
  - whip (0.24 s smear + whoosh) into B-roll photos;
  - everything else is a hard cut.
- **Halftone** on B-roll and AI shots only. The past is graded cool grey or sepia; the present is warm.
- **Music:**
  - ~12 dB under the voice in the hook, ~19 dB under after;
  - **silent 0.8 s before each punch line and under the last line**;
  - a new track at the act change;
  - Tal's music is in the Drive folders "Most Viral 100 Songs" and the sound-design library (memory `viral-songs-drive`, `sound-design-drive-library`).
- **Ending:** the gold SA outro (`assets/brand/social-accords-outro.mp4`), 5 s, joined after the render (`append-outro.sh`).
- **Podcast clips:** a **top title card** (`HEADLINE`), the payoff in under 8 words. Tal liked it on will.i.am V3 (LESSONS 254).

---

## 4. Story shape (every format)

1. **Hook in 1.5 s:**
   - a face or the most surprising line;
   - one of three patterns:
     - a paradox, one key word per clause ("GANGSTER ... 24 YEARS ... Orthodox JEW");
     - an open loop ("a tower so big they refuse to say what's inside");
     - a contrast ("You've seen what happens when men hoard power. Here's what happened when a woman shared it");
   - put the famous name early.
2. **Fall / before:** where they came from, with one vivid concrete detail.
3. **The turn:** the moment that changed them, the strongest beat. Give it a leak and a boom, and let the music drop.
4. **Proof / today:** what they do now, with real pictures.
5. **Ending:**
   - the strongest human line, with the music silent under it;
   - or a callback to the hook over the first picture;
   - or a shared value people comment on ("Tag them below").

**Picture rules:**
- **Every shot is the noun being said**, on that word (LESSONS 252).
- **A place gets a map** (`geo`, with the name in gold) or a drone shot, never a random street still.
- **A number becomes an object on screen**: a counter, a calendar or a scale.
- **Never an empty or black frame** (LESSONS 249).

**Length:** 45–75 s. 25–30 cuts a minute. No shot of the subject talking held over 3 s without a cutaway, unless the face is doing the work.

---

## 5. Pictures — use them in this order

1. **Real:**
   - their own interview footage;
   - Wikimedia Commons and archive photos;
   - news photos credited on screen;
   - YouTube (`system/bin/yt-dlp.exe`, downloads into `A:/CLAUDE WORK/<name>/`).
2. **Our own graphics:** `geo` maps, kinetic text, counters, `sides` splits, `flag`, `inset`. All are in the engines.
3. **Blender, for objects and abstract explainers only, never a real place** (LESSONS 256) (`A:/tools/blender-5.3.0-windows-x64/blender.exe -b -P script.py`):
   - for 3D objects, planes, ships and toy-world scenes;
   - use free CC0 models (Poly Haven, Kenney), never cubes;
   - ~1.4 s a frame at half resolution on this laptop.
4. **OpenArt AI shots, only when nothing real exists** (Tal: "only when it's really needed"):
   - **Images:** Nano Banana 2 Lite (15 credits) or Nano Banana 2 (20).
   - **Video:** Gemini Omni 1.2 Flash at 3 s 9:16 (115 credits), or PixVerse V6 (50–70) for simple moves.
   - **Make the still first, check it, then animate it.**
   - No Seedance or other expensive model without Tal's yes. Check the price with `openart_model_cost` first.
   - **Never a generated face of a real person unless Tal says so.** Recreations show hands, backs, silhouettes, crowds and places.
     Yahunda's consistent young face was Tal's own call.

---

## 6. Writing an AI-shot prompt (OpenArt)

**Standard:** `assets/references/openart-prompts-2026-11-24/PROMPT-ANATOMY.md`, taken from the 7 prompts Tal pasted.

**Tools:**
- `skills/toolbox/video-prompting/`: model guides, plus **character sheets** to keep one face across shots;
- `skills/toolbox/seedance2-prompting/`;
- `skills/toolbox/ai-ad-prompt-guide/`: subject, lighting, camera, technical, and how to avoid glitches.

**Every prompt names:**
1. Format and length (vertical 9:16, 3–5 s).
2. Real camera, lens and film stock (e.g. ARRI Alexa 35, Cooke S4/i, Kodak Vision3 500T, 35 mm grain).
3. Light and palette in named colours.
4. Realism details: skin pores, fabric, dust, steam, wet ground. "Real filmed live-action footage, not CGI, not cartoon."
5. A character lock, if a person appears: age, build, hair, every garment, "same throughout".
6. One shot: its size, camera move and action.
7. Negatives: no text, no logos, no watermark, no extra fingers, no warped faces, no flicker.

Leave the model name and duration out of the prompt text; set them as settings.

---

## 7. The build loop

1. **Story:**
   - pick the format (section 2);
   - write the script and beat sheet: hook, fall, turn, proof, ending;
   - check every fact against a named source.
2. **Gather:** real footage and photos first; then maps and graphics; then Blender; then AI.
3. **Build:**
   - `clip.py` / `story.py` → `PYTHONUTF8=1 python ../../ai-story-kit/podcast.py` (or `engine.py`) → `index.html`;
   - `node ai-story-kit/jscheck.mjs` must pass.
4. **Render:**
   - one at a time, through `ai-story-kit/queue.sh`: render, then outro, then black check, then phone copy, then loudness;
   - agents never render.
5. **Look:**
   - a 1 fps contact sheet of the whole film; look at every second;
   - read every caption as English;
   - automatic checks do not see captions or frozen animations (LESSONS 253).
6. **Send:**
   - the small phone copy goes to Tal in chat;
   - he approves;
   - then Metricool trial reel (5 a day: 08:00 / 11:00 / 14:00 / 17:00 / 20:30, never over 5);
   - then Frame.io `FINAL VIDEOS / APPROVED FOR TRIALS` (Tal 2026-11-24), named "AI STORY - ..." or "PODCAST CLIP - ...".
7. **Learn:** write every correction from Tal into `LESSONS.md` the same day.

---

## 8. Where everything is

**Every reference studied:**
- `assets/references/refs-2026-11-23b/`: Oasis, Yahunda, 14 reels;
- `assets/references/ai-stories-2026-11-24/`: SZA, Nauru, Drakon, Entebbe;
- `assets/references/podcast-refs-2026-11-23/`.

**Formats in detail:**
- `formats/ai-story-reel.md`: top boxes = newest;
- `formats/podcast-clip.md`.

**Other files:**
- **Story ideas and their formats:** `system/projects/STORY-SLATE-2026-11-24.md`.
- **Research already done** on ~90 people (sources + photos): `system/projects/carousels/<name>/SOURCES.md`.
- **Mistakes not to repeat:** `LESSONS.md` 249–255.
