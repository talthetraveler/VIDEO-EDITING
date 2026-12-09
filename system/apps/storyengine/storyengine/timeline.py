"""The editable timeline. This JSON is the project; the MP4 is only an output of it."""
import json
import time
import uuid

from . import config, store


def from_matches(tmpl, matches, name=None):
    """Keeps the reference's shot timing. A gap stays a named gap on the timeline."""
    video, gaps = [], []
    for m in matches:
        sc, c = m["scene"], m.get("chosen")
        item = {"slot": sc["id"], "tl_start": sc["start"], "tl_end": sc["end"], "transition_in": sc["transition_in"]}
        if c:
            item.update(asset=c["source_asset_id"], name=c["name"], path=c["path"], source_start=c["source_start"],
                        source_end=c["source_end"], score=c["similarity_score"], sub=c["sub"],
                        confidence=c["confidence"], reason=c["reason"])
        else:
            gaps.append({"slot": sc["id"], "why": "no candidate above the confidence floor"})
        video.append(item)
    return {"name": name or tmpl["ref_id"], "duration": tmpl["duration"], "fps": 30, "picture": tmpl.get("picture"),
            "video": video, "text": [], "audio": [], "gaps": gaps, "candidates":
            {m["scene"]["id"]: m["candidates"] for m in matches}}


def replace_clip(tl, slot, cand):
    """Swaps a slot to another candidate. The source range must fit the slot exactly."""
    item = next(v for v in tl["video"] if v["slot"] == slot)
    need = item["tl_end"] - item["tl_start"]
    have = cand["source_end"] - cand["source_start"]
    if have + 0.05 < need and not cand.get("fit"):
        raise ValueError(f"clip is {have:.2f} s, slot needs {need:.2f} s; choose a fit: freeze or slow")
    item.update(asset=cand["source_asset_id"], name=cand["name"], path=cand["path"],
                source_start=cand["source_start"], source_end=cand["source_start"] + need if have >= need
                else cand["source_end"], score=cand.get("similarity_score"), sub=cand.get("sub"),
                confidence=cand.get("confidence"), reason=cand.get("reason"), fit=cand.get("fit"), replaced=True)
    tl["gaps"] = [g for g in tl["gaps"] if g["slot"] != slot]
    return tl


def save(tl, pid=None, kind="recreate", ref_id=None, experience_id=None):
    pid = pid or uuid.uuid4().hex[:10]
    store.run("INSERT OR REPLACE INTO projects VALUES(?,?,?,?,?,?)",
              (pid, kind, ref_id, experience_id, json.dumps(tl), time.time()))
    return pid


def load(pid):
    r = store.one("SELECT * FROM projects WHERE id=?", (pid,))
    return json.loads(r["state"]) if r else None


def out_dir(pid):
    d = config.DATA / "projects" / pid
    d.mkdir(parents=True, exist_ok=True)
    return d
