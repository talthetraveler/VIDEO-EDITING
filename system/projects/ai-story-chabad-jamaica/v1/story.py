# CHABAD OF JAMAICA - AI explainer V1 (2026-12-07). Tal: "also do one of the Chabad of Jamaica."
# Built to ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md + BUILD-BRIEF-2026-12-05.md (UPDATE 2: rolefont, SA yellow cards, GRADE, IMPACTS,
# SNAPCUTS, PACE; UPDATE 3: glitch gate). Fact ledger with a URL per line: script.md. Footage/research: C:/Users/taldo/claude-work/chabad-jamaica/
# (dl/ sources, raw/ photos as downloaded, tx/ Groq transcripts + source-cut lists, tools/, sh/ contact sheets).
# THE RABBI'S OWN VOICE: CBS News 24/7 "Rabbi helps Jamaica recover from hurricane" (June 2026, 1920x1080): his Nov 12 2025 webcam
# interview from his office in Montego Bay (r1) and his studio interview (r2). Nothing cleared; CBS credited on screen.
# Tal's own Jamaica footage (Frame.io "giving back in jamaica", Side Quester 37. JAMAICA, 24-25 Nov 2025) has NO Chabad / rabbi in any
# transcript (25 + the trip index checked) - so nothing of his is used here.
# Sensitivity: the hurricane is told through the Chabad House damage and storm weather only - no bodies, no injured people, no rubble with
# people in it; the turn (food line, doctors, kindness boxes) carries the video. No politics; the only flags are Jamaica and Israel.
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "The strongest hurricane in Jamaica's history blew the front door off this rabbi's synagogue."),
     ("h2", "The next morning, he was handing out food to his neighbors."),
     ("h3", "This is Rabbi Yaakov Raskin."),
     ("n1", "Jews have lived in Jamaica for over 400 years."),
     ("n2", "But in 1914, Montego Bay's synagogue closed."),
     ("n3", "A hundred years later, Yaakov and his wife Mushkee arrived."),
     ("n4", "They held Shabbat in hotel ballrooms, then opened a kosher restaurant by the beach."),
     ("n6", "In 2022, they opened a Chabad House, a new Torah, and Jamaica's first mikvah."),
     ("n7", "In October 2025, Hurricane Melissa hit at 185 miles an hour."),
     ("n8", "The family hid in a windowless bathroom."),
     ("n9", "Their kosher restaurant became a free food line."),
     ("n10", "Israeli doctors flew in to work beside Jamaican medical staff."),
     ("n11", "In two weeks, they reached about 14,000 people."),
     ("n12", "Now he gives children charity boxes shaped like Noah's Ark."),
     ("n13", "The storm took his front door. He's still there for anyone who walks in.")]
C = "C:/Users/taldo/claude-work/chabad-jamaica/dl/"
CBS, IG, FB = C + "cbs_raskin.mp4", C + "ig_DRnDgR0jZm0.mp4", C + "fb_721779137620330.mp4"
EU, CT = C + "dm_x9sv732.mp4", C + "dm_x9sxyte.mp4"          # euronews NoComment (Kingston, 28 Oct 2025, 25 fps); Caters (Jamaica coast, 30 fps)
# BITES (Groq whisper-large-v3 word timings tx/cbs.json + a 40 ms RMS read):
#  (both bites are 16:9 STRIPS above the middle caption: as 9:16 crops the middle caption line sat on his mouth)
#  r1 webcam, Montego Bay, 12 Nov 2025: "The" onset 28.66 (dip -50 dB at 28.62), "roofs." decays by 35.04, silence -62 dB 35.08-35.40, next
#     word "Now" 35.44 -> sound 28.58-35.38. Picture = the same webcam shot (one shot 26.0-36.0), cropped above CBS's two lower thirds.
#  r2 studio: "And" from 149.22 (silence -44 dB before), "kindness" ends 152.18, dip -42 dB 152.40-152.60, next word "so" 152.68 -> sound
#     149.12-152.55. Picture: a WIDE studio shot until the source cut at 150.35, then his close-up - the plan cuts away for the first 1.33 s.
ON = {"r1": (CBS, [(28.58, 35.38)], (28.58, 35.65), "crop=1000:562:528:70"),
      "r2": (CBS, [(149.12, 152.55)], (149.12, 152.85), "crop=1000:562:420:0")}
BITELANG = {}
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
EUV = "minterpolate=fps=30:mi_mode=mci"
CLIPS = {
    # CBS field footage (credited "CHABAD OF JAMAICA" in the CBS piece); crops above the CBS lower third (y >= 816) and right of the credit (x <= 400)
    "serve": (CBS, 9.00, 13.80, 1.0, "crop=450:800:620:0"),          # the rabbi spooning food into a box for a line of young men (one shot 8.5-14.3, dissolve after)
    "boy": (CBS, 15.20, 20.00, 1.0, "crop=450:800:830:0"),          # the rabbi in a CHABAD T-shirt with a smiling boy (one shot 14.8-20.3)
    "debris": (CBS, 21.20, 24.60, 1.0, "crop=450:800:420:0"),          # the rabbi walking into a storm-wrecked yard (one shot 20.8-25.0)
    # Chabad of Jamaica's own Instagram reel DRnDgR0jZm0 (Kosher Hot Spot / ARK Center food line with World Central Kitchen, Nov 2025), 360x640
    "ig_pack": (IG, 4.00, 13.20, 1.0),
    "ig_hand": (IG, 14.00, 20.20, 1.0),
    "ig_kids": (IG, 20.60, 23.20, 1.0),
    "ig_sign": (IG, 27.70, 33.60, 1.0),
    "ig_door": (IG, 34.30, 41.00, 1.0),
    "ig_sea": (IG, 44.95, 50.05, 1.0),
    "ig_give": (IG, 57.85, 62.35, 1.0),
    "ig_man": (IG, 69.70, 76.30, 1.0),
    # Chabad.org's reel "37 Israeli doctors hosted by Chabad of Jamaica" (Facebook 721779137620330), 1440x2560; its yellow burned captions sit at
    # y 0.57-0.66, so every crop is the top 1400 rows (y 0-0.547); the Chabad.org bug (y 0.87) is out too
    "fb_hall": (FB, 2.60, 6.80, 1.0, "crop=1440:810:0:630"),          # the doctors at dinner tables (16:9 strip, rows 630-1440)
    "fb_torah": (FB, 10.10, 14.10, 1.0, "crop=600:1066:280:0"),          # the rabbi carrying a Torah scroll through storm debris
    "fb_house": (FB, 28.20, 29.38, 1.0, "crop=1440:810:0:620"),          # the Chabad House after Melissa: the upper floor, windows and wall panels blown out (1.18 s shot; strip rows 620-1430, above the burned caption)
    "fb_selfie": (FB, 34.20, 38.50, 1.0, "crop=1440:810:0:300"),          # the rabbi and an Israeli doctor, smiling
    # storm weather (no people): euronews NoComment Kingston 28 Oct 2025 - crop under its location tag + logo (y >= 150); Caters (coast)
    "eu_palms": (EU, 30.30, 37.60, 1.0, "crop=320:570:640:150," + EUV),
    "ct_waves": (CT, 0.40, 12.40, 1.0, "crop=404:720:438:0"),
}
SEQ = [("h1", .05), ("h2", .05), ("h3", .12), ("n1", .08), ("n2", .08), ("n3", .08), ("n4", .1), ("n6", .12),
       ("n7", .06), ("n8", .2), ("r1", .2), ("n9", .06), ("n10", .06), ("n11", .1), ("n12", .2), ("r2", .25), ("n13", .05)]
TEXT = {
    "h1": "The strongest hurricane | in Jamaica&rsquo;s history | blew the front door | off this rabbi&rsquo;s | synagogue.",
    "h2": "The next morning, | he was handing out | food | to his neighbors.",
    "h3": "This is | Rabbi Yaakov Raskin.",
    "n1": "Jews have lived | in Jamaica | for over | 400 years.",
    "n2": "But in 1914, | Montego Bay&rsquo;s | synagogue | closed.",
    "n3": "A hundred years later, | Yaakov | and his wife Mushkee | arrived.",
    "n4": "They held Shabbat | in hotel ballrooms, | then opened | a kosher restaurant | by the beach.",
    "n6": "In 2022, | they opened | a Chabad House, | a new Torah, | and Jamaica&rsquo;s | first mikvah.",
    "n7": "In October 2025, | Hurricane Melissa | hit at | 185 miles | an hour.",
    "n8": "The family hid | in a windowless | bathroom.",
    "r1": "The first two weeks | was food, | water, | tarps, | zincs | to cover their roofs.",
    "n9": "Their kosher restaurant | became | a free food line.",
    "n10": "Israeli doctors | flew in | to work beside | Jamaican | medical staff.",
    "n11": "In two weeks, | they reached | about | 14,000 people.",
    "n12": "Now he gives children | charity boxes | shaped like | Noah&rsquo;s Ark.",
    "r2": "And ARK | stands for | three words: | acts of | routine kindness.",
    "n13": "The storm | took his front door. | He&rsquo;s still there | for anyone | who walks in.",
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
END_HOLD = 2.0          # the closing yellow card (the gold SA outro is appended after the render)
WHO = {"r1": "RABBI YAAKOV RASKIN &middot; MONTEGO BAY"}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a seg-relative second, a word (its onset after the last cut) or None (= the rest).
    Returns the engine's PLAN parts with negative (seconds) shares; a b_ ref given as "b_xx_0.mp4@=" starts at the cut time (lip sync)."""
    ws, t, out = _W.get(seg, []), 0.0, []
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


V, P_, PA = "V", "P", "paper.jpg"
PLAN = [
    _seg("h1", [("in", V, "eu_palms.mp4@0.3", 50, ""), ("the", V, "ct_waves.mp4@0.5", 50, ""), ("this", V, "fb_house.mp4@0.05", "strip", ""),
                ("synagogue", V, "fb_torah.mp4@0.2", 50, ""), (None, P_, "p_house.jpg", "strip", "")]),          # storm, the blown-out Chabad House, the rabbi and his Torah, the house before
    _seg("h2", [("he", V, "debris.mp4@0.2", 50, ""), ("to", V, "serve.mp4@0.3", 50, ""), (None, V, "boy.mp4@0.5", 50, "")]),
    _seg("h3", [("rabbi", V, "b_r1_0.mp4@5.6", "strip", ""), (0.88, P_, "p_govgen.jpg", 66, "hit caplow"), (1.10, P_, "p_chang.jpg", "strip70", ""),
                (1.32, P_, "p_menorah.jpg", "strip66", ""), (None, P_, "p_torah.jpg", 46, "caplow")]),          # 4 portraits on the name (FOUNDED)
    _seg("n1", [("for", P_, "p_mobay.jpg", 50, "flag:jm@Jamaica"), (None, P_, PA, 50, Y)]),
    _seg("n2", [("montego", P_, PA, 50, Y), ("synagogue", P_, "p_port.jpg", "strip", ""), (None, P_, "p_mobay2.jpg", 40, "")]),
    _seg("n3", [("yaakov", P_, "p_beach.jpg", 30, "count:cap||1914..2014"), ("mushki", P_, "p_menorah.jpg", 66, "caplow"),
                (None, P_, "p_candles.jpg", "strip", "")]),
    _seg("n4", [("in", P_, "p_seder.jpg", "strip", ""), ("then", V, "fb_hall.mp4@0.3", "strip", ""), ("kosher", P_, "p_hotspot.jpg", "strip", ""),
                ("by", V, "ig_sign.mp4@0.2", 50, ""), (None, V, "ig_sea.mp4@0.3", 50, "")]),
    _seg("n6", [("they", P_, PA, 50, Y), ("chabad", P_, "p_open.jpg", "strip", ""), ("a", P_, "p_bbq.jpg", "strip", ""),
                ("and", P_, "p_torahwalk.jpg", "strip", ""), ("first", P_, "p_tefillin.jpg", 50, "caplow"), (None, P_, "p_mikvah.jpg", 50, "")]),
    _seg("n7", [("hurricane", P_, PA, 50, Y), ("hit", P_, "p_prep.jpg", 60, ""), ("185", V, "ct_waves.mp4@4.0", 50, ""),
                (None, V, "eu_palms.mp4@3.5", 50, "count:cap||0..185|_mph")]),
    _seg("n8", [("in", V, "ct_waves.mp4@8.5", 50, ""), (None, P_, PA, 50, Y)]),
    _seg("r1", [("food", V, "b_r1_0.mp4@=", "strip", ""), ("water", V, "ig_pack.mp4@0.5", 50, ""), ("tarps", P_, "p_aid2.jpg", "strip", ""),
                ("zincs", V, "ig_hand.mp4@0.5", 50, ""), ("to", P_, "p_aid1.jpg", "strip70", ""), (None, V, "b_r1_0.mp4@=", "strip", "")]),          # his face first and last
    _seg("n9", [("became", V, "ig_door.mp4@0.3", 50, ""), ("food", V, "ig_give.mp4@0.3", 50, ""), (None, V, "ig_kids.mp4@0.2", 50, "")]),
    _seg("n10", [("flew", V, "fb_hall.mp4@2.4", "strip", "flag:il@Israeli"), ("jamaican", V, "fb_selfie.mp4@0.3", "strip", ""),
                 (None, P_, "p_social.jpg", 50, "caplow flag:jm@Jamaican")]),
    _seg("n11", [("they", P_, PA, 50, Y), ("14000", P_, "p_hug.jpg", 45, ""), (None, V, "ig_man.mp4@0.5", 50, "count:cap||0..14,000|_people")]),
    _seg("n12", [("children", V, "boy.mp4@2.6", 50, ""), ("shaped", P_, "p_arkbox.jpg", 50, ""), (None, P_, "p_school.jpg", "strip", "")]),
    _seg("r2", [("acts", P_, PA, 50, Y), (None, V, "b_r2_0.mp4@=", "strip", "")]),          # cut away over the WIDE studio shot (source cut 150.35), his close-up from "acts"
    _seg("n13", [("took", V, "ct_waves.mp4@10.5", 50, ""), ("hes", V, "fb_house.mp4@0.02", "strip", ""), ("anyone", V, "serve.mp4@2.4", 50, ""),
                 (None, V, "ig_give.mp4@2.6", 50, "")]),          # the hook's pictures come back
    ("end", [(1, P_, PA, 50, "wcard:#FACC27:Let&rsquo;s_make|kindness_go_viral.")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"r1": "CBS NEWS", "r2": "CBS NEWS"}
CO, LV = "CHABAD.ORG/NEWS", "LUBAVITCH.COM"
PC = {"paper.jpg": "", "p_open.jpg": CO, "p_school.jpg": CO, "p_torahwalk.jpg": CO, "p_candles.jpg": CO, "p_tefillin.jpg": CO,
      "p_govgen.jpg": "KING&rsquo;S HOUSE, 2024 &middot; " + CO, "p_hotspot.jpg": "CHABAD OF JAMAICA &middot; CHABAD.ORG", "p_arkbox.jpg": "CHABAD OF JAMAICA &middot; CHABAD.ORG",
      "p_mikvah.jpg": LV, "p_chang.jpg": LV, "p_seder.jpg": LV, "p_bbq.jpg": LV, "p_menorah.jpg": LV, "p_torah.jpg": LV,
      "p_hug.jpg": "RIVKIN MEDIA &middot; DIRECT RELIEF", "p_aid1.jpg": "RIVKIN MEDIA &middot; DIRECT RELIEF", "p_aid2.jpg": "CHABAD &middot; DIRECT RELIEF",
      "p_social.jpg": "CHABAD OF JAMAICA &middot; DIRECT RELIEF", "p_house.jpg": "CHABAD HOUSE, 2023 &middot; CHABAD OF JAMAICA",
      "p_prep.jpg": "CHABAD JAMAICA (FACEBOOK)",
      "p_mobay.jpg": "MONTEGO BAY &middot; GRAHAMPURSE, CC BY-SA 4.0", "p_beach.jpg": "DOCTOR&rsquo;S CAVE BEACH &middot; PUBLIC DOMAIN",
      "p_mobay2.jpg": "MONTEGO BAY &middot; DON RAMEY LOGAN, CC BY-SA 3.0", "p_port.jpg": "MONTEGO BAY &middot; HEATHER0714, CC BY 2.0"}
_CR = {"se": "CHABAD OF JAMAICA &middot; CBS NEWS", "bo": "CHABAD OF JAMAICA &middot; CBS NEWS", "de": "CHABAD OF JAMAICA &middot; CBS NEWS",
       "ig": "@CHABADOFJAMAICA", "fb": "CHABAD.ORG", "eu": "EURONEWS / NO COMMENT", "ct": "CATERS NEWS"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
# FOUNDED shape: full under the hook, a boom on the name, thin under the backstory, a riser into the storm, the bed OUT under the storm
# and under his first bite (his voice dry), back on the turn (-4 dB: +2 left the voice only 6.3 dB over the bed in n9) (the food line), cut under his ARK line, back for the payoff, dead stop on the last word.
MUSIC_CUES = [("boom", "h3@Raskin"), ("thin", "n1", "n6.end"), ("riser", "n7@Hurricane", 1.2), ("drop", "n7@Hurricane", "n9", -4),
              ("cut", "r2"), ("return", "n13", -4), ("cut", "n13.end")]
MUSIC_AUTO = False
GEO = {}
