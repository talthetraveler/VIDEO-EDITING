# V2 (2026-12-15 glitch-gate rebuild): NO strips. Low-res sources re-cut at their full frame (IG 320x240, ynet 384x288) or in Africanews'
# zoomed lower panel; the strips' photos go full frame at the face (engine). Kessim close-up swapped for the Sigd view (no caption slot).
# JEWS FROM EVERYWHERE - HyperFrames AI explainer V1 (2026-12-07). Tal: "make an explainer video (HyperFrames) showing where Jews come
# from - how they're from every country: Jews in Jamaica, Jews from China ..." + "Jews from Yemen, India, Ethiopia, Mexico - add that" +
# "Indonesia Jews, and Uzbekistan, Nigeria, India, Kochi - go through that with a map of the world ... ending with a zoom out of the world".
# Built to ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md + BUILD-BRIEF-2026-12-05.md (UPDATE 2/3: rolefont, SA yellow cards, GRADE,
# IMPACTS, SNAPCUTS, PACE, glitch gate). Fact ledger with a URL per line: script.md. Footage/research: C:/Users/taldo/claude-work/jews-from-everywhere/
# (dl/ sources, raw/ photos + _credits.tsv, map/ the world-map generator + its clips, tx/ transcripts and source-cut lists, sh/ sheets).
# THE SPINE is ONE world map (map/worldtour.py, house vector look of tools/geomap.py + fx/maphop.py pins/plane/labels, imported): a plane
# flies pin to pin Mexico -> Jamaica -> Nigeria -> Ethiopia -> Yemen -> Uzbekistan -> India -> China -> Indonesia; every earlier pin, trail
# and gold country stays lit. Each flight starts in the 0.45 s pause before the country is named and lands as its name is said. The end
# clip zooms out from Indonesia to the whole world with all nine pins (one pulse).
# ONE REAL VOICE: Rabbi Yaakov Baruch, Tondano, AFP 2017, English, on camera in sync (strip above the middle caption).
# Nothing cleared: every source credited on screen. No AI pictures, no political flags (only the nine countries' own flags), no conflict.
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Jews from Nigeria."),
     ("h2", "Jews from China."),
     ("h3", "Jews from Indonesia."),
     ("n0", "Jews live in over 100 countries. Let's go."),
     ("n1", "Mexico: about 40,000 Jews, most of them in Mexico City."),
     ("n2", "Jamaica: over 400 years of Jewish life, and a synagogue with a floor of sand."),
     ("n3", "Nigeria: thousands of Igbo people practise Judaism."),
     ("n4", "Ethiopia: the Beta Israel have their own holiday, Sigd."),
     ("n5", "Yemen: about 49,000 Jews were flown out in 1949 and 1950."),
     ("n6", "Uzbekistan: the Bukharan Jews, with their own language. This photo is from 1911."),
     ("n7", "India: Kochi's synagogue, built in 1568, is still in use."),
     ("n7b", "And the Bene Israel trace their roots to a shipwreck."),
     ("n8", "China: Jews built a synagogue in Kaifeng in 1163."),
     ("n9", "And Indonesia, the country with the most Muslims on Earth, has a synagogue too."),
     ("n10", "Jews come in every colour, from every corner of the map."),
     ("n11", "Different faces. One people.")]
W_ = "C:/Users/taldo/claude-work/jews-from-everywhere/"
D = W_ + "dl/"
MAP = W_ + "map/out/"
AFP = D + "dm_x5jvbot.mp4"          # AFP "In Muslim Indonesia, tiny Jewish community lives on", 27 Apr 2017, 1280x720 25p
VOA = "C:/Users/taldo/claude-work/yaakov-baruch/dl/voa_6666124.mp4"          # VOA Indonesia "Gak Biasa: Yahudi di Indonesia", 21 Jul 2022, 1920x1080 25p (US government broadcaster)
KO = D + "dm_x7c0gas.mp4"           # The New Indian Express, Kochi, the Paradesi Synagogue's 450th year (2018), 1280x720 25p; burned subtitles bottom-left, logo top-right
SG = D + "dm_xbv8932.mp4"           # Africanews, "Thousands of Ethiopian Jews mark holy day of Sigd in Jerusalem", 9 Nov 2026, 480x848 25p; logo top-right, title card 0-7 s
YI = D + "dm_x5b6dih.mp4"           # i24NEWS "La saga des Juifs d'Orient: les Juifs du Yemen" (2017), 640x360 25p; logos along the bottom
EU = D + "dm_x2b1k4i.mp4"           # euronews "Bukhara, escale incontournable sur la Route de la soie" (2014), 1280x720 25p; lower third from ~10 s, logo top-right
YN = D + "dm_x4c5xr.mp4"            # ynet / Shavei Israel: the Jerusalem wedding of Shoshana Rebecca Li, a descendant of Kaifeng's Jews (Jan 2008), 384x288 25p
IG = D + "dm_x1n2jw.mp4"            # an Igbo Jewish congregation at prayer, Nigeria (Dailymotion upload "Juifs Nigerians - Nigeria Jews", 2007), 320x240 15p
YJ = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-yemen-last-jews/v1/src/"          # JDC Archives 1949 airlift (Aden), already cut to 1080x720 30p
TS = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-thaha-sarah/v1/src/"          # 101India "The Last Jews of Cochin: Sarah Cohen" (2017), already cut 404x720 30p
MI = "minterpolate=fps=30:mi_mode=mci"          # 25/15 fps sources -> 30 without a repeated frame every 6th (LESSONS 2026-12-06)
PREP_VF = "setsar=1"          # every clip carries its own crop + size below (the map clips are 1080x1920 already)


def C9(x, h, y=0, mi=True):          # a 9:16 window: x = left edge, h rows from y
    cw = int(round(h * 9 / 16 / 2)) * 2
    return f"crop={cw}:{h}:{x}:{y}," + (MI + "," if mi else "") + "scale=720:1280:flags=lanczos"


def S16(w, h, x, y, mi=True):          # a 16:9 strip window
    return f"crop={w}:{h}:{x}:{y}," + (MI + "," if mi else "") + "scale=1280:720:flags=lanczos"


# Africanews' vertical frame is two stacked pictures: a 16:9 panel (rows 0-268, logo x 340-375 / rows 0-40) over a zoomed panel (rows 270-848,
# logo x >= 450 / rows 280-370). SGB = a 9:16 window inside the lower panel; SGT = a 16:9 strip from the upper panel, under its logo.
SGB = "crop=324:576:40:272," + MI + ",scale=720:1280:flags=lanczos"
SGT = "crop=400:225:0:43," + MI + ",scale=1280:720:flags=lanczos"
JDC = "crop=1080:608:0:56,scale=1280:720:flags=lanczos"
# BITE r1 (AFP 2017, English; tx/afp_bite.json + tx/afp_b2.json + 20 ms RMS reads): "Indonesia," ends 14.30 (-50 dB at 14.42), "We" onset
# 14.44 -> in 14.38 (0.06 s: "-sia" still decays at -42 dB until 14.36); "...as well." decays by 22.46 (-46 dB), room tone to the AFP narrator at 23.30 -> out 22.75. One interview shot 13.01-22.93.
# Crop x 384-1280, rows 0-504: AFP's "Yaakov Baruch / Rabbi" chip (x < 290, rows 495-585) is outside it. Shown as a STRIP (face above the caption).
ON = {"r1": (AFP, [(14.38, 22.75)], (14.38, 22.88), "crop=990:720:290:0," + MI + ",scale=990:720:flags=lanczos")}          # V2: full height (was an 896x504 strip): a 9:16 window at his face leaves room for the name label; x >= 290 keeps AFP's chip out
BITELANG = {"r1": "en"}
CLIPS = {
    # THE WORLD MAP (map/worldtour.py): hopK = fly from the last pin to stop K (0.05-0.95 s), pin drops, label types, country lights gold.
    **{f"hop{k}": (MAP + f"hop{k}.mp4", 0, 2.40, 1.0) for k in range(9)},
    "worldend": (MAP + "end.mp4", 0, 5.00, 1.0),
    # Nigeria (one handheld take, 320x240 15p: strips only)
    "ig_pray": (IG, 24.00, 28.10, 1.0, MI + ",scale=960:720:flags=lanczos"),          # V2: the whole 4:3 frame (was a 320x180 strip); the engine cuts its 9:16 window at the face          # one steady stretch between the handheld jolts (cuts 23.8 / 28.2)
    "ig_pray2": (IG, 16.50, 23.70, 1.0, MI + ",scale=960:720:flags=lanczos"),          # V2: the whole 4:3 frame
    # China: the Kaifeng descendant's wedding (ynet 2008)
    "yn_bride": (YN, 10.05, 13.00, 1.0, MI + ",scale=960:720:flags=lanczos"),          # V2: the whole 4:3 frame (was a 384x216 strip)
    # Indonesia (AFP 2017 shots: 0-5.37 ext, 5.37-9.09 star rail, 9.09-13.01 through the star, 47.17-51.37 Torah, 66.97-70.1 tallit)
    "a_through": (AFP, 9.25, 12.85, 1.0, S16(1280, 720, 0, 0)),
    "a_ext": (AFP, 0.30, 5.20, 1.0, C9(520, 720)),
    "a_torah": (AFP, 47.35, 51.20, 1.0, C9(438, 720)),
    "a_tallit": (AFP, 67.15, 70.00, 1.0, C9(438, 720)),
    "v_cong": (VOA, 1107.90, 1113.70, 1.0, C9(660, 1080)),          # (the yaakov-baruch story's checked crops: inside both VOA marks)
    "v_shab": (VOA, 455.10, 461.00, 1.0, C9(660, 1080)),
    # Ethiopia (Africanews Sigd 2026, shots 9.6-12.56 crowd, 12.56-15.56 father and child, 15.56-19.04 woman praying, 22.36-25.32 kessim)
    "sg_crowd": (SG, 9.70, 12.45, 1.0, SGB),
    "sg_child": (SG, 12.65, 15.45, 1.0, "crop=324:576:126:272," + MI + ",scale=720:1280:flags=lanczos"),          # V2: a 9:16 window in the zoomed lower panel (2.5x the pixels of the old strip; captions now keep off faces by themselves)          # strip: in the 9:16 panel the middle caption fell on the father's mouth
    "sg_woman": (SG, 15.65, 18.95, 1.0, "crop=324:576:120:272," + MI + ",scale=720:1280:flags=lanczos"),          # V2: the same          # strip, the same reason
    "sg_kessim": (SG, 22.45, 25.20, 1.0, SGB),          # V2: not used (its faces leave no caption slot)
    "sg_view": (SG, 19.20, 21.80, 1.0, SGB),          # V2: Sigd on the hill above Jerusalem - flags, umbrellas, the city
    # Yemen
    "yi_gold": (YI, 20.45, 29.65, 1.0, S16(520, 292, 120, 32)),          # clear of i24's DIRECT (top left), PARISJAFFA (bottom left) and logo (bottom right)          # a Yemenite Jewish woman's gold jewellery (i24NEWS, one shot 20.32-29.8)
    "jdc_plane": (YJ + "plane.mp4", 0.0, 7.40, 1.0, JDC),
    # India: Kochi (New Indian Express 2018: rows above its subtitles, left of its logo) + 101India's Sarah Cohen
    "k_lamps": (KO, 136.35, 141.95, 1.0, C9(640, 600)),          # the Paradesi Synagogue's glass lamps (one move 136.2-142.04)
    "k_ark": (KO, 142.15, 150.05, 1.0, C9(560, 600)),           # the ark curtain and the Ten Commandments (one move 142.04-150.16)
}
GAP_C = 0.45          # the pause before each country: the plane takes off in it
SEQ = [("h1", .03), ("h2", .03), ("h3", .10), ("n0", .25), ("n1", GAP_C), ("n2", GAP_C), ("n3", GAP_C), ("n4", GAP_C), ("n5", GAP_C), ("n6", GAP_C),
       ("n7", .05), ("n7b", GAP_C), ("n8", GAP_C), ("n9", .15), ("r1", .05), ("n10", .10), ("n11", .30)]
TEXT = {
    "h1": "Jews from Nigeria.",
    "h2": "Jews from China.",
    "h3": "Jews from Indonesia.",
    "n0": "Jews live in | over 100 countries. | Let&rsquo;s go.",
    "n1": "Mexico: | about 40,000 Jews, | most of them | in Mexico City.",
    "n2": "Jamaica: | over 400 years | of Jewish life, | and a synagogue | with a floor | of sand.",
    "n3": "Nigeria: | thousands | of Igbo people | practise Judaism.",
    "n4": "Ethiopia: | the Beta Israel | have their own | holiday, | Sigd.",
    "n5": "Yemen: | about 49,000 Jews | were flown out | in 1949 | and 1950.",
    "n6": "Uzbekistan: | the Bukharan Jews, | with their own | language. | This photo | is from 1911.",
    "n7": "India: | Kochi&rsquo;s synagogue, | built in 1568, | is still | in use.",
    "n7b": "And the Bene Israel | trace their roots | to a shipwreck.",
    "n8": "China: | Jews built | a synagogue | in Kaifeng | in 1163.",
    "n9": "And Indonesia, | the country | with the most Muslims | on Earth, | has a synagogue | too.",
    "r1": "We were in | this country | far before | the country | was born. | This means | we are part | of this country | as well.",
    "n10": "Jews come | in every colour, | from every corner | of the map.",
    "n11": "Different faces. | One people.",
}
# ---------------------------------------------------------------- look (BUILD-BRIEF UPDATE 2: FOUNDED) ----------------------------------------------------------------
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"          # Social Accords yellow
CAPLOOK = "rolefont"
CAPBLUR = False
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
END_HOLD = 1.0           # V2: Tal 2026-12-15, 0.8-1.0 s (was 1.4)          # the whole world with all nine pins holds after "One people." (the gold SA outro is appended after the render)
WHO = {"r1": "RABBI YAAKOV BARUCH, TONDANO"}
Y = "wcard:#FACC27"
import json as _json, os as _os, wave as _wave
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}
_GAP = dict(SEQ)


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _sd(seg):          # spoken length of a segment (its vo file)
    with _wave.open(f"vo/{seg}.wav") as w_:
        return round(w_.getnframes() / w_.getframerate(), 2)


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a seg-relative second, a word (its next onset after the last cut) or None (= the rest).
    Returns the engine's PLAN parts with negative (seconds) shares; a b_ ref given as "b_xx_0.mp4@=" starts at the cut time (lip sync).
    Before words.json exists (the engine's first pass writes it) a word cut falls back to an equal share."""
    ws, t, out = _W.get(seg, []), 0.0, []
    if not ws:
        return (seg, [(1, k, ref.replace("@=", "@0"), x, fl) for until, k, ref, x, fl in shots])
    for until, k, ref, x, fl in shots:
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        else:
            e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(until) and w["start"] - 0.04 > t + 0.2), None)
            if e is None:
                raise SystemExit(f"story: no word {until!r} after {t:.2f} in {seg}")
        if ref.endswith("@="):
            ref = ref[:-1] + f"{max(0.0, t):.2f}"
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


def _land(prev, k, until, code, word, extra=""):          # the first shot of the next segment: the same flight, on from where it was, lands on the name
    return (until, "V", f"hop{k}.mp4@{_GAP[prev]:.2f}", 50, f"nocap hit flag:{code}@{word}@540,1300 {extra}".strip())


def _s(seg, shots, k=None):          # _seg with an optional take-off for stop k at the end (the numeric cut = the end of the words)
    if k is None:
        return _seg(seg, shots)
    last = list(shots[-1]); last[0] = _sd(seg) if _W.get(seg) else last[0]
    return _seg(seg, shots[:-1] + [tuple(last), (None, "V", f"hop{k}.mp4@0", 50, "nocap")])


def _stay(seg, a, b):          # a counter that rides on from word a to word b (it hides the captions while it is up)
    ws = _W.get(seg, [])
    ta = next((w["start"] for w in ws if _nw(w["word"]) == a), None); tb = next((w["start"] for w in ws if _nw(w["word"]) == b), None)
    return 1.0 if ta is None or tb is None else round(tb - ta, 2)


def _lets():          # where hop0 starts inside n0 (the cut on "go"), to continue it in n1 from the right frame
    ws = _W.get("n0", [])
    on = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == "go"), None)
    return 0.80 if on is None else round(_sd("n0") + _GAP["n0"] - on, 2)


PLAN = [
    # HOOK: three surprising faces in 4 s, each with its flag; strips sit above the middle caption (flags go under it on strips).
    _seg("h1", [(None, "V", "ig_pray.mp4@0", "strip", "flag:ng@Nigeria@540,1650 hit")]),
    _seg("h2", [(None, "V", "yn_bride.mp4@0.3", "strip", "flag:cn@China@540,1650 hit")]),
    _seg("h3", [(0.95, "V", "a_ext.mp4@0.4", 50, "flag:id@Indonesia hit"), (None, "V", "a_through.mp4@0.4", "strip", "")]),          # the synagogue, then the rabbi through its star (a 9:16 crop put the middle caption on his mouth)
    # more than 100 countries: faces under the counter, then the map pulls back and dives to the first pin on "Let's go."
    _seg("n0", [("over", "V", "sg_woman.mp4@0.3", 50, ""), ("countries", "V", "yi_gold.mp4@1.0", "strip", f"count:cap|over|0..100|_countries|{_stay('n0', 'over', 'lets')}"),
                ("go", "P", "p_loc_04442v.jpg", 50, ""),
                (None, "V", "hop0.mp4@0", 50, "nocap")]),
    _s("n1", [("about", "V", f"hop0.mp4@{_lets():.2f}", 50, "nocap hit flag:mx@Mexico@540,1300"), ("most", "P", "p_mx_hist.jpg", 50, "count:cap|about|0..40,000|_Jews"),
              ("in", "P", "p_mx_ms1.jpg", 50, ""), ("city", "P", "p_mx_maguen.jpg", 50, ""), (None, "P", "p_mx_t02.jpg", 50, "")], k=1),
    _s("n2", [_land("n1", 1, "over", "jm", "Jamaica"), ("of", "P", "p_jm_ap2.jpg", 50, "count:cap|over|0..400|_years"),
              ("and", "P", "p_jm_crowd.jpg", 50, ""), ("sand", "P", "p_jm_ap_sand.jpg", 50, ""),
              (None, "P", "p_jm_ap_sand.jpg", 50, "z1.6")], k=2),          # the punch onto the sand floor on "sand"
    _s("n3", [_land("n2", 2, "of", "ng", "Nigeria"), ("practice", "V", "ig_pray2.mp4@0.3", "strip", ""),
              ("judaism", "P", "p_ng_rabbis.jpg", "strip", ""), (None, "V", "ig_pray2.mp4@4.5", "strip", "")], k=3),
    _s("n4", [_land("n3", 3, "beta", "et", "Ethiopia"), ("have", "P", "p_et_wolleka1.jpg", 50, ""),
              ("holiday", "V", "sg_view.mp4@0.2", 50, ""), ("sigged", "V", "sg_child.mp4@0.3", 50, ""), (None, "V", "sg_crowd.mp4@0.3", 50, "")], k=4),
    _s("n5", [_land("n4", 4, "about", "ye", "Yemen"), ("jews", "V", "jdc_plane.mp4@5.0", "strip", "count:cap|about|0..49,000|_Jews|1.38"),          # the counter rides on to "were"
              ("in", "P", "p_ye_aden.jpg", 50, ""), (None, "P", "paper.jpg", 50, Y)], k=5),
    _s("n6", [_land("n5", 5, "jews", "uz", "Uzbekistan"), ("language", "P", "p_uz_1899.jpg", "strip", ""),
              ("this", "P", "p_loc_02295v.jpg", 50, ""), ("from", "P", "p_loc_04442v.jpg", 50, ""),
              (None, "P", "p_loc_04442v.jpg", 45, "z1.5")], k=6),          # "This photo is from 1911": THE photo, then a push onto the faces
    _s("n7", [_land("n6", 6, "synagogue", "in", "India"), ("in", "P", "p_in_par01.jpg", 50, ""), ("is", "P", "paper.jpg", 50, Y),
              (None, "V", "k_ark.mp4@0.5", 50, "")]),          # V2: the 0.46 s k_lamps whip-pan dropped (audit 42.57); the ark holds "is still in use"
    _s("n7b", [("traced", "P", "p_in_bene_fam.jpg", "strip", ""), (None, "P", "p_in_bene_teach.jpg", 50, "")], k=7),
    _s("n8", [_land("n7b", 7, "a", "cn", "China"), (2.34, "P", "p_cn_interior.jpg", 50, ""),
              (None, "P", "paper.jpg", 50, Y)], k=8),          # V2: the 1722 drawing holds "a synagogue in Kaifeng" (was 0.46 s + the 286 px Kaifeng photo, audit 48.90)
    _s("n9", [_land("n8", 8, "with", "id", "Indonesia"), ("has", "P", "p_istiq.jpg", 50, ""),
              ("too", "V", "v_shab.mp4@0.5", 50, ""), (None, "V", "a_ext.mp4@0.3", 50, "")]),
    # his own voice, on camera first and last (lip sync), the congregation between
    _seg("r1", [(2.40, "V", "b_r1_0.mp4@=", "strip", ""), (3.40, "V", "v_cong.mp4@0.5", 50, ""), (4.50, "V", "a_tallit.mp4@0.3", 50, ""),
                (5.60, "V", "a_torah.mp4@0.3", 50, ""), (None, "V", "b_r1_0.mp4@=", "strip", "")]),
    # the zoom out: from Tondano to the whole world, every pin lit; then the faces again (the hook's three among them)
    _seg("n10", [(None, "V", "worldend.mp4@0", 50, "")]),
    _seg("n11", [(0.35, "V", "sg_woman.mp4@1.5", 50, ""), (0.70, "V", "ig_pray.mp4@0.2", "strip", ""),
                 (1.05, "P", "p_cn_zhao.jpg", "strip", ""), (1.40, "P", "p_jm_crowd.jpg", 50, ""), (1.80, "V", "yn_bride.mp4@1.5", "strip", ""),
                 (None, "V", "a_through.mp4@1.5", "strip", "")]),
    ("end", [(1, "V", "worldend.mp4@3.40", 50, "")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"r1": "AFP, 2017"}
AP_ = "AP PHOTO / DAVID McFADDEN, 2015"
PC = {"paper.jpg": "",
      "p_mx_hist.jpg": "SINAGOGA HIST&Oacute;RICA, MEXICO CITY &middot; MEXCH, CC BY-SA 3.0",
      "p_mx_ms1.jpg": "MONTE SINA&Iacute; SYNAGOGUE, MEXICO CITY &middot; J. C. FONSECA MATA, CC BY-SA 4.0",
      "p_mx_maguen.jpg": "MAGUEN DAVID SYNAGOGUE, MEXICO CITY &middot; NOAHEDITS, CC BY-SA 4.0",
      "p_mx_t02.jpg": "JUSTO SIERRA SYNAGOGUES, MEXICO CITY &middot; CORREOGSK, CC BY-SA 3.0",
      "p_jm_ap2.jpg": "SHAARE SHALOM, KINGSTON &middot; " + AP_,
      "p_jm_ap3.jpg": "KINGSTON &middot; " + AP_,
      "p_jm_ap_sand.jpg": "SHAARE SHALOM, KINGSTON &middot; " + AP_,
      "p_jm_crowd.jpg": "MONTEGO BAY &middot; CHABAD.ORG/NEWS",
      "p_ng_rabbis.jpg": "IGBO JEWISH LEADERS &middot; SAVERX, CC BY-SA 3.0",
      "p_et_wolleka1.jpg": "WOLLEKA, ETHIOPIA &middot; ADAM JONES, CC BY-SA 2.0",
      "p_uz_1899.jpg": "BUKHARAN JEWS, BEFORE 1899 &middot; PUBLIC DOMAIN",
      "p_loc_02295v.jpg": "SAMARKAND &middot; PROKUDIN-GORSKII, LIBRARY OF CONGRESS",
      "p_loc_04442v.jpg": "SAMARKAND, c.1911 &middot; PROKUDIN-GORSKII, LIBRARY OF CONGRESS",
      "p_in_par01.jpg": "PARADESI SYNAGOGUE, KOCHI &middot; OLEG YUNAKOV, CC BY-SA 4.0",
      "p_in_bene_fam.jpg": "A BENE ISRAEL FAMILY &middot; WIKIMEDIA, CC BY-SA 4.0",
      "p_in_bene_teach.jpg": "BENE ISRAEL TEACHERS, BOMBAY, 1856 &middot; SMU LIBRARIES",
      "p_cn_interior.jpg": "KAIFENG SYNAGOGUE, DRAWN 1722 &middot; JEAN DOMENGE, PUBLIC DOMAIN",
      "p_cn_kaifung.jpg": "JEWS OF KAIFENG &middot; PUBLIC DOMAIN",
      "p_ye_aden.jpg": "YEMENITE JEWS AT ADEN AIRPORT &middot; ZOLTAN KLUGER, PUBLIC DOMAIN",
      "p_cn_zhao.jpg": "A MEMBER OF KAIFENG&rsquo;S JEWISH ZHAO CLAN &middot; ASTEINER, CC BY 2.5",
      "p_istiq.jpg": "ISTIQLAL MOSQUE, JAKARTA &middot; AISHA TANDUK, CC BY-SA 4.0"}
_CR = {"a_": "AFP, 2017", "v_": "VOA INDONESIA, 2022", "sg": "AFRICANEWS, 2026", "yi": "i24NEWS", "jd": "JDC ARCHIVES, 1949",
       "eu": "BUKHARA &middot; EURONEWS", "k_": "PARADESI SYNAGOGUE &middot; THE NEW INDIAN EXPRESS", "yn": "KAIFENG DESCENDANT&rsquo;S WEDDING &middot; YNET, 2008",
       "ig": "NIGERIA &middot; DAILYMOTION / 613 CAMP", "ho": "", "wo": ""}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a riser into "Let's go" and a boom as the plane leaves, a sub under each counter (MUSIC_AUTO), thin under India's
# history, the bed down under the rabbi's own words, a gap + full return + boom on the zoom-out, stop dead on the last word.
MUSIC_CUES = [("level", "h1", 0), ("riser", "n0@go", 1.2), ("boom", "n0@go"), ("level", "n1", -2), ("thin", "n7", "n7b.end"),
              ("level", "n8", -2), ("level", "r1", -10), ("gap", "n10", 0.3), ("return", "n10", -3), ("boom", "n10"),
              ("level", "n11.end", -5), ("level", "n11.end+0.25", -9), ("level", "n11.end+0.5", -13), ("level", "n11.end+0.75", -19)]          # V2: eased out, no dead stop
MUSIC_AUTO = True
GEO = {}
