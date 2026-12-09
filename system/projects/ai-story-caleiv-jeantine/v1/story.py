# CALEIV JEAN (Caleiv Jeantine) - AI explainer V1 (2026-12-07). Tal: "make a video about Caleiv Jean the Jew from Haiti".
# Built to ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md + BUILD-BRIEF-2026-12-05.md (UPDATE 2 + 3). NOT rendered.
# Fact ledger + every source: script.md. Research/footage: C:/Users/taldo/claude-work/caleiv-jeantine/ (tx/ Groq transcripts of both
# long interviews, dl/ytc/ the cut ranges of the Stories of Hope video, dl/ig/ his reels, raw/ Commons photos + _credits.tsv).
# SOURCES OF HIS (AND CHANA'S) OWN VOICE:
#   Stories of Hope with Tzipora Grodko (Meaningful Minute), ep. 95, 14 Jun 2026, "Why This Christian Couple Left Everything to Become
#   Jewish" - the video (YouTube TYRvHf3x6I4, Tal's link, downloaded by the main session); its audio = the Transistor MP3 to the ms.
#   Inspiration for the Nation with Yaakov Langer (Living Lchaim), 27 Dec 2025, "Calev Jean: How a Haitian Music Producer Found
#   Judaism on Twitter" - audio only (Megaphone MP3 in the public RSS feed); used for ONE bite ("he was like, Caleb") over a still.
# PICTURES: the interview porch (Stories of Hope), his own Instagram reels (@caleivjean: Shabbat song, Brag Bout G-d, It's Hanukkah
# with Kosha Dillz), his album/single covers (Apple Music artwork), the two podcast covers, Wikimedia Commons place/object photos.
# Nothing cleared; every source credited on screen. No AI images. No OpenArt.
# TONE: warm to BOTH families - his Christian father picked his Hebrew name; he calls the church people "really good people" while
# Chana wipes a tear. No theology on screen (no "Jesus" line, no "kicked out" wording; the church line is the publisher's own "it cost
# them their church").
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
# TTS spellings: "Kahlev" (he and both hosts say KAH-lev), "Khana" (Chana, guttural ch), "Khabad". Captions keep the real spellings.
L = [("h1", "He grew up playing piano in his father's gospel church."),
     ("h2", "Today, he's an Orthodox Jew. And his Hebrew name? His father picked it."),
     ("h3", "This is Kahlev Jean."),
     ("n1", "His parents came from Haiti to Queens, New York, and met through gospel music."),
     ("n2", "As a teenager, he produced hip-hop in Atlanta. Millions heard his records, he says."),
     ("n3", "Then, at a Bible study, he met Hana."),
     ("n4", "Months later, they were married. And every morning, for a year and a half, they read the Hebrew Bible together."),
     ("n5", "It cost them their church. But ask him about the people there."),
     ("n6", "So he called the Chabad rabbi in Augusta, Georgia."),
     ("n7", "For two years, they came every Shabbat, with a baby in a car seat. Then, they converted."),
     ("n8", "Today, he makes kosher Caribbean music."),
     ("n9", "So when he needed a Hebrew name, he asked the man who first sat him at that church piano."),
     ("n10", "Caleb. In Hebrew, Kahlev.")]
D = "C:/Users/taldo/claude-work/caleiv-jeantine/dl/"
YA, YB, YC, YD = D + "ytc/yt_A_258.mp4", D + "ytc/yt_B_1060.mp4", D + "ytc/yt_C_1376.mp4", D + "ytc/yt_D_1614.mp4"          # Stories of Hope video, ranges 258-274 / 1060-1082 / 1376-1392 / 1614-1628 s
YE, YG, YH, YI = D + "ytc/yt_E_2354.mp4", D + "ytc/yt_G_2280.mp4", D + "ytc/yt_H_1184.mp4", D + "ytc/yt_I_2470.mp4"          # 2354-2370 / 2280-2294 / 1184-1202 / 2470-2492 s
NAME = D + "name_src.mp4"          # IFN audio 2476.28-2479.68 s under the IFN cover photo (a slow push); built with ffmpeg, see script.md
IG = D + "ig/"
# BITES - edges from Groq whisper-large-v3 word timings + a 20-40 ms RMS read; every cut re-transcribed on its own (tx/chk/):
#  pia  (SoH 264.22-269.97) "I'm going to teach you to play the piano. And the reason why was because he always wanted me to have an
#       excuse to go to church."  264.22 = a -37/-40 dB dip after "you know,"; "church" ends 269.92, "That" starts 270.00 -> cut 269.97.
#  cha  (SoH 1066.62-1072.62, CHANA) "He's like, oh yeah, like I make music, I'm a rapper. And I was just like, oh, not my type."
#       starts in a dip inside "talking"; ends in silence (1072.48-1072.72). The source goes split-screen at 1072.08 (seg 12.08) ->
#       the PLAN cuts away to her photo before that.
#  key  (SoH 1382.92-1386.50) "The more Tanakh we learned, the less Christian we became."  silence 1382.84-1383.04 and 1386.12-1386.52.
#  good (SoH 1620.66-1623.16) "Because these are really good people and they did a lot for us."  silence before; Chana wipes a tear.
#  rab  (SoH 2284.61-2289.80) "Hey Rabbi, what time is services on Shabbat? He was like, nine thirty. I said, all right, I'll see you
#       there."  "there" ends before 2289.60 (silence to 2289.88).
#  chol (SoH 2362.62-2364.78) "And we took a bite of that cholent. We kept coming back."  silence 2362.54-2362.70 / 2364.36-2364.80;
#       the source goes split-screen at 2364.81 (seg 10.81) - the picture stops at 10.78.
#  name (IFN 2476.58-2479.22) "And he didn't even think about it. He was like, Caleb."  silence 2476.32-2476.62 and 2478.88-2479.28.
ON = {"pia": (YA, [(6.22, 11.97)], (6.22, 12.20), "crop=540:960:780:60"),
      "cha": (YB, [(6.62, 12.62)], (6.62, 12.62), "crop=540:960:420:120"),
      "key": (YC, [(6.92, 10.50)], (6.92, 10.75), "crop=540:960:800:80"),
      "good": (YD, [(6.66, 9.16)], (6.66, 9.40), "crop=560:996:205:40"),
      "rab": (YG, [(4.61, 9.80)], (4.61, 9.90), "crop=540:960:760:80"),
      "chol": (YE, [(8.62, 10.78)], (8.62, 10.78), "crop=540:960:755:60"),
      "name": (NAME, [(0.30, 2.94)], (0.30, 3.20))}
BITELANG = {}
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
CLIPS = {
    # the porch interview, Stories of Hope (two-shot crops right of the MM bug at x<150, left of the painting at x>1830)
    "y_open": (YA, 0.40, 5.60, 1.0, "crop=480:854:800:130"),          # 258.4-263.6: him talking, Chana listening
    "y_b0": (YB, 0.30, 5.80, 1.0, "crop=480:854:380:200"),            # 1060.3-1065.8: Chana talking (close on her)
    "y_ah": (YA, 0.30, 15.50, 1.0, "crop=480:854:380:200"),           # 258.3-273.5: Chana listening while he tells the piano story (cutaway inside his bite, same seconds)
    "y_b0h": (YB, 0.30, 5.80, 1.0, "crop=480:854:800:130"),           # the same seconds, close on him smiling
    "y_c0": (YC, 0.30, 6.00, 1.0, "crop=480:854:800:130"),            # 1376.3-1382: him talking (the Tanakh mornings)
    "y_h": (YH, 3.30, 8.50, 1.0, "crop=480:854:380:200"),             # 1187.3-1192.5: "four months" - both smile (layout cuts at 3.14 / 8.68)
    "y_i": (YI, 4.00, 12.00, 1.0, "crop=480:854:380:200"),            # 2474-2482: Chana talking about their first Chabad Shabbats (layout cut at 3.84)
    "y_e": (YE, 0.30, 8.20, 1.0, "crop=480:854:800:130"),             # 2354.3-2362.2: "we just kept showing up" (layout cut at 10.81)
    # his own Instagram reels (@caleivjean), cropped above their burned lyric captions
    "ig_shab": (IG + "Db-y_Z0EwyS.mp4", 3.20, 17.50, 1.0, "crop=416:740:330:500"),          # Shabbat song in a studio, headphones (title text gone at 3.0 s)
    "ig_hnk": (IG + "DgX_dA8hneU.mp4", 10.40, 14.80, 1.0, "crop=546:970:267:509"),          # "It's Hanukkah" with Kosha Dillz: him in New York
    "ig_hnk2": (IG + "DgX_dA8hneU.mp4", 40.00, 41.90, 1.0, "crop=453:805:313:674"),         # him dancing, same video
}
SEQ = [("h1", .05), ("h2", .05), ("h3", .12), ("n1", .1), ("pia", .15), ("n2", .08), ("n3", .1), ("cha", .15), ("n4", .1), ("key", .15),
       ("n5", .1), ("good", .2), ("n6", .1), ("rab", .1), ("chol", .02), ("n7", .1), ("n8", .1), ("n9", .1), ("name", .15), ("n10", .05)]
TEXT = {
    "h1": "He grew up | playing piano | in his father&rsquo;s | gospel church.",
    "h2": "Today, | he&rsquo;s an | Orthodox Jew. | And his | Hebrew name? | His father | picked it.",
    "h3": "This is | Caleiv Jean.",
    "n1": "His parents | came from Haiti | to Queens, | New York, | and met through | gospel music.",
    "pia": "I&rsquo;m going to teach you | to play the piano. | And the reason why | was because | he always wanted me | to have an excuse | to go to church.",
    "n2": "As a teenager, | he produced hip-hop | in Atlanta. | Millions | heard his records, | he says.",
    "n3": "Then, | at a Bible study, | he met Chana.",
    "cha": "And he&rsquo;s like, | oh yeah, | like I make music, | I&rsquo;m a rapper. | And I was just like, | oh, | not my type.",
    "n4": "Months later, | they were married. | And every morning, | for a year and a half, | they read | the Hebrew Bible | together.",
    "key": "The more Tanakh | we learned, | the less Christian | we became.",
    "n5": "It cost them | their church. | But ask him | about the people there.",
    "good": "Because these are | really good people | and they did | a lot for us.",
    "n6": "So he called | the Chabad rabbi | in Augusta, | Georgia.",
    "rab": "Hey Rabbi, | what time is services | on Shabbat? | He was like, | 9:30. | I said, all right, | I&rsquo;ll see you there.",
    "chol": "We took a bite | of that cholent. | We kept | coming back.",
    "n7": "For two years, | they came | every Shabbat, | with a baby | in a car seat. | Then, | they converted.",
    "n8": "Today, | he makes | kosher Caribbean | music.",
    "n9": "So when he needed | a Hebrew name, | he asked the man | who first sat him | at that | church piano.",
    "name": "And he didn&rsquo;t | even think about it. | He was like, | Caleb.",
    "n10": "Caleb. | In Hebrew, | Calev.",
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
END_HOLD = 1.0          # a 1 s hold on the hook's synagogue picture, then the gold SA outro (appended after the render)
WHO = {"pia": "CALEIV JEAN", "cha": "CHANA JEANTINE"}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a seg-relative second, a word (cut 0.04 s before its onset, the first one after the
    last cut) or None (= the rest). Before words.json exists (first engine run) a word cut falls back to an even split.
    A b_ ref given as "b_xx_0.mp4@=" starts at the cut time (lip sync)."""
    ws, t, out = _W.get(seg, []), 0.0, []
    n_ = len(shots)
    for k_, (until, k, ref, x, fl) in enumerate(shots):
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        else:
            e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(until) and w["start"] - 0.04 > t + 0.2), None)
            if e is None:
                if ws:
                    raise SystemExit(f"story: no word {until!r} after {t:.2f} in {seg}")
                e = t + 0.8          # placeholder until words.json exists
        if ref.endswith("@="):
            ref = ref[:-1] + f"{max(0.0, t):.2f}"
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


V, P_ = "V", "P"
PLAN = [
    # HOOK: him singing today -> the church piano he grew up on -> him in a synagogue, the Hebrew-name question
    _seg("h1", [("in", V, "y_open.mp4@0.3", 50, "hit"), ("gospel", P_, "p_piano.jpg", 50, ""), (None, P_, "p_piano2.jpg", 50, "")]),
    _seg("h2", [("an", P_, "paper.jpg", 50, Y + ":Today,"), ("and", P_, "p_artjer.jpg", 50, ""), ("father", P_, "paper.jpg", 50, Y + ":His_Hebrew_name?"),
                (None, V, "y_b0h.mp4@2.0", 50, "")]),
    _seg("h3", [("jean", P_, "p_ifn.jpg", 50, ""), (1.08, P_, "p_sohme.jpg", 50, "hit"), (1.30, P_, "p_artbrag.jpg", 50, ""),
                (1.52, V, "y_open.mp4@3.2", 50, ""), (None, P_, "p_artiy.jpg", 50, "")]),          # 4 portraits on the name (FOUNDED)
    # BACKSTORY
    _seg("n1", [("queens", P_, "p_jacmel.jpg", 50, "flag:ht@Haiti"), ("and", P_, "p_lic.jpg", 60, "flag:us@Queens"), (None, P_, "p_qbb.jpg", 50, "")]),
    _seg("pia", [("play", V, "b_pia_0.mp4@=", 50, ""), ("the", P_, "p_piano.jpg", 40, ""), ("he", V, "b_pia_0.mp4@=", 50, ""),
                 ("excuse", V, "y_ah.mp4@9.10", 50, ""), (None, V, "b_pia_0.mp4@=", 50, "")]),          # on camera first and last
    _seg("n2", [("hiphop", P_, "p_console.jpg", 50, ""), ("millions", P_, "p_atl.jpg", 45, ""), ("heard", P_, "paper.jpg", 50, Y + ":Millions"),
                ("he", P_, "p_console2.jpg", 50, ""), (None, P_, "p_atl2.jpg", 50, "")]),
    _seg("n3", [("he", P_, "paper.jpg", 50, Y + ":At_a_Bible_study,"), (None, P_, "p_before.jpg", 50, "")]),
    _seg("cha", [("i'm", V, "b_cha_0.mp4@=", 50, ""), ("and", P_, "p_artbrag.jpg", 50, ""), ("not", V, "b_cha_0.mp4@=", 50, ""),
                 (None, V, "y_b0h.mp4@0.5", 50, "")]),          # "I'm a rapper" on his rap video; "not my type" on his smile (cut away before seg 12.08, the source's split screen)
    _seg("n4", [("and", V, "y_h.mp4@0.3", 50, ""), ("for", P_, "paper.jpg", 50, Y + ":Every_morning,"), ("they", P_, "p_codex.jpg", 50, ""),
                (None, V, "y_b0.mp4@2.0", 50, "")]),
    _seg("key", [(None, V, "b_key_0.mp4@0", 50, "")]),          # his face does the work: one shot
    _seg("n5", [("but", P_, "p_before.jpg", 50, ""), (None, V, "y_ah.mp4@2.0", 50, "")]),
    _seg("good", [(None, V, "b_good_0.mp4@0", 50, "")]),          # Chana wipes a tear while he says it
    _seg("n6", [("the", V, "y_e.mp4@0.4", 50, ""), ("in", P_, "p_shabbat.jpg", 50, ""), ("georgia", P_, "p_aug.jpg", 50, "flag:us@Augusta"),
                (None, P_, "p_aug2.jpg", 50, "")]),
    _seg("rab", [("like", V, "b_rab_0.mp4@=", 50, ""), ("i", P_, "paper.jpg", 50, Y + ":9:30"), (None, V, "b_rab_0.mp4@=", 50, "")]),
    _seg("chol", [("we", P_, "p_chol.jpg", 50, ""), (None, V, "b_chol_0.mp4@=", 50, "")]),
    _seg("n7", [("they", P_, "paper.jpg", 50, Y + ":Two_years,"), ("with", P_, "p_shabbat.jpg", 50, ""), ("then", V, "y_i.mp4@3.4", 50, ""),
                (None, V, "y_e.mp4@4.5", 50, "")]),
    _seg("n8", [("kosher", V, "ig_hnk2.mp4@0.1", 50, ""), ("music", P_, "p_artbrag.jpg", 50, ""), (None, P_, "p_artiy.jpg", 50, "")]),
    _seg("n9", [("asked", P_, "p_codex.jpg", 50, ""), ("who", V, "y_open.mp4@1.4", 50, ""), ("church", P_, "p_piano.jpg", 50, ""),
                (None, P_, "p_piano2.jpg", 50, "")]),          # the hook's church piano comes back
    _seg("name", [(None, V, "b_name_0.mp4@0", 50, "")]),
    _seg("n10", [("in", P_, "paper.jpg", 50, Y + ":Caleb."), (None, P_, "p_artjer.jpg", 50, "")]),
    ("end", [(1, P_, "p_artjer.jpg", 50, "")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
SOH = "STORIES OF HOPE &middot; MEANINGFUL MINUTE"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"pia": SOH, "cha": SOH, "key": SOH, "good": SOH, "rab": SOH, "chol": SOH, "name": "INSPIRATION FOR THE NATION &middot; LIVING LCHAIM"}
PC = {"paper.jpg": "",
      "p_ifn.jpg": "INSPIRATION FOR THE NATION &middot; LIVING LCHAIM", "p_sohme.jpg": SOH, "p_sohchana.jpg": SOH, "p_before.jpg": SOH,
      "p_artbrag.jpg": "&ldquo;BRAG BOUT G-D&rdquo; &middot; ESTEEM RECORDS, 2025", "p_artiy.jpg": "ISLAND YID &middot; ESTEEM RECORDS, 2026", "p_artjer.jpg": "&ldquo;JERUSALEM&rdquo; &middot; CALEIV JEAN, 2025",
      "p_piano.jpg": "THOMAS KIRCHEL, CC BY-SA 4.0", "p_piano2.jpg": "PETR CHUTNY, CC BY 3.0",
      "p_jacmel.jpg": "JACMEL, HAITI &middot; WIKIM&Eacute;DIA HA&Iuml;TI, CC BY-SA 4.0", "p_haiti.jpg": "MILOT, HAITI &middot; PHELONY13, CC BY-SA 4.0",
      "p_lic.jpg": "QUEENS, NEW YORK &middot; KING OF HEARTS, CC BY-SA 3.0", "p_qbb.jpg": "QUEENSBORO BRIDGE &middot; KING OF HEARTS, CC BY-SA 4.0",
      "p_console.jpg": "DEJAN KRSMANOVIC, CC BY 2.0", "p_console2.jpg": "DEJAN KRSMANOVIC, CC BY 2.0",
      "p_atl.jpg": "ATLANTA &middot; MARC MERLIN, CC BY-SA 4.0", "p_atl2.jpg": "ATLANTA &middot; MARC MERLIN, CC BY-SA 4.0",
      "p_codex.jpg": "LENINGRAD CODEX, c. 1010 &middot; PUBLIC DOMAIN", "p_shabbat.jpg": "CRZRUSSIAN, CC BY-SA 3.0",
      "p_aug.jpg": "AUGUSTA, GEORGIA &middot; THOMSON200, CC0", "p_aug2.jpg": "AUGUSTA, GEORGIA &middot; THOMSON200, CC0",
      "p_chol.jpg": "CHOLENT &middot; NEWMILA, CC BY-SA 4.0", "p_chol2.jpg": "CHOLENT &middot; NEWMILA, CC BY-SA 4.0"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = SOH if c_.startswith("y_") else ("@CALEIVJEAN &middot; WITH @KOSHADILLZ" if c_.startswith("ig_hnk") else "@CALEIVJEAN")
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a boom on his name, thin under the backstory, the bed CUT for the key line (his voice dry), thin under the
# church/"good people" moment, back full on the Chabad turn, cut again under "he was like, Caleb", back for the last line, dead stop.
MUSIC_CUES = [("level", "h1", -2), ("boom", "h3@Jean"), ("thin", "n1", "n3.end"), ("gap", "key"), ("cut", "key"), ("return", "n5", -3),
              ("thin", "n5", "good.end"), ("return", "n6", -2), ("riser", "n9", 1.0), ("cut", "name"), ("return", "n10", -2), ("cut", "n10.end")]
MUSIC_AUTO = False          # FOUNDED: hits only on intros, dates and the end (IMPACTS)
GEO = {}
