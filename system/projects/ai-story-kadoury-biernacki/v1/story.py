# MICHAEL KADOURY & KAJETAN (KAY) BIERNACKI - "From antisemite to ally" - AI story V1 (2026-12-07). Built, NOT rendered.
# Brief: ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md -> BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 (rolefont, SA yellow cards, GRADE,
# IMPACTS, SNAPCUTS, PACE) and UPDATE 3 (glitch gate). Fact ledger + every source URL: script.md.
# Research + footage: C:/Users/taldo/claude-work/kadoury-biernacki/ (research/ the article, photos/ its 3 photos, commons/ Wikimedia
# photos + _credits.tsv, stock/ Mixkit clips, cv/ Commons videos, tools/ helper scripts, sheets/ contact sheets).
# ONE SOURCE: The Jewish Independent, Elana Benjamin, "From antisemite to ally: the power of friendship", 4 Nov 2026. A web search for
# any other interview, talk, podcast or social page of either man found nothing (both are private people) - so there is NO clip of
# their own voices; the narrator carries every line and their own words come as attributed quotes ("he says", "in his words").
# PICTURES: the article's 3 photos of the two men (the pair at Kadoury's home, Kay helping put up the sukkah, Kay and his son), real
# Krynki / Bialystok / Sydney places (Wikimedia Commons, CC BY / BY-SA, credited), and ILLUSTRATIVE STOCK (Mixkit free licence,
# labelled) for gym / dinner / candles / wedding / father - never presented as the men themselves.
# TONE (Tal): the friendship that changed a man. Kay's views are told as HIS upbringing, in his words, attributed; nothing about Poles
# as a people, no politics, no Israel (the article's Oct 7 / Gaza line is left out on purpose), nothing negative at the end (his
# illness and the distance from his son are left out on purpose).
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "In his hometown, two in three people were once Jewish."),
     ("h2", "He was thirty-one before he met one."),
     ("n1", "This is Kay Byernatski. And this is Michael Kadoury, the first Jew he ever met."),          # "Byernatski" = how George should say Biernacki (byer-NAHTS-kee); the caption keeps the real spelling
     ("n2", "He was born in Krynki, Poland. Almost all its Jews were killed in the Holocaust."),
     ("n3", "His dad left when he was one. At sixteen, he joined football hooligans in Bialystok."),
     ("n4", "The older men were like fathers. He says he believed what they said about Jews."),
     ("n5", "He became a father himself, stopped fighting, and in 2014 moved to Sydney."),
     ("n6", "In 2022, Michael needed a training partner. He picked, in his words, the baddest-looking dude at the gym."),
     ("n7", "The deal: Michael would help with visas, Kay would help with the gym."),
     ("n8", "For two years, they trained almost every day. And they talked."),
     ("n9", "Kay thought all Jews wore black hats."),
     ("n10", "Then Michael invited him home for Shabbat dinner."),
     ("n11", "They treated me like part of their family, Kay says."),
     ("n12", "Michael was at Kay's wedding. And every year, Kay helps put up Michael's sukkah."),
     ("n13", "How could I change my perspective, he asks, if I didn't know any Jewish people?"),
     ("n14", "It took knowing one.")]
# ---------------------------------------------------------------- footage ----------------------------------------------------------------
K = "C:/Users/taldo/claude-work/kadoury-biernacki/"
ST, CV = K + "stock/", K + "cv/"
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
# 24/25 fps sources are NOT padded to 30 (a repeated frame every 5th/6th = judder, LESSONS 2026-12-06): each source frame is shown
# once at 30 fps (setpts via prep's 4th field: 23.976 -> 0.7992, 24 -> 0.8, 25 -> 0.8333 = a little faster); the 50 fps gym clip
# plays every frame at 30 = slow motion (1.6667). 29.97/30 fps sources play as they are.
F24, F2397, F25, F50 = 0.8, 0.7992, 0.8333, 1.6667
C9 = lambda x, w=1920, h=1080: f"crop={int(h * 9 / 16) // 2 * 2}:{h}:{x}:0"          # a 9:16 window from x
CLIPS = {
    # gym (ILLUSTRATIVE STOCK - Mixkit)
    "g_ropes": (ST + "mk_52079.mp4", 0.20, 6.40, F2397),                      # vertical 1080x1920: battle ropes
    "g_bar": (ST + "mk_52091.mp4", 0.30, 10.60, F2397, C9(656)),               # overhead barbell press
    "g_plate": (ST + "mk_52089.mp4", 0.30, 12.40, F2397, C9(368)),             # one-arm barbell
    "g_kettle": (ST + "mk_52097.mp4", 0.30, 10.40, F2397, C9(464)),            # kettlebell, close
    "g_lunge": (ST + "mk_52317.mp4", 0.30, 10.00, F2397, C9(1040)),            # the wide gym, a man on the ropes
    "g_pair": (ST + "mk_47760.mp4", 0.30, 8.30, F50),                          # TWO men side by side on battle ropes - 16:9 strip (50 fps -> slow motion)
    # Shabbat / family / wedding / father (ILLUSTRATIVE STOCK - Mixkit)
    "candles": (ST + "mk_29425.mp4", 0.30, 10.00, 1.0, C9(310, 1280, 720)),    # candles
    "candles2": (ST + "mk_34203.mp4", 2.00, 14.00, F25, C9(374, 1280, 720)),   # three candles in the dark
    "dinner": (ST + "mk_23046.mp4", 0.30, 14.00, F25, C9(502, 1280, 720)),     # a family round a dinner table, candles
    "dinner2": (ST + "mk_24240.mp4", 0.30, 12.00, F25, C9(566, 1280, 720)),    # a man serving at a family table
    "bread": (ST + "mk_43903.mp4", 0.30, 12.00, F2397, C9(848)),               # a braided loaf cut (challah-like)
    "ring": (ST + "mk_5206.mp4", 0.30, 12.00, F24, C9(176)),                   # a hand with a wedding ring on a suit shoulder
    "rings": (ST + "mk_5218.mp4", 0.30, 11.50, F2397, C9(752)),                # two wedding rings
    "father": (ST + "mk_7678.mp4", 3.00, 16.00, F25, C9(463, 1280, 720)),      # silhouette: a father lifts his child at sunset
    "father2": (ST + "mk_7681.mp4", 2.00, 14.00, F25, C9(374, 1280, 720)),     # silhouette: a father holds his child
    "fans": (ST + "mk_9585.mp4", 0.50, 14.00, 1.0, C9(438, 1280, 720)),        # a football crowd behind the goal net
    "visa": (ST + "mk_27691.mp4", 0.30, 12.00, F24, C9(630, 1280, 720)),       # a passport on a plane window seat
    # Sydney
    "syd_cbd": (ST + "mk_11001.mp4", 0.20, 11.80, F25, C9(758, 1280, 720)),    # Sydney CBD towers time-lapse (Mixkit)
    "syd_air": (CV + "syd_aerial.mp4", 9.00, 35.00, F2397),                    # Circular Quay, Harbour Bridge, Opera House (Commons, CC BY 3.0) - 16:9 strip
    "syd_land": (CV + "syd_landing.mp4", 0.20, 11.20, 1.0, C9(1150)),          # landing in Sydney, wing top right (Commons, CC BY-SA 4.0)
    # the real article, as proof
    "clip_tji": (K + "gen/clip_tji.mp4", 0, 2.60, 1.0),                        # fx/clipping.py: TJI's real headline, untouched words, SA-yellow highlighter
}
# ---------------------------------------------------------------- timing / words ----------------------------------------------------------------
SEQ = [("h1", .05), ("h2", .15), ("n1", .10), ("n2", .10), ("n3", .05), ("n4", .30), ("n5", .10), ("n6", .10), ("n7", .05),
       ("n8", .10), ("n9", .05), ("n10", .05), ("n11", .15), ("n12", .10), ("n13", .25), ("n14", .05)]
TEXT = {
    "h1": "In his hometown, | two in three people | were once Jewish.",
    "h2": "He was 31 | before he met one.",
    "n1": "This is | Kay Biernacki. | And this is | Michael Kadoury, | the first Jew | he ever met.",
    "n2": "He was born | in Krynki, Poland. | Almost all its Jews | were killed | in the Holocaust.",
    "n3": "His dad left | when he was one. | At 16, | he joined | football hooligans | in Bialystok.",
    "n4": "The older men | were like fathers. | He says | he believed | what they said | about Jews.",
    "n5": "He became | a father himself, | stopped fighting, | and in 2014 | moved to Sydney.",
    "n6": "In 2022, | Michael needed | a training partner. | He picked, | in his words, | the baddest-looking dude | at the gym.",
    "n7": "The deal: | Michael would help | with visas, | Kay would help | with the gym.",
    "n8": "For two years, | they trained | almost every day. | And they talked.",
    "n9": "Kay thought | all Jews | wore black hats.",
    "n10": "Then Michael | invited him home | for Shabbat dinner.",
    "n11": "&ldquo;They treated me | like part | of their family,&rdquo; | Kay says.",
    "n12": "Michael was | at Kay&rsquo;s wedding. | And every year, | Kay helps put up | Michael&rsquo;s sukkah.",
    "n13": "&ldquo;How could I change | my perspective,&rdquo; | he asks, | &ldquo;if I didn&rsquo;t know | any Jewish people?&rdquo;",
    "n14": "It took | knowing one.",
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
END_HOLD = 1.4
GEO = {}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a word (its onset after the last cut ends the shot), "+0.22" (seconds after the
    last cut), a seg-relative second, or None (= the rest). Before words.json exists (first engine run) every shot gets an equal share."""
    ws, t, out = _W.get(seg, []), 0.0, []
    if not ws:
        return (seg, [(1, k, ref, x, fl) for until, k, ref, x, fl in shots])
    for until, k, ref, x, fl in shots:
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        elif until.startswith("+"):
            e = t + float(until[1:])
        else:
            e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(until) and w["start"] - 0.04 > t + 0.2), None)
            if e is None:
                raise SystemExit(f"story: no word {until!r} after {t:.2f} in {seg}")
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


# PLAN shots: (until, kind, ref, x, flags). x = the photo/clip horizontal focus in % (pair photo: Kay's face ~90, Michael's ~30).
PLAN = [
    _seg("h1", [("two", "P", "p_pair.jpg", 90, "z1.25"), ("were", "P", "kc_1.jpg", 50, ""), ("jewish", "P", "kr_slon1.jpg", 45, ""),
                (None, "P", "kc_k10.jpg", 50, "")]),
    _seg("h2", [("before", "P", "paper.jpg", 50, Y), (None, "P", "p_pair.jpg", "strip", "")]),
    _seg("n1", [("kay", "P", "p_sukkah.jpg", 45, ""), ("+0.22", "P", "p_son.jpg", "strip", "hit"), ("+0.22", "P", "p_pair.jpg", 90, ""),
                ("and", "P", "p_sukkah.jpg", 47, "z1.4"), ("michael", "P", "p_pair.jpg", "strip", ""), ("the", "P", "p_pair.jpg", 28, "hit"),
                (None, "V", "clip_tji.mp4@0", 50, "nocap")]),
    _seg("n2", [("in", "P", "kr_from.jpg", 50, ""), ("almost", "P", "kr_uk1.jpg", 50, "flag:pl@Poland"), ("were", "P", "kr_slon3.jpg", 50, ""),
                ("in", "P", "kc_k9.jpg", 50, ""), (None, "P", "kr_gsyn2.jpg", 50, "")]),
    _seg("n3", [("at", "P", "paper.jpg", 50, Y), ("football", "V", "fans.mp4@0.3", 50, ""), ("in", "P", "bi_stad2.jpg", 45, ""),
                (None, "P", "bi_sq.jpg", 60, "")]),
    _seg("n4", [("were", "P", "bi_stad.jpg", 55, ""), ("he", "V", "fans.mp4@9.0", 50, ""), ("what", "P", "paper.jpg", 50, Y),
                (None, "P", "kc_5.jpg", 50, "")]),
    _seg("n5", [("a", "V", "father.mp4@1.0", 50, ""), ("stopped", "P", "p_son.jpg", "strip", ""), ("and", "V", "father2.mp4@0.5", 50, ""),
                ("moved", "P", "paper.jpg", 50, Y), ("sydney", "V", "syd_land.mp4@1.0", 50, ""), (None, "V", "syd_air.mp4@0.5", "strip", "flag:au@Sydney")]),
    _seg("n6", [("michael", "P", "paper.jpg", 50, Y), ("a", "P", "p_pair.jpg", 28, "hit"), ("he", "V", "g_lunge.mp4@0.5", 50, ""),
                ("in", "V", "g_ropes.mp4@0.3", 50, ""), ("the", "V", "g_plate.mp4@0.5", 50, ""), ("at", "P", "p_pair.jpg", 92, "z1.5 hit"),
                (None, "V", "g_lunge.mp4@5.0", 50, "")]),
    _seg("n7", [("michael", "P", "paper.jpg", 50, Y), ("with", "P", "p_pair.jpg", 30, "z1.2"), ("kay", "V", "visa.mp4@0.5", 50, ""),
                ("with", "V", "g_bar.mp4@0.5", 50, ""), (None, "V", "g_ropes.mp4@2.5", 50, "")]),
    _seg("n8", [("almost", "V", "g_pair.mp4@0.3", "strip", ""), ("and", "V", "g_bar.mp4@4.5", 50, ""), (None, "P", "p_pair.jpg", "strip", "")]),
    _seg("n9", [(None, "P", "paper.jpg", 50, Y)]),
    _seg("n10", [("invited", "V", "candles.mp4@0.3", 50, ""), ("for", "V", "dinner.mp4@0.5", 50, ""), (None, "V", "bread.mp4@1.0", 50, "")]),
    _seg("n11", [("like", "V", "dinner2.mp4@0.5", 50, ""), ("of", "V", "candles2.mp4@0.5", 50, ""), ("kay", "P", "p_pair.jpg", "strip", ""),
                 (None, "P", "p_son.jpg", "strip", "z1.2")]),
    _seg("n12", [("at", "V", "ring.mp4@0.5", 50, ""), ("and", "V", "rings.mp4@0.5", 50, ""), ("michaels", "P", "p_sukkah.jpg", "strip", ""),
                 (None, "P", "p_sukkah.jpg", 45, "z1.3")]),
    _seg("n13", [("my", "P", "p_pair.jpg", 90, "z1.3"), ("he", "P", "kr_old9.jpg", 50, ""), ("if", "P", "p_son.jpg", "strip", ""),
                 ("any", "P", "kc_12.jpg", 40, ""), (None, "P", "kr_slon1.jpg", 45, "")]),          # the hook's pictures come back
    _seg("n14", [(None, "P", "p_pair.jpg", "strip", "")]),
    ("end", [(1, "P", "p_pair.jpg", "strip", "")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
TJI = "THE JEWISH INDEPENDENT"
STOCK = "ILLUSTRATIVE STOCK"
PC = {"paper.jpg": "", "p_pair.jpg": TJI, "p_son.jpg": TJI + " &middot; KAY &amp; HIS SON, 2024", "p_sukkah.jpg": TJI,
      "kc_1.jpg": "KRYNKI &middot; MOS810, CC BY-SA 4.0", "kc_10.jpg": "KRYNKI &middot; MOS810, CC BY-SA 4.0", "kc_12.jpg": "KRYNKI JEWISH CEMETERY &middot; MOS810, CC BY-SA 4.0",
      "kc_2020.jpg": "KRYNKI JEWISH CEMETERY &middot; TOMASZ PRZECHLEWSKI, CC BY 2.0", "kc_5.jpg": "KRYNKI JEWISH CEMETERY &middot; MOS810, CC BY-SA 4.0",
      "kc_k9.jpg": "KRYNKI JEWISH CEMETERY &middot; ZALA, CC BY-SA 4.0", "kc_k10.jpg": "KRYNKI JEWISH CEMETERY &middot; ZALA, CC BY-SA 4.0",
      "kr_slon1.jpg": "SLONIM SYNAGOGUE, KRYNKI &middot; MOS810, CC BY-SA 4.0", "kr_slon3.jpg": "SLONIM SYNAGOGUE, KRYNKI &middot; MOS810, CC BY-SA 4.0",
      "kr_gsyn2.jpg": "GREAT SYNAGOGUE RUINS, KRYNKI &middot; K. KUNDZICZ, CC BY-SA 3.0", "kr_gsyn3.jpg": "GREAT SYNAGOGUE RUINS, KRYNKI &middot; K. KUNDZICZ, CC BY-SA 3.0", "kr_from.jpg": "KRYNKI &middot; ADRIAN GRYCUK, CC BY-SA 3.0 PL",
      "kr_uk1.jpg": "KRYNKI &middot; ZALA, CC BY-SA 4.0", "kr_old9.jpg": "KRYNKI &middot; MOS810, CC BY-SA 4.0", "kr_pano.jpg": "KRYNKI &middot; HR13, CC BY-SA 3.0",
      "bi_stad.jpg": "BIALYSTOK STADIUM &middot; HENRYK BORAWSKI, CC BY-SA 4.0", "bi_stad2.jpg": "BIALYSTOK STADIUM &middot; HENRYK BORAWSKI, CC BY-SA 3.0",
      "bi_sq.jpg": "BIALYSTOK &middot; SCOTCH MIST, CC BY-SA 4.0"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = STOCK
PC["syd_air.mp4@0"] = "SYDNEY &middot; JOHNNY XMAS, CC BY 3.0"
PC["syd_land.mp4@0"] = "SYDNEY &middot; WITTYLAMA, CC BY-SA 4.0"
PC["syd_cbd.mp4@0"] = STOCK
PC["clip_tji.mp4@0"] = ""
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a boom on Kay's name, thin under the backstory (Krynki, the crew), near drop-out under "what they said about
# Jews" (the obstacle), a gap and the full return on the turn (2022, the gym), level under the dinner/quotes, stop dead on the last word.
MUSIC_CUES = [("boom", "n1@Kay"), ("thin", "n2", "n3.end"), ("drop", "n4", "n4.end"), ("return", "n5", -5), ("gap", "n6", 0.3), ("return", "n6", 0),
              ("boom", "n6@Michael"), ("level", "n10", -3), ("level", "n13", -6), ("cut", "n14.end")]
MUSIC_AUTO = True
