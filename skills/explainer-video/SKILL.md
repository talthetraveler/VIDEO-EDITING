---
name: explainer-video
description: "Draw an explainer scene ENTIRELY IN CODE (Three.js / Canvas) in one of the 133 templates of doorlessai/explainer-video: vox-halftone map, spotlight-map-flyover, battle maps, 3D globe, day-one ink essay and so on. Use when Tal asks for this repo by name, for a Vox / Kurzgesagt / Johnny Harris style drawn scene, or for a drawn insert. NOT for his footage: a shoot, a clip, 'edit this' or 'make me a video' from real footage is tal-video-editor, always."
---

# Explainer Video (doorlessai/explainer-video) on Tal's laptop

MIT, commit `59c6782`, installed 2026-12-27 on Tal's word (*"download and install this open source, you can use it"*).
Library: `A:/CLAUDE WORK/repos/explainer-video` (do not clone again; `node_modules` is there, installed without scripts).

```bash
cd "A:/CLAUDE WORK/repos/explainer-video"
export TEMP="A:/_work/tmp" TMP="A:/_work/tmp"          # C: is full
node core/cli.mjs list                                  # the 133 templates
node core/cli.mjs render vox-halftone --duration 6 --silent --out "A:/CLAUDE WORK/repos/_test/vox.mp4"
```

- One heavy job at a time: run it through the project's render lock.
- Template rules: `styles/<id>/STYLE.md`; full workflow: `skills/explainer-video/SKILL.md` inside the library.
- **Leave its voice off.** `openspeaker-tts` is an outside paid service with a referral link. Tal's voice is ElevenLabs.
- The demos show other subjects and carry other people's photo credits. Take the motion, draw our own facts, keep the map credits.
- It has **no headline match cut**. For that use `system/scripts/headline-match-cut.py`.
- An insert goes into an edit that stays `tal-video-editor`.
