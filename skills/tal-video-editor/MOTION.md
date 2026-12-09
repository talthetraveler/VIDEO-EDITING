# MOTION — the INSERTS track: maps, numbers, flags and cards on the word (2026-12-09)

The motion-graphics engine for **Nas-Daily-style explainers** (`formats/nas-explainer.md`), **AI explainers**
(`ai-explainer.md`) and **voiceover + B-roll** (`voiceover-broll.md`). An insert is a designed graphic that lands ON
the word that names it: the place gets its map, the number its big number, the country its flag, the source its
receipt. Street formats (POV, kindness, split) use none of this except, rarely, a `flag-pop` or a `lower-third`.

```
build-edit.mjs  ->  apply-inserts.mjs  ->  phrase-captions.py  ->  stamp-logo.py  ->  qa-gate.mjs
  <out>_RAW.mp4      <out>_INS_RAW.mp4      captions the _INS film,    logo + outro      the gate
                     + inserts.resolved.json   no caption under a nocap card
```

```bash
node system/scripts/apply-inserts.mjs <slug> --dry          # resolve every insert's word -> film time, render nothing
node system/scripts/apply-inserts.mjs <slug> --stills       # render (cached) + composite + SFX; stills in _review/inserts/
python system/scripts/phrase-captions.py <slug> preview     # picks up the _INS film by itself
node system/scripts/inserts-test.mjs [--only kind] [--check]   # every component's sample + contact sheets (A:/CLAUDE WORK/studio-data/inserts-test)
```

Files: components `system/inserts/components.mjs` (one function per kind), render + cache `system/scripts/inserts-lib.mjs`,
assets `system/inserts/assets/` (GSAP 3.14.2, Anton / Montserrat / Inter, 272 flags from flag-icons MIT), cache
`A:/CLAUDE WORK/studio-data/inserts-cache/<kind>-<hash>/` (the HyperFrames project + `out.mov`/`out.mp4`, kept: a
re-run with the same kind + props + duration costs nothing).

## 1. The spec — `"inserts"` in edit.json

```json
"inserts": [
  {"at": {"beat": 1, "word": "Israel"},  "kind": "flag-pop",   "props": {"country": "Israel"}},
  {"at": {"beat": 2, "word": "Israel"},  "kind": "map-flyto",  "props": {"country": "Israel", "city": "Nazareth"}},
  {"at": {"beat": 14, "word": "60"},     "kind": "big-number", "props": {"value": 60, "suffix": " YEARS", "label": "one hummus shop"}}
]
```

| key | meaning |
|---|---|
| `at` | film seconds (`12.4`), or `{"beat": n, "word": "...", "nth": 1}` (the word's WhisperX onset in that beat, the same lookup phrase-captions uses for `pops`), or `{"word": "..."}` (first in the film), or `{"beat": n, "sec": 1.2}`. A non-English clip is matched in the English wording the captions use (`phrases.json` / `translate/`), placed by character position and logged `approx`. |
| `lead` | seconds the insert starts before the word (default 0.06): its entrance lands on the word |
| `dur` | seconds; each kind has a default (below) |
| `kind` | one of the components below, or `custom` |
| `props` | per kind (below) |
| `layout` | `full` (opaque, replaces the picture), `overlay` (alpha, centred ~y 820), `top` (~y 560-700), `bottom` (~y 1440, under the captions), `pip` (photo-pop small, top-left). Each kind knows its default. |
| `engine` | `hyperframes` (default) or `remotion` (section 4) |
| `sfx` | a library id, a list `[{"id": "...", "t": 0.3}]`, or `false`; default = the component's own cues |
| `sfxDb` | trim on top of the rule: every SFX sits **7 dB under the voice** (film integrated LUFS - 7 - the cue's loudest 50 ms RMS), its transient placed with the library's `attack_ms` so the peak hits the beat |
| `nocap` | drop / trim captions under it (cards that carry words default `true`; lower-third, flag-pop, counter, photo-pop default `false`) |
| `blurBehind` | blur + dim the real footage under it (quote-card, receipt-card default `true`) |

## 2. The components (all 1080x1920, gold #FACC27 only, Anton / Montserrat 800 / Inter)

| kind | draws | default | props | use it for |
|---|---|---|---|---|
| `map-flyto` | vector Natural Earth map; camera flies wide -> country (gold, flag + name) -> city (pin drop, ring, gold name on a dark plate) | full, 4.6 s (3.0 s without a city), nocap | `country`, `city` (Israeli places built in: Nazareth, Jerusalem, Tel Aviv, Haifa, Eilat, Be'er Sheva, Tiberias, Akko, Jaffa, Safed, Netanya, Kafr Kanna, Abu Ghosh, Ramla, Lod) or `cityLonLat`, `countryLabel`, `cityLabel`, `flag:false` | nas TOP LESSON 5: "a place gets a map with its name". The first time a country or city is named. |
| `big-number` | the number IS the shot: radial dim, gold Anton counts up, lands with a pulse, white label | overlay, 2.8 s, nocap | `value`, `prefix`, `suffix`, `lead`, `label`, `from`, `decimals` | nas recipe 3 "every number a big title"; the hook number. Replaces `titleword` for numbers. |
| `counter` | compact dark card, gold label, white number ticking | top, 2.6 s | `value`, `label`, `prefix`, `suffix` | a number that should not stop the speaker (captions stay on) |
| `waffle` | 10x10 dots (or 2x5 for "in 10"), share fills gold, % counts | overlay (dark 82 %), 3.2 s, nocap | `value`, `total` 100\|10, `display`, `label` | "78.7 %", "eight in ten": the example plan's r04 |
| `timeline` | years down a gold line, one per beat | overlay (dark 90 %), 0.7 + 0.75/row + 0.9 s, nocap | `items: [{year, label}]` (1-6), `title` | history / backstory acts (ai-explainer, nas backstory) |
| `kinetic-headline` | 2-3 words, one per line, Anton slam + 3-frame shake, key word gold | overlay, 2.4 s, nocap | `text`, `gold: [words]` | the key term in big ("BETA ISRAEL IN BIG?" - Birhan note 27.5 s) |
| `lower-third` | name rises, gold rule draws, role fades (+ flag) | bottom (~y 1440), 3.2 s | `name`, `role`, `flag` | a guest or authority's first bite (nas proof act) |
| `flag-pop` | the country's real flag in a white rounded frame, pops on the word, name under | overlay at (0.5, 0.45), 1.8 s | `country`, `label` / `false`, `x`, `y`, `size` | nas TOP LESSON 2/3: every country named gets its flag. **Refuses the Palestinian flag** (TOP LESSON 4). |
| `quote-card` | white card, gold quote mark, words fade in, highlight sweeps gold, attribution | overlay + blurred footage, 3.6 s, nocap | `quote`, `who`, `highlight` | a line said off-camera or in another language that must be read |
| `receipt-card` | the source block: publisher, date, headline with gold highlighter, SOURCE tag + url, tilted over the blurred speaker | overlay + blurred footage, 3.4 s, nocap | `publisher`, `date`, `headline`, `highlight`, `url` | voiceover-broll "receipts instead of title words"; nas "a source block"; every fact-ledger claim shown |
| `photo-pop` | a real photo in a white frame with caption + credit, slow push inside | overlay (780 px) or pip (470 px top-left), 2.8 s | `src`, `credit`, `caption`, `aspect` | an archive photo / the person named, with its credit line |
| `custom` | your own `html` / `css` / `js` (with `tl`, `D`, `OUT`, `fit()`, `rows()`) on the same page skeleton | overlay, `props.dur` | `html`, `css`, `js`, `assets` | a one-off; when Tal approves it, promote it to a kind |

Every component animates in, holds, and animates out inside its own duration; overlays are ProRes 4444 with alpha, so
there is no hard edge. Captions stay out of `nocap` windows (phrase-captions trims or drops them).

## 3. From plan.json to inserts

`rows[].insert.component` names the component (SCRIPT-TO-SCREEN section 5); the edit.json line is mechanical:

| plan row says | edit.json insert |
|---|---|
| `tools:geomap`, `ai-story-kit:geo`, "map fly to X" | `{"kind": "map-flyto", "props": {"country": "...", "city": "..."}}` |
| `build-edit:titleword` with a NUMBER, `ai-story-kit:num` | `big-number` (`counter` when the speaker must stay on screen) |
| `custom:waffle-10`, "eight in ten", "78.7 %" | `waffle` (`total` 10 or 100) |
| `build-edit:pops-icon` flag, `ai-story-kit:flag` | `flag-pop` |
| key term in big, gold word | `kinetic-headline` |
| "receipt card over blurred A-roll", a source block | `receipt-card` |
| `custom:pill-card` (yellow myth pill) | still `pops` `"pill"` in phrase-captions (it sits in the caption slot); not an insert |

- `at` = `{"beat": <the beat that plays this row>, "word": row.see.onWord}`.
- `dur` = the row's length when the picture must cover the whole line, otherwise the component's default.
- The plan's derived `inserts[]` (t, type, label) stays as it is for `system/library/search.py --for-plan`; search now
  returns these components (`motion-insert-<kind>`, previews in `system/inserts/previews/`).

## 4. Engines

- **hyperframes** (default): each insert is one standalone HyperFrames composition (HyperFrames CLI 0.9.106 at
  `A:/tools/hyperframes-cli`, `HYPERFRAMES_NO_TELEMETRY=1`, `--workers 1`, below-normal priority, `--strict`).
  Registry blocks reused and re-laid for 9:16: `count-up` (frame-row counting), `headline-slam` (slam + shake),
  `lt-accent-underline` (lower-third envelope). Run `hyperframes check` through `inserts-test.mjs --check`.
- **remotion**: `{"kind": "counter", "engine": "remotion", "props": {"effect": "glass", "value": 82, "suffix": "%", "label": "..."}}`
  reuses `src/effects/LiquidGlassGraph` through `scripts/effect.mjs`: the glass card refracts the real footage of that
  window, so apply-inserts cuts the window out, renders it, and lays it back (opaque). Or any Remotion composition:
  `props.entry` + `props.composition` + `props.inputProps`, rendered ProRes 4444 alpha with an empty `--public-dir`
  (never the 5 GB `public/`).

## 5. Reuse first, build new, save back

1. **Reuse.** `python system/library/search.py "<what the row needs>" --kind motion` (or `--for-plan`). A kind here, an
   approved ai-story-kit card, a `src/effects` effect: use it with props.
2. **Build new** only when nothing fits: start as `custom` (or a new function in `components.mjs`), from a registry block
   when one is close (`hyperframes catalog --query "<the move>"`, `hyperframes add <name>` into a scratch dir on A:,
   read it, re-lay it for 1080x1920 - never paste a 16:9 block as is).
3. **Save back** when Tal approves it: a named kind in `components.mjs`, a sample in `inserts-test.mjs` SAMPLES, an
   entry in `system/library/build.py` (section b2), rebuild the library, and a row in the table above.

## 6. QA

- `inserts-test.mjs` sheets: 5 frames per component over a real footage frame, Reels UI zones in red, caption band in
  blue. LOOK at every one after a component change: text inside the safe area, nothing cut off, the right flag, the
  right place on the map, readable at phone size.
- `apply-inserts --stills`: one still on the word and one mid-insert, per insert, in `_review/inserts/`. LOOK at them.
- The result goes through `qa-gate.mjs` like any render. Ear-check that the SFX sit under the voice.

## 7. Measured (2026-12-09) and known limits

See the bottom of this file, "Test log", for the render times and what the sheets showed.

- Map data is Natural Earth 1:50m-class: Israel is a 106-point polygon, so the coast is simplified at city zoom; fine for
  orientation, not for street-level geography. No roads, no terrain.
- Word anchoring needs an aligned transcript; a non-English clip falls back to the caption wording by character
  position (logged `approx`) - LOOK at that still.
- A render costs ~30 s on an idle machine for a 2-3 s overlay (HyperFrames capture ~0.3 s a frame), 1.5-2 min when
  other jobs are running; cached after that.
