"""Loads what already exists into the database: footage index, drive listing, transcripts."""
import csv
import glob
import hashlib
import json
import os
import re

from . import config, gates, store


def _top_country(top):
    return re.sub(r"^(a\.?|A\.?)\s+", "", top or "").strip().title()


def seed_assets():
    idx = json.load(open(config.KIT / "index/tal_footage_index.json", encoding="utf-8"))["records"]
    listing = {}
    for r in csv.DictReader(open(config.KIT / "harddrive-listing.csv", encoding="utf-8")):
        if r["kind"] == "video":
            listing[(r["name"], int(r["bytes"] or 0))] = r
    used = set()
    rows = []

    def row(aid, name, size, drive, rec):
        rel = os.path.join(drive["folder"], name) if drive else None
        path = str(config.SRC_ROOT / rel) if rel else None
        top = drive["top"] if drive else None
        folder = (rec or {}).get("folder", "") or (drive or {}).get("folder", "")
        ex = int(gates.is_excluded_path(rel or folder) or gates.is_excluded_path(folder))
        r = rec or {}
        return (aid, name, path, size, top, folder, r.get("country") or _top_country(top), r.get("camera"),
                r.get("dur"), r.get("orientation"), int(bool(r.get("hdr"))), r.get("d"), r.get("who"),
                " ".join(r.get("act") or []), " ".join(r.get("set") or []), r.get("tod"), r.get("shot"),
                r.get("place"), r.get("book"), r.get("star"), int(bool(r.get("cinematic_ok"))),
                int(bool(r.get("kids"))), r.get("dup_of"), ex)

    for r in idx:
        if r.get("type") != "Video":
            continue
        k = (r["name"], r.get("size") or 0)
        d = listing.get(k)
        if d:
            used.add(k)
        rows.append(row(r["id"], r["name"], r.get("size"), d, r))
    for k, d in listing.items():
        if k not in used:
            aid = "d-" + hashlib.sha1(f"{d['folder']}/{k[0]}|{k[1]}".encode()).hexdigest()[:20]
            rows.append(row(aid, k[0], k[1], d, None))
    store.many("""INSERT OR REPLACE INTO assets(id,name,path,bytes,top,folder,country,camera,dur,orientation,hdr,
        d,who,act,setting,tod,shot,place,book,star,cinematic_ok,kids,dup_of,excluded)
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", rows)
    store.run("DELETE FROM assets_fts")
    store.conn().execute("""INSERT INTO assets_fts(id,name,d,act,setting,place)
        SELECT id,name,COALESCE(d,''),COALESCE(act,''),COALESCE(setting,''),COALESCE(place,'')
        FROM assets WHERE excluded=0""")
    store.conn().commit()
    return len(rows)


def _add_transcript(aid, source, lang, text, words=None):
    cur = store.conn().execute(
        "INSERT OR IGNORE INTO transcripts(asset_id,source,lang,text,words) VALUES(?,?,?,?,?)",
        (aid, source, lang, text, json.dumps(words) if words else None))
    if cur.rowcount:
        store.conn().execute("INSERT INTO transcripts_fts(asset_id,text) VALUES(?,?)", (aid, text))
    return cur.rowcount


def seed_transcripts(drive=True):
    n = 0
    ids = {r["id"] for r in store.q("SELECT id FROM assets")}
    for f in glob.glob(str(config.KIT / "sources/transcripts/*.md")):
        t = open(f, encoding="utf-8").read()
        i = t.find("## All transcripts")
        if i < 0:
            continue
        for block in re.split(r"\n(?=\*\*[^\n]+\*\* · )", t[i:]):
            m = re.search(r"id `([0-9a-f-]{36})`", block)
            if not m or m.group(1) not in ids:
                continue
            lines = [ln[2:] for ln in block.splitlines() if ln.startswith("> ")]
            if lines:
                n += _add_transcript(m.group(1), "tab", None, " ".join(lines))
    by_key = {(r["name"], r["bytes"]): r["id"] for r in store.q("SELECT id,name,bytes FROM assets")}
    if drive and config.TRANSCRIBE_OUT.exists():
        for f in glob.glob(str(config.TRANSCRIBE_OUT / "*" / "*.json")):
            try:
                d = json.load(open(f, encoding="utf-8"))
            except (ValueError, OSError):
                continue
            aid = by_key.get((d.get("name"), d.get("bytes")))
            if aid and d.get("text") and not d.get("silent"):
                n += _add_transcript(aid, d.get("engine", "groq"), d.get("language"), d["text"], d.get("words"))
    store.conn().commit()
    return n
