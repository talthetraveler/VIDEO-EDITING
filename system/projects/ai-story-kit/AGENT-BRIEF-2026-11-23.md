# Shared brief for agents preparing Tal's reels (2026-11-23 evening)

Tal: *"I feel like you're doing a bad job at editing videos."* A 25-reel re-study followed. Its rules are law for this batch:
- `skills/tal-video-editor/formats/podcast-clip.md` **section 0** (read it whole)
- `formats/ai-story-reel.md` **section 0c and its RE-STUDIED box**
- `skills/tal-video-editor/LESSONS.md` **249 and 250**
- the evidence: `assets/references/podcast-refs-2026-11-23/ANALYSIS-*.md`

## Two kinds of video
1. **PODCAST CLIP** (DiploAct look): the person's REAL voice only, no narrator.
   - Engine: `system/projects/ai-story-kit/podcast.py`. Its header lists every option.
   - Worked example: `system/projects/podcast-drphil/v1/clip.py`, read it first.
   - Full-bleed 9:16 crops of the interview, one crop per camera angle. Measure the face position on stills.
   - Run the passage whole, with pauses trimmed.
   - Real B-roll only where it names or proves something.
   - Our own kinetic text ("kinetic", "punch") where a line deserves it.
   - Word-by-word captions with one gold key word.
   - A music bed that follows the story (MUSIC keyframes). A level of -1 dB puts it about 9 dB under the voice; -60 is silent.
   - End on the strongest line, with no end card.
2. **AI-VOICE STORY** (DeployTLV look): `engine.py` with `LOOK = "deploy"` in story.py.
   - The George narrator (`JBFqnCBsd6RMkjVDRZzb`) joins the subject's own real bites.
   - Bites full-bleed: give a V shot a NUMBER for x (object-position %), never `tall50`, `wide` or `band`.
   - **No AI images** (no gen.py / Agnes). Mood shots are real photos or footage.
   - Every number is shown with its source: a photo of the article or headline, or the PC credit naming the outlet.
   - **Hard cuts:** do not use the `whip` flag.
   - 48-60 s total.
   - The last line is a callback to the hook, over the FIRST picture again. The 1.7 s logo card follows automatically.
   - Worked examples of the story.py format, in the OLD look, so copy the shape and not the look: `system/projects/ai-story-dalia-ziada/v1/` and `ai-story-mosab-yousef/v1/`.

## Rules for every agent
- **Prepare only.** Run `PYTHONUTF8=1 python ../../ai-story-kit/podcast.py` (or `engine.py`) to build index.html.
  **Do NOT run `hyperframes render` or `snapshot`.** The parent renders one video at a time.
- **Do NOT edit anything in `system/projects/ai-story-kit/`.** If you need a feature, describe it in your report.
- Source `system/.env` for keys (`set -a; . "<repo>/system/.env"; set +a`). Never print a key.
- Downloads:
  - YouTube with `system/bin/yt-dlp.exe`, into `A:/CLAUDE WORK/<name>/`, never into the repo.
  - Commons pictures with `python <scratch>/commons_get.py <outdir> "name.jpg=File title"`, where
    `<scratch>` = `C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad`.
  - Search Commons with `commons.py "query"` in the same folder.
  - Wikimedia rate-limits: go slowly.
  - **Never put Tal's name or email in any request to an outside service.**
- **Verify the cut:** read the cut's own `words.json` as English and check every join.
  - Never cut anyone off mid-word.
  - Fix misheard words with FIX.
- **Never anything empty or black on screen** (LESSONS 249).
- **Nothing negative or hateful toward any people or faith.** Social Accords is warm.
- Credit the source show on screen (name-tag role line, or BITECREDIT).
- **Report in under 300 words:**
  - the folder and duration;
  - the passage or bites, with source times and lines;
  - what covers what;
  - everything unverified;
  - any engine feature you needed but did not have.
