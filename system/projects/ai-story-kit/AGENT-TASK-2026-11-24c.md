# Fix task 2026-11-24 (late): no repeated pictures, every shot the noun

Tal watched the batch and said: *"never use the same picture ... I saw you use the same picture on 24 seconds and then on 45 seconds
... it'd be way better if you zoomed in ... why is there just a random picture? ... You got to review these shots."*
Read `skills/tal-video-editor/LESSONS.md` 257-261 first, then `AI-VIDEO-GUIDE.md` and `ai-story-kit/AGENT-BRIEF-2026-11-24.md`.

## The rule
A picture (a photo file or a video clip file) appears ONCE in the film. Allowed exceptions only:
1. a back-to-back punch-in on the same beat (same photo, consecutive shots, zoom changes);
2. the same speaker's interview bite resuming after a cutaway inside that same bite;
3. the final callback line: it must be a tight zoom (`z1.5` or more) with a different x (object-position) than the first use,
   so it reads as a new shot.

Also: every shot must be the noun said on that word. A website screenshot or an unrelated photo under a line is a defect.

## What to do
1. List the PLAN in timeline order (geo shots don't count: their photo is only a placeholder under the map).
   `python C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/repeats2.py <v1 dir>`
   prints every repeat that is not adjacent, plus the unused photos already in `photos/`.
2. Replace every later repeat with a NEW picture of that beat's noun. Order: unused photos already downloaded -> new real photos or
   footage (Commons, archives, YouTube via system/bin/yt-dlp.exe into A:/CLAUDE WORK/<name>/; go slowly, Commons rate-limits) ->
   our own graphics (geo map, title, counter) -> an AI shot ONLY if nothing real exists: write the prompt into AI-SHOTS.md as
   `g_<name>.jpg` with a placeholder and list it in your report. Never a generated face of a real person.
3. New photos: resize like new.sh does (max 2000 px) into `v1/photos/`, add a PC credit line with the licence.
4. Do NOT change the narration (L), SEQ or the bites' audio ranges. Do not touch vo/ or words.json.
   After editing story.py run: `touch voice.wav` (so the engine keeps the word timings), then
   `set -a; . <repo>/system/.env; set +a; PYTHONUTF8=1 python ../../ai-story-kit/engine.py` and `node ../../ai-story-kit/jscheck.mjs index.html`.
   Then run repeats2.py again: it must print no REPEAT lines except the allowed callback.
5. Do NOT render, snapshot or generate AI images. Do not edit ai-story-kit/ or skills/.
6. Report in under 200 words: each repeat and what replaced it (file, source, licence), any AI shot needed, anything unverified.
