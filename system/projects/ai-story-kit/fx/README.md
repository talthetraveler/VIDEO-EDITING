# fx/ — clip generators for AI explainer / AI story reels

Each tool renders ONE clip: 1080x1920, 30 fps CFR, H.264, yuv420p, **limited (tv) range, bt709-tagged**, no audio.
A story uses it like any other source in `story.py`:

```python
CLIPS = {"ledger": ("A:/_work/<story>/ledger.mp4", 0, 4.2, 1.0)}   # file, in, out, speed
```

Run from `system/projects/ai-story-kit`:

```bash
PYTHONUTF8=1 python fx/clipping.py    fx/examples/clipping.json  A:/_work/<story>/clip.mp4
PYTHONUTF8=1 python fx/clipping.py    fx/examples/ledger.json    A:/_work/<story>/ledger.mp4
PYTHONUTF8=1 python fx/socialcard.py  fx/examples/comment.json   A:/_work/<story>/comment.mp4   # also comments.json, profile.json
PYTHONUTF8=1 python fx/retroscreen.py fx/examples/editor.json    A:/_work/<story>/notes.mp4     # also browser.json
PYTHONUTF8=1 python fx/maphop.py      fx/examples/maphop-sat.json A:/_work/<story>/hop.mp4      # also maphop-house.json
bash fx/sheet.sh OUT.mp4 OUT.jpg "0+10+30+60" 4 360                                            # look at the frames
```

Any spec key can be overridden after the output path: `--accent "#E0B056" --dur 3.2 --hl '[{"text":"$150 million","t":0.8}]'`
(values are parsed as JSON when they parse). Single-quote anything with a `$` in bash.

| file | what | reference |
|---|---|---|
| `clipping.py` | torn newspaper clipping over footage (fade 4 f + text 3 f, 1.5° tilt, red highlighter wipe, marker underline, hand-drawn ellipse, slow zoom out) / typewriter ledger on a desk (red box wipes, camera from close to the whole sheet, ellipse round the result) | Deploy `Dfo4Qn5Ce2t`, `DfFHYOJtB9y`; Togi `DeoY3BsSaH-` |
| `socialcard.py` | generic social UI on white: one comment, a stack of comments, a profile header whose follower count rolls up on twos inside a red box; highlighter per word in sync | Gazi `DgKb-8QySub`, Grandma `DfwmvCkydzn` |
| `retroscreen.py` | 90s text window that types each word on its onset then drag-selects; period browser + encyclopedia page with a hard punch-in and a selected phrase; on twos; CRT finish | USVC `DgS9LxSiwSI` |
| `maphop.py` | pin, typed label, plane on a dashed trail between two lat/lons; follow or fit camera; satellite (teal-graded Blue Marble + clouds) or house vector look | Togi `DeoY3BsSaH-`; `ai-story-hayun/v1/_route/make_route.py` |
| `mapexplain.py` | a WHOLE map explainer from one JSON, with sound: moving map camera, country fills, landing labels, chapter discs, strips, arrows, pins, cut-outs, captions. Spec and JSON of each device: `skills/tal-video-editor/formats/map-explainer.md` | @mapwise01 `DagGoFTp_P7` |
| `fxlib.py` | shared: fonts, paper/wood textures, background reader (video/photo/colour), encoder, word layout + highlight helpers, affine placement | |

Rules that came with them:
- **Captions off** over every one of these clips; the words on screen are the caption.
- Times are **seconds from the clip start**. For anything "in sync with the narrator", put the word onsets from the story's
  `words.json` (minus the clip's start in the timeline) into `times` / `hl[].times`.
- Colours are arguments: Tal's gold `#FACC27` is the default accent; a story with its own gold passes it (Thaha: `#E0B056`).
  Highlighter defaults are the measured ones (#E59090 clipping, #E5432B ledger, #F8765E social).
- Generic look-alikes only: no platform logos, no OS artwork, no site names unless the story passes them as text.
- Render to **A:** (C: is nearly full). One process, no frame files; a 3-4 s clip takes 20-90 s on the laptop.
- Look at the frames (`sheet.sh`) before using a clip; check `ffprobe` says `yuv420p,tv,bt709` (the tool prints it).

Not built yet: YouTube grid / phone-frame post card with a running count, the date-picker dialog, the ACQUIRED stamp and
the $/hr meter, a map check that the drawn shape is the place the narrator names.

## mapexplain.py: data and licences

- **Map picture**: NASA Blue Marble, shaded relief and bathymetry (500 m), as web-mercator tiles z0-z8 from NASA GIBS
  (`gibs.earthdata.nasa.gov`, layer `BlueMarble_ShadedRelief_Bathymetry`). NASA imagery, free to use; credit "NASA Earth Observatory / GIBS".
  Only the tiles a story needs are fetched, then kept in `A:/CLAUDE WORK/The_Social_Accords/_tools/mapdata/tiles` (set `MAPDATA` to move it).
  Sharp down to about 7 degrees across the frame; tighter than that is enlarged and softens.
- **Borders**: Natural Earth 10m countries and disputed areas (public domain), from GitHub `nvkelso/natural-earth-vector`. Drawn as used on
  the ground: read section 5 of the format file before a story about disputed land.
- **Fonts**: `fx/fonts/Poppins-Bold.ttf` (SIL OFL, copied from `vo-skate-across-the-world-v6`; `.ttf` is gitignored), Windows Times New Roman, the kit's Inter and
  EB Garamond.
- `examples/mapexplain-devices.json` shows every device once; its portrait is a drawn placeholder.
- Speed on the laptop: 0.3-0.5 s a frame, so 25 s of video takes 4-7 minutes and a full 60 s about 10-17.
