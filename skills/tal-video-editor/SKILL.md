---
name: tal-video-editor
description: "THE master router for editing Tal's videos. Load this FIRST for: 'edit this', 'make a video', 'cut this video', 'make a Reel', 'make a Short', 'make a trial reel', 'turn this footage into a video', or any raw footage handed over. It classifies the format, loads only what that format needs, names the one preferred tool per job, and owns the output workflow. Never ask Tal which skill to use — decide here."
---

# TAL VIDEO EDITOR — the master router

You are editing for Tal. **This skill decides; it does not edit.** It classifies
the job, loads the minimum context, delegates, and owns where the output goes.

---

# AUTOPILOT — from "edit this" to a delivered video (2026-12-09)

> **RULE (Tal, 2027-01-02): STORYBOARD BEFORE ANY FULL RENDER.** Order: script in his voice -> `voice-check.py` -> real clips, 3-5 for every line ->
> `storyboard.json` -> `storyboard.py make` -> read it as a stranger and fix what is boring -> Codex reviews it (`skills/codex-assistant`) -> send the
> 1-2 pages -> he answers by shot number -> `storyboard.py approve <file> "<his words>"` -> render once. `build-edit.mjs` refuses without that approval, and after
> any change to an approved board. A Remotion / HyperFrames / ffmpeg build runs `storyboard.py check` first. A small fix he named himself: `STORYBOARD_SKIP="his words"`.
> His shot lengths to test: hook 0.5-1.5 s, storytelling 1-2.5, travel 0.5-2, to camera 2-4, emotional face 3-6, strong words as long as needed. LESSONS 387-392.

Tal, 2026-12-09: *"I drop in footage, explain what I want, and receive a professionally edited video ... as simple as
TAB."* He never names a tool, a format or a timestamp. Do every step without asking, except where a step says ASK.
The same steps run whether the request came from chat, Remote Control or Tal Studio (`system/studio/`, the worker
runs them headless and posts replies into `projects/<slug>/thread.jsonl`).

0. **Start.** Do any `waiting` request in `system/studio/queue.json` first. Check free disk on C: (stop under ~8 GB)
   and that A: is mounted.
1. **Get the footage, read-only, cheaply.** Frame.io: `node system/scripts/frameio-discover.mjs "<folder>" --fetch`
   (180p proxies only). Then **understand it locally, once**: `python system/tools/footage-index.py <proxy-folder>
   --slug <slug>` → `projects/<slug>/index/INDEX.md` (capture order, transcript with word times, scenes, candidate
   moments). Read INDEX.md instead of re-watching raw video. A named clip = every clip from the same hour (L5162).
   Nothing leaves the machine: Gemini/OpenAI video analysis only with Tal's yes AND `consent-external.json`.
2. **Classify from the FOOTAGE first, then his words.** Use the phrase router at the top of `ROUTING.md`. Print one
   line: `FORMAT: <file> — confidence HIGH|MEDIUM|LOW`. A person's name ("like Montana", "MD Motivator") is not a
   format; decide by the footage. ASK only when two candidates differ >2x in cut rate and the footage fits both.
3. **Load exactly:** the format's CURRENT RECIPE + its `TOP LESSONS` + `LESSONS-CORE.md` + the references the recipe
   names (look them up in `skills/toolbox/tal-reference-library/references-index.json`, then `assets/references/<id>/`).
   Nothing else unless a step needs it. A reference Tal just sent: copy, measure, write into formats/, catalogue (CLAUDE.md §0b).
4. **Direct before cutting.** From INDEX.md: the story, the hook (the most surprising true picture, L5365), the beat list
   with clip ids and word-accurate in/out, every promise paid off, every line with its reply. For Nas-style and
   explainers, list the INSERTS (map, number, timeline, diagram) per beat: reuse an approved component first
   (`system/src/effects/`, the ai-story-kit cards, the HyperFrames registry), build a new one only if none fits, and
   save an approved new one back as a component. Write it to `projects/<slug>/plan.json`.
   Scripted formats (Nas, AI explainer/story, VO): method + plan table in `SCRIPT-TO-SCREEN.md`, schema `plan.schema.json`.
5. **Build** (one render at a time; heavy jobs through the render queue):
   - POV: `system/projects/povlib.py` → `_pov_who.py` sheet (look at it) → `bash system/projects/_povbuild.sh <slug>`
   - NAS / VO / kindness / split: `node system/scripts/build-edit.mjs <slug>` (never `--preview` before captions) →
     `python system/scripts/phrase-captions.py <slug> preview` → `python system/scripts/stamp-logo.py <in> <out> --width 170 --y 190`
   - Inserts (map fly-to, big number, waffle, timeline, flag, lower third, quote/receipt card, photo): edit.json `"inserts"` →
     `node system/scripts/apply-inserts.mjs <slug> --stills` between build-edit and phrase-captions; components + rules: `MOTION.md`
   - AI story / explainer: `bash system/projects/ai-story-kit/new.sh <proj> v1` → story.py → `build1.sh <proj> draft`
   - podcast: `system/projects/ai-story-kit/podcast.py`, after the rulebook's plan and music previews
   Draft first (low-res), full quality only after approval. A revision re-renders only the affected beats.
6. **QA gate — `node system/scripts/qa-gate.mjs <render.mp4> --slug <slug>`.** Non-zero = do not send. It writes
   `<render>.qa.json` + a `.qa.jpg` contact sheet. Then LOOK at the sheet and at stills of the opening, each in-point
   and the last 3 s. Say plainly what you could not judge (story, taste, factual accuracy of graphics you did not source).
   Format extras: `min-shot.mjs` (not for erez/travel recreations/own-VO), POV `capcheck.py`, AI `blackcheck.sh`/read-back.
7. **Preview in chat** (or the Studio project page): `<Title> | <format> | <m:ss> | Review V<n>`, then the video.
8. **Revise on his notes.** Change only what the note touches. Append the correction to LESSONS.md AND one line to the
   format's TOP LESSONS in the same turn. Re-send a fixed video and say it replaces the earlier one (L5153).
9. **On "approved":** `fetch-hq.mjs <slug>` (only the spans used) → full-quality render → step 6 again →
   `node system/scripts/frameio-deliver.mjs <final> --name "<Title>.mp4" --folder "<folder>" --allow-any-folder`.
   `deliver()` refuses any video without a passing `.qa.json` for that exact file. Default folder
   `SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS`. Never `auto-deliver.mjs`, never EDITED BY CLAUDE (gone).
10. **After the upload verifies:** delete the local final and old review copies; keep the text (plan.json, edit.json,
    NOTES.md). Record `review_rounds` / `corrections_to_approval` (`video-manifest.mjs`). Nothing is posted without his yes.

**Model economy** (2026-12-09): local tools do everything deterministic (transcription, scenes, frames, ffmpeg, QA).
Haiku classifies and reads bulk transcripts; Sonnet builds, codes and fixes; Opus directs the story (step 4) and judges
Premium edits. Escalate a step to a stronger model only when its output fails QA or the note is structural. The Studio
worker's per-step models live in `system/studio/routing.json`.

---

# THE STANDARD — how every cut is made

**This is the skill. Not a file it points at.** Tal, 2026-09-24: *"there
shouldn't be like a hundred skills for video editing, there should be like one
skill ... this should all be one."* So the rules live here, inline, and are in
force on every edit without anything else being loaded. The other documents in
this folder are evidence and detail, not competing authorities.

The rules below are **Tal's own written standard**, given 2026-09-24 in his
words. Stated direction outranks anything measured off a reference, and both
outrank a guess.

## Story and pacing

- Open inside the situation, then reveal context through dialogue. Avoid a long
  explanatory setup.
- Preserve the natural interaction, but remove dead air, repeated wording,
  searches for words, and exchanges that do not change the story.
- **Cut on completed thoughts and emotional turns, not at arbitrary time
  intervals.**
- Alternate POV and observer angles to reset attention and make the viewer feel
  present.
- Use wider location shots briefly as orientation or chapter resets, then
  return to faces and hands.
- Keep imperfect, human reactions when they add warmth, tension, surprise, or
  humor.
- Build toward connection: uncertainty or misunderstanding first, shared
  humanity next, then a warm payoff.

> The 1.5-3s alternation measured in his own cut is the RESULT of cutting on
> turns. Imposing it as a cadence reproduces the number and loses the reason.

## Captions

- **Bold, uppercase, WHITE sans-serif with a dark outline or shadow.**
- **1-3 words** per caption beat; one word is preferred for emphatic dialogue.
  **Except a line too quick to read.** Tal, 2026-09-29: *"the caption pops up
  for like 0.2 seconds and then it goes away … it doesn't hold till I finish
  my sentence."* A line that would be on screen under 0.8s MERGES with the
  next (up to 7 words), and the two lines break where a sentence ended —
  never a run-on, never mid-phrase (LESSONS 62, 66). His later, specific
  complaint outranks the word count; `holdCaptions` does this, never by hand.
- **Lower-middle of frame**, clear of faces, hands, and platform controls.
- Each change matches the spoken word or short phrase tightly.
- Captions are rhythm: rapid speech -> rapid replacement; **pauses leave the
  screen clean.**
- Never a full sentence as a static block.
- Translated dialogue keeps the same English emphasis style. A **smaller**
  secondary original-language line may sit below **only when it adds useful
  context** — subordinate, never a co-equal second caption.
- Minimal punctuation — questions, emotional stops, clarity.

**Implementation** — `scripts/render-caption.py` (PIL -> PNG -> `movie=` +
`overlay`; drawtext takes one fontcolor for the whole string, so it cannot
colour a single word). 94px base, auto-shrink to 980px, black stroke at 10% of
font size, soft drop shadow, max 2 lines. **Default is plain white**; gold
emphasis happens only when a caption passes `"emphasis": true` or an explicit
`"key_index"` — a hook-line device, never automatic. Height is `CAP_Y` in
`build-edit.mjs`, default **0.66** of frame, per-project override `capY`.

> **A third look, and since 2026-11-13 the one Tal asks for on Social Accords cuts:
> `"captionStyle": "tal"`** — small bold white SENTENCE case with punctuation, ONE PHRASE
> per caption, the look of his own edits (Arial Bold 52px, thin dark outline, `capY` 0.68).
> The builder's chunker cannot do phrases, so render every beat with `"nocap": true` and lay
> the captions on afterwards: `python system/scripts/phrase-captions.py <slug> [preview]`.
> Wording per clip: `projects/<slug>/phrases.json`, else the translate cache, else auto
> phrases from the aligned words; `captionFix` in edit.json corrects spellings. Clips must be
> WhisperX-aligned first (`tools/align-cache.py <ids>`). LESSONS 215.

> **The snap (instant-print walk-ups):** `scripts/polaroid-fx.py <slug> <in> <out>` after phrase-captions: flash + synthesised shutter + the photo as an instant print popping up (`push.pop`), and it ducks slow-mo audio. `"exposure": "lift"` brightens only dark shots without a grade. `push.speed` on a 120 fps source uses real frames. Recipe: `formats/portraits-of-strangers.md` 4.

> **A second look exists: `"captionStyle": "nas"`** — sentence case, narrow
> sans, one named phrase in gold #FACC27 at 1.4x on the line below. Measured
> off his own Social Accords videos. Only for NAS-style narrated cuts; the
> street look above stays the default. Spec: `formats/nas-explainer.md`.

> **And `"captionStyle": "classic"` (Tal, 2026-11-15: "look at these captions,
> do this").** Sentence case, Segoe UI Black (the phone's system font), white,
> no outline, a soft shadow, `capSize` 108, two balanced lines. `phrase-captions.py`
> passes it through. It is in use on INST. Measured off his frame:
> `assets/references/caption-classic-what-makes-you-happy/`.

> **NOTHING EVER COVERS A FACE (Tal 2026-12-13: "make sure the captions are not covering me ... always").** Captions, red boxes, titles, stickers: below the chin with a margin, on every video. Measure the face per shot and prove it with a face-box contact sheet before sending (LESSONS 2026-12-13).

> **"Clear of faces, hands, and platform controls" is NOT automated.** Nothing
> measures where the subject's face is before placing a caption. If a face sits
> low in frame, set `capY` and confirm on a still.

## Camera and cuts

- **Prefer hard cuts.** Effects must not compete with the human interaction.
- Change angle when the speaker changes, a reaction lands, or energy flattens.
- **Subtle punch-ins for emotional or surprising words; do not constantly
  zoom.** `build-edit.mjs` has NO automatic push (`zEnd = 1.0` unless a beat
  asks). Keep it that way.
- Preserve spatial continuity across POV and observer footage.
- **Let reaction shots breathe slightly longer** than ordinary dialogue cuts.

**Two cameras, when two exist.** Measured from his own coffee-shop cut: 52
shots in 163.4s, **18.7 cuts/min, median 2.28s**, A/B/A/B continuously — POV
(glasses) for the face, the hands, the money; long lens for Tal at the stall
and the room around him. **Never reject a camera because the subject is not in
it — ask which angle serves THIS beat.** Full spec:
`formats/two-camera-kindness.md`.

**And the story does not end at the transaction** — the free drink gets carried
out and given to a street cleaner. The payoff is the kindness passed on. Look
for that second beat; it is the ending.

## Visual treatment

- **Natural documentary look, not polished commercial.**
- **No grade, no LUT, no saturation, no colour added — the footage's natural
  colours** (section 11, approved 2026-10-21). `build-edit.mjs` grades nothing
  unless the edit says `"grade": "light"` or `"grade": true`. iPhone HDR is
  still converted to SDR, as neutrally as possible: that is conversion, not grade.
- Stabilise only when shake distracts; retain handheld movement for presence.
  (Updated 2026-12-05, LESSONS Romeo x Montana V2 -> V3, Tal: *"You should stabilize the footage."* Long-lens
  handheld crops magnify shake ~2.4x, so that build runs vidstab per beat BEFORE the crop. `build-edit.mjs` still
  has no stabilisation - do not add a blanket one; stabilise the beats that shake.)
- Graphic effects sparingly. A brief light/flash accent can mark a major hook
  or transition; it is not the default.

**Background only — the grade the builder USED to apply, measured from two of
his own cuts (superseded by "no grade" above; kept so an opt-in grade has a target):**

| | coffee-shop cut | "Spread love" |
|---|---|---|
| YAVG median | 61.5 | 102 |
| SATAVG median | 4.1 | 8.6 |
| YMIN / YMAX | **0 / 255** | **0 / 255** |

**The constant is the black point at 0 and highlights reaching 255.** The
midtone level belongs to the scene — an awning-shaded stall is genuinely dark
and Damascus Gate at midday is not. Do not force one YAVG across every film.
Use `curves` (it holds the endpoints); `eq=contrast` lifts blacks.

## Audio

- **Dialogue is primary, and it is CLEANED by default (2026-11-23).** Tal,
  2026-11-02: *"when I'm speaking, you should reduce the background noise so
  there's no like wind in the background."* `build-edit.mjs` now runs DPDFNet
  (`scripts/dpdfnet-clean.py`, its own venv) on every beat, at most 12 dB taken
  away. Measured: background between words down ~10 dB, voice level and words
  unchanged (LESSONS 250). `"denoise": 0` turns it off (music, singing);
  `"denoise": 6-18` sets the limit; `push.denoise` per beat; `"denoiseEngine":
  "deepfilter"` brings the old engine back. Never past 18. No heavy EQ. The 70
  Hz highpass and floor expander still run only with `"audioCleanup": true`.
- Ambient location sound low enough to keep realism without masking speech.
- **MUSIC CHANGES WITH THE STORY (Tal, 2026-12-25: "make this a rule for our edits").** An emotional story is not one song on a
  loop: soft opening -> sad piano on the hard part -> hope -> build-up -> big happy lift on the best moment -> quiet close-up ->
  happy end. Crossfaded, never silent, low under talking. Songs, start points and the full recipe: `formats/surprise-gift-story.md`.
  Commercial songs: say so with the preview (a YouTube Short over 1 minute with a music claim is blocked).
- Music supports the arc, stays below dialogue, rises on movement, reactions,
  the payoff. **Tal, 2026-09-24: "you don't need to add music."** Deliver
  without it; do not caveat every cut for its absence.
- Sound effects only to reinforce a real cut, reveal, or transition.

> If an edit does opt in: denoise per shot, never per beat, and never measure the floor through
> already-cleaned audio — that combination produced an ambience shift he heard
> as a cut at 0:22.

## The quality check — run it against the RENDERED FILE

1. The opening creates a question within the first two seconds.
2. Every retained exchange changes the relationship or advances the story.
3. Captions match the exact spoken timing and stay readable on a phone.
4. POV and observer angles preserve chronological continuity.
5. The most human reaction is not cut off early.
6. Music never competes with dialogue.
7. The ending delivers a clear emotional payoff rather than simply stopping.

| check | measure it with |
|---|---|
| 3 — placement logic | `node system/scripts/test-caption-timing.mjs` — must print 0 0 0. **Run after ANY change to caption placement.** |
| 3 — the rendered file | `python system/scripts/caption-sync.py <render.mp4> <slug>` |
| 4, 5 | `node system/scripts/check-beats.mjs <slug>` |
| 6 | band-energy / `signalstats` |
| 3 - the WORDS are right and are English | `python system/scripts/caption-rehear.py <slug>` - re-hears every beat and prints each caption that differs. Then READ every line as a sentence: one that does not parse is a mishearing (Tal, 2026-12-19: "It's more moving to Israel") |
| 5 - no word clipped at a beat's end | `python system/scripts/beat-endcheck.py <slug>` - re-hears every rendered beat (Groq) and checks its last word is there. Control-tested on dose-5329 (flags the old 22.22 cut of "father?", passes 22.42). A MISS means LISTEN: an accent can be misheard ("those two" -> "those do") |
| no flash: every shot >= 1.2 s | `node system/scripts/min-shot.mjs <render.mp4>` — exit 1 lists every shot under 1.2 s. Control-tested: a planted 0.5 s shot came back as 2.00-2.50. A whip pan can score as a cut, so a hit means LOOK, not reject |

1, 2 and 7 are judgement. Make them by looking at stills of the opening, each
retained in-point, and the last 3 seconds — and **say they were judged, not
measured** (CLAUDE.md §1 Honesty).

---

## Where the detail lives

Everything above is in force by default. These are the appendices — open one
when the job needs it, not to find out what the rules are:

| file | what it adds |
|---|---|
| `formats/*.md` | 49 format presets — the more specific rule wins. **The five styles Tal edits in each open with a CURRENT RECIPE (2026-12-05)**: see STEP 0 |
| `archive/SUPERSEDED-2026-12-05.md` | older rules a newer dated decision overrides, moved verbatim with what replaced them. History, not rules |
| `formats/IMPLEMENTATION-AUDIT.md` | what the code really does vs what the format files promise (2026-12-05) |
| `LESSONS.md` | ~290 numbered defects and their causes, plus dated notes since (newest at the bottom). **Read before a rebuild.** |
| `LOOK-AND-SOUND.md` | the grade/caption/sound measurement working |
| `EDITING-DOCTRINE.md` | provenance: his standard verbatim, as given |
| `formats/two-camera-kindness.md` | the full 52-shot breakdown of his cut |
| `APPROVED-JAMAICA-V14.md` | the first cut he approved |
| `COMPILATION-ORDER.md` | who appears, in what order |
| `ROUTING.md`, `DELIVERY.md` | format classification, Frame.io upload |
| `formats/sa-story-style.md` | **THE ONE STYLE for every AI explainer / AI story** (all references merged, 2026-12-12) - the looks in ai-explainer.md / ai-story-reel.md are its evidence only |
| `QUICK-FIXES.md` | Tal's plain-words notes -> the exact fix, the last-take rule, filming tips (from the guide he shared 2026-12-12) |
| `REPOS.md` | every GitHub repo Tal has handed over: installed or not, what it can and cannot do, measured |
| `TAL-EDITING-BIBLE.md`, `CLAUDE.md` §1/§7 | non-negotiables, machine truths |

On a **creative** call this file wins over any of them and over every generic
skill. On a purely **technical** call (a codec, an API signature) the technical
source wins.

---

**ONE DOOR, MANY TOOLS.** Tal, 2026-09-22: *"i dont want so many skills, i
just want... when i ask u to edit my videos"*, and 2026-09-24: *"whatever you
need to be doing to edit the video to make it the best video editor, you should
use."*

Both are true at once, and the distinction is the whole point:

> **He never picks a tool, and neither does a trigger. This file picks, by
> sub-problem, and opens the file on purpose.**

The 49 editing tools live in `skills/toolbox/` — read by path, never loaded as
skills. That demotion is deliberate: dozens declare *"use this skill EVERY time
the user wants to create a video"*, and when several match one request the wrong
one can win silently, losing the framing, the grade and the caption rules with
nothing erroring. **Pruned 2026-09-27 from 140 to 49** - every cut, and why, is in `toolbox/PRUNED.md`.

**USING THEM IS A STEP, NOT AN OPTION.** Before cutting, open the rows below
that the job actually touches. "I have a toolbox" is not the same as reading it.

| sub-problem | open | watch out |
|---|---|---|
| where a cut may fall; dead air out, laughs kept | `toolbox/cut-video/`, `toolbox/cut-silences/`, `toolbox/cut-mistakes/` | `cut-video`'s own docs record **1-6s MFA drift on retake-heavy footage** — this footage is nothing but retakes. Ground-truth every boundary against real audio. |
| caption craft and every pitfall already paid for | `toolbox/04-captions-and-typography/`, `toolbox/embedded-captions/`, `toolbox/remotion-captions/` | house style is set HERE (white, 1-3 words, lower-middle). They inform timing, never look. |
| proving captions match the speech | `toolbox/caption-qc/`, `toolbox/multilingual-dialogue-qc/` | the pre-delivery gate. Cue lists must be build-emitted, never hand-typed. |
| two cameras / coverage / continuity | `toolbox/02-multicam-and-coverage/` | pairs with `formats/two-camera-kindness.md`, which outranks it |
| story shape, hook, payoff, ordering | `toolbox/06-story-structure/`, `toolbox/director/`, `toolbox/video-storytelling/` | the closest thing to the real gap (below) |
| audio levels, ducking, cleanup | `toolbox/03-audio-post/` | the do-not-over-denoise line is absolute |
| b-roll on the WORD it illustrates | `toolbox/find-broll/` | it does not choose the moment |
| following a subject who WALKS | `toolbox/clipify/` | take the tracker, not its moment-picking |
| genuinely HORIZONTAL footage -> 9:16 (long-form -> Shorts, horizontal B-roll) | `system/vendor/Autocrop-vertical` — `REPOS.md` has the command | one FIXED crop per scene from one frame; its letterbox fallback is not his look. **His Sony clips are sideways portrait with no rotation tag — rotate, never crop** |
| zoom / punch-in emphasis | `toolbox/add-zooms/` | `zoompan` retimes by FRAME COUNT (LESSONS 21). `build-edit.mjs` already owns zoom — **never both on one file** |
| a raw ffmpeg filter or encode question | `toolbox/ffmpeg-skill/` | 42 typed scripts; call with `python`, not `python3` |
| reading a reference into a recipe | `toolbox/07-cinematic-reference/`, `toolbox/08-creator-formats/`, `toolbox/tal-reference-library/` | technique only, never assets (CLAUDE.md 1 Rights) |
| long source -> short | `toolbox/01-longform-to-short/`, `toolbox/youtube-clipper/` | |
| a second opinion on a finished render | `toolbox/vertical-video-editing/` | **steal its quality check, never its pipeline** |
| motion / titles, when a film actually needs them | `toolbox/05-motion-graphics/`, `toolbox/motion-doctrine/`, `toolbox/style-library/` | taste only; they do not know this footage |
| hook or caption copy | `toolbox/tal-scriptwriting/` | |
| Instagram WORDS: a post caption, a comment, a reply, a DM, a reel script, the week's plan | the `ig-*` skills (`skills/ig-caption/` etc., loadable) | they write text, they cannot cut footage. `PYTHONUTF8=1 python`. **`hookscore.py` rates 60/60 of his titles WEAK — never a gate** (`toolbox/instagram-agent/README.md`) |
| an INDEPENDENT check on caption timing | `caption-crosscheck.mjs` (AutoSubSync/ffsubsync) | a PASS is real evidence; anything else means **not checked**. It refuses on a montage and loses lock on sparse street speech - `REPOS.md` has the measurements |
| cutting a person out, a vanish, 3D objects, a split-screen explainer | `formats/talking-to-camera-effects.md` -> `hyperframes-*` skills, `npx hyperframes remove-background` | needs a **clean plate** (2s of the empty room) from the shoot. Not yet built on his footage |
| writing a prompt for an AI shot (image or video), a consistent face across shots | `toolbox/video-prompting/` (model guides + character sheets), `toolbox/seedance2-prompting/`, `toolbox/ai-ad-prompt-guide/`; standard: `assets/references/openart-prompts-2026-11-24/PROMPT-ANATOMY.md` | they write prompts only. Generate through OpenArt, Gemini Flash only, nothing until Tal says go (LESSONS 255) |
| a launch video about a PROJECT or a URL | `/brag-slim` (installed skill) | reads a codebase, **not footage**. Never point it at a shoot |
| an Effect of the Day on a talking clip: liquid-glass graph + counter, LCD screen push word by word, over-the-shoulder zoom with two cards | `node system/scripts/effect.mjs <glass / screen / shoulder> <clip> ...` (header lists every flag; components in `system/src/effects/`, ported from his toolkit PDF) | renders its own entry point, so it does NOT bundle `public/`. Screen push times words from the real transcript (Groq) and holds each >= 3 frames. Shoulder measures the face with `face-eyes.py` and warns when the face moves; **look at the check stills before the render** |
| text BEHIND the head on a talking-to-camera clip | `toolbox/video-edit-skill/` (assemble -> cutout -> HyperFrames template) — `REPOS.md` | **iPhone HDR silently drops every word: retag to BT.709 first** |
| measuring a NEW reference's pace + caption geometry, as a second instrument | `toolbox/ai-video-editor-cooked/` (`AI_EDITOR_HOME=<clone>/.home`) | median shot matches ours to 0.02 s; cut count runs high. **Never its cutter on a conversation (one-speaker tool), never `post`** |
| a word-locked chat/board composition Remotion makes awkward | `toolbox/hypit/` — local path only | ~6 min per 14 s; its generation path is PAID |
| an explainer device as a clip: torn clipping / ledger, social-UI comment or profile card, 90s editor or browser screen, map hop with a plane | `system/projects/ai-story-kit/fx/` (`clipping.py`, `socialcard.py`, `retroscreen.py`, `maphop.py`; `fx/README.md`), 2026-12-05 | one 1080x1920 clip each, used in `CLIPS`; captions OFF over them; render to A:, never C: |
| a music bed with a SHAPE (drop before the turn, return, sub-drop on cards, boom on a name, ding on a count) | `system/projects/ai-story-kit/musicshape.py` (`MUSIC_CUES` / `MUSIC_AUTO` in story.py), 2026-12-05 | keeps the flat bed as `music_lo_flat.wav`; `--dry` prints the times; warns when the bed is < 10 dB under the voice in the speech band |
| a map / counter / diagram INSERT in one of 100 code-drawn styles (transit-map, satellite-briefing, caption-news ...) | `/lemo-opuscar` (loadable skill, `skills/lemo-opuscar/`) | inserts rendered as clips; try it before hand-building a diagram |
| a motion card (406, landscape only) | `toolbox/herk-edit-kit/style-library/registry.json` — `REPOS.md` has the commands | every card is 1920x1080; for 9:16 take the motion as the design, not the file |

**None of this closes the real gap.** Every failure Tal has flagged was a
**selection** failure — the wrong moment chosen, a wheelbarrow captioned "FOR
YOU", a caption drawn after the sentence ended — not a rendering one. These
tools place and polish a shot already chosen. **Choosing is this file's job**,
done by reading the transcripts and looking at real frames.

## STEP -1 — IF THE FOOTAGE IS ON FRAME.IO

When Tal names a Frame.io location — *"go to Social Accords → Assets → Shot in
Israel → What Makes You Happy and edit the best video"* — the source is
Frame.io, not a local folder.

```bash
node system/scripts/frameio-test.mjs                                  # login works? lists projects
node system/scripts/frameio-discover.mjs "SHOT IN ISRAEL/WHAT MAKES YOU HAPPY" --fetch   # metadata + 180p proxies
node system/scripts/frameio-transcribe.mjs --words                     # Groq, cached
#   never prompt it with names - it drops whole lines (LESSONS 65); fix spelling in the captions
node system/scripts/fetch-hq.mjs <slug>                                # originals, ONLY the spans used
```

> **Not `frameio.mjs`.** That older CLI reads a `credentials.json` that does
> not exist and fails with "No Frame.io credentials" (checked 2026-09-28).
> The working login is the SPA+PKCE token the `frameio-*.mjs` scripts share
> (`system/projects/_frameio/`); every session in this folder has it.

**Discovery downloads NO originals.** It pulls metadata, comments, durations
and tiny proxies, and caches them. **Frame.io V4 exposes no transcripts**, so
we transcribe the proxies locally. Read the transcripts to find the strongest
answers, characters, hooks and emotional moments; look at the proxies.

**Only then** fetch the originals — for the handful of clips actually going in
the cut. A shoot is hundreds of GB; discovery must never trigger that.

**Source footage is read-only.** Never delete, rename, move, overwrite or modify
anything in a source folder. The CLI has no such command — keep it that way.

Frame.io transcripts are fine for **discovery**. But if a selected clip is
Hebrew, Arabic or mixed-language, still run `multilingual-dialogue-qc` before
final captions — Frame.io's transcript is not a substitute for the original /
translation / speaker / uncertainty record.

**Delivery:** after Tal approves, `node system/scripts/finish.mjs <slug> --name "TITLE.mp4"` (QA gate -> upload -> verify)
uploads to **Assets → Shot in Israel → Final Videos → Edited by Claude** — the
only approved destination. **Never upload V1/V2/review renders.** Those stay in
chat. No trial variations unless he asks.

---

## STEP 0 — CLASSIFY before loading anything

Answer three questions first. Do not load a single specialist skill until you have.

**1. Which format?** First the five styles Tal edits in (ROUTING.md section 0, Tal 2026-12-05, *"We edit videos in a
couple styles"*). Each file opens with a CURRENT RECIPE; read that first, the rest of the file is evidence:

| he hands over | style | open |
|---|---|---|
| "like Seal on Tour", "travel vlog shorts", him questioning people, 45-60 s | **Travel-vlog short** | `formats/travel-vlog-short.md` |
| a SCRIPT + footage HE shot (him to camera + his B-roll) | **NAS Daily style** | `formats/nas-explainer.md` (target: his "Tal x nvidia in ISRAEL") |
| a topic, no footage of his: AI narrator over found footage, AI shots, maps, graphics | **AI explainer** | `formats/ai-explainer.md` (+ `ai-story-reel.md` for the engine) |
| a real kindness/hope story found online, AI narrator + the real people's voices | **AI story** | `formats/ai-story-reel.md` |
| Meta-glasses / first-person street footage | **POV** | `formats/pov-walk-up.md` (one stranger, the default), `pov-meta-glasses.md` (many strangers), `pov-kindness.md` (helping one person; `pov-kindness-md.md` when he says "MD Motivator" or hands over money to a seller) |
| one tender meeting (hospital, survivor, old couple), told by white cards over the real talk | **Story-card reel** | `formats/story-card-reel.md` |
| a host or celebrity spending a day giving back: voiceover, live mic lines and short interviews with the kids | **Host + charity day** | `formats/host-charity-day.md` |
| him (or someone) talking to camera, cut with a lot of B-roll | **Talking to camera + B-roll** | `formats/voiceover-broll.md` |

Cross-style rules from his 2026-12-05 notes, in every recipe: the most surprising picture goes in the hook; a country
named gets its flag on the word; never a white caption over a white card; check a bite's out-point against the next
speaker's first word. Anything else, or a finer match, from the full table:

| Signal in the footage or the ask | Format |
|---|---|
| **ANY travel video**: The Side Quester, "travel the world with no money", a country folder on Frame.io, a travel reel to recreate, a YouTube episode (2026-10-30). **Anything shot in Israel is separate: never this row** | `no-money-travel` — read it first; it replaces parts of THE STANDARD for travel (grade, music, captions, steady shots). Every build adds `no-money-craft` (which rule wins, clip rules, recipes, methods). VO reels add `no-money-voiceover`, recreates add `no-money-templates` + `no-money-recipes` + `no-money-grades`, YouTube adds `no-money-episodes` |
| Meta Ray-Ban POV, handheld, first-person | `pov-meta-glasses` |
| Walking up to strangers, greetings, giving something | `pov-kindness` |
| **Travel, one real moment with a local, a title on top**, "like my viral Jordan ones", glasses or GoPro interactions (2026-11-01). Check this before any template: it's his proven format | `no-money-interaction` |
| **"POV: Meeting a ___"**: a street interview with someone who carries a surprising identity, "the Nissim one" (2026-11-01), any POV walk-up | `social-accords-house-guide` for the Social Accords account, then `pov-walk-up` **section 0** (his three target reels, 2026-11-26): the walk-up, or a 3-5 s cold open of his own "Wait, so you're a ___?" line and nothing else in front |
| **"Like Erez" / "erezv1" / "fast cuts, fast zooms"**: a staged surprise from two cameras with little dialogue, Tal in the picture as the giver | `erez-fast-cut` — read his reel at 30 fps first; wide → 4-frame zoom → tight → cut; preview before anything |
| One person, real substance, a payoff | `human-story` |
| **Travel, one stranger with one surprising thing about their life, told in his cloned VO with the stranger's own line** ("like the monk one", Nas "He never eats after 12 pm", 2026-11-18) | `narrated-stranger-story`: measured SFX and grade; its tone curve overrides "no grade", nothing else does |
| A SCRIPT + footage he shot, explaining something, facts, numbers (the NAS Daily style) | `nas-explainer` |
| **No footage, explaining a THING** (a deal, a mechanism, a piece of history) with an AI narrator, real proof and designed graphics (2026-12-05) | `ai-explainer` |
| **Tal's own voice over B-roll**: his life story, a mission, a cause, "here's my voice, do the B-roll" | `voiceover-broll` |
| **No footage at all**: "a cool story", "an AI video", "like Jewish Business Report / the Waze one", a person or company to tell the story of (2026-10-05) | `ai-story-reel` — a real story told by an AI narrator with the real people's own voices and found footage; built with `ai-story-kit` (`engine.py`), Arno title-block captions since 2026-12-05 |
| **Someone talking to camera about a person or cause, cut out over changing backgrounds** (articles, B-roll, flags), cut-out people popping in, "like the Women Changing the World reels" (2026-11-29) | `cutout-host-story` |
| One person to camera, no script | `talking-head` |
| **Tal on camera asking for effects** (said on camera or typed): zooms on a word, logo in his hand, cutouts, split-screen explainer | `talking-to-camera-effects` |
| Asking strangers a question, many answers | `street-interview` |
| ONE stranger, one deep question, the answer cut tight, name + city at the end ("Dose of Society" style) | `street-qa-dose` |
| Two people of different faiths side by side (a Muslim and a Jew), Tal asking questions off camera; tight single -> whip -> other single, question card on top | `two-faiths-qa` |
| Two people of different faiths WALKING together, one phone; "like the cousins reel", big white captions (no Arabic), words behind the heads. Also the look for redoing past street interviews | `two-faiths-walk-talk` |
| An organisation, a cause, a mission | `nonprofit-story` |
| A product, a company, technology | `startup-tech` |
| Music-led, feeling over information | `emotional-montage` |
| Talking-head + machine-gun cutaways + kinetic type | `social-accords` |
| 3+ minutes, YouTube | `longform` |
| One long source → several verticals | `longform-to-shorts` |
| **Two people from a stream / debate / call, side by side** ("like the Talia one", Myron x the rabbi, 2026-12-04) | `split-debate`: stacked halves, hard cuts to one face full-screen with a whoosh; since Tal's V2 note (2026-12-04) NO identity emoji, NO title card over the footage, his `classic` captions on the seam |
| A motion-graphic reference to rebuild — same timing, new look | `motion-recreation` |

**State the format and keep going. Do not wait for approval.**

```
FORMAT: POV Kindness — confidence HIGH
```

Then edit. **Only stop and ask when** you are genuinely torn between two formats
whose difference would materially change the video (e.g. `talking-head` at
moderate pace vs `social-accords` at ~41 cuts/min — that choice has produced a
rejected edit before). Otherwise just make the video. Tal wants minimal
babysitting.

**2. Which approved references are closest?** Look them up in
`skills/toolbox/tal-reference-library/references-index.json` (one row per reference: creator, format, measured numbers,
path; built 2026-12-09) and `references.md`, take the **2–5 nearest** by format → subject → emotional register.
(`golden-references/INDEX.md` never existed; this replaces it.)

**Golden references are FORMAT-AWARE.** A lesson from an approved video is
**strong inside the format it came from and weak outside it.** Never apply a
POV-kindness rule to a Nas-style explainer just because it came from an approved
video. Two approved videos do not define all of Tal's content.

If the library has nothing for this format, **say so plainly** rather than
stretching a reference from a different format to cover it.

**3. How complex?** This sets what loads in Step 1.

---

## STEP 1 — LOAD the minimum

**Always:** `TAL-EDITING-BIBLE.md` + the matched preset + the retrieved references.

**Then only what the job needs:**

| Job | Also load |
|---|---|
| talking-head / street interview | `skills/toolbox/04-captions-and-typography`, `skills/toolbox/03-audio-post` |
| human story | `skills/toolbox/06-story-structure`, `04`, `03` |
| montage / compilation | `skills/toolbox/06-story-structure`, `skills/toolbox/08-creator-formats`, `03` |
| nas-explainer / social-accords | `skills/toolbox/08-creator-formats`, `skills/toolbox/05-motion-graphics`, `06` |
| animated explainer | `05`, `06`, `skills/toolbox/remotion-*`, the `hyperframes-*` skills |
| longform → shorts | `skills/toolbox/01-longform-to-short`, `06` |

**Never load for an editing job:** any `gsd-*` or gstack skill (software planning),
`zernio-*` (no account), `extracting-transcripts` (no API key), `slideshow`,
`figma`, `pr-to-video`, `changelog-video`, `product-launch-video`,
`faceless-explainer`, `brag`, `general-video`, `media-use` (they compete on "make a video" but know nothing of his
footage; reach HyperFrames through the `hyperframes-*` skills only for a designed insert).

---

## STEP 2 — EXECUTE: one preferred tool per job

Use the preferred tool. Reach for the fallback **only when the preferred one
fails**, and say that it failed.

| Job | Preferred | Fallback |
|---|---|---|
| ingest / probe | `scripts/index-footage.mjs` | `ffprobe` direct |
| transcription | whisper.cpp `ggml-medium` | WhisperX |
| word-level timing | WhisperX forced alignment | whisper.cpp `-sow -ml 1` |
| visual analysis | CLIP + PySceneDetect (`npm run index`) | frame sampling |
| denoise | `bin/deep-filter.exe -D -a 10` | `ffmpeg afftdn` |
| story + moment + cut | `story-editor` agent | — |
| captions | `proj-recaption` → caption pipeline | `embedded-captions` |
| motion graphics | Remotion | HyperFrames |
| render | Remotion `--crf 24` | ffmpeg libx264 |
| loudness | `loudnorm` → **−14 LUFS** | — |
| caption verification | `tools/verify-captions.py` | — |
| delivery QA | `tools/qa-check.py` | — |

**Split creative from technical.** Claude decides story, moments, hook, shot
choice, pacing, B-roll and music direction. **Scripts measure** word timestamps,
cut points, loudness, dimensions, silence, frame boundaries and export validity.
**Never use judgement where a script can measure exactly.**

---

## STEP 3 — VERIFY before showing Tal anything

- `tools/verify-captions.py <file> --cues <build-emitted cues.json>`
  **Its PASS proves timing only.** On fast cuts (<8s per clip-run) it silently
  skips the text check. Read the findings, not the headline.
- `tools/qa-check.py <file>` — black/frozen frames, loudness, A/V sync
- Pull real stills and **look at them**. Never call a render good because it
  compiled.
- **Check what the title and captions are actually covering.** The measured
  positions are **defaults, not coordinates**. Style consistency outranks
  identical pixel values — see "Layout" below.
- Compare against the retrieved references: runtime, cuts/min, hook length,
  caption density. Flag anything unusual — *"your approved human stories
  introduce the person within 2s; this waits 7s."*

**Confidence labels.** State these, don't bury them:
`VERIFIED` (measured) · `HIGH` · `MEDIUM` · `LOW`.
Anything MEDIUM or below gets checked again before delivery, not assumed.
A translated caption is always *"timing verified, wording unverified."*

---

## LAYOUT — defaults, not coordinates

The measured positions are **where to start, not where to stay.**

Keep the visual language: **title just above the speaker's head, captions in
the lower-middle, short caption groups, one highlighted word where
appropriate.** That is what makes it look like Tal's.

**THE TITLE (section 11, built 2026-10-21, the default in `build-edit.mjs` and
`title-captions.mjs`):** a solid white rounded box tight to the text, two lines,
black **Barlow Condensed Black Italic**, centred, sentence case, no yellow, no
emojis, on screen from the first frame, no fade-in. `make-title-box.py` draws it
(font: `assets/brand/fonts/`, OFL — on a new machine fetch
`BarlowCondensed-BlackItalic.ttf` from github.com/google/fonts `ofl/barlowcondensed/`).
`lib/title-place.mjs` places it by measuring the face on the RENDERED opening
(`face-eyes.py`): box bottom 22 px above the crown, never above y 215 so it never
covers the top-right logo; when the head is too high for that it goes under the
chin and the build says **LOOK at it**. `"titleY"` overrides; `"titleStyle": "pill"`
brings back the old white/yellow pill for re-cuts of earlier series.

**THE OUTRO (section 11) is HIS file.** Tal, 2026-10-21, on one designed here:
*"forget that, I'll give you the outro file."* Drop it at
`assets/brand/social-accords-outro.mp4` (or .mov/.webm). `make-outro.mjs` conforms
a copy once (1080x1920 fitted on black, 30 fps, limited range, stereo AAC) and
`stamp-logo.py` — already the last step — appends it after stamping, so the
top-right mark is never on it. **Until the file is there, no outro is added and
`stamp-logo.py` says so** — never stand in a made-up one. `--no-outro` for a
collab creator's cut or the Ezel videos. It replaces the old black end card: do
not also set `"endCard"` in a `title-captions` spec.
**ONE SECOND.** Tal, 2026-11-26: *"the ending screens should only be one second."*
`make-outro.mjs` cuts his file to its first second (flash + logo landing). Never longer (LESSONS 271).

**But the footage wins.** If the default position would cover a face, eyes, a
sign, or the object being talked about, **move it** — and keep it moved for that
shot only. A caption sitting over someone's mouth is worse than a caption 6%
higher than usual.

**Always stay inside the Reels/TikTok/Shorts safe zones.** Platform UI eats
the bottom ~400px (about 20%), the top ~220px and the right ~150px (the
like/comment rail) of a 1080x1920 frame. These numbers come from
`system/src/lib/safe-area.ts`. This line used to say ~250px bottom and ~130px
top; corrected 2026-09-29. A title pushed too high or a caption pushed too low
disappears behind the platform's buttons.

`style consistency > identical pixel coordinates`

---

## STEP 4 — DELIVER

### The chat is the review workspace

```
RAW FOOTAGE → EDIT → LOW-RES REVIEW IN CHAT/STUDIO → NOTES
           → LOW-RES REVIEW → ... → APPROVED
           → FULL-QUALITY FINAL → qa-gate.mjs → Frame.io (verified) → local copy deleted
```
(2026-12-09: the `Videos Edited by AI/` folders below are historical and do not exist. Nothing is kept local:
CLAUDE.md §1, amended 2026-10-12. The approved final lives on Frame.io.)

**Every review version is shown in this chat, not filed in a folder.**

- Render low-res (`--scale 0.5`, or a compact re-encode under ~25MB) into the
  project's own `projects/<slug>/preview/` — **a temp location, not a
  deliverable**
- Send it into the chat with the short summary below
- Revise on his notes, render again, show again
- **Do not accumulate V1/V2/V3 in `Videos Edited by AI/`.** Review renders are
  working files. Overwrite or discard them freely

### Only what he approved gets filed

On *"approved" / "final" / "this is good" / "use this one" / "ship it"*:

1. Render the **full-quality** final
2. Run final QA — `verify-captions.py`, `qa-check.py`, loudness to −14 LUFS
3. Save to **`Videos Edited by AI/Finals/<Title> FINAL.mp4`**. Never overwrite
   an existing final
4. `node system/scripts/video-manifest.mjs`
5. **Preserve the project metadata** — `projects/<slug>/` keeps `project.json`,
   `AI_DRAFT.json`, revisions, the edit-JSON and the build-emitted cues, so the
   edit can still be revised later. The review MP4s are disposable; **the edit
   data is not**

### The folders

```
Finals/     approved, full-quality, QA'd. The main library
Trials/     intentional ALTERNATES kept on purpose (Hook A vs Hook B). 1–2 max
New Edits/  only when there is a real technical reason to preserve a render
Posted/     confirmed posted. Never guess this
Archive/    the 120 legacy videos. Do not re-edit
```

**`Trials/` is not the revision cycle.** V1 → V2 → V3 is normal review and lives
in chat. `Trials/` is for two genuinely different creative versions Tal asked to
keep side by side. It has nothing to do with Instagram trial reels.

**The permanent library should contain what he approved or asked to keep —
nothing else.**

Naming: `<Title> FINAL.mp4` → `No Limits - Matthew FINAL.mp4`.
Alternates: `<Title> - Hook A.mp4`.

Then update the manifest: `node system/scripts/video-manifest.mjs`

### Sending a review version — one line, then the video

```
No Limits — Matthew | Human Story | 1:14 | Review V1
```

**That is the whole message.** Send the video. Say nothing else.

**Do not explain or defend the edit before he has watched it.** No rationale, no
beat-by-beat, no list of what you tried. He watches first, then asks. Anything
you want to justify can wait until he has an opinion of his own.

The only exception: a caveat he **must** know before watching — a constraint you
could not satisfy, a translation nobody has verified, a shot you had to use
despite a flaw. One line, after the video, not before.

Usually one strong edit is what he wants. If testing hooks, make **1–2
meaningful variations, never ten tiny ones.**

---

## STEP 5 — LEARN from the approval

This is the main learning loop, and the richest signal in the whole system: the
**delta between the V1 you made and the final Tal approved.**

Capture what changed and why:

title was too low · hook was 4s too long · wrong B-roll choice · reaction needed
another second · captions too large · music too dramatic · he preferred natural
audio · he rejected a rewritten sentence · he removed motion graphics

### Two tiers of approval — do not confuse them

| | What it means | What you do |
|---|---|---|
| **APPROVED FOR POSTING** | "approved", "good", "ship it" — it is good enough to post | Render the final. **Do not treat every detail as ideal.** Learn only from what he explicitly corrected |
| **GOLDEN REFERENCE** | "perfect" · "this is exactly it" · "I really like this edit" · "use this style going forward" | Add to `golden-references/` with a real measured analysis, tagged with its format |

Most approvals are the first kind. **Only the second kind defines style.**

### Where a lesson goes

**To the FORMAT file, not the bible, unless it is genuinely universal.**

- A POV correction updates `formats/pov-walk-up.md`, `pov-meta-glasses.md` or `pov-kindness.md`
- A correction that changes one of the five styles also updates that file's **CURRENT RECIPE** at the top; the
  older rule it overrides moves verbatim to `archive/SUPERSEDED-<date>.md` with a one-line pointer (2026-12-05)
- A human-story correction updates `formats/human-story.md`
- Only a rule that holds across *every* format belongs in `TAL-EDITING-BIBLE.md`

Then classify the scope:

- **Video-specific** ("cut this clip") → the project's `NOTES.md`, do not generalise
- **Reusable** → check the existing rule first. Agrees → strengthen it, add the
  example. Refines → narrow the old rule's scope, keep both. **Contradicts →
  surface it and ask which wins.** Never silently stack contradictory rules.

**A contradiction usually means a missing format distinction**, not a changed
preference.

### THE BENCHMARK — corrections before approval

**This is the real measure of whether the system is learning.** Not vibes, not
how good a single edit felt.

Count the **meaningful corrections** Tal makes before he approves — a note that
changes the edit. "Make the hook shorter", "wrong B-roll", "title's too low"
each count as one. "Looks good" does not. Typos and repeats of the same note do
not.

Record on every approved final:

```json
"review_rounds": 3,
"corrections_to_approval": 8,
"corrections": ["hook 4s too long", "title too low", "cut the drone shot", ...]
```

`node system/scripts/video-manifest.mjs` carries these fields.

**The trend is the signal.** Video 1 at 14 corrections, video 5 at 6, video 15
at 2 means it is working. A flat or rising count means the lessons are being
written to the wrong place — most often a format-specific lesson filed as a
global rule, where it is too vague to fire, or a global truth filed under one
format, where it never gets loaded again.

**Review the trend every ~5 videos.** Report the number honestly even when it
goes the wrong way.

### Provisional formats

`nonprofit-story`, `startup-tech`, `longform`, `longform-to-shorts` are marked
**PROVISIONAL** — nothing in them was measured from an approved Tal video. On
the first real edit in one of those formats, **replace the guessed rules with
what he actually corrects.** Never present guessed style knowledge as though he
taught it to you.

---

## DELIVERY — chat first, Frame.io only after he says yes

Tal, 2026-09-24, after having every uploaded cut deleted: *"for the Frame.io,
we should start it locally in the chat, and then move there."*

1. Render locally.
2. Show a **low-res preview in chat**.
3. **He approves.**
4. Only then: full-quality render → `node system/scripts/qa-gate.mjs <final>` → `node system/scripts/frameio-deliver.mjs
   <final> --name "<Title>.mp4" --folder "<folder>" --allow-any-folder` (AUTOPILOT step 9). **Never `auto-deliver.mjs`**:
   it uploads every render in every project with no approval check (2026-12-09 audit).

Uploading a review version is a defect, not a convenience. `EDITED BY CLAUDE` on Frame.io **no longer exists**
(DELIVERY.md, LESSONS L4202); never target it.

**Re-rendering something already delivered? Bump the version first.**
`build-edit.mjs` writes to `cfg.out` and will overwrite it in place.

## NEVER

- Ask Tal which skill to use. Decide here.
- Post anything. Publishing is `content-engine` + an explicit yes from him, and
  the ShortSync key is currently missing.
- Re-edit or bulk-analyse the 120 archived videos. Archive means archive.
- Install a new repo or skill to solve a problem the current system can handle.
  If proposing one, state: PROBLEM / CURRENT METHOD / NEW TOOL / WHY BETTER /
  DOWNSIDE / DO WE ACTUALLY NEED IT.
