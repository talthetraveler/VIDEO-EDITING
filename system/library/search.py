#!/usr/bin/env python
"""Search the creative asset library.   (run from system/:  PYTHONUTF8=1 python library/search.py "whoosh transition")

  python library/search.py "<query>" [--kind sfx|music|caption|motion|map|hook|transition|brand|feedback] [--format nas-explainer] [-n 10]
  python library/search.py --for-plan projects/<slug>/plan.json [--format nas-explainer] [-n 3] [--json]

Scoring = keyword (title/tags/desc/id) + synonym expansion + format match + approved bonus - licence penalty.
Read-only: it only reads library.json.
"""
import json, re, sys, argparse, os
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding="utf-8", errors="replace") if hasattr(sys.stdout, "reconfigure") else None

# synonym groups: a query word also matches every word in its group (at 0.6 weight)
GROUPS = [
    {"whoosh", "swoosh", "swish", "whip", "zip", "transition", "movement"},
    {"pop", "bubble", "popup", "appear", "bloop"},
    {"ding", "chime", "bell", "success", "notification", "positive", "reveal"},
    {"riser", "swell", "build", "buildup", "tension", "rise"},
    {"impact", "boom", "hit", "thud", "slam", "stinger", "punch"},
    {"typing", "keyboard", "type", "typewriter", "writing"},
    {"camera", "shutter", "photo", "snap", "polaroid"},
    {"glitch", "digital", "vhs", "distort", "error"},
    {"counter", "number", "numbers", "count", "stat", "odometer", "figure", "kpi", "metric"},
    {"map", "maps", "geo", "country", "route", "globe", "location", "israel", "geomap"},
    {"gold", "golden", "yellow", "#facc27", "facc27"},
    {"caption", "captions", "subtitle", "subtitles", "karaoke"},
    {"lowerthird", "lower-third", "name", "nametag"},
    {"timeline", "roadmap", "milestone", "chronology", "history"},
    {"chart", "graph", "bar", "pie", "data"},
    {"hook", "opening", "opener", "intro", "cold-open"},
    {"kindness", "kind", "warm", "wholesome", "emotional", "stranger", "strangers", "pov"},
    {"music", "song", "bed", "track", "soundtrack", "background"},
    {"logo", "brand", "outro", "branding"},
    {"approved", "final", "delivered", "shipped"},
    {"lesson", "feedback", "correction", "rule", "mistake"},
    {"nas", "nasdaily", "explainer"},
]
STOP = set("a an the of for to in on with and or my me i it is this that at by from as be".split())
KIND_WORDS = {  # words in a query that hint at a kind (soft boost only)
    "sfx": {"sfx", "sound", "whoosh", "swoosh", "pop", "ding", "riser", "impact", "typing", "shutter"},
    "music": {"music", "song", "track", "bed"},
    "caption": {"caption", "captions", "subtitle", "font"},
    "map": {"map", "maps", "globe", "route"},
    "hook": {"hook", "opener", "opening"},
    "transition": {"transition", "wipe", "dissolve", "glitch-flash"},
    "brand": {"logo", "brand", "outro", "font"},
    "feedback": {"lesson", "feedback", "approved", "correction"},
}


def toks(s):
    out = []
    for w in re.findall(r"[#\w][\w\-#]*", s.lower()):
        if w in STOP:
            continue
        out.append(w)
    return out


def stem(w):
    for suf in ("ing", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    return w


def expand(ws):
    ex = {}
    for w in ws:
        ex[stem(w)] = max(ex.get(stem(w), 0), 1.0)
        for g in GROUPS:
            if w in g or stem(w) in {stem(x) for x in g}:
                for x in g:
                    ex[stem(x)] = max(ex.get(stem(x), 0), 0.6)
    return ex


def load():
    return json.loads((HERE / "library.json").read_text(encoding="utf-8"))


def score(e, ws, ex, fmt, kind_hint):
    title = " ".join(stem(t) for t in toks(e["title"]))
    tags = {stem(t) for t in e["tags"]}
    tagtxt = " ".join(e["tags"]).lower()
    body = " ".join(stem(t) for t in toks(e.get("desc", "") + " " + e["how_to_use"]))
    ids = e["id"].lower()
    s = 0.0
    hit = 0
    for w, wt in ex.items():
        a = 0.0
        if re.search(r"\b" + re.escape(w), title):
            a += 4
        if w in tags:
            a += 3
        elif w in tagtxt:
            a += 1.2
        if w in body:
            a += 1
        if w in ids:
            a += 1.5
        if a:
            hit += 1
        s += a * wt
    # direct (unexpanded) coverage bonus: every original query word matched somewhere
    cover = sum(1 for w in ws if stem(w) in title or stem(w) in tags or stem(w) in body or stem(w) in ids)
    if ws:
        s += 3 * cover / len(ws)
        if cover == len(ws) and len(ws) > 1:
            s += 3
    # bigram -> tag/format  ("nas explainer" -> nas-explainer)
    for a, b in zip(ws, ws[1:]):
        bg = a + "-" + b
        if bg in tagtxt or bg in [f.lower() for f in e["formats"]] or bg in ids:
            s += 6
    if fmt:
        f = fmt.lower().replace(".md", "")
        if f in [x.lower() for x in e["formats"]] or f in tags:
            s += 4
        elif s > 0:
            s *= 0.85
    if s <= 0:
        return 0
    if e.get("approved"):
        s += 1.5
    if kind_hint and e["kind"] in kind_hint:
        s += 2
    lic = e.get("licence", "").lower()
    if e["kind"] in ("sfx", "music") and (lic.startswith("unknown") or "not for commercial" in lic):
        s -= 1.5
    if e.get("remote"):
        s -= 0.5
    if e["id"].startswith(("lesson-", "final-")):
        s -= 1.0            # 1,200 of these: let curated rules/hooks/assets outrank them on ties
    return s


def search(lib, query, kind=None, fmt=None, n=10):
    ws = toks(query)
    ex = expand(ws)
    hint = {k for k, v in KIND_WORDS.items() if v & set(ws)}
    res = []
    for e in lib:
        if kind and e["kind"] != kind:
            continue
        sc = score(e, ws, ex, fmt, hint)
        if sc > 0:
            res.append((sc, e))
    res.sort(key=lambda x: -x[0])
    return res[:n]


def show(res, long=False):
    if not res:
        print("  (no match)")
    for sc, e in res:
        flags = ("A" if e["approved"] else "-") + ("R" if e.get("remote") else "-")
        extra = ""
        if e["kind"] in ("sfx", "music") and e.get("duration"):
            extra += f" {e['duration']}s"
        if e.get("rms_db") is not None:
            extra += f" rms {e['rms_db']}dB atk {e.get('attack_ms')}ms"
        if e.get("aspect"):
            extra += f" {e['aspect']}"
        print(f"{sc:6.1f} [{e['kind']:<10}] {flags} {e['id']}  {e['title'][:70]}{extra}")
        print(f"        path: {e['path']}")
        print(f"        licence: {e['licence'][:70]}   formats: {','.join(e['formats'][:4]) or '-'}")
        print(f"        use: {e['how_to_use'][:230]}")


# ---------------------------------------------------------------- plan mode
INSERT_KIND = [
    (r"map|globe|route|geo|country|location|flight", "map"),
    (r"number|counter|stat|figure|kpi|percent|\$|count", "motion"),
    (r"timeline|diagram|chart|graph|lower.?third|card|title|screen|comment|clipping|ledger|newspaper|browser", "motion"),
    (r"transition|wipe|flash|leak|glitch|whip", "transition"),
    (r"sfx|sound|whoosh|pop|ding|riser|impact|shutter|click", "sfx"),
    (r"music|bed|song", "music"),
    (r"caption|subtitle", "caption"),
    (r"hook", "hook"),
    (r"logo|outro|brand", "brand"),
]
TEXTKEYS = ("type", "kind", "label", "text", "query", "what", "description", "desc", "name", "cue", "sfx", "title", "show", "mood", "note", "style", "for", "beat")


def item_query(it):
    if isinstance(it, str):
        return it
    return " ".join(str(it[k]) for k in TEXTKEYS if k in it and isinstance(it[k], (str, int, float)))


def guess_kind(it, default):
    if isinstance(it, dict):
        for k in ("library_kind", "lib_kind"):
            if it.get(k):
                return it[k]
    q = item_query(it).lower()
    for rx, k in INSERT_KIND:
        if re.search(rx, q):
            return k
    return default


def for_plan(lib, plan, fmt, n, as_json):
    out = []
    fmt = fmt or (plan.get("format") or "").replace(".md", "") or None
    groups = [("inserts", "motion"), ("insert", "motion"), ("graphics", "motion"), ("sfx", "sfx"), ("sfxCues", "sfx"), ("sfx_cues", "sfx"), ("cues", "sfx"),
              ("transitions", "transition"), ("music", "music")]
    for key, dk in groups:
        v = plan.get(key)
        if v is None:
            continue
        items = v if isinstance(v, list) else [v]
        for i, it in enumerate(items):
            q = item_query(it)
            if not q.strip():
                continue
            k = guess_kind(it, dk) if dk in ("motion",) else dk
            res = search(lib, q, k, fmt, n)
            if not res and k != dk:
                res = search(lib, q, dk, fmt, n)
            if not res:
                res = search(lib, q, None, fmt, n)
            out.append({"slot": f"{key}[{i}]", "query": q, "kind": k, "t": (it.get("t") or it.get("at") or it.get("start")) if isinstance(it, dict) else None,
                        "matches": [dict(score=round(s, 1), **{x: e.get(x) for x in ("id", "kind", "title", "path", "how_to_use", "licence", "approved")}) for s, e in res]})
    for b_i, b in enumerate(plan.get("beats", []) if isinstance(plan.get("beats"), list) else []):
        if isinstance(b, dict) and b.get("insert"):
            q = item_query(b["insert"]) if isinstance(b["insert"], dict) else str(b["insert"])
            k = guess_kind(b["insert"], "motion")
            res = search(lib, q, k, fmt, n) or search(lib, q, None, fmt, n)
            out.append({"slot": f"beats[{b_i}].insert", "query": q, "kind": k, "t": b.get("t") or b.get("start"),
                        "matches": [dict(score=round(s, 1), **{x: e.get(x) for x in ("id", "kind", "title", "path", "how_to_use", "licence", "approved")}) for s, e in res]})
    # format-level suggestions
    sug = []
    if fmt:
        for kind, q in (("caption", fmt + " captions"), ("hook", fmt + " hook"), ("feedback", fmt + " lessons")):
            res = search(lib, q, kind, fmt, 2)
            sug.append({"slot": f"format:{kind}", "query": q, "kind": kind, "matches": [dict(score=round(s, 1), **{x: e.get(x) for x in ("id", "title", "path", "how_to_use", "licence", "approved")}) for s, e in res]})
    if as_json:
        print(json.dumps({"format": fmt, "slots": out, "format_suggestions": sug}, ensure_ascii=False, indent=1))
        return
    print(f"FORMAT: {fmt or '(none in plan)'}   slots: {len(out)}")
    for o in out + sug:
        print(f"\n[{o['slot']}] t={o.get('t')}  q='{o['query']}'  kind={o['kind']}")
        if not o["matches"]:
            print("   (no match - GAP: build new, then add it to the library)")
        for m in o["matches"][:n]:
            print(f"   {m['score']:5.1f}  {m['id']}  {m['title'][:60]}  | {m['path']}  | {m['licence'][:34]}{'  [approved]' if m.get('approved') else ''}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?")
    ap.add_argument("--kind")
    ap.add_argument("--format")
    ap.add_argument("-n", type=int, default=10)
    ap.add_argument("--for-plan")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    lib = load()
    if a.for_plan:
        p = Path(a.for_plan)
        if not p.exists():
            p = HERE.parent / a.for_plan
        for_plan(lib, json.loads(p.read_text(encoding="utf-8")), a.format, a.n if a.n != 10 else 3, a.json)
        return
    if not a.query:
        ap.error("give a query or --for-plan")
    res = search(lib, a.query, a.kind, a.format, a.n)
    if a.json:
        print(json.dumps([dict(score=round(s, 1), **e) for s, e in res], ensure_ascii=False, indent=1))
    else:
        show(res)


if __name__ == "__main__":
    main()
