# RETRIEVAL - how the editor uses the creative asset library

Proposed text for AUTOPILOT steps 3 and 4 (SKILL.md is NOT edited by the library; paste this where it fits).

Run from `system/` with `PYTHONUTF8=1 python library/search.py ...`. The library only INDEXES: paths point at files where they live
(A:/ for ghost-editor sounds and music, `system/` for tools, `skills/` for docs). Nothing is copied. Rebuild after adding assets or
lessons: `PYTHONUTF8=1 python library/build.py` (about 1 minute; audio analysis is cached).

## Step 3 (load) - add one line

After the format is chosen, pull its house assets in one call instead of grepping:

```bash
python library/search.py "<format>" --kind format                       # the recipe file
python library/search.py "<format> captions" --kind caption --format <format> -n 3   # the caption style Tal approved for it
python library/search.py "<format> hook" --kind hook --format <format> -n 5           # hook shapes with real examples
python library/search.py "<format> lessons" --kind feedback --format <format> -n 8    # TOP LESSONS lines for that format
```

Prefer entries flagged `A` (approved: built from Tal's own finished edit, his pick, or his stated "I liked it").
Entries not flagged `A` are candidates, never defaults.

## Step 4 (direct) - match every insert and SFX cue

When `projects/<slug>/plan.json` is written, add (or run) this keyed list; the search reads whichever of these keys exist:

```json
{ "format": "nas-explainer",
  "inserts":     [{"t": 12.4, "type": "map",            "label": "Israel country zoom"}],
  "sfx":         [{"t": 12.3, "cue": "whoosh into map"}],
  "transitions": [{"t": 28.0, "type": "light leak"}],
  "music":       {"mood": "tense tech ambient bed"} }
```

```bash
python library/search.py --for-plan projects/<slug>/plan.json            # top 3 per slot, human readable
python library/search.py --for-plan projects/<slug>/plan.json --json     # for scripts / the Studio worker
```

Per slot it prints the best matches with score, path, licence, approved flag, and a one-line `how_to_use`. Rules:

1. **Reuse before building.** Take the top approved match when its score is >= ~20. Under ~15 it is a GAP: build the new
   component, and when Tal approves it add it to the library (a new entry in `build.py` or its source folder) so the next plan finds it.
2. **Aspect.** Motion entries carry `aspect`. `16:9` (herk cards, most HyperFrames blocks) must be re-laid out for 1080x1920
   before use; only entries tagged `vertical` / `9:16` are drop-in.
3. **Sound licence gate.** Use `CC0` and `Mixkit-Free` freely. Anything `unknown` (the Drive Sound Design folder and the Viral 100 songs)
   is NOT for commercial/monetised posts until Tal clears it; tell him which track you used. `remote` entries must be fetched first
   (the `how_to_use` line has the exact `rclone ... copyid` command); fetch ONE file, delete the local copy after the upload.
4. **Placement facts** (from the SFX entries): a whoosh starts 0.13-0.33 s before the cut and PEAKS on the cut frame; SFX sit ~10 dB under the
   voice; music 9-17 dB under the voice, quietest under the hook, entering at the story turn. `attack_ms` and `onset_sharpness` in the entry tell you
   where the transient lands inside the file: shift the clip start by `attack_ms` so the peak, not the file start, hits the frame.
5. **Colours and fonts** come from `--kind brand` ("gold", "yellow", "font"). Never invent a new yellow: #FACC27 is the house gold.
6. **Feedback before rebuild.** `python library/search.py "<what you are about to do>" --kind feedback` surfaces LESSONS headings
   (with the LESSONS.md line number) and approved finals (titles + dates only, no URLs).

## What the library cannot do yet

See the GAPS list in LIBRARY.md / the build report: no licensed vertical music library, no vertical timeline/diagram cards, no rendered
previews for herk cards or HyperFrames blocks, SFX loudness is RMS-based (not LUFS; pyloudnorm is not installed).
