"""Private rules, applied at runtime.

The rules themselves stay in the gitignored kit: PRIVATE-RULES.md, the PRIVATE sections of
findings/, and gates.json, which holds them as patterns. This file holds none of their content.
If the rules cannot be read, story steps refuse to run.
"""
import json
import re

from . import config


class GatesMissing(RuntimeError):
    pass


def _load():
    p = config.KIT / "gates.json"
    if not p.exists() or not (config.KIT / "PRIVATE-RULES.md").exists():
        raise GatesMissing(f"private rules not found in {config.KIT}")
    return json.loads(p.read_text(encoding="utf-8"))


def excluded_folders():
    try:
        return [x.lower() for x in _load().get("excluded_folders", [])]
    except GatesMissing:
        return []


def is_excluded_path(path):
    low = (path or "").replace("\\", "/").lower()
    return any(f"/{x}/" in f"/{low}/" for x in excluded_folders())


def check(text):
    """Returns {'blocked': [...], 'ask_first': [...]} with the rule ids that matched."""
    g = _load()
    out = {"blocked": [], "ask_first": []}
    for kind, key in (("block", "blocked"), ("ask_first", "ask_first")):
        for r in g.get(kind, []):
            if re.search(r["pattern"], text or "", re.I):
                out[key].append(r["id"])
    return out


def context(country=None):
    """Text handed to the writer of a story step. Stays in the data folder, never in git."""
    _load()
    rules = (config.KIT / "PRIVATE-RULES.md").read_text(encoding="utf-8")
    notes = []
    for f in sorted((config.KIT / "findings").glob("*.md")):
        t = f.read_text(encoding="utf-8")
        i = t.find("# PRIVATE")
        if i < 0:
            continue
        sec = t[i:].split("\n# ", 1)[0]
        if country:
            sec = "\n".join(ln for ln in sec.splitlines() if country.lower() in ln.lower())
        if sec.strip():
            notes.append(f"[{f.name}]\n{sec}")
    return {"rules": rules, "notes": "\n\n".join(notes)}
