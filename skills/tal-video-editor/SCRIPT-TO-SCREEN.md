# SCRIPT → SCREEN — from a story to a production plan (2026-12-09)

The method for **Nas-Daily-style explainers** (`formats/nas-explainer.md`), **AI explainers** (`ai-explainer.md`), **AI
stories** (`ai-story-reel.md`) and **voiceover + B-roll** (`voiceover-broll.md`). It is AUTOPILOT step 4 written out:
the output is `system/projects/<slug>/plan.json` (schema `plan.schema.json`, worked example
`plans/EXAMPLE-christians-in-israel.plan.json`). The builder, the Studio worker and `system/tools/tal-voice.py` read it.

**What wins.** The format file's CURRENT RECIPE and TOP LESSONS win on look, pace and sound. `toolbox/tal-scriptwriting/SKILL.md`
wins on words (hooks, skeletons, Hard Rules 1-17, the Raihaana length). This file only joins them: words → pictures → sound.
Street formats (POV, kindness, split) do not write a script; they use the plan table only (step 6), with every line a real take.

---

## 1. Research — find the real story, with sources

1. **Start from the closest reference**, never a blank page: tal-scriptwriting playbook §1 (story type → references →
   skeleton). Name the references in `script.copies`.
2. **Find the primary source for every fact**: the official statistic (for Israel: the Central Bureau of Statistics release,
   not the article quoting it), the court record, the company's own page, the person's own interview. A news article is
   `secondary` until the primary is opened.
3. **For an AI story, find the footage first** (ai-story-reel recipe 1): the TV news package or the creator's own film. If a
   package exists, ZERO AI pictures. Note every clip's URL and credit line while researching, not after.
4. **Find the person's own voice** (tal-scriptwriting Rule 0: the fact belongs to the person). A bite = the speaker ON CAMERA in
   sync (ai-story-reel TOP LESSON 2). Search for an on-camera recording in any language before writing a narrated line.
5. **Look for the kindness on the other side** of the story, only as far as a source supports it.
6. Two numbers in the hook = two sources each (ai-explainer TOP LESSON 3, LESSONS L5284).

Write the sources straight into `factLedger` as you find them. Research notes without URLs do not count.

## 2. The fact ledger — every claim gets a URL

| status | meaning | may it be said? |
|---|---|---|
| `verified` | primary source opened + a second source agrees | yes |
| `secondary` | a reputable outlet quoting the primary; primary not yet opened | yes in a draft; open the primary before delivery |
| `attributed` | said on camera by the person | only in THEIR mouth, as their bite, never narrated as fact |
| `placeholder` | `<FACT NEEDED + source>` | **no: blocks the build** |
| `cut` | removed | kept in the ledger for the record |

Rules:
- **Never invent.** No number, date, quote, name, or event without a ledger row. If it can't be sourced, attribute it to the
  person who said it, or cut the line (tal-scriptwriting Rule 23).
- **Round toward the true side** and write the rounding down (`rounding`): 78.7 % → "almost eight in ten", 180,300 →
  "about 180,000" (Hard Rule 8). A number is said once and on screen once (Hard Rule 7, ai-explainer TOP LESSON 7).
- **Every row that states a fact lists its fact ids** (`rows[].facts`), and every fact lists the rows it is used in. The
  plan check (section 8) fails on a fact with no row or a row with an unlisted claim.
- **Nothing negative, no politics** (Hard Rule 3): a strong bite about a political accusation stays out even when it is real.
- A **translated** bite's English wording is "wording unverified" until a person checks it (CLAUDE.md §3).

## 3. The hook — one named shape, one true surprise

Use THE HOOK LIBRARY in `toolbox/tal-scriptwriting/SKILL.md` §2. Pick ONE named shape and write its name in
`script.hookShape`. Then:
- **The most surprising true picture of the story goes in the hook**, and the body does not repeat it (LESSONS L5365).
- **Nas-style: the hook is HIS face or HIS voice** saying it, never a title over B-roll (nas-explainer recipe 1, Tal's note at
  14.8 s). Hook ≤ 6 s, with a number.
- **"This man / this woman" = that person on screen on the word** (ai-story-reel recipe 2; cut-out pop-in).
- A hook asks; it never answers (pov-walk-up 0b: the title that answered the question was the flat reel). Never give away the
  whole story (tal-scriptwriting §5).
- Shape by story type, quick pick: a number vs giants → "A title for the place + one number"; a myth → the contradiction
  in one line, said by the person it is about; a person's arc → "Full arc in three lines"; a mechanism → "A contradiction in
  one line" / "In my country + a number + Let me show you how this system works".

## 4. Curiosity gaps, simplifying, the ending

- **Open a gap, close it later, and log both rows** (`script.curiosityGaps`). An open gap at the end is a broken promise
  (THE STANDARD rule 2). Two to three gaps in 60 s; each closed by a picture or a real person, not by the narrator.
- **One idea per sentence; one picture per idea** (tal-scriptwriting §11, §35). Every "but / so / then" must follow from the
  line before (the BUT/SO rule).
- **Simplify by translating, not by deleting:** a percentage becomes people ("eight in ten"); a scale becomes an everyday
  object (UAE "10 million of these"); a mechanism becomes ONE analogy (ai-explainer recipe 3). No words viewers don't know
  (Hard Rule 2).
- **The ending pays off the hook** (Hard Rule 14): the hook's picture or question returns, answered. Set
  `script.endingPaysOff` to the hook row. AI explainers end on an ironic callback, never a moral (ai-explainer recipe 3); AI
  stories end on the real people's own words (ai-story-reel recipe 3); Nas-style ends on a CTA to camera or the series line
  "That's another story from Israel the headlines don't show you" (Hard Rule 15), then the 1 s gold outro.
- **Length:** ~160 spoken words, 55-65 s for a short (Hard Rule 16). Count before sending.

## 5. The insert components — reuse first, build last

**Step 4 runs the library search before anything is built:**

```bash
python system/library/search.py --for-plan system/projects/<slug>/plan.json          # top 3 per slot
python system/library/search.py --for-plan system/projects/<slug>/plan.json --json   # for the Studio worker
```

It reads the plan's top-level `inserts` (t, type, label), `sfx` (t, cue), `transitions` (t, type) and `music` (mood),
which plan.json derives from the rows. For each slot take the top APPROVED match when it scores >= ~20 and write its id
into `inserts[].libraryMatch` / `sfx[].asset` / `transitions[].asset` (and the row's `insert`); under ~15 it is a GAP, so build
it, and once Tal approves it add it to the library so the next plan finds it (`system/library/RETRIEVAL.md`). 16:9 entries
(herk cards, most HyperFrames blocks) must be re-laid out for 9:16 before use. Example run on the Christians plan: the map
slot found `map-geomap` (44.4, approved), the outro `brand-outro` (51.1), the light leak `transition-leak` (34.2); the
waffle chart scored 19.1, a GAP.

Every `rows[].insert.component` is one of the ids below (or the library id search.py returned). Status is from
`formats/IMPLEMENTATION-AUDIT.md` (2026-12-05) and the recipes; check it before promising a device. A new device is
`custom:<name>` with `status: "to-build"` and a `fallback`; once Tal approves it, save it back as a component and add it here.

| id | what it draws | lives in | status |
|---|---|---|---|
| `build-edit:titleword` | big Anton word + small serif lead-in (white + tan extrude) | `build-edit.mjs` `titleword` pops | exists (gold keyline look: to build) |
| `build-edit:pops-icon` | an icon / flag PNG popping beside a word | `build-edit.mjs` `pops` `"icon"` | exists (nas stand-in for a flag pop) |
| `build-edit:push-audio` | one beat's picture over another beat's sound (cutaways over an interview) | `build-edit.mjs` `push.audio` | exists |
| `build-edit:leak` / `:whip` / `:hit` / `:musicDrop` | chapter light-leak, whip blur, SFX hit, music drop-out | `build-edit.mjs` `trans`, `hit`, `musicDrop` | exists |
| `scripts:make-title` | white rounded title box, black caps, flag emoji | `system/scripts/make-title.py` | exists |
| `scripts:make-outro` | the 1 s gold SA outro | `system/scripts/make-outro.mjs` | exists |
| `scripts:stamp-logo` | logo top right | `stamp-logo.py --width 170 --y 190` | exists |
| `scripts:polaroid` | flash + shutter + instant print | `polaroid-fx.py` | exists |
| `ai-story-kit:flag` | flag on a country word (`flag:il@Israel`) | `engine.py`; PNGs ae bh gb il in pk us only | exists (add PNGs as needed) |
| `ai-story-kit:geo` / `:map` | map fly-in, place lit, name in gold | `engine.py` `geo:NAME` | exists |
| `tools:geomap` / `tools:mapgen` | animated highlight map (country/state zoom) / route map on Blue Marble, as a clip for any builder | `system/tools/geomap.py`, `mapgen.py` (library: approved) | exists |
| `ai-story-kit:num` / `:card` | full-frame number card + sub-drop | `num:`, `card:` | exists |
| `ai-story-kit:wcard` | red/white/deep word card, highlighter, typed year | `wcard:red\|white\|deep[+type\|+grain]:TEXT` | exists |
| `ai-story-kit:count` | counter in the caption slot | `count:cap\|...` | exists |
| `ai-story-kit:check` / `:hbox` / `:punch` | ticking list / headline box / punch onto a word | `check:`, `hbox:`, `punch:WORD` | exists |
| `ai-story-kit:pop1` | cut-out pop-in of the person named ("this man") | `_pop/make_pop.sh` + `hyperframes remove-background` | exists |
| `ai-story-kit:sides` / `:inset` | contrast split / small framed photo | `engine.py` | exists |
| `ai-story-kit:clipping` / `:socialcard` / `:retroscreen` / `:maphop` | article + highlighter, comment/profile UI, 90s screen, plane map hop | `ai-story-kit/fx/*.py` | exists |
| `gfx-kit:<name>` | countries-pop, dm-messages, map-route, phone-scroll-list, profile-card, search-results, zero-dollars-card | `A:/CLAUDE WORK/reels/shorts/gfx-kit/` (HyperFrames) | exists (A: must be mounted) |
| `src-effects:<name>` | LiquidGlassGraph, OverTheShoulder, ScreenPush | `system/src/effects/` (Remotion) | exists |
| `hyperframes:<block>` | registry blocks (e.g. `data-chart`, `grain-overlay`) | `hyperframes add <name>` (`hyperframes-registry` skill) | search the registry first; never assume a name |
| `lemo-opuscar:<style>` | a DRAWN insert: map, counter, newsreel, diagram | `skills/lemo-opuscar` | exists (render as a clip) |
| not built (2026-12-05) | waffle/diagram kit, receipt card over blurred A-roll, stepped punch-ins, yellow pill card, hate-collage wall, text behind subject, gold keyline title | IMPLEMENTATION-AUDIT "Still missing" | `custom:` + fallback |

Rules for inserts: real footage first, then a designed graphic, then AI only for what no camera saw (hands, objects, places;
never a generated face of a real person) (memory missing-shots-graphics). A graphic never uses a real brand UI or an
invented number. A place named = map + its flag on the word; no Palestinian flag graphic (nas TOP LESSON 4).

## 6. THE PLAN TABLE

One row per script line; a line and its reply are ONE row (THE STANDARD rule 1). Fill it before anything is cut.

| col | asks | plan.json |
|---|---|---|
| **#, time** | where it sits; estimated from wpm (Nas 150-165, VO 193-199, AI 165-200) until audio exists, then real word times | `id`, `t` |
| **LINE** | the exact words heard | `line`, `unit[]` |
| **WHO SAYS IT** | `tal`, `narrator`, `subject:<name>`, `none` | `speaker` |
| **HEARS** | Tal's recorded line (exists / to-record) · **TAL VOICE** generated line · a real interview bite · AI narrator George (AI stories only) · SFX · music cue | `hear.source`, `hear.recordStatus`, `hear.sfx`, `hear.music` |
| **SEES** | the footage clip + in/out, or the B-roll, or the insert; the WORD the picture lands on (cut ~2 frames before its onset) | `see.kind`, `see.desc`, `see.clip/in/out`, `see.onWord`, `see.shots`, `see.status` |
| **FEELS** | the intent: what the viewer should feel or understand | `feel` |
| **RENDERED BY** | a component id from section 5, its params, exists/partial/to-build, fallback | `insert` |
| **CAPTION** | the caption text, or `nocap` (title word up, white card, quote clip) | `caption` |
| **CUT INTO IT** | cut / leak / whip / pop / flash / dip | `transition` |
| **FACTS** | ledger ids | `facts` |

`beats` and `inserts` at the bottom of plan.json are **derived** from the rows, in the exact shape the Studio worker already
asks for (`system/studio/worker.mjs`, CREATIVE PLAN step), so nothing downstream breaks. `sfx` and `transitions` are derived
the same way for the library search; `inserts` carries `t`, `type`, `label` for it too.

**Music policy (`music.policy`, required).** Most music in the library has an UNKNOWN licence (on 2026-12-09 only 23 Mixkit
tracks and 12 generated beds were cleared). So:
- `none-format-rule` when the format says no music (street kindness, POV many strangers, kindness test unless asked).
- `cleared-only` is the default everywhere else: a CC0, Mixkit-Free or generated track found by `search.py`; write its id
  into `music.track` and its licence into `music.licence`.
- `reference-song-preview-only` for travel recreations: the reference's own song in the low-res preview only, named so Tal
  adds it on Instagram (no-money-travel step 9).
- `tal-pick-flagged`: an unknown-licence track only when Tal asks for it, and its name goes into `music.flagForTal` and the
  preview line, never silently.

## 7. Who may speak what (HEAR)

| source | when | guard |
|---|---|---|
| `tal_recorded` | his own take. Always first choice; on-camera lines (hook, hinges, peaks, last line) are always his | none; mark `to-record` lines and list them for him |
| `tal_voice` | a BRIDGE / VO line he did not record, in a format whose workflow allows it (see each format's PRODUCTION WORKFLOW) | `python system/tools/tal-voice.py --slug <slug> --line-id <rNN> --text "<line>"`: needs `consent-voice.json` `{"tal_voice": true}`, a plan row with `speaker` tal/narrator and the same words, and the project's character budget. Settings TAKE E (`--preset take-e`) or `fast-1.2` |
| `interview` | a real person's own words, on camera, in sync | never generated, never re-worded; cut on silence; check the out-point against the next speaker's first word |
| `narrator_ai` | AI stories / AI explainers only: George, through `ai-story-kit/voice.py` | not Tal's voice; never used in his own-footage formats |

Travel (`no-money-travel.md` §5): a cloned voice is only a placeholder to judge a cut; the posted video uses his real read.

After any generated line: transcribe the finished audio (WhisperX) and read it back against the plan before it goes in a
cut (ai-explainer TOP LESSON 10); names come out right only if `pronunciation.json` has them.

## 8. Plan check before the build (the model runs it; it is short)

1. Every row has SEE, HEAR, FEEL; no `see.status: "placeholder"` and no `placeholder` fact remains (or the row is cut).
2. Every fact used is in the ledger with a URL; every `secondary` has its `check` written.
3. Every `tal_voice` row: speaker tal/narrator, consent present (`--dry-run` passes).
4. Every curiosity gap closes; the last spoken row pays off `script.endingPaysOff`.
5. Words ≤ ~160 for a short; the hook ≤ 6 s (Nas) and the surprise is in it.
6. `search.py --for-plan` has been run; every insert is `exists` / a library match, or `to-build` with a fallback the
   builder can use today. `music.policy` is set and no unknown-licence track is used unless it is in `flagForTal`.
7. Hard Rules 1-3 (fact to the person, no unknown words, nothing negative) read once more against the rows.

## 9. Worked example (EXAMPLE — `plans/EXAMPLE-christians-in-israel.plan.json`)

60 s, nas-explainer, skeleton L. Interview lines are the words of his posted reels DagXcvrR7ib and DfwzKzRRmaq (locators
only; the raw clips still have to be found). F1-F3 are `secondary` (JNS citing the CBS, Christmas 2024); F7 is a placeholder.

| # | t | says | HEARS | SEES | FEELS | insert |
|---|---|---|---|---|---|---|
| r01 | 0.0-2.4 | tal: "You're a Christian? And you're a police officer in Israel?" | his POV take | the officer, uniform + cross, punch-in | contradiction, "how?" | — |
| r02 | 2.4-5.6 | tal: "Israel has about 180,000 Christians." [F1] | to record + hit | Tal to camera | it's not one man | `build-edit:titleword` 180,000 |
| r03 | 5.6-8.4 | tal: "So why does the internet say you can only be Jewish here?" | to record | Tal, jump cut | the promise (G2) | — |
| r04 | 8.4-11.0 | narrator: "Almost eight in ten of them are Arab." [F2] | TAL VOICE bridge | church faces ×3 | numbers become people | `custom:waffle-10` → fallback titleword |
| r05 | 11.0-13.8 | narrator: "And the city with the most of them is Nazareth." [F3] | TAL VOICE + whoosh | map to Nazareth, gold name | orientation | `tools:geomap` (library `map-geomap`) |
| r07 | 15.8-21.2 | tal / officer: "…friends that are Muslim? / Yep." [F4] | interview, music drop | his face, hold the smile | the turn: belonging | — |
| r10 | 30.0-35.9 | tal / family: "…you can only be Jewish. / No, no, no. It's not like that." | interview | the family answering | the myth answered (closes G2) | `custom:pill-card` (to build) |
| r13 | 46.0-52.2 | tal: "So the next time someone tells you Israel is only for Jews, think of a police officer from Nazareth." | to record | Tal → the officer's smile from r01 | the hook answered by its own picture | — |
