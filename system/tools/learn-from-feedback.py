"""LEARN-FROM-FEEDBACK - record Tal's verdict on a video and tell the model what to learn from it.

  python tools/learn-from-feedback.py --slug <slug> --verdict approved|rejected|revise --note "<Tal's words>"
        [--version main] [--by tal|studio] [--json] [--dry-run]

What it does (and only this):
  1. Appends ONE structured line to skills/tal-video-editor/feedback.jsonl: slug, format, verdict, note, the diff between
     plan.json and the edit that was reviewed (when both exist), review_rounds, corrections_to_approval, golden candidate.
  2. Prints a checklist for the model: which format's TOP LESSONS to update, whether this approval may be a GOLDEN reference
     (SKILL.md "Two tiers of approval"), and which components to save as reusable (captions preset, insert, transition).

What it never does: edit LESSONS.md, a format file, SKILL.md or any rule. The model does that, with judgement
(LEARNING-LOOP.md). Read-only on the project; append-only on feedback.jsonl. Nothing leaves the machine.

The Studio worker calls it after Tal answers a review (see LEARNING-LOOP.md "Studio call"); --json prints the same
checklist as JSON for the worker to post into the project thread.
"""
import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[1]
REPO = SYSTEM.parent
SKILL = REPO / "skills" / "tal-video-editor"
FEEDBACK = SKILL / "feedback.jsonl"

# SKILL.md "Two tiers of approval": only these phrasings make a GOLDEN reference. The model confirms; this only flags.
GOLDEN_PHRASES = [r"\bperfect\b", r"this is exactly it", r"exactly like this", r"i really like this edit",
                  r"use this style going forward", r"this is the style", r"from now on (do|make) (it|them) like this"]
CORRECTION_HINTS = [r"\btoo (long|short|fast|slow|big|small|loud|quiet|low|high)\b", r"\bshould\b", r"\bdon'?t\b",
                    r"\bnever\b", r"\binstead\b", r"\bwrong\b", r"\bcut\b", r"\bremove\b", r"\bmove\b", r"\bchange\b",
                    r"\bmissing\b", r"\badd\b", r"\bwhy\b", r"\?"]


def read_json(p, default=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf8"))
    except Exception:
        return default


def prior_entries(slug):
    out = []
    if FEEDBACK.exists():
        for line in FEEDBACK.read_text(encoding="utf8", errors="ignore").splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("slug") == slug:
                out.append(r)
    return out


def pick_edit(proj, version):
    if version:
        p = proj / f"edit-{version}.json"
        return p if p.exists() else None
    cands = [Path(x) for x in glob.glob(str(proj / "edit-*.json")) if not x.endswith(".bak")]
    return max(cands, key=lambda x: x.stat().st_mtime) if cands else None


def edit_beats(edit):
    """build-edit beats are arrays [clip, in, out, ...] or objects; return [(clip, in, out, text)]."""
    out = []
    for b in edit.get("beats") or []:
        if isinstance(b, list) and len(b) >= 3:
            txt = next((x for x in b[3:] if isinstance(x, str)), "")
            out.append((str(b[0]), float(b[1] or 0), float(b[2] or 0), txt))
        elif isinstance(b, dict):
            out.append((str(b.get("clip")), float(b.get("in") or 0), float(b.get("out") or 0), b.get("line") or b.get("text") or ""))
    return out


def plan_beats(plan):
    out = []
    for b in plan.get("beats") or []:
        if isinstance(b, dict):
            try:
                out.append((str(b.get("clip")), float(b.get("in") or 0), float(b.get("out") or 0), b.get("line") or ""))
            except (TypeError, ValueError):
                out.append((str(b.get("clip")), 0.0, 0.0, b.get("line") or ""))
    return out


def diff_plan_edit(plan, edit):
    if not plan or not edit:
        return {"available": False, "why": "no plan.json" if not plan else "no edit-*.json"}
    pb, eb = plan_beats(plan), edit_beats(edit)
    pclips, eclips = [b[0] for b in pb], [b[0] for b in eb]
    added = [c for c in dict.fromkeys(eclips) if c not in pclips]
    dropped = [c for c in dict.fromkeys(pclips) if c not in eclips]
    retimed = []
    for c, i, o, _ in pb:
        m = next((e for e in eb if e[0] == c and abs(e[1] - i) < 3), None)
        if m and (abs(m[1] - i) > 0.3 or abs(m[2] - o) > 0.3):
            retimed.append({"clip": c, "plan": [round(i, 2), round(o, 2)], "edit": [round(m[1], 2), round(m[2], 2)]})
    order_changed = [c for c in eclips if c in pclips] != [c for c in pclips if c in eclips]
    plan_sec = plan.get("targetSec")
    edit_sec = round(sum(max(0, o - i) for _, i, o, _ in eb), 1)
    cap_plan = (plan.get("captions") or {}).get("captionStyle")
    cap_edit = edit.get("captionStyle")
    return {"available": True, "plan_beats": len(pb), "edit_beats": len(eb), "added_clips": added[:20],
            "dropped_clips": dropped[:20], "retimed": retimed[:20], "order_changed": order_changed,
            "target_sec": plan_sec, "edit_sec_from_beats": edit_sec,
            "caption_style": {"plan": cap_plan, "edit": cap_edit, "changed": bool(cap_plan and cap_edit and cap_plan != cap_edit)}}


def components(plan, edit):
    """What could be saved as reusable after an approval."""
    out = []
    for ins in (plan or {}).get("inserts") or []:
        if isinstance(ins, dict) and (str(ins.get("status")) in ("to-build", "partial") or str(ins.get("component", "")).startswith("custom:")):
            out.append({"kind": "insert", "what": ins.get("what") or ins.get("label"), "component": ins.get("component"),
                        "action": "if Tal approved this video, save the built insert as a component (SCRIPT-TO-SCREEN §5) and add it to system/library"})
    if edit:
        keys = {k: edit[k] for k in edit if re.match(r"^(caption|karaoke|cap)", k) and k != "captionFix"}
        if keys:
            out.append({"kind": "captions preset", "what": keys,
                        "action": "if these caption keys are not already a named preset for this format, record them in the format's CURRENT RECIPE (with Tal's approval as the evidence)"})
        trans = set()
        for b in edit.get("beats") or []:
            push = next((x for x in (b if isinstance(b, list) else [b]) if isinstance(x, dict)), {}) if b else {}
            t = push.get("trans") if isinstance(push, dict) else None
            if t:
                trans.add(str(t))
        if trans:
            out.append({"kind": "transition", "what": sorted(trans),
                        "action": "transitions used in an approved cut: confirm they are in system/library (search.py) with the approved flag"})
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="record a verdict and print what to learn")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--verdict", required=True, choices=["approved", "rejected", "revise"])
    ap.add_argument("--note", default="", help="Tal's words, verbatim")
    ap.add_argument("--version", help="which edit-<version>.json was reviewed (default: the newest)")
    ap.add_argument("--by", default="tal", choices=["tal", "studio"])
    ap.add_argument("--json", action="store_true", help="print the checklist as JSON (for the Studio worker)")
    ap.add_argument("--dry-run", action="store_true", help="print, do not append")
    a = ap.parse_args()

    proj = SYSTEM / "projects" / a.slug
    plan = read_json(proj / "plan.json")
    edit_p = pick_edit(proj, a.version)
    edit = read_json(edit_p) if edit_p else None
    fmt = (plan or {}).get("format") or (edit or {}).get("format")
    fmt_file = (plan or {}).get("formatFile") or (f"skills/tal-video-editor/formats/{fmt}.md" if fmt else None)

    prior = prior_entries(a.slug)
    review_rounds = len(prior) + 1
    corrections = sum(1 for r in prior if r.get("verdict") in ("revise", "rejected"))
    if a.verdict != "approved" and a.note.strip():
        corrections += 1
    low = a.note.lower()
    golden = a.verdict == "approved" and any(re.search(p, low) for p in GOLDEN_PHRASES)
    has_correction = a.verdict != "approved" or any(re.search(p, low) for p in CORRECTION_HINTS)
    d = diff_plan_edit(plan, edit)
    comps = components(plan, edit) if a.verdict == "approved" else []

    entry = {"at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "slug": a.slug, "format": fmt,
             "formatFile": fmt_file, "version": a.version or (edit_p.stem.replace("edit-", "") if edit_p else None),
             "edit_file": str(edit_p.relative_to(SYSTEM)) if edit_p else None, "verdict": a.verdict, "note": a.note,
             "by": a.by, "review_rounds": review_rounds,
             "corrections_to_approval": corrections if a.verdict == "approved" else None,
             "corrections_so_far": corrections, "golden_candidate": golden, "diff": d}

    checklist = []
    if has_correction and a.note.strip():
        checklist.append(f"LESSONS: append this correction to skills/tal-video-editor/LESSONS.md (his words + the cause) "
                         f"AND one line to the TOP LESSONS of {fmt_file or '<format file: unknown, find it in plan.json/ROUTING>'} "
                         f"(AUTOPILOT step 8). Check the existing rule first: agree -> strengthen; refine -> narrow; contradict -> ask Tal.")
        checklist.append("SCOPE: video-specific note -> projects/<slug>/NOTES.md only; reusable -> the format file; universal "
                         "(every format) -> TAL-EDITING-BIBLE.md. Never the bible for a one-format rule.")
    if a.verdict == "approved":
        checklist.append(f"APPROVAL TIER: {'GOLDEN REFERENCE candidate - his words match the golden phrasing' if golden else 'APPROVED FOR POSTING (not golden: learn only from what he explicitly corrected)'}. "
                         "Golden = measure the final, add it to toolbox/tal-reference-library/references.md + references-index.json "
                         "tagged with its format, and set golden_reference in video-manifest. Confirm the tier with his exact words.")
        checklist.append(f"MANIFEST: review_rounds = {review_rounds}, corrections_to_approval = {corrections} "
                         "(node system/scripts/video-manifest.mjs keeps them; write them on the video's record).")
        for c in comps:
            checklist.append(f"SAVE {c['kind'].upper()}: {c['what']} - {c['action']}")
        checklist.append("DELIVER: AUTOPILOT step 9 (fetch-hq -> full render -> qa-gate -> frameio-deliver).")
    elif a.verdict == "revise":
        checklist.append("REVISE: change only what the note touches (AUTOPILOT step 8); re-render only the affected beats; "
                         "say the new preview replaces the old one.")
    else:
        checklist.append("REJECTED: ask what is really wrong before a full redo if this is the second rejection "
                         "(no-money-travel handbook rule); re-read the format's CURRENT RECIPE and the plan's hook.")
    if d.get("available") and (d["added_clips"] or d["dropped_clips"] or d["retimed"] or d["caption_style"]["changed"]):
        checklist.append(f"PLAN DRIFT: the reviewed edit differs from plan.json (added {len(d['added_clips'])}, dropped "
                         f"{len(d['dropped_clips'])}, retimed {len(d['retimed'])}, caption style changed: "
                         f"{d['caption_style']['changed']}). If Tal liked the edit, update plan.json so the plan stays the record.")
    checklist.append("RULE FILES ARE EDITED BY THE MODEL, NOT BY THIS SCRIPT.")

    if not a.dry_run:
        FEEDBACK.parent.mkdir(parents=True, exist_ok=True)
        with open(FEEDBACK, "a", encoding="utf8") as f:   # append only
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    if a.json:
        print(json.dumps({"entry": entry, "checklist": checklist, "written": not a.dry_run}, ensure_ascii=False, indent=1))
        return 0
    print(f"FEEDBACK {a.slug} | {a.verdict.upper()} | format {fmt or '?'} | round {review_rounds}"
          + (" | DRY RUN (nothing written)" if a.dry_run else f" | appended to {FEEDBACK.relative_to(REPO)}"))
    if a.note:
        print(f"  note: \"{a.note}\"")
    if d.get("available"):
        print(f"  plan vs edit: {d['plan_beats']} planned beats, {d['edit_beats']} in the edit; added {d['added_clips'][:5]}, "
              f"dropped {d['dropped_clips'][:5]}, retimed {len(d['retimed'])}, order changed {d['order_changed']}")
    else:
        print(f"  plan vs edit: not available ({d.get('why')})")
    print("CHECKLIST for the model:")
    for i, c in enumerate(checklist, 1):
        print(f"  {i}. {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
