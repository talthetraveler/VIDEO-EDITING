---
name: codex-assistant
description: "Claude's assistant: OpenAI Codex, on this Windows computer, on Tal's ChatGPT Plus plan (no API key, no extra cost). Claude uses it BY ITSELF, without being asked, when a second mind makes the video better: a script that should sound like Tal, a cold-viewer review of a storyboard, stronger ideas, animation code, a stuck technical problem, AI pictures. Also when Tal says 'ask Codex', 'use ChatGPT', 'get a second opinion'. NOT for cutting, choosing the story, rendering or the last check: those stay with Claude and tal-video-editor."
---

# Codex, the assistant

Tal, 2027-01-02: *"Claude, you are still the main video producer and are responsible for the entire project. I want Codex to act as
your assistant, not replace you ... Automatically involve Codex whenever you believe its assistance will improve the quality."*
He never talks to Codex. Everything runs on the Windows computer, the Mac can be off.

```bash
cd "C:/Users/taldo/Downloads/videos to edit"; export PYTHONUTF8=1
python system/scripts/codex-ask.py --check                                                    # signed in, plan, how much is used
python system/scripts/codex-ask.py --project <slug> --role review --image Storyboard_1.jpg Storyboard_2.jpg --task "..."
python system/scripts/codex-ask.py --project <slug> --role script --task "..."               # ideas | fix work the same way
python system/scripts/codex-ask.py --project <slug> --role animation --work <name> --task "..."   # may write, only in that new folder
python system/scripts/ai-image.py --kind broll --out system/projects/<slug>/codex/images/x.png --prompt "..."   # pictures (openai-image)
```
Run it in the background (1-4 minutes) and keep working.

## When to call it, without being asked
| moment | role | why |
|---|---|---|
| a script is written, before Tal sees it | script | a second ear for "would Tal say this"; `voice-check.py` runs first |
| a storyboard is made, before Tal sees it | review, with the pages as `--image` | a cold viewer who did not build it |
| the hook or the idea feels weak | ideas | |
| a number or date needs a graphic | animation | only after real footage was ruled out |
| a bug survived one honest try | fix | |
| no real picture exists, and Tal said yes to an AI one (2027-01-02: "no need for AI generation of pics") | ai-image.py | |
Do not call it for what Claude can settle in a minute, for captions, cuts, trims, facts, or to be agreed with.

## How they work together
1. One clear task, with what was already tried. Codex reads `system/codex/GUIDE.md`, the project's `codex/BRIEF.md` (Claude writes it: the
   story, the checked facts, Tal's own lines) and `storyboard.json` by itself.
2. Judge the answer. Use what is better, drop the rest, check every fact yourself. Fill in "What Claude did with it" in the saved answer.
3. Feedback goes back in the same talk (run the same role again). **3 rounds at most, normally one.** Then Claude decides.
4. Each video and role has its own talk (`codex/session-<role>.json`), so two stories never mix. `--new` starts again.
5. Tell Tal only what changed in the video because of it, in one line.

## What it can and cannot do (tested 2027-01-02)
- Yes: script, ideas, review of pictures, code for animations, AI still images, editing a still image.
- **No AI video.** OpenAI closed Sora (app April 2026, API September 2026), and no ChatGPT plan makes video now. Moving pictures = Tal's footage,
  a slow push on a still, or Remotion / HyperFrames. Other AI video tools cost credits: only with Tal's yes.
- It cannot hear. It cannot play a video: give it frames.

## Money and limits
Signed in with ChatGPT, every API key is removed before it starts. The script reads the plan's own counter and stops at 80% of the 5-hour window or
90% of the week. Pictures use 3-5 times more of the plan than text. At a limit: carry on without Codex and tell Tal. Never a paid key, never buy credits.
Signed out: Tal runs `codex login` himself on this computer. Never type his password.

## Private
Allowed: the story, frames and words of the video being worked on. Not: `.env`, logins, cookies, the sidequester kit, other projects, and nothing from a
video with private children's material unless Tal says so for that video. `codex/` folders stay out of git.
