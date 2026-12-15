# Rebuild brief, 2026-12-15 (main session). The glitch-fix pass over the AI explainers on Frame.io.

Tal: "make sure there's [no] glitches and bugs with the AI explainer video ... fix the AI videos that are currently in the frame.io".
The audit (AUDIT-2026-12-15.md) found glitches in 51 of 54 titles. engine.py is now the GLITCH GATE version (ENGINE-FIX-2026-12-15.md).
You rebuild the stories you are given so each passes the gate with zero refusals and nothing Tal would call a glitch.

Repo root C:/Users/taldo/Downloads/videos to edit. Git Bash. PYTHONUTF8=1. `python` not python3. Never print keys (.env).

For EACH story, in the order given:
1. Read its section in AUDIT-2026-12-15.md + any Frame.io notes quoted there (Montana's notes are Tal's team: act on glitch notes;
   content/voice notes -> list them in your report, do not rewrite the story).
2. NEW VERSION FOLDER: copy the latest version folder (the one the audit names) to the next number (v3 -> v4), never edit the
   version that is on Frame.io. Delete copied render outputs (*.mp4, draft/final_draft) from the new folder; keep src/, vo/, sfx/.
   Name in the render must become "<slug> V<n>" (check how story.py / new.sh sets the title).
3. Run `python ../../ai-story-kit/engine.py` in it. Resolve every REFUSED line by the table in ENGINE-FIX-2026-12-15.md
   (BITE: trim/split behind B-roll; CLIP: shorten/swap, or `cutok` only after LOOKING at the frames; REPLAY/JUMP: one continuous range
   or another clip; BLACK: a real picture; CARD: own text; FACE: re-frame / caption slot; OVERLAP: move the WHO label).
   Read EVERY "FIXED" line and check it on frames (the engine may auto-shift a designed punch-in).
4. Fix every audit item for that story even if the gate did not flag it (look at the times listed).
5. NO letterbox strips (Tal 12-13) and avoid the "tall" picture-in-blur window unless nothing else keeps captions off a face; if you
   use it, say where and for how long. Captions never on a face (Tal: "always"). No text on text.
6. Run facesheet.py, inpoints.py, the kit checks, jscheck (node ../../ai-story-kit/jscheck.mjs index.html). LOOK at the face sheet.
7. Do NOT render, never run hyperframes. Do NOT edit engine.py or other kit files (report engine bugs to me instead). No git, no
   Frame.io, no posting. Stay inside your own stories' folders. If C: free space drops under 10 GB, stop and report.

Report per story, concisely: ready folder path (gate stamped), refusals resolved and how, FIXED lines accepted/overridden, any
tall-window use, open doubts, Montana content notes not acted on.

## UPDATE 12-15b (engine live, commit c2a52cf)
- The face gate now covers EVERY caption look (deploy, capx, default, obsession) and the WHO label; facesheet.py shows all looks.
- story.py edits no longer wipe words.json (audio-hash stamp). No more touch/keep workarounds needed.
- renderq2 names files "<slug> V<n>" from the version folder.
- FACE refusal, in this order of preference: (1) re-frame the shot (x / zoom) so the chin clears; (2) the engine's slot above
  the head (on hair/background), if it reads cleanly; (3) the "tall" picture-in-blur window for THAT BITE ONLY (precedent:
  Mashaly's two talking bites); (4) swap the picture. NEVER the horizontal "band"/letterbox (Tal banned strips 12-13).
  Never hide a spoken line's caption to dodge the gate unless nothing else works - and then say so.

## UPDATE 12-15c (wave 2)
- Engine 12-15c is live: safe chin on close-ups (box bottom or mouth + 1.0 x eye-mouth, +40 px), big key-word blocks face-checked.
- Tal APPROVED the tall picture-in-blur window for full-face talking bites ("Window is fine"). Still never the horizontal band.
- Ending: if the story ends on "Follow The Social Accords for stories that unite people" (or any website end card), replace the
  line with exactly "Follow for more stories." (voice.py, the story's own VOICE) over a real picture; stories that end on their
  own line without a CTA stay as they are. Give the last line a 0.8-1.0 s hold; ease the music out, no dead stop.
  The outro is now 1.8 s with a 0.35 s cross-fade (append-outro.sh) - nothing to do in story.py.
- Do NOT re-voice a story with another voice. Keep its narrator.
- The A: drive is mounted again: projects whose sources live on A: can be rebuilt now (Dalia Ziada, Irena Sendler, Parastoo,
  Imam Abubakar, Levi Marhabi) and close-ups can be re-cropped wider from the A: originals where that beats a window.
- glitchcheck now tolerates planned cuts within 1 frame.

## UPDATE 12-15d (wave 3 - the last 20 titles still glitched on Frame.io)
- Tal 12-15: "fix all the notes, and then replace it in the frame IO ... there shouldn't be any ones in the frame IO that have
  comments". Every story in this wave gets uploaded over its old Frame.io file once it renders clean, so it must be glitch-free.
- Counters must never show 0 or a wrong number on their first frame (audit item 9): start the roll near the target or hold the
  final value. Number cards on near-black need a real picture behind them.
- Montana's voice notes ("should be your voice") are acted on in this wave where named in the story's brief line: re-voice with
  Tal's voice A (VOICE 3s5Mlp2AkrifV1ZooVYY, STABILITY 0.55, SIMILARITY 0.95, STYLE 0, SPEED 1.0, no tighten.py) and write full
  sentences, not fragments (Tal: "it needs to make full sentences").
- Old-style white-flash photo transitions are out: hard cuts or the pop-in.
- All renders now come out yuv420p (append-outro.sh fixed 12-15e); nothing to do in story.py.
