# Common builder brief, 2026-12-07 (main session). Read this, then your own story section in your prompt.

You are building (NOT rendering) an AI explainer for Tal (Social Accords, "The Story You Never Knew"). Repo root:
C:/Users/taldo/Downloads/videos to edit. Git Bash.

1. Read in full: system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md (UPDATE 2 and 3 override earlier lines: CAPLOOK
   "rolefont", yellow cards wcard:#FACC27, GRADE/IMPACTS/SNAPCUTS True, PACE (45,60), the GLITCH GATE).
2. Read the bottom ~40 entries of skills/tal-video-editor/LESSONS.md (every 2026-12-06 and 2026-12-07 entry: strips sit
   ABOVE the middle caption, flags on strip shots go under the caption at y 1210, flag coordinates are the sticker CENTRE,
   no same-clip jump cuts, captions never move, a test edit uses the whole encounter).
3. Working examples: system/projects/ai-story-malala/v1/story.py (real bites from news footage), ai-story-ruth-handler/v1,
   ai-story-damascus-torah/v1, ai-story-fitness-coach-yoel/v1 (a person's own social clips as the bites).

Story: Tal's scriptwriting rules (skills/toolbox/tal-scriptwriting/SKILL.md section 4): ~150-170 narrated words, 60-80 s,
hook in 2 s (most surprising true picture + a number or contradiction), warm, human, no politics, nothing negative, no fact
twice, ending pays off the hook and reuses hook pictures. The person's OWN voice says the key line on camera when such a
clip exists (exact in/out from word timings, 0.12 s before the first word, ~0.45 s after the last, nobody else's voice at the
edges). Fact ledger script.md: every line with its URL; uncertain facts attributed ("he says") or cut. Never invent a fact.

Footage: A: drive is UNPLUGGED. Put footage in C:/Users/taldo/claude-work/<slug>/ (keep it under ~2 GB; C: is shared
by three builders at once, check `df -h /c` and stop downloading if it drops under 15 GB). YouTube blocks yt-dlp (do not get
around it, never use browser cookies). Use: the subject's own public pages/sites/Instagram-hosted pages that download
without login, Dailymotion (API search + yt-dlp), archive.org, Wikimedia Commons, Vimeo, news sites' embedded MP4s, Library
of Congress. Real moving footage first; photos with slow moves where needed; NO OpenArt or any paid generation. Every country
named gets its flag sticker; no political flags. Sources must not be HDR (tone-map to bt709 if ffprobe says
arib-std-b67/smpte2084). Credit lines for agency/news pictures as in the Malala/last-Jew stories.

Build: bash system/projects/ai-story-kit/new.sh ai-story-<slug> v1; env: export PYTHONUTF8=1; set -a;
. "C:/Users/taldo/Downloads/videos to edit/system/.env"; set +a (NEVER print keys). voice.py (George JBFqnCBsd6RMkjVDRZzb,
SPEED 1.1), prep.py, engine.py, musicshape.py (reuse an already-levelled bed from another story's sfx/ and say which and
why), node ../../ai-story-kit/jscheck.mjs index.html. Do NOT edit engine.py, musicshape.py, fx/*.py or any other story's
folder (copying files out is fine). No git. No posting. NEVER render, never run hyperframes or npx hyperframes.

Run the full GLITCH GATE (UPDATE 3) and look at a still of every clip crop (faces, logos, burned captions, watermarks).
Hand back, concisely: narration text, the hook, length + cuts/min (engine summary line), the musicshape voice-over-music
line, gate results, every caveat (rights per source, uncertain facts), and confirm the v1 folder path is ready to render.
