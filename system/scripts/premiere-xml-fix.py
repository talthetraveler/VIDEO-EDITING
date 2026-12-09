# Fix two Premiere import bugs in an exported FCP7 XML, in place, safe to run twice (export-premiere-xml.py runs it):
# 1. clipitems carried the SOURCE frame rate (60/120/48/29.97) while start/end were in 30 fps sequence frames.
#    xmeml reads start/end/in/out all in the clipitem's own rate, so those shots would land at the wrong place and
#    length. Now every clipitem uses the sequence rate (30) and in/out are converted to it; the <file> keeps its real rate.
# 2. caption clips that overlap on V2 (the end text over the last caption) go to their own track (V3), clamped to the end.
import sys, glob, os, shutil, re, xml.etree.ElementTree as ET
SEQ = 30
def real(r): tb = int(r.findtext("timebase")); return tb * 1000 / 1001 if r.findtext("ntsc") == "TRUE" else tb
for slug in sys.argv[1:]:
    x = glob.glob(f"projects/{slug}/premiere/*.xml")[0]
    src = open(x, encoding="utf8").read()
    body = src.split("\n", 2)[2]
    r = ET.fromstring(body); seq = r.find("sequence"); sd = int(seq.findtext("duration"))
    files = {f.get("id"): f for f in r.iter("file") if f.find("pathurl") is not None}
    for c in r.iter("clipitem"):
        cr = c.find("rate"); rr = real(cr)
        if int(cr.findtext("timebase")) == SEQ and cr.findtext("ntsc") == "FALSE": continue
        st, en, i = int(c.findtext("start")), int(c.findtext("end")), int(c.findtext("in"))
        ni = round(i / rr * SEQ)
        c.find("in").text, c.find("out").text = str(ni), str(ni + en - st)
        fd = int(files[c.find("file").get("id")].findtext("duration"))
        c.find("duration").text = str(int(fd / real(files[c.find("file").get("id")].find("rate")) * SEQ))
        cr.find("timebase").text, cr.find("ntsc").text = str(SEQ), "FALSE"
    vid = seq.find("media").find("video"); trs = vid.findall("track"); caps = []
    for t in trs[1:]:
        caps += t.findall("clipitem")
        if t is not trs[1]: vid.remove(t)
    lanes = [[]]
    for c in caps: trs[1].remove(c) if c in list(trs[1]) else None
    for c in sorted(caps, key=lambda c: int(c.findtext("start"))):
        st, en = int(c.findtext("start")), min(int(c.findtext("end")), sd)
        if en <= st: continue
        if en != int(c.findtext("end")):
            c.find("end").text = str(en); c.find("out").text = str(en - st)
        for lane in lanes:
            if not lane or int(lane[-1].findtext("end")) <= st: lane.append(c); break
        else: lanes.append([c])
    for c in lanes[0]: trs[1].append(c)
    for lane in lanes[1:]:
        t = ET.SubElement(vid, "track")
        for c in lane: t.append(c)
    out = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n' + ET.tostring(r, encoding="unicode") + "\n"
    open(x, "w", encoding="utf8").write(out)
    print(os.path.basename(x), "caption tracks:", len(lanes))
