---
name: openai-image
description: "Make or edit a PICTURE with OpenAI, through the Codex app signed in with Tal's ChatGPT plan (no API key, no extra cost). Use whenever a still image is wanted: 'make me an image', 'generate a picture', missing B-roll stills, a YouTube thumbnail picture, a transparent cutout, a cartoon or prop for an edit, 'put me in...', 'edit this photo', 'remove the background'. NOT for cutting footage (tal-video-editor, always) and not for pictures drawn in code such as maps, counters and charts."
---

# Pictures with OpenAI (ChatGPT plan, through Codex)

Tal, 2026-12-28: *"integrate OpenAI Codex into my workflow for all AI image generation ... automatically use OpenAI
whenever I request visual assets ... if subscription-based image generation is unavailable, tell me before using any paid API."*

```bash
cd "C:/Users/taldo/Downloads/videos to edit"
PYTHONUTF8=1 python system/scripts/ai-image.py --check
PYTHONUTF8=1 python system/scripts/ai-image.py --kind broll  --out system/projects/<slug>/assets/desk.png --prompt "..."
PYTHONUTF8=1 python system/scripts/ai-image.py --kind edit   --ref photo.jpg --out .../photo-edit.png --prompt "Change only ..."
PYTHONUTF8=1 python system/scripts/ai-image.py --kind cutout --shape 1:1 --out .../lamp.png --prompt "..."
PYTHONUTF8=1 python system/scripts/ai-image.py --kind thumb  --ref tal.jpg --out .../thumb.png --prompt "..."
```

- `--kind` broll (realistic still), thumb (one subject, readable small), edit (first `--ref` is the picture to change),
  cutout (real transparency, checked), plain. `--shape` 16:9, 9:16 or 1:1. `--ref` takes several pictures.
- Pictures go straight into the project's `assets/`. Nothing is overwritten: the second one becomes `-v2`.
- About one minute a picture. Largest size measured: 1672 x 941. That is under 1920 wide: fine with a slow push, too soft for a deep zoom.
- **Make it move** (Tal, 2027-01-02: animate the pictures with Remotion, camera movement and parallax): a background (`--kind broll --shape 9:16`) and a
  cut-out (`--kind cutout`), then `python system/scripts/parallax.py --back b.png --front c.png --out shot.mp4`. Tested: 4 s at 1080x1920 in about 30 s, clean edges. Look at
  `--stills` first: the front piece must stand on the ground. Always give `--shape`, words like "vertical" in the prompt are not enough. Works on his own photos too (`--label ""`).
- Codex runs read-only in an empty folder. It gets the prompt and the `--ref` pictures, nothing else of the project.
- Many pictures: two at a time at most, so the plan's limit and the laptop both survive.

## Money

The script removes any API key before it starts, so it can only use the plan. Exit 2 (not signed in) or 3 (no picture:
a limit or a refusal): **stop and tell Tal what it said.** The paid API is his decision, every time. Never type or ask for a key in chat.

## Before you make a picture

1. **Real footage first.** Then a free-licence photo, then a picture drawn in code, then this.
2. **Look at every picture before it goes in**: hands, text, flags, extra fingers, a wrong place. One change per retry.
3. **Never as news.** No invented scene that could be taken for a real event (a crowd, police, an attack, an explosion).
   In a documentary, an AI picture is plainly a drawing or carries a small "Illustration" note.
4. **Real people.** Tal himself: yes, clothes, props and backgrounds, never put at a real event he was not at. Other real people:
   no realistic invented picture of what they did or said. Nobody under 18. Nothing that degrades someone.
5. Send a picture of another person as `--ref` only when Tal gave it for that.
6. No text inside the picture unless he gives the words: titles and labels are added in the edit, where they can be fixed.
7. Thumbnails: the rules in `tal-video-editor/formats/youtube-thumbnail.md` win.

## Tested 2026-12-28

Codex 0.167 inside the Windows app, signed in with ChatGPT: a new 16:9 still, an edit that changed only what was asked
(cards and string added, lamp and desk identical), and a cutout with a real alpha channel. A reference photo of a person was not tested.
