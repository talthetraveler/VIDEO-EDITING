# MAP EXPLAINER: the map mode of `sa-story-style.md`

One drifting map is the stage for the whole video. Nothing is filmed. Every noun the narrator says appears ON the map as
a coloured country, a label, a number strip, an arrow or a cut-out, and the camera flies from one to the next.

Reference: @mapwise01, reel DagGoFTp_P7 (64.3 s, 113K likes), `assets/references/ig-DagGoFTp_P7-2026-12-26/`. MEASURED
2026-12-26: contact strips at 7-15 fps through every transition, 15 full-size frames, camera tracked frame by frame, voice and
music separated. **Copy the technique only. Its facts are not safe** (the Arab League has 22 members; Thomas Edward Gordon was
an army general; it prints "South East Asia" over South Asia).

Tool: `system/projects/ai-story-kit/fx/mapexplain.py` (one JSON in, finished video with sound out).
Use it when the story is about places, words, peoples or numbers by country. For one hop inside another story use `maphop.py`.

## 1. The script skeleton (about 165 words a minute, no gaps)

| part | reference | what happens |
|---|---|---|
| Hook, 0-8 s | "difference between A, B and C" | dark map. Each term gets its own pull-out shot: a giant label shrinks onto its coloured region, 0.7-1 s each |
| Promise | why people get it wrong | satellite map, three leader labels one after another, then a two-line title that flies at the lens |
| Chapters 1, 2, 3 (15-17 s each) | "First, ..." | numbered disc, the word in quotes, what KIND of thing it is (a language, a place, a religion), who and where, one number, then "A doesn't mean B" with the slash |
| Recap, last 4 s | "one is cultural, one is geographic..." | back to the dark map, the three hook shots again with their one-word answers |

Facts: two sources a line, in `facts.md` beside the spec. Run `--check` and read the list of places every fill really draws.

## 2. Measured spec (frames at 30 fps, sizes as a share of the 1080 x 1920 frame)

**Camera.** It never stops: between moves it drifts in about 2.4 % a second.
- Big pull-out: x6-8 in 27-30 frames, smoothstep in LOG zoom (fastest at 45 %), turning 3-4 degrees, around a fixed point. Seven of these.
- Travel: 30-42 frames, often turning 20-50 degrees on the way; the longest pans take 3-5 s and pass several labels.
- About ten hard map cuts in 64 s. Each is hidden by a content change or a giant letter.
- Subject at y 0.45-0.55. y 0.74-0.82 belongs to the caption.

**The trick that makes it.** Labels are printed on the map. A label is bigger than the screen when the camera is close and
shrinks to its size as the camera pulls out. That is the "white shape that wipes the screen"; it is not a transition effect.
Only the letters get motion blur, the map stays sharp.

**Pace.** Something lands every 0.5-0.8 s, 0-0.5 s before or on its word. More than 70 small sounds a minute.

**Looks.** Dark: grey relief (land about #3D3D3D), sea #050505-#0C0C0C, faint wavy grid. Satellite: sea #123A3E-#173F45 with the sea
floor visible, desert #C3A678-#EBD49E, forest #4E5431. Both have a dark vignette.

**Fill colours.** Yellow #F9E43D (tint on dark #918431), green #0C6E08, blue #0B5EC1, navy #120276, red #CC0003, Iran olive #85860A, gradient #120000 to
#AD000A. White or cream line 3-5 px, soft white glow, darker inner edge, small shadow.

**Type.** Labels Poppins (SemiBold in the reference, Bold here). Quotes, titles and coast names Times Bold. Number strips a rough old serif, cream on
#1F1F1F. Tilt -2 to -8 degrees; coast names -38 to -60. Final label width 0.42-0.67 of the frame.

**Captions.** One line, 2-5 words, white semi-bold about 62 px, centre y 0.777, small dark shadow, hard changes, no highlight.

**Sound.** -14.3 LUFS. Music and effects together sit about 8 dB under the voice. Whoosh on camera moves and landings, a flutter on scattered letters, pops on pins,
low hits on the big labels.

## 3. The devices and their JSON

Every element has `"type"`, `"t"` (start), `"end"`. Times are seconds, or a spoken word: `"@Hebrew"`, `"@Hebrew#2"` (second time it is
said), `"@Yemen-0.1"`, `"@books.end+0.2"`. Places are `[lon, lat]`. An element with `"at"` rides on the map; with `"xy"` (share of the
frame) it stays on the screen. `"ref"` = the moment at which the camera shows an `"at"` element at its written size (use the END of the move, and
a time BEFORE the next hard cut).

| device | JSON | timing |
|---|---|---|
| Camera | `"camera":[{"t":0,"at":[35,31.6],"w":1.9,"rot":3},{"t":0.6,"dur":0.6,"at":[35,31.6],"w":10},{"t":"@Next","cut":true,...}]` | `t` = arrival, `w` = degrees across the frame |
| Map look | `"looks":[[0,"dark"],["@People-0.1","sat"]]` | hard cut |
| Country fill | `{"type":"fill","shape":"ISR","color":"#0B5EC1","in":"grow","glow":8}` | grows from a blob in 0.45-0.8 s |
| ... other entries | `"in":"rough"` (ragged edge), `"fade"`, `"flash"` (white, then colour), `"stagger"` (country after country), `"cut"` | |
| ... other surfaces | `"style":"tint"` (relief shows through), `"gradient"` + `"color2"`, `"image"` + `"image":"il.png"` or `"stripes":["#..","#.."]`, `"folds":true` | |
| ... colour change | `"colors":[[16.6,"#0B5EC1"],[17.75,"#F9E43D"]]` | 0.18 s blend |
| ... group of countries | `"shape":["SAU","YEM"]`, `{"continent":"Africa"}`, `{"countries":["FRA"],"box":[-6,41,10,52]}` (drops overseas land) | `"borders":"#8E2A34"` adds the inner borders |
| Drawn or dotted border | `"trace":[7.5,0.9]`, `"dots":true` | pen line 0.8-1.5 s |
| Giant label that lands | `{"type":"text","text":"Hebrew","font":"label","size":150,"glow":"#F5C400","at":[35,32.6],"ref":0.6,"map_wipe":true,"rot":-3,"outro":"cut"}` | with a pull-out |
| Two-line title | `{"type":"text","lines":[{"text":"Three Different","size":118},{"text":"Things","size":150,"glow":"#FF1E46","dx":170}],"in":"land","outro":"fly","xy":[0.5,0.31]}` | in 0.62 s, out 0.68 s |
| Quoted word | `{"type":"text","text":"“Hebrew”","size":176,"glow":"#FFD21E","quote_color":"#FFF000","in":"scatter","rot":-4}` | letters fall in and out, 0.4 s |
| Neon coast name | `{"type":"text","text":"MOROCCO","glow":"#19C8FF","at":[-13.2,30.8],"rot":-58,"track":0.03}` | |
| Leader label | `{"type":"leader","at":[35,31.6],"text":"ISRAELI","len":640,"dx":0}` (`"strip":true` puts it on paper) | pops in 0.16 s |
| Number strip | `{"type":"strip","text":"9 MILLION","xy":[0.5,0.205],"size":128}` | opens in 0.3 s, letters scatter in |
| Travelling arrow | `{"type":"arrow","path":[[20,51],[40,47],[47,30],[44.6,17]],"style":"dash","color":"#E1AF06","px":[12,32],"head":88}` | 1-2 s, tail leaves first |
| Drop arrow | same with `"style":"ladder"`, `"px":[46,30]`, `"dur":0.4` | |
| Burst arrows | several arrows from one point, `"style":"solid"`, `"px":[8,40]`, `"tip_glow":"#D8F02A"`, 0.03 s apart | |
| Pins | `{"type":"pins","at":[[lon,lat],...],"size":70,"marks":{"0":"#FFC81E"}}` | 0.045 s apart, overshoot |
| A = B with slash | `{"type":"equation","a":"Hebrew","b":"Israeli","slash":"@mean#2","xy":[0.5,0.29]}` | slash 0.2 s |
| Cut-out on the map | `{"type":"cutout","image":"scroll.png","at":[29,30.2],"h":560}` | grows from its foot, 0.5 s |
| Historic person | same with `"from":[lon,lat]`, `"rays":["#0B5EC1","#F4EBD0"]`, `"name":"..."` | a REAL photo cut out, checked |
| Year in map texture | `{"type":"text","text":"1948","size":330,"fill":"map"}` | |
| Symbol | `{"type":"icon","name":"magen","at":[30,24],"off":[0,-190],"glow":"#4EA8FF"}` (also `crescent`, `cross`) | |
| Chapter disc | `{"type":"chapter","n":1,"t":"@First-0.08","end":18.75,"color":"#0F94E6"}` | clock wipe 0.36 s, flies top-left 0.6 s, ring fills until `end` |
| Recap | `"looks"` back to `"dark"` and the three hook shots again | |

Whole examples: `fx/examples/mapexplain-devices.json` (every device) and the sample's `spec.json` in
`A:/CLAUDE WORK/The_Social_Accords/Map_Explainer_Test/src/`.

## 4. How to run it

```bash
cd system/projects/ai-story-kit
PYTHONUTF8=1 python fx/mapexplain.py A:/.../spec.json --check                       # places drawn, caption widths, times
PYTHONUTF8=1 python fx/mapexplain.py A:/.../spec.json A:/.../t.jpg --still 0.3,1.2,4.8   # look first
PYTHONUTF8=1 python fx/mapexplain.py A:/.../spec.json A:/.../clip.mp4 --range 4 7        # one transition, silent
PYTHONUTF8=1 python fx/mapexplain.py A:/.../spec.json A:/.../final.mp4                  # all, with sound at -14 LUFS
```

1. Voice: `voice.py`, one take. 2. `words.json` = `[{"w":"Hebrew","s":0.02,"e":0.60}, ...]`, ends checked against the silences.
3. `captions` = the script cut into phrases; the tool stops if a phrase is not what is said or is too wide.
4. Stills of every shot, then the render, then a strip of every transition. It runs at idle priority on two or three threads.

## 5. Rules for the map

- Highlight only the place that is named. Read the `--check` list.
- **Borders are Natural Earth 10m, drawn as they are used on the ground.** "Israel" (ISR) includes the Golan Heights and East Jerusalem and
  leaves out the West Bank and Gaza, which are a separate shape (PSX). "Morocco" (MAR) includes the part of Western Sahara it
  controls (Laayoune). `"add"` and `"cut"` with `"d:Golan Heights"`, `"d:West Bank"`, `"d:Gaza"`, `"d:East Jerusalem"`, `"d:W. Sahara"` change that. Tal
  decides; never label a disputed line.
- No flags for disputed territory.
- A small country needs a tight camera: Israel wants `w` 7-10, or it is a sliver under its own glow.
- Nothing sits on y 0.74-0.82. Keep the top-left corner (x under 0.28, y under 0.17) free for the disc.

## 6. Not matched yet

- The big title covers the screen with a letter but not with full white (the reference goes fully white for a few frames; we don't send white frames). `"fill_screen": 1.35` gives the reference version.
- Coloured glow behind titles is weaker than the reference on bright sand, and our country outline is a little thicker. `glow_px`, `glow_op`, `line_px` and `glow` adjust them.
- Captions use Inter, not TikTok Sans, and number strips EB Garamond roughened in code: the exact fonts are not on this machine.
- The reference's cut-outs are photo collages. The tool places any cut-out PNG; the pictures have to be made or found per story.
- Sea names in small capitals, and the dashed line behind the flying portrait, are possible with `text` and `arrow` but have no preset.
- No music in the tool's test. `"music"` and `"music_db"` add a track; start about 8 dB under the voice.

## 7. The series (Tal, 2026-12-26)

Four repeating shows, all in this look, plans in `system/projects/ai-story-kit/series/series_specs.py` (helpers `chap`, `title`, `strip`, `emo`, `pins`, `label`;
it also breaks the captions at natural places) and the scripts in `series_text.json`:
1. **Jewish Communities Around the World**, three countries an episode. His opening line: "Welcome to our new series, where we discover Jewish communities in the most unexpected places around the world."
2. **Righteous Among the Nations**, one rescuer an episode (E1: Refik Veseli, Albania).
3. **Kindness Has No Religion**, one faith helping another, always both directions.
4. **Good News on Purpose**, three real stories with two sources each. His opening line: "Welcome to Good News on Purpose, where we share the stories that deserve more attention."
Every number and every action in the script needs a source in the project's `src/facts.md`. Close: "Follow for more stories."
