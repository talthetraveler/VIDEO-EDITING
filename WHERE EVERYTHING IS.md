# Where everything is (checked 2026-12-05)

Everything that makes Claude edit your videos lives on THIS LAPTOP. One folder is the front door; four other
places hold the rest, and the front door points to all of them. GitHub only has an old backup.

| What | Where | What's in it |
|---|---|---|
| **The front door** | `Downloads\videos to edit\CLAUDE.md` | The operating manual. Every chat opened in this folder reads it first, automatically. |
| **Your editing skill** | `Downloads\videos to edit\skills\tal-video-editor\` | The one editing skill: your standard, 48 format presets (`formats\`), `LESSONS.md` (5,300 lines of your corrections), `REPOS.md` (all 42 GitHub repos you gave me: what each does, tested or not). |
| **Editing tools** | `skills\toolbox\` (76) | Caption, cut, audio, b-roll, motion, prompt-writing tools. Opened by the editing skill when a job needs them. |
| **Instagram writing** | `skills\ig-*` (13) | **Jake Schincariol's `instagram-agent-skill`**: captions, hooks, comments, DMs, plans. Plus `brag`, `copy-video-style`. |
| **The machine** | `system\` | Scripts that cut, caption, render, check and upload; Tal Studio; your Frame.io login (never leaves the laptop). |
| **References you gave me** | `assets\references\` (112 folders, 7 GB) | Every reel you pointed at: the file, frames, measurements. Catalogue: `skills\toolbox\tal-reference-library\references.md`. Your brand: `assets\brand\` (logo, outro, fonts). |
| **Tab's handoff** | `system\vendor\tab-handoff\` | The repos and notes Tab used (2026-10-30), installed here. |
| **Installed GitHub repos** | `system\vendor\` and `A:\tools\repos\` | The repo code itself (A: holds the big ones - the C: drive is almost full). |
| **HyperFrames + general skills** | `C:\Users\taldo\.claude\skills\` | HyperFrames (9 skills) and general-purpose ones. Every Claude chat on this laptop can use them, in any folder. |
| **Claude's memory** | `C:\Users\taldo\.claude\projects\C--Users-taldo-Downloads-videos-to-edit\memory\` | ~90 short notes (your rules, accounts, preferences). Loaded into every chat in this folder. |
| **Connectors** | Your Claude account (Settings -> Connectors) | Notion, Google Drive, Gmail, Calendar, Metricool, Supermetrics, Supabase, Vercel, Figma, OpenArt, HyperFrames cloud, Linear, your DM automation, SuperProfile. They follow your ACCOUNT, so any chat you are signed into has them. Local ones (Audacity, Obsidian, mimic) are in `.mcp.json` in this folder. |
| **Footage and finished videos** | Frame.io (+ the A: drive while a job runs) | Source footage and approved finals. Nothing rendered is kept on the laptop. |
| **Backup** | GitHub `talthetraveler/VIDEO-EDITING` (public) | Last updated 2026-11-08. Missing a month of skills and lessons. Nothing reads from it. |

## How a chat "knows" how to edit
It does not remember past chats. Each new chat in this folder reads `CLAUDE.md` + the memory notes; when you say
"edit this" it opens `tal-video-editor\SKILL.md`, the matching `formats\*.md` and `LESSONS.md`, then uses the tools.
Every correction you give is written back into those files - that is how the next chat starts better.

**Rule of thumb: start editing chats in the `VIDEO EDITING` group (this folder, on this laptop).**
