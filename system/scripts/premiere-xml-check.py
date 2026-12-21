"""premiere-xml-check.py <slug>... : structural check of an exported Premiere XML (rates, in/out inside the source,
no overlaps, every file under media/, caption PNGs present, each shot's in-point = the edit's). Not a Premiere import."""
import sys, glob, os, json, xml.etree.ElementTree as ET
from urllib.parse import unquote
for slug in sys.argv[1:]:
    x = glob.glob(f"projects/{slug}/premiere/*.xml")[0]; s = open(x, encoding="utf8").read()
    r = ET.fromstring(s.split("\n", 2)[2]); seq = r.find("sequence"); sd = int(seq.findtext("duration")); errs = []
    files = {f.get("id"): f for f in r.iter("file") if f.find("pathurl") is not None}
    for f in r.iter("file"):
        if f.find("pathurl") is None and f.get("id") not in files: errs.append("undefined " + f.get("id"))
    caps = [unquote(f.findtext("pathurl")).replace("file://localhost/", "") for f in files.values() if "/cap_" in f.findtext("pathurl")]
    miss = [p for p in caps if not os.path.exists(p)]; 
    if miss: errs.append(f"{len(miss)} pngs missing")
    if any("/media/" not in f.findtext("pathurl") for f in files.values()): errs.append("a path outside media/")
    for kind in ("video", "audio"):
        for ti, tr in enumerate(seq.find("media").find(kind).findall("track")):
            last = 0
            for c in tr.findall("clipitem"):
                st, en, i, o, du = (int(c.findtext(k)) for k in ("start", "end", "in", "out", "duration"))
                if c.find("rate").findtext("timebase") != "30" or c.find("rate").findtext("ntsc") != "FALSE": errs.append("rate " + c.get("id"))
                if en - st != o - i: errs.append(f"len {c.get('id')}")
                if i < 0 or o > du + 1: errs.append(f"in/out outside source {c.get('id')} {o}>{du}")
                if st < last: errs.append(f"overlap {kind}{ti} {c.get('id')}")
                if en > sd: errs.append(f"past end {c.get('id')}")
                last = en
    # semantic: each V1 shot's source in-point (seconds) = the edit's beat in-point
    e = json.load(open(f"projects/{slug}/edit.json", encoding="utf8")); beats = [b for b in e["beats"] if b[0] != "CARD"]
    v1 = [c for c in seq.find("media").find("video").findall("track")[0].findall("clipitem")
          if not c.get("id", "").startswith("x")]    # x_* = premiere-extras.py (the outro after the last shot)
    off = [abs(int(c.findtext("in")) / 30 - b[1]) for c, b in zip(v1, beats)]
    if len(v1) != len(beats) or max(off) > 0.05: errs.append(f"in-points vs edit: {len(v1)} shots/{len(beats)} beats, max off {max(off):.3f}s")
    ntr = len(seq.find("media").find("video").findall("track"))
    print(f"{os.path.basename(x)}: {sd/30:.2f}s, {len(v1)} shots, {len(caps)} captions on {ntr-1} track(s), max in-point error {max(off):.3f}s, errors: {errs or 'none'}")
