#!/usr/bin/env python
"""ref-search.py - find the references most relevant to a job, from assets/references/_library.json.

    python tools/ref-search.py "nas explainer maps hook" [-n 3] [--json]
    python tools/ref-search.py "fast cuts music" --where "cuts_per_min>30" --where music=true
    python tools/ref-search.py "nas daily map animation" --moments        # exact moments: reference + timestamp
    python tools/ref-search.py "whoosh on a reveal" --moments -n 10

MOMENTS come from analysis/**/DEEP.json (tools/ref-deep.py): every cut row, SFX, animation, music change, script beat
and creative decision is one searchable moment. Words that name a reference (creator, account, style, format) pick the
reference; the rest must match the moment itself. Without --moments, references are listed first and the best moments
follow when any DEEP.json exists.

Keyword match, weighted by field (id/style/formats/creator > format_fit/what_to_steal > hook text),
plus a few numeric words: "fast" (>= 30 cuts/min), "slow" (<= 10), "music", "silent" (no music),
"sfx", "captions". No embeddings. Rebuild the library first with: python tools/ref-analyze.py --report
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIB = os.path.join(ROOT, "assets", "references", "_library.json")
W = {"id": 3.0, "account_or_subfolder": 3.0, "style": 3.0, "formats": 3.0, "creator": 2.5, "format_fit": 2.5,
     "hook_type": 1.5, "what_to_steal": 1.5, "hook_text": 1.0, "folder": 1.0}
SYN = {"nas": ["nas", "nasdaily", "nas-explainer", "social accords", "narrated"],
       "kindness": ["kindness", "mdmotivator", "md motivator", "kindness-test", "giving"],
       "pov": ["pov", "walk-up", "meta", "glasses"], "ai": ["ai-story", "ai-explainer", "ai story", "comma"],
       "podcast": ["podcast", "diploact"], "travel": ["travel", "no-money", "side quester", "tab"],
       "trailer": ["trailer", "cinematic"], "montage": ["montage", "aesthetic", "beat"],
       "map": ["map", "maps", "country"], "explainer": ["explainer", "ai-explainer", "nas-explainer"],
       "voiceover": ["voiceover", "vo", "voiceover-broll", "narrated"]}


MSYN = {"whoosh": ["whoosh", "swoosh", "whip", "swish"], "swoosh": ["swoosh", "whoosh", "whip"],
        "reveal": ["reveal", "appears", "unveil", "pops in", "pop-in", "pop in", "graphic/text appears", "shows the", "payoff"],
        "map": ["map", "globe", "country outline", "geo"], "pop": ["pop", "pops", "bubble", "click"],
        "riser": ["riser", "rise", "build"], "impact": ["impact", "hit", "boom", "thud"], "ding": ["ding", "chime", "bell"],
        "zoom": ["zoom", "punch-in", "punch in", "push-in"], "flash": ["flash", "white frame"], "glitch": ["glitch", "flicker"],
        "counter": ["counter", "number", "count", "odometer"], "title": ["title", "headline"], "caption": ["caption"],
        "jump": ["jump cut"], "j-cut": ["j-cut"], "l-cut": ["l-cut"], "beat": ["on beat", "beat"], "drop": ["drop"],
        "dip": ["dip", "duck"], "silence": ["silence", "stop (hard)"], "hook": ["hook"], "cta": ["cta", "call to action"],
        "lower-third": ["lower-third", "lower third", "name tag"], "screen": ["screen recording", "screen"],
        "emoji": ["emoji", "sticker"], "reaction": ["reaction", "react"], "transition": ["transition", "cut", "whip", "flash", "glitch"]}
SFX_WORDS = {"whoosh", "swoosh", "pop", "riser", "impact", "ding", "typing", "camera", "hit", "boom"}
MSTOP = set("a an the of on in at to with and or for by is it this that from as".split())
REF_FIELDS = ("id", "account_or_subfolder", "style", "formats", "creator", "folder")


def moments_of(r):
    a = r.get("analysis")
    p = os.path.join(ROOT, a, "DEEP.json") if a else None
    if not p or not os.path.exists(p):
        return []
    try:
        X = json.load(open(p, encoding="utf-8"))
    except Exception:
        return []
    out = []
    J = lambda *xs: " ".join(str(x) for x in xs if x not in (None, "", [])).lower()
    for c in X.get("cuts", []):
        out.append(("cut", c["t_in"], f"#{c['i']} {c.get('shot_type')} {c.get('camera')}, into: {c.get('transition_in')}; "
                    f"{c.get('seen') or ''}; why: {c.get('why') or '; '.join(c.get('why_measured', []))}",
                    J(c.get("shot_type"), c.get("camera"), c.get("transition_in"), c.get("audio_edge"), c.get("seen"),
                      c.get("on_screen_text"), c.get("caption"), c.get("why"), " ".join(c.get("why_measured", [])),
                      " ".join(s["type"] for s in c.get("sfx", [])), c.get("sfx_heard"), "cut transition")))
    for s in X.get("sound", {}).get("sfx", []):
        if s.get("type") == "not-an-sfx":
            continue
        out.append(("sfx", s["t"], f"{s.get('type')} {'' if s.get('vs_voice_db') is None else format(s['vs_voice_db'], '+.0f') + ' dB vs voice'}"
                    f"{' ON A CUT' if s.get('on_cut') else ''}; punctuates: {s.get('punctuates') or s.get('word') or '-'}",
                    J("sfx sound effect", s.get("type"), s.get("punctuates"), s.get("word"), "on a cut" if s.get("on_cut") else "")))
    for m in X.get("sound", {}).get("music_events", []):
        out.append(("music", m["t"], f"music {m['kind']} {m.get('db')} dB under: {m.get('line') or '-'}",
                    J("music", m["kind"], m.get("line"))))
    for an in X.get("animations", []):
        out.append(("animation", an["t_in"], f"{an.get('kind')}: {an.get('what')} ({an.get('entry')} / {an.get('exit')}) tied to "
                    f"{an.get('tied_to')}; component {an.get('nearest_component', {}).get('component')}",
                    J("animation graphic", an.get("kind"), an.get("what"), an.get("entry"), an.get("exit"), an.get("tied_to"))))
    for b in (X.get("script") or {}).get("beats", []):
        out.append(("beat", b["t_in"], f"{b['beat']}: {b['summary']}", J("script beat", b["beat"], b["summary"])))
    for d in X.get("decisions", []):
        out.append(("decision", d["t"], f"{d['did']} because {d['because']}", J("decision", d["did"], d["because"], d.get("evidence"))))
    return out


KINDS = {"animation": "animation", "animations": "animation", "graphic": "animation", "graphics": "animation",
         "sfx": "sfx", "effect": "sfx", "effects": "sfx", "music": "music", "cut": "cut", "cuts": "cut",
         "transition": "cut", "transitions": "cut", "decision": "decision", "decisions": "decision"}


def ref_hit(r, t):
    toks = set(re.findall(r"[a-z0-9]+", " ".join(text_of(r, k) for k in REF_FIELDS)))
    for a in SYN.get(t, [t]):
        if (" " in a or "-" in a) and a in " ".join(text_of(r, k) for k in REF_FIELDS):
            return True
        if a in toks:
            return True
    return False


def search_moments(lib, terms, n):
    terms = [t for t in terms if t not in MSTOP]
    kinds = {KINDS[t] for t in terms if t in KINDS}
    terms = [t for t in terms if t not in KINDS]
    ref_terms = [t for t in terms if t not in MSYN and any(ref_hit(r, t) for r in lib)]
    mom_terms = [t for t in terms if t not in ref_terms]
    hits = []
    for r in lib:
        rs = sum(1 for t in ref_terms if ref_hit(r, t))
        if ref_terms and not rs:
            continue
        for kind, t, label, txt in moments_of(r):
            if kinds and kind not in kinds:
                continue
            ms = sum(1 for t2 in mom_terms if any(a in txt for a in MSYN.get(t2, [t2])))
            if mom_terms and ms < len(mom_terms):      # every moment word must match (ref words pick the reference)
                continue
            if not mom_terms and not kinds:
                continue
            boost = 1.5 if (kind == "sfx" and any(t2 in SFX_WORDS for t2 in mom_terms)) else 0.0
            hits.append((2.0 * ms + 1.0 * rs + (1.0 if kinds else 0) + boost, r, kind, t, label))
    hits.sort(key=lambda x: (-x[0], x[1]["id"], x[3]))
    return hits[:n], ref_terms, mom_terms + [f"kind={k}" for k in sorted(kinds)]


def text_of(r, k):
    v = r.get(k)
    if v is None:
        return ""
    if isinstance(v, list):
        return " ".join(str(x) for x in v).lower()
    return str(v).lower()


def score(r, terms):
    s, why = 0.0, []
    for t in terms:
        alts = SYN.get(t, [t])
        hit = 0.0
        for k, w in W.items():
            tx = text_of(r, k)
            if any(a in tx for a in alts):
                hit = max(hit, w)
        if t == "fast" and (r.get("cuts_per_min") or 0) >= 30: hit = max(hit, 2.0)
        if t == "slow" and r.get("cuts_per_min") is not None and r["cuts_per_min"] <= 10: hit = max(hit, 2.0)
        if t == "music" and r.get("music"): hit = max(hit, 1.5)
        if t == "silent" and r.get("music") is False: hit = max(hit, 1.5)
        if t == "sfx" and (r.get("sfx_count") or 0) >= 5: hit = max(hit, 1.5)
        if t in ("captions", "caption") and r.get("caption_band_y") is not None: hit = max(hit, 1.0)
        if hit:
            why.append(t)
        s += hit
    s *= {"DEEP": 1.15, "MEASURED": 1.0}.get(r.get("status"), 0.8)
    return s, why


def where_ok(r, conds):
    for c in conds:
        m = re.match(r"(\w+)\s*(>=|<=|=|>|<)\s*(.+)", c)
        if not m:
            continue
        k, op, v = m.groups()
        x = r.get(k)
        if v.lower() in ("true", "false"):
            if x != (v.lower() == "true"):
                return False
            continue
        try:
            v = float(v); x = float(x)
        except (TypeError, ValueError):
            return False
        if not {"=": x == v, ">": x > v, "<": x < v, ">=": x >= v, "<=": x <= v}[op]:
            return False
    return True


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("-n", type=int, default=3)
    ap.add_argument("--where", action="append", default=[])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--moments", action="store_true", help="return exact moments (reference + timestamp) from DEEP.json")
    a = ap.parse_args()
    lib = json.load(open(LIB, encoding="utf-8"))["refs"]
    terms = [t for t in re.findall(r"[a-z0-9\-]+", a.query.lower()) if len(t) > 1]
    if a.moments:
        hits, rt, mt = search_moments(lib, terms, a.n)
        if a.json:
            print(json.dumps([{"ref": r["id"], "t": t, "kind": k, "what": lab, "score": sc, "deep": r.get("analysis")}
                              for sc, r, k, t, lab in hits], ensure_ascii=False, indent=1)); return
        print(f"reference words: {rt or '-'}   moment words: {mt or '-'}")
        if not hits:
            print(f"no moment matches every word ({sum(1 for r in lib if r.get('deep_cut_level'))} references have a DEEP.json so far; run tools/ref-deep.py --queue)"); return
        for sc, r, k, t, lab in hits:
            print(f"{sc:4.1f}  {r['id']}  {int(t // 60):02d}:{t % 60:04.1f}  [{k}]  {lab[:150]}")
            print(f"        {r.get('analysis')}/DEEP.md")
        return
    ranked = []
    for r in lib:
        if not where_ok(r, a.where):
            continue
        s, why = score(r, terms)
        if s > 0:
            ranked.append((s, why, r))
    ranked.sort(key=lambda x: -x[0])
    out = ranked[: a.n]
    if a.json:
        print(json.dumps([dict(r, _score=round(s, 2), _matched=w) for s, w, r in out], ensure_ascii=False, indent=1))
        return
    if not out:
        print("no match"); return
    for s, why, r in out:
        print(f"{s:5.1f}  {r['id']}  [{r.get('status')}]  {r.get('creator') or ''}  formats={','.join(r.get('formats') or [])}")
        print(f"       {r.get('duration_s')} s, {r.get('cuts_per_min')} cuts/min, wpm {r.get('wpm')}, music {r.get('music')} "
              f"{r.get('tempo_bpm') or ''}, sfx {r.get('sfx_count')}, caption y {r.get('caption_band_y')}  matched: {', '.join(why)}")
        if r.get("hook_text"):
            print(f"       hook: {str(r['hook_text'])[:110]}")
        if r.get("format_fit"):
            print(f"       fit: {str(r['format_fit'])[:110]}")
        if r.get("analysis"):
            print(f"       {r['analysis']}")
    hits, _, _ = search_moments(lib, terms, 5)
    if hits:
        print("\nbest moments (--moments for more):")
        for sc, r, k, t, lab in hits:
            print(f"  {r['id']}  {int(t // 60):02d}:{t % 60:04.1f}  [{k}]  {lab[:130]}")


if __name__ == "__main__":
    main()
