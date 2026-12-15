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
