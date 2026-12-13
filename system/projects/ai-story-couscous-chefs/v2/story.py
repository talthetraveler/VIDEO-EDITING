# THE COUSCOUS CHAMPIONS - an Israeli chef (Tze'ela Rubinstein) and a Palestinian-Italian chef (Shady Hasbun) won the Cous Cous Fest
# world championship together, San Vito Lo Capo, Sicily, September 2026. AI explainer V1, 2026-12-12.
# Tal: sent ynetglobal's Instagram post (Dg0hycnIyM_) - "Make an explainer also about this".
# Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 + 3 and BUILD-BRIEF-COMMON-2026-12-07.md; model story.py = Karachi v1.
# Fact ledger + every picture source: ../script.md. Research/footage: C:/Users/taldo/claude-work/couscous-chefs/ (dl/ video, raw/ photos,
# commons/ Wikimedia Commons, html/ pages, sh/ contact sheets).
# HOUSE RULES: warm, never political. NO Palestinian flag graphic. No Israeli flag either (the brief allows it only paired with Italy on
# the map beat; the map beat is about Italy, so only Italy's flag appears). No West Bank map. No AI pictures, no AI people.
import json as _json, os as _os
D = "C:/Users/taldo/claude-work/couscous-chefs/dl/"
FBW = D + "fb_win.mp4"          # Cous Cous Fest's own Facebook video, 26 Sep 2026, "Vince il Cous Cous Fest 2026 la squadra Cous Cous Fest United!",
#                                 1080x1920 30 fps, ONE phone take (no edits: the only hard changes, 35.97 / 36.27, are sparkler flashes)
RAI = D + "rai_tgr_hq.mp4"      # RAI TGR Sicilia "Torna il Cous Cous Fest a San Vito Lo Capo", 18 Sep 2026, 768x432 25 fps (the 1024x576 listing
#                                 delivers 768x432); TGR bug top-left x 15-60 y 15-50 -> every RAI shot is a 16:9 strip cropped at x >= 68
MI = ",minterpolate=fps=30:mi_mode=mci"          # 25 fps news source -> 30 without a repeated frame every 6th (LESSONS 2026-12-06)


def RS(x=68, y=38):          # RAI 768x432 -> a 700x394 16:9 crop clear of the TGR bug, scaled for a strip
    return f"crop=700:394:{x}:{y},scale=1280:720:flags=lanczos" + MI


FV = "scale=1080:1920:flags=lanczos,fps=30"          # the festival's vertical phone video, full frame
PREP_VF = "setsar=1"          # every clip carries its own scale (a vertical source and 16:9 strips in one story)
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"          # Social Accords yellow
CAPLOOK = "rolefont"
CAPBLUR = False
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
END_HOLD = 1.3          # the gold thesocialaccords.org end picture, then the runner adds the 1 s outro
L = [("h1", "An Israeli chef and a Palestinian-Italian chef just won a world cooking championship. Together."),
     ("h2", "It all started with tahini."),
     ("n1", "At Sicily's Cous Cous Fest, where chefs from around the world compete, Tze'ela Rubinstein was randomly assigned to help Shadi Hasboun."),
     ("n2", "He needed tahini. He asked her to make it, because he trusted her."),
     ("n3", "She grew up in Israel and has lived in Tuscany for twenty-six years. His father is Palestinian, and he grew up in the West Bank."),
     ("n4", "This September, they cooked as one team, and won."),
     ("n5", "Their dish was called \"The Taste of the Other\": watermelon instead of tomato, sumac, pine nuts, and kubbeh made with couscous."),
     ("n6", "Not everyone liked it. People in both their communities asked why, especially now."),
     ("n7", "Change can only happen when we make the effort to humanise the other."),
     ("n8", "Peace is possible between people, between one person and another."),
     ("n9", "A world championship, and a friendship that survived a war. And it all started with tahini.")]
SEQ = [("h1", .05), ("h2", .12), ("n1", .08), ("n2", .08), ("n3", .08), ("n4", .12), ("n5", .10), ("n6", .22), ("n7", .18), ("n8", .22), ("n9", .05)]
TEXT = {
    "h1": "An Israeli chef | and a Palestinian-Italian chef | just won | a world cooking | championship. | Together.",
    "h2": "It all started | with tahini.",
    "n1": "At Sicily&rsquo;s | Cous&nbsp;Cous Fest, | where chefs | from around | the world compete, | Tze&rsquo;ela Rubinstein | was randomly | assigned | to help | Shady Hasbun.",
    "n2": "He needed | tahini. | He asked her | to make it, | because | he trusted her.",
    "n3": "She grew up | in Israel | and has lived | in Tuscany | for 26 years. | His father | is Palestinian, | and he grew up | in the West Bank.",
    "n4": "This September, | they cooked | as one team, | and won.",
    "n5": "Their dish | was called | &ldquo;The Taste | of the Other&rdquo;: | watermelon | instead of tomato, | sumac, | pine nuts, | and kubbeh | made with couscous.",
    "n6": "Not everyone | liked it. | People in both | their communities | asked why, | especially now.",
    "n7": "&ldquo;Change | can only happen | when we | make the effort | to humanise | the other.&rdquo;",
    "n8": "&ldquo;Peace | is possible | between people, | between one person | and another.&rdquo;",
    "n9": "A world championship, | and a friendship | that survived | a war. | And it all started | with tahini.",
}
# Source shot cuts (mean 128x72 grey diff > 25, scratch cuts.py; inpoints.py uses the same test):
#  RAI 8.64 12.24 14.04 16.24 18.04 20.52 21.84-21.92 23.24 26.12 35.24 37.84 42.20 44.52 47.08 49.68 52.36 55.80-56.60 59.28-61.32 (flicker)
#      66.92 71.32 75.20 78.44 84.12 92.52 95.40 100.08; a slow dissolve 7.56-8.32. Every RAI range below sits inside one shot, >= 0.08 s clear.
#      Interview shots (26-35, 61-67, 84-92: TGR mics) are not used.
#  FBW one take; sparkler flashes at 35.97 / 36.27 are avoided (the two spark ranges stop before / start after them).
CLIPS = {
    # Cous Cous Fest's own vertical phone video of the 2026 final, 26 Sep 2026
    "fbw_stage": (FBW, 0.30, 6.80, 1.0, FV),          # the finalists lined up on stage, the big screen behind
    "fbw_sparkA": (FBW, 33.30, 35.85, 1.0, FV),       # the winners announced: sparklers go up
    "fbw_sparkB": (FBW, 36.40, 39.95, 1.0, FV),       # sparklers, the chefs celebrating  (2026-12-12 main: each spark shot enters on a white flash - the win reveal; their constant flicker read as a stray cut to glitchcheck)
    # RAI TGR Sicilia, 18 Sep 2026: the festival in San Vito Lo Capo (16:9 strips)
    "ra_street": (RAI, 42.30, 44.42, 1.0, RS()),      # the yellow "Cous Cous Fest" sign on the main street
    "ra_chef": (RAI, 49.78, 52.26, 1.0, RS()),        # a chef serving couscous in the competition kitchen
    "ra_plate": (RAI, 67.02, 71.22, 1.0, RS()),       # a chef plating at the competition table
    "ra_cous": (RAI, 95.50, 99.98, 1.0, RS()),        # couscous with cherry tomatoes, close
    "ra_aerial": (RAI, 100.18, 104.60, 1.0, RS()),    # San Vito Lo Capo from the hill, Monte Monaco and the bay
}
Y = "wcard:#FACC27"
GEO = {"SICILY": {"box": (5, 20, 35, 48), "view0": (12.5, 41.8, 13.0), "view1": (13.3, 37.95, 3.6), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Italy")], "labels": [("SAN VITO LO CAPO", 12.735, 38.30, 44), ("SICILY", 14.15, 37.62, 60)]},
       "TUSCANY": {"box": (5, 20, 35, 48), "view0": (12.5, 41.8, 13.0), "view1": (11.2, 43.55, 3.2), "lines": [],
                   "hl": [("countries.geojson", "NAME", "Italy")], "labels": [("LUCCA", 10.50, 43.95, 52), ("AREZZO", 11.88, 43.35, 52), ("TUSCANY", 11.15, 43.65, 40)]}}
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = seg-relative seconds, "word" (its next onset after the last cut, -0.04),
    "word+0.22" (that onset plus seconds), "@+0.22" (the previous cut plus seconds) or None (= the rest).
    No words.json yet -> equal shares (first engine run). (Karachi v1's helper, unchanged.)"""
    ws, t, out = _W.get(seg, []), 0.0, []
    for until, k, ref, x, fl in shots:
        if not ws:
            out.append((1, k, ref, x, fl))
            continue
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        else:
            wd, _, add = until.partition("+")
            if wd.startswith("@"):
                e = t + float(add)
            else:
                e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(wd) and w["start"] - 0.04 > t + 0.2), None)
                if e is None:
                    print(f"story: no word {wd!r} after {t:.2f} in {seg} - equal shares for {seg}")
                    return (seg, [(1, k_, r_, x_, f_) for _, k_, r_, x_, f_ in shots])
                e += float(add or 0)
        if ref.endswith("@="):
            ref = ref[:-1] + f"{max(0.0, t):.2f}"
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


S_ = 50          # 2026-12-13 Tal: "they weren't vertical" - full-frame 9:16, no letterbox strips
PLAN = [          # each shot plays UNTIL the onset of its word (None = the rest of the segment)
    # HOOK: her on "An Israeli chef", him on "a Palestinian-Italian chef" (one festival photo, cropped to each), the win's sparklers on
    # "just won", the trophy plate on "world cooking championship", both of them on "Together."; then tahini.
    _seg("h1", [("and", "P", "p_holddish.jpg", 27, "hit"), ("just", "P", "p_holddish.jpg", 74, "hit z1.12"), ("a", "V", "fbw_sparkA.mp4@0", 50, "flash"),
                ("together", "P", "p_plate.jpg", S_, ""), (None, "P", "p_cc4.jpg", 50, "")]),
    _seg("h2", [("tahini", "P", "p_cc2.jpg", S_, ""), (None, "P", "c_tahini.jpg", 70, "z1.1")]),
    # n1: the map on Sicily (Italy's flag), the festival street, chefs, the finalists on stage; two portraits on each name
    _seg("n1", [("fest", "P", "paper.jpg", 50, "geo:SICILY flag:it@Sicily's@790,1340"), ("chefs", "V", "ra_street.mp4@0", S_, ""), ("world", "V", "ra_chef.mp4@0.2", S_, ""),
                ("zeyla", "V", "fbw_stage.mp4@0", 50, ""), ("@+0.5", "P", "p_tz_class.jpg", 98, "hit"), ("was", "P", "p_cc13.jpg", 36, "hit"),
                ("shadi", "V", "ra_plate.mp4@0.3", S_, ""), ("@+0.7", "P", "p_sh_show.jpg", 50, "hit"), (None, "P", "p_cc7.jpg", 88, "hit")]),
    _seg("n2", [("he", "P", "c_tahini_b.jpg", 50, "z1.1"), ("because", "P", "p_cc8.jpg", S_, ""), (None, "P", "p_corr.jpg", S_, "")]),
    # n3: her (Cooking in Toscana, her own business), the map on Tuscany (Lucca, Arezzo; Italy's flag), 26 years counted over Lucca, him;
    # "and he grew up in the West Bank" on a yellow card - no map, no flag (house rule)
    _seg("n3", [("has", "P", "p_tz_toscana.jpg", 82, ""), ("for", "P", "paper.jpg", 50, "geo:TUSCANY flag:it@Tuscany@790,1340"),
                ("his", "P", "c_lucca.jpg", 50, "count:cap|for|0..26|_years"), ("and", "P", "p_sh_tv.jpg", 72, ""), (None, "P", "paper.jpg", 50, Y)]),
    _seg("n4", [("cooked", "P", "paper.jpg", 50, Y), ("and", "P", "p_cc9.jpg", S_, ""), (None, "V", "fbw_sparkB.mp4@0", 50, "flash")]),
    # n5: the real dish, its name on a card, each ingredient on its word, the real dish again on "kubbeh", couscous by hand
    _seg("n5", [("the", "P", "p_dish.jpg", 50, ""), ("watermelon", "P", "paper.jpg", 50, Y + ":&ldquo;The_Taste|of_the_Other&rdquo;"),
                ("instead", "P", "c_watermelon.jpg", 50, ""), ("sumac", "V", "ra_cous.mp4@0", S_, ""), ("pine", "P", "c_sumac.jpg", S_, ""),
                ("kuba", "P", "c_pine.jpg", 50, ""), ("couscous", "P", "p_cc5.jpg", 50, ""), (None, "P", "p_hands.jpg", S_, "")]),
    # n6: the turn on a yellow card; calm Sicilian pictures (no crowd - a crowd would read as the critics); the two of them on "especially now"
    _seg("n6", [("people", "P", "paper.jpg", 50, Y), ("asked", "P", "c_sanvito.jpg", S_, ""), ("especially", "V", "ra_aerial.mp4@0.3", S_, ""),
                (None, "P", "p_cc11.jpg", 30, "")]),
    _seg("n7", [(None, "V", "q_tzeela.mp4@0", 50, "nocap")]),          # her quote card (Hyphen, 2024)
    _seg("n8", [(None, "V", "q_shady.mp4@0", 50, "nocap")]),           # his quote card (The Ethicalist, 2024)
    # n9: the ending returns to the hook's pictures: the sparklers, both with the trophy plate, the plate, and tahini last
    _seg("n9", [("and", "V", "fbw_sparkA.mp4@1.0", 50, "flash"), ("survived", "P", "p_both.jpg", S_, ""), ("and", "P", "p_holddish.jpg", S_, ""),
                ("with", "P", "p_plate.jpg", 50, ""), (None, "P", "c_tahini.jpg", 70, "z1.25")]),
    ("end", [(1, "P", "p_end.jpg", 50, "")]),          # the gold thesocialaccords.org over the hook's stage photo; the runner adds the 1 s outro
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
_CCF = "COUS COUS FEST 2026"
PC = {"paper.jpg": "", "p_end.jpg": "",
      "p_holddish.jpg": f"{_CCF} &middot; COURTESY COUS COUS FEST / YNET",
      "p_plate.jpg": "&ldquo;THE TASTE OF THE OTHER&rdquo; &middot; COURTESY COUS COUS FEST / YNET",
      "p_dish.jpg": "&ldquo;THE TASTE OF THE OTHER&rdquo; &middot; COURTESY COUS COUS FEST / YNET",
      "p_tz_kitchen.jpg": "TZE&rsquo;ELA RUBINSTEIN &middot; COURTESY / YNET",
      "p_tz_toscana.jpg": "TZE&rsquo;ELA RUBINSTEIN, COOKING IN TOSCANA &middot; COURTESY / YNET",
      "p_tz_class.jpg": "TZE&rsquo;ELA RUBINSTEIN, LUCCA &middot; COOKINGINTOSCANA.IT",
      "p_cc13.jpg": f"{_CCF} &middot; VIA AREZZO24", "p_cc4.jpg": f"{_CCF} &middot; VIA AREZZO24", "p_cc2.jpg": f"{_CCF} &middot; VIA AREZZO24",
      "p_cc5.jpg": f"{_CCF} &middot; VIA AREZZO24", "p_cc7.jpg": f"SHADY HASBUN, {_CCF} &middot; VIA AREZZO24",
      "p_cc8.jpg": f"{_CCF} &middot; VIA AREZZO24", "p_cc9.jpg": f"{_CCF} &middot; VIA AREZZO24",
      "p_cc11.jpg": "SAN VITO LO CAPO &middot; VIA AREZZO24", "p_both.jpg": f"{_CCF} &middot; VIA AREZZO24",
      "p_sh_show.jpg": "SHADY HASBUN &middot; VIA AREZZO24", "p_corr.jpg": f"{_CCF} &middot; VIA CORRIERE DELLA SERA",
      "p_sh_portrait.jpg": "SHADY HASBUN &middot; CHEFSHADY.IT", "p_sh_tv.jpg": "SHADY HASBUN &middot; CHEFSHADY.IT",
      "p_hands.jpg": "COUSCOUS &middot; VIA LA REPUBBLICA",
      "c_watermelon.jpg": "WATERMELON &middot; HARSHA K R, CC BY-SA 2.0", "c_sumac.jpg": "SUMAC &middot; WEBAWARE, CC BY-SA 3.0",
      "c_pine.jpg": "PINE NUTS &middot; EUGENE ZELENKO, CC BY-SA 4.0", "c_tahini.jpg": "TAHINI &middot; GILABRAND, CC BY-SA 3.0",
      "c_tahini_b.jpg": "TAHINI &middot; MIANSARI66, CC0", "c_lucca.jpg": "LUCCA &middot; MYRABELLA, CC BY-SA 3.0",
      "c_sanvito.jpg": "SAN VITO LO CAPO &middot; MATEUSZ GIE&#321;CZY&#323;SKI, CC BY 3.0",
      "q_tzeela.mp4@0": "QUOTE: HYPHEN, 2024 &middot; PHOTO: COURTESY / YNET",
      "q_shady.mp4@0": "QUOTE: THE ETHICALIST, 2024 &middot; PHOTO: CHEFSHADY.IT"}
_CR = {"fbw": f"{_CCF} FINAL &middot; COUS COUS FEST / FACEBOOK", "ra_": f"{_CCF}, SAN VITO LO CAPO &middot; RAI TGR SICILIA"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:3], "")
# ---------------------------------------------------------------- sound ----------------------------------------------------------------
# Bed: "Adeus Joao" (acoustic bossa guitar, labelled no-copyright / royalty-free) from Tal's Drive library, Jazz - warm, sunny, acoustic,
# no drums to fight the voice. Shape: full under the hook, a boom on each name, a small lift on "and won" (boom + level up), a gap before
# the turn ("Not everyone liked it") and thin under it, low under the two quote cards, the full return on the callback, dead stop on "tahini".
MUSIC_CUES = [("level", "h1", -4), ("boom", "n1@Zeyla"), ("boom", "n1@Shadi"), ("level", "n2", -5), ("level", "n3", -5), ("boom", "n4@won"),
              ("level", "n4", -2), ("level", "n5", -6), ("gap", "n6", 0.4), ("thin", "n6", "n6.end"), ("level", "n6", -6), ("level", "n7", -8),
              ("level", "n8", -8), ("gap", "n9", 0.3), ("return", "n9", -4), ("cut", "n9.end")]
MUSIC_AUTO = True
