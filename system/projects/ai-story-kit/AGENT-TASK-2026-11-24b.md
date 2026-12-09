# Batch task 2026-11-24 (evening): 7 stories from Tal's backlog

Tal said "Go" to these 7. You prepare ONE of them. Read, in order:
1. `skills/tal-video-editor/AI-VIDEO-GUIDE.md` (the one guide, it wins)
2. `system/projects/ai-story-kit/AGENT-BRIEF-2026-11-24.md` and `AGENT-BRIEF-2026-11-23.md` (mechanics, hard rules)
3. Worked examples, copy their shape:
   - story with narrator + archive: `system/projects/ai-story-nathan-straus/v1/` (story.py, script.md, AI-SHOTS.md)
   - story with the person's own real bites: `system/projects/ai-story-imam-abubakar/v3/`, `ai-story-wasi-mohamed/v2/`
   - podcast clip: `system/projects/podcast-mosab/v2/`, `podcast-william/v2/`
4. Your research: `system/projects/carousels/<name>/SOURCES.md` and its `photos/`. Re-use them; verify.

Setup: `bash system/projects/ai-story-kit/new.sh <project> v1` after putting raw photos in `system/projects/<project>/raw/`.
Then write `v1/story.py` (or `clip.py`), `v1/script.md` (script + fact ledger with a named source for every fact),
and `v1/AI-SHOTS.md` ONLY if a beat has no real picture (OpenArt prompts per PROMPT-ANATOMY; placeholders `g_*.jpg`).
Use as few AI shots as possible (0-3). Never a generated face of a real person.
Voice: run `PYTHONUTF8=1 python ../../ai-story-kit/voice.py` (ElevenLabs, allowed) then `prep.py`, then `engine.py`,
then `node system/projects/ai-story-kit/jscheck.mjs index.html`. That is the end: NO hyperframes render/snapshot, NO OpenArt, NO Blender, NO gen.py.

Story rules: hook in 1.5 s naming the famous name or the paradox; fall -> turn -> proof -> ending on the strongest human line;
45-75 s; every shot is the noun said; every place a geo map; nothing black; warm tone, nothing hateful toward any people or faith.
The person's own real voice beats a narrator wherever a clean interview exists (YouTube via system/bin/yt-dlp.exe into A:/CLAUDE WORK/<name>/).

Report under 300 words: folder, duration, hook line, beats with sources, what covers what, AI shots needed (names), unverified items,
any rights caveat (non-free photos/footage), missing engine features.
