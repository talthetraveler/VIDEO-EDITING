# LEARNING LOOP — every verdict makes the next edit closer (2026-12-09)

Tal gives creative direction; the system has to remember it. CLAUDE.md §0b: *"When Tal corrects something, append the
correction to LESSONS.md in the same turn."* AUTOPILOT step 8 adds one line to the format's TOP LESSONS. This file is how
that happens the same way every time, whether the verdict came in chat, by Remote Control or in Tal Studio.

## The loop

```
review sent ─► Tal's verdict (approved | revise | rejected) + his words
            ─► python system/tools/learn-from-feedback.py --slug <slug> --verdict <v> --note "<his words>"
                 · appends one line to skills/tal-video-editor/feedback.jsonl   (the record, append-only)
                 · prints the checklist                                          (what to learn, where)
            ─► THE MODEL acts on the checklist, with judgement:
                 · LESSONS.md + the format's TOP LESSONS          (on any correction)
                 · CURRENT RECIPE of the format                   (when a correction changes one of the five styles)
                 · golden reference: references.md + references-index.json   (only on golden phrasing)
                 · component saved + added to system/library       (an approved new insert / caption preset / transition)
                 · plan.json updated if the approved edit drifted from it
            ─► next plan (AUTOPILOT steps 3-4) loads those TOP LESSONS and finds those components
```

**The script never edits a rule file.** It records and reminds. Deciding whether a note is video-specific, a format rule or
universal, and whether it agrees with, refines or contradicts an existing rule, is the model's job (SKILL.md "Where a lesson
goes"): agree → strengthen the existing line; refine → narrow its scope; contradict → surface it and ask Tal which wins.

## The command

```bash
python system/tools/learn-from-feedback.py --slug <slug> --verdict approved|rejected|revise --note "<Tal's words, verbatim>"
      [--version <v>]      # which edit-<v>.json was reviewed (default: the newest)
      [--by tal|studio]    # who recorded it
      [--json]             # the same checklist as JSON (for the Studio worker)
      [--dry-run]          # print only, append nothing
```

Each feedback.jsonl line holds: `at`, `slug`, `format`, `formatFile`, `version`, `edit_file`, `verdict`, `note` (verbatim),
`by`, `review_rounds` (this is round N for the slug), `corrections_so_far`, `corrections_to_approval` (on approval only),
`golden_candidate`, and `diff` = plan.json vs the reviewed edit (clips added / dropped / retimed > 0.3 s, order changed,
caption style changed, target vs actual seconds). The diff is `available: false` when the project has no plan.json or no edit.

## What the checklist asks, by verdict

| verdict | the model does |
|---|---|
| **revise** | append his correction to `LESSONS.md` (his words + the cause) and ONE line to the format's TOP LESSONS (cite the LESSONS line); change only what the note touches; re-render only the affected beats; say the new preview replaces the old |
| **rejected** | the same lesson step; if this is the second rejection of the same video, ask what is really wrong before a full redo; re-read the CURRENT RECIPE and the plan's hook |
| **approved** | decide the tier (below); write `review_rounds` and `corrections_to_approval` on the video's record (`video-manifest.mjs`); save new components; deliver (AUTOPILOT step 9) |

**Tiers (SKILL.md "Two tiers of approval").** APPROVED FOR POSTING ("approved", "good", "ship it") teaches only what he
explicitly corrected. GOLDEN REFERENCE ("perfect", "this is exactly it", "I really like this edit", "use this style going
forward") defines style: measure the final, add it to `toolbox/tal-reference-library/references.md` and
`references-index.json` tagged with its format, set `golden_reference` in the manifest. The script only flags a *candidate*
from his phrasing; confirm it from his exact words. A golden lesson is strong inside its format and weak outside it.

**Components worth saving after an approval** (the checklist lists them from plan.json and the edit):
- an insert the plan marked `to-build` / `custom:` → save it as a component (`SCRIPT-TO-SCREEN.md` §5) and add it to
  `system/library` so `search.py --for-plan` finds it next time;
- the caption keys of the approved edit → a named preset in the format's CURRENT RECIPE, if it is not one already;
- the transitions used → confirm they are in the library with the approved flag.

## Studio call (the worker owns `system/studio/`; this is the contract)

When Tal answers a review in the Studio (approve / revise note / reject), the worker runs, from `system/`:

```bash
python tools/learn-from-feedback.py --slug <slug> --verdict <approved|revise|rejected> --note "<his text>" \
       --version <version reviewed> --by studio --json
```

- Exit code 0 = recorded. The JSON has `entry` (what was appended) and `checklist` (strings). Post the checklist into
  `projects/<slug>/thread.jsonl` for the model step that follows (revise step, or the approval step), not to Tal.
- The worker does not edit rules either; the next Claude step (revise / approve) acts on the checklist.
- Voice notes: transcribe first (`studio/voice-transcribe.py`), pass the transcript as `--note`, verbatim.
- Run it once per verdict. A second run appends a second line and counts as another round.

## Measuring that the loop works

`review_rounds` and `corrections_to_approval` per video, by format, over time (feedback.jsonl + VIDEO-MANIFEST.json) are the
benchmark: they should fall. If one format's numbers do not fall, its TOP LESSONS are not being read at plan time (AUTOPILOT
step 3) or the lessons were filed in the wrong format.

## Privacy

`feedback.jsonl` holds Tal's notes about edits (the same kind of text LESSONS.md already holds). It holds no transcripts, no
keys and no footage. The repo is public: never paste a subject's private story into a note line.
