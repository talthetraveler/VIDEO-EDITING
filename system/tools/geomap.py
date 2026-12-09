"""Animated highlight map (Tal 2026-11-23: "Plateau State, Nigeria - that needs to be a map of that", "When I go to Israel,
put a map of Israel, zoom in on Israel", Dr. Phil "Texas and Oklahoma ... put a map animation").

A clean vector news-map look, drawn here with PIL at a high resolution so it stays sharp at the final zoom
(the NASA satellite map turns to mush past ~3.6x; LESSONS 251 era): dark ocean, slate land, thin country borders,
optional thin state borders, and the named regions in gold, which fade in when the camera arrives.

geo_zoom(pid, st, dur, spec, out_prefix, track=3) -> (html, tl_lines, sfx)
spec = {
  "box":   (lon0, lon1, lat0, lat1),          # what the picture covers
  "view0": (lon, lat, width_deg),             # where the camera starts (wide)
  "view1": (lon, lat, width_deg),             # where it lands
  "hl":    [("us_states.geojson", "name", "Texas"), ...],      # regions filled gold (files in tools/maps/geo/)
  "lines": ["us_states.geojson"],              # extra thin borders (states)
  "ring":  [("countries.geojson", "NAME", "Nigeria")],        # regions outlined in gold but not filled
  "labels": [("TEXAS", lon, lat, 74), ...],    # label text + where + px size on screen at the final view
}
Data: Natural Earth (public domain) countries 50m + US states 110m; geoBoundaries NGA ADM1 (CC BY 4.0, credit it).
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFilter

GEO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "maps", "geo")
OCEAN, LAND, BORDER, STATE, GOLD = (9, 24, 38), (40, 52, 64), (128, 144, 160), (84, 100, 116), (250, 204, 39)
_cache = {}


def _feat(f):
    if f not in _cache:
        _cache[f] = json.load(open(os.path.join(GEO, f), encoding="utf-8"))["features"]
    return _cache[f]


def _polys(geom):
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    if geom["type"] == "MultiPolygon":
        return geom["coordinates"]
    return []


def geo_zoom(pid, st, dur, spec, out_prefix, track=3):
    lon0, lon1, lat0, lat1 = spec["box"]
    # The camera frames 1080 px wide around the place, which sits at y=cy (720): 720 px above it and 1200 below, plus the 4% push.
    # A box smaller than that showed a black band under the map (Elizabeth Taylor V1, 2026-11-24), so the box grows to cover
    # every view, and the picture grows with it so the landing view keeps its sharpness.
    w_in = lon1 - lon0
    for _ in range(4):
        kx = math.cos(math.radians((lat0 + lat1) / 2))
        for (vl, vt, vw) in (spec["view0"], spec["view1"]):
            m = vw * 1.12
            lon0, lon1 = min(lon0, vl - m / 2), max(lon1, vl + m / 2)
            lat1 = min(85.0, max(lat1, vt + 720 / 1080 * kx * m))
            lat0 = max(-85.0, min(lat0, vt - 1200 / 1080 * kx * m))
    kx = math.cos(math.radians((lat0 + lat1) / 2))          # equal-ish area look: squeeze longitude by cos(lat)
    TW = int(min(9000, spec.get("res", 4400) * max(1.0, (lon1 - lon0) / w_in)))
    TH = int(TW * (lat1 - lat0) / ((lon1 - lon0) * kx))

    def P(lon, lat):
        return ((lon - lon0) / (lon1 - lon0) * TW, (lat1 - lat) / (lat1 - lat0) * TH)

    def inbox(poly):
        xs = [p[0] for p in poly[0]]
        ys = [p[1] for p in poly[0]]
        return max(xs) >= lon0 - 2 and min(xs) <= lon1 + 2 and max(ys) >= lat0 - 2 and min(ys) <= lat1 + 2

    lw = max(2, TW // 1400)
    base = out_prefix + "_base.jpg"
    hlp = out_prefix + "_hl.png"
    key = repr((round(lon0, 3), round(lon1, 3), round(lat0, 3), round(lat1, 3), TW, TH, spec.get("lines"), spec.get("hl")))
    kp = out_prefix + "_key.txt"           # a cached picture drawn for another box would sit in the wrong place: redraw on any change
    if not (os.path.exists(base) and os.path.exists(hlp) and os.path.exists(kp) and open(kp).read() == key):
        im = Image.new("RGB", (TW, TH), OCEAN)
        d = ImageDraw.Draw(im)
        countries = [f for f in _feat("countries.geojson")]
        for f in countries:
            for poly in _polys(f["geometry"]):
                if inbox(poly):
                    d.polygon([P(*p) for p in poly[0]], fill=LAND)
        for fn in spec.get("lines", []):
            for f in _feat(fn):
                for poly in _polys(f["geometry"]):
                    if inbox(poly):
                        d.line([P(*p) for p in poly[0]] + [P(*poly[0][0])], fill=STATE, width=lw)
        for f in countries:
            for poly in _polys(f["geometry"]):
                if inbox(poly):
                    d.line([P(*p) for p in poly[0]] + [P(*poly[0][0])], fill=BORDER, width=lw + 1)
        glow = Image.new("L", (TW, TH), 0)          # a soft vignette so the frame edges fall away
        ImageDraw.Draw(glow).ellipse([-TW * 0.2, -TH * 0.2, TW * 1.2, TH * 1.2], fill=255)
        glow = glow.filter(ImageFilter.GaussianBlur(TW // 10))
        im = Image.composite(im, Image.new("RGB", (TW, TH), (4, 12, 20)), glow)
        im.save(base, quality=88)
        hl = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
        fill = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
        dh, df = ImageDraw.Draw(hl), ImageDraw.Draw(fill)
        for fn, key, val in spec.get("hl", []):
            hit = [f for f in _feat(fn) if f["properties"].get(key) == val]
            assert hit, f"geomap: no {key}={val} in {fn}"
            for f in hit:
                for poly in _polys(f["geometry"]):
                    pts = [P(*p) for p in poly[0]]
                    df.polygon(pts, fill=GOLD + (150,))
                    dh.line(pts + [pts[0]], fill=GOLD + (255,), width=lw * 3)
        for fn, key, val in spec.get("ring", []):
            hit = [f for f in _feat(fn) if f["properties"].get(key) == val]
            assert hit, f"geomap: no {key}={val} in {fn}"
            for f in hit:
                for poly in _polys(f["geometry"]):
                    pts = [P(*p) for p in poly[0]]
                    dh.line(pts + [pts[0]], fill=(255, 255, 255, 230), width=lw * 2)
        Image.alpha_composite(fill, hl).save(hlp)
        open(kp, "w").write(key)

    def cam(v):
        lon, lat, wdeg = v
        cx, cy = P(lon, lat)
        s = 1080 / (wdeg / (lon1 - lon0) * TW)
        return 540 - cx * s, spec.get("cy", 720) - cy * s, s          # the place sits above the centred captions

    cy = spec.get("cy", 720)
    x0, y0, s0 = cam(spec["view0"])
    x1, y1, s1 = cam(spec["view1"])
    labs = ""
    for j, (txt, lon, lat, px) in enumerate(spec.get("labels", [])):
        cx, cy = P(lon, lat)
        sx, sy = cx * s1 + x1, cy * s1 + y1
        labs += (f'<div class="glab" id="{pid}l{j}" style="left:{sx - 500:.0f}px;top:{sy - px * 0.6:.0f}px;font-size:{px}px">{txt}</div>')
    html = (f'      <div id="{pid}" class="clip" data-start="{st:.3f}" data-duration="{dur:.3f}" data-track-index="{track}"><div class="solid" style="background:#040c14"></div>'
            f'<div id="{pid}c" style="position:absolute;left:0;top:0;width:{TW}px;height:{TH}px;transform-origin:0 0">'
            f'<img src="{base}" style="position:absolute;left:0;top:0;width:{TW}px;height:{TH}px" />'
            f'<img id="{pid}h" src="{hlp}" style="position:absolute;left:0;top:0;width:{TW}px;height:{TH}px;opacity:0" /></div>{labs}</div>')
    move = min(dur * 0.62, 1.6)
    hit = st + move * 0.9
    tl = [f'tl.fromTo("#{pid}c", {{x:{x0:.1f}, y:{y0:.1f}, scale:{s0:.5f}}}, {{x:{x1:.1f}, y:{y1:.1f}, scale:{s1:.5f}, duration:{move:.3f}, ease:"power3.inOut"}}, {st:.3f});',
          f'tl.to("#{pid}c", {{scale:{s1 * 1.04:.5f}, x:{540 - (540 - x1) * 1.04:.1f}, y:{cy - (cy - y1) * 1.04:.1f}, duration:{max(0.1, dur - move):.3f}, ease:"none"}}, {st + move:.3f});',          # the slow push keeps the place still on screen (it drifted off the edge, Dr. Phil v2 16 s)
          f'tl.fromTo("#{pid}h", {{opacity:0}}, {{opacity:1, duration:0.22, ease:"power2.out"}}, {hit:.3f});']
    for j in range(len(spec.get("labels", []))):
        tl.append(f'tl.fromTo("#{pid}l{j}", {{opacity:0, scale:1.7}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(2.2)"}}, {hit + 0.12 + j * 0.14:.3f});')
    sfx = [(st, "swish", 0.35), (hit, "marker", 0.5)]
    return html, tl, sfx


GEO_CSS = """
      .glab { position: absolute; width: 1000px; text-align: center; font: 900 74px/1 "Montserrat", Arial, sans-serif; letter-spacing: .06em; color: #fff; text-transform: uppercase; text-shadow: 0 4px 18px rgba(0,0,0,.9), 0 0 2px #000; }
"""
