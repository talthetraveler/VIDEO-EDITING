# THE KARACHI JEWISH CEMETERY - a Muslim caretaker, Chand, whose family has kept Karachi's Jewish (Bene Israel) cemetery for five generations.
# "The Story You Never Knew", AI explainer V1, 2026-12-07. Tal: "make a video about the cemetery in Karachi also."
# HONEST STORY (fact ledger with every URL + exact quote: script.md): AP (Feb 2023) calls him "The Muslim caretaker" and quotes "I am part of
# the fifth or sixth generation"; Express Tribune (Jun 2023): "I was born here", "My father Suleman Bashir Baloch handed over the
# responsibility", "some graves date back to 1814, and the last burial was in 1987". Dawn (2007): Solomon David (d. 1902) "had built the Magain
# Shalome synagogue ... and was the surveyor of the Karachi municipality"; Dawn (2010): about 2,500 Jews in Karachi before 1947, "tradesmen,
# artisans, poets, philosophers, and civil servants", the synagogue "built in 1893". His NAME varies by outlet (DW: Chand Suleiman; AP: Chand
# Suleman; Tribune/The News: Arif Chand Baloch) - the narration says only "Chand"; the chip uses DW's spelling because the footage is DW's.
# His faith is stated by AP only (single reliable source; DW never says it) - see script.md.
# Sister story ai-story-peshawar-synagogue ends on Chand: no narration line is repeated; the promise bite (m2 there, bP here) is shared because
# it is the payoff here too, framed the same way (it is the only take of it); the two other bites (bA "People of the Book", DW Arabic 2026;
# bE "people who used to live in Pakistan", DW 2023) are new.
# Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 + 3 and BUILD-BRIEF-COMMON-2026-12-07.md.
# Footage/research: C:/Users/taldo/claude-work/karachi-jewish-cemetery/ (dl/ sources, raw/ Commons + _credits.tsv, tx/ transcripts, sh/ sheets).
# PICTURES (nothing cleared; every source credited on screen): DW Arabic "the last traces of the Jews in Karachi" (Jun 2026, Dailymotion xae0xpe,
# 1080x1920 50 fps - Chand in blue, the graves), DW English "Pakistan: Preserving a piece of Jewish heritage in Karachi" (11 Jan 2023,
# Dailymotion x8h4dzq, copied from the Peshawar folder), Wikimedia Commons (Magain Shalome synagogue c.1893 and 1951, Bene Israel 1850s-1900s,
# old Karachi 1890s - credits in raw/_credits.tsv). No AI pictures. Flags: Pakistan, India (Bene Israel's origin).
import json as _json, os as _os
D = "C:/Users/taldo/claude-work/karachi-jewish-cemetery/dl/"
DW = D + "dm_x8h4dzq.mp4"        # DW English, 11 Jan 2023, 1920x1080 25 fps; DW bug top-left x 120-240 y 88-155; narration text lower-left from y ~650, his subtitles from y ~860
DWA = D + "dm_xae0xpe.mp4"       # DW Arabic, Jun 2026, 1080x1920 50 fps; DW bug top-right x 910-1000 y 285-340; Arabic text boxes from y ~1050 down
MI = ",minterpolate=fps=30:mi_mode=mci"          # 25 fps news source -> 30 without a repeated frame every 6th (LESSONS 2026-12-06)


def DS(x=300):        # DW English 1920x1080 -> a 16:9 STRIP of the top 600 rows (above DW's burned text), clear of the bug (x >= 300)
    return f"crop=1066:600:{x}:0" + MI


def AV(x=200):        # DW Arabic 1080x1920 -> a 9:16 crop of the top 1000 rows (above the Arabic text boxes), left of the bug (x <= 338)
    return f"crop=562:1000:{x}:0,fps=30"


PREP_VF = "scale=-2:1080:flags=lanczos,setsar=1"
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
END_HOLD = 0.8
L = [("h1", "In Karachi, a Muslim caretaker guards a Jewish cemetery his family has kept for five generations."),
     ("h2", "The last burial here was in 1987."),
     ("n1", "Meet Chand. He was born here, among the graves."),
     ("n2", "His father passed the job on to him."),
     ("n3", "Many of those buried here were Bene Israel, Jews whose families came from India's west coast."),
     ("n4", "The oldest stones date to 1814."),
     ("n5", "Before 1947, about 2,500 Jews lived in Karachi: traders, artisans, poets and civil servants."),
     ("n6", "In 1893, they built a synagogue, Magain Shalome."),
     ("n7", "Its builder, Solomon David, the city's surveyor, rests right here."),
     ("n9", "The synagogue is gone now. But the graves remain."),
     ("n10", "Over the years, students and heritage lovers came to see it. Once, he says, a Jewish woman came to visit her grandmother's grave."),
     ("n11", "Ask Chand how long he'll keep going."),
     ("n12", "Most of Karachi's Jews left long ago. The family who keeps their graves never did.")]
# BITES (his own voice, Urdu; captions = the PUBLISHER's translation, spread evenly over his speech by fix_words.py):
#  bA  DW Arabic 2026: "hamare jo dada pardada ye cheezein sambhal ke rakhe hain pehle, kyunke ye ahl-e-kitab the, ye abhi bhi ahl-e-kitab
#      hai". DW Arabic's subtitles: "اجدادنا وآباؤنا حافظوا على هذه القبور" / "لأن اليهود من أهل الكتاب" -> in English (my rendering of DW's
#      Arabic, checked against his Urdu): "Our grandfathers and fathers protected these graves, because the Jews are People of the Book."
#      Speech onset 19.70 = DW's own cut (19.68); "hai" decays by 27.84, silence -45 dB to 28.30, next word ("ye") 28.32 -> sound 19.66-28.18
#      (0.04 lead: nothing before the cut is his voice; 0.34 tail, 0.14 short of the next word). Picture from 19.70 (first frame of the shot)
#      = 0.04 s offset. Strip crop 900x506 at (0,70): his face, above DW's name chip (y >= 980) and left of the bug (x >= 910).
#  bE  DW 2023: "hum is liye hifazat kar rahe hain kyunke pehle ke log ye Pakistan mein rehte the" = DW: "I am protecting these graves because
#      they are of people who used to live in Pakistan." Onset 18.38 (DW's cut 18.40, music under it), last word ends ~24.30, silence -52 dB
#      24.32-24.76, next word 24.78 -> sound 18.30-24.62. Picture from 18.30 too (exact lip sync); its first 0.1 s is DW's previous shot, so
#      the bite OPENS on B-roll and cuts to his face at 1.0 s. DW's bug (x 120-240, y 88-155) touches his head: delogo'd, then a 472x840 crop at x 190 (his whole head), above his subtitles (y >= 860).
#  bP  DW 2023: "Of course, I will take care of this cemetery until my last breath." (DW's subtitle) - 141.27-146.10, picture 141.30 (the cut
#      is 141.28), next line ("I am sick") 146.18. Crop 472x840 at x 284 (bug x <= 240 and name chip x >= 1150 outside). Same take Peshawar used.
ON = {"bA": (DWA, [(19.66, 28.18)], (19.70, 28.70), "crop=900:506:0:70,fps=30"),
      "bE": (DW, [(18.30, 24.62)], (18.30, 25.00), "delogo=x=118:y=84:w=128:h=76,crop=472:840:190:0" + MI),
      "bP": (DW, [(141.27, 146.10)], (141.30, 146.60), "crop=472:840:284:0" + MI)}
BITELANG = {"bA": "ur", "bE": "ur", "bP": "ur"}
WHO = {"bA": "CHAND SULEIMAN, CARETAKER"}
SEQ = [("h1", .05), ("h2", .12), ("n1", .08), ("n2", .08), ("bA", .15), ("n3", .10), ("n4", .08), ("n5", .08), ("n6", .08), ("n7", .10),
       ("n9", .12), ("bE", .15), ("n10", .10), ("n11", .10), ("bP", .20), ("n12", .05)]
TEXT = {
    "h1": "In Karachi, | a Muslim | caretaker | guards a | Jewish cemetery | his family | has kept | for five | generations.",
    "h2": "The last | burial here | was in 1987.",
    "n1": "Meet Chand. | He was | born here, | among | the graves.",
    "n2": "His father | passed the job | on to him.",
    "bA": "&ldquo;Our grandfathers | and fathers | protected | these graves, | because the Jews | are People | of the Book.&rdquo;",
    "n3": "Many of those | buried here | were Bene Israel, | Jews whose | families came | from India&rsquo;s | west coast.",
    "n4": "The oldest | stones date | to 1814.",
    "n5": "Before 1947, | about 2,500 Jews | lived in Karachi: | traders, | artisans, | poets | and civil servants.",
    "n6": "In 1893, | they built | a synagogue, | Magain Shalome.",
    "n7": "Its builder, | Solomon David, | the city&rsquo;s | surveyor, | rests | right here.",
    "n9": "The synagogue | is gone now. | But the graves | remain.",
    "bE": "&ldquo;I am protecting | these graves | because they are | of people | who used to live | in Pakistan.&rdquo;",
    "n10": "Over the years, | students | and heritage lovers | came to see it. | Once, he says, | a Jewish woman | came to visit | her grandmother&rsquo;s | grave.",
    "n11": "Ask Chand | how long | he&rsquo;ll keep going.",
    "bP": "&ldquo;Of course, | I will take care | of this cemetery | until my | last breath.&rdquo;",
    "n12": "Most of | Karachi&rsquo;s Jews | left long ago. | The family | who keeps | their graves | never did.",
}
# shot cuts (scdet, mean frame diff > 18): DW English 2.88 10.48 14.96 18.40 32.68 40.28 48.68 57.08 65.48 78.88 83.36 89.04 93.28 101.76 110.16
# 117.96 126.36 132.84 141.28 148.16 151.88; DW Arabic 1.32 3.28 5.60 8.00 10.28 12.12 13.68 15.60 19.68 36.24 41.40 43.52 45.36 46.72 48.60 50.68
# 52.72 58.12 61.20 64.32 66.76 68.88 71.88 73.32 81.00 83.76 86.80 89.40 92.60 94.60 96.28. Every range below sits inside one shot, >= 0.08 s clear.
CLIPS = {
    # DW Arabic 2026 (vertical): Chand in blue, the graves
    "ar_face": (DWA, 10.38, 12.02, 1.0, "crop=960:540:60:360,fps=30"),      # Chand, close, looking at a grave - a STRIP (eyes to chin): a 9:16 crop put the middle caption across his eyes
    "ar_hand": (DWA, 12.22, 13.58, 1.0, AV(260)),      # his hand on a gravestone
    "ar_walk": (DWA, 15.70, 19.58, 1.0, AV(200)),      # Chand walks along a grave
    "ar_walk2": (DWA, 36.34, 41.30, 1.0, AV(150)),     # Chand walks among the graves, wide
    "ar_graves": (DWA, 41.50, 43.42, 1.0, AV(200)),    # arched Hebrew gravestones
    "ar_star2": (DWA, 43.62, 45.26, 1.0, AV(260)),     # a Star of David carved on a broken stone
    "ar_arch": (DWA, 45.46, 46.62, 1.0, AV(200)),      # arched gravestones
    "ar_walk3": (DWA, 48.70, 50.58, 1.0, "crop=900:506:0:200,fps=30"),     # Chand walks, closer - STRIP
    "ar_tombs": (DWA, 50.78, 52.62, 1.0, AV(200)),     # a row of tombs
    "ar_1814": (DWA, 68.98, 71.78, 1.0, AV(150)),      # old tombs by the cemetery's broken wall (DW Arabic says here: the oldest date to 1814)
    "ar_tomb3": (DWA, 71.98, 73.22, 1.0, AV(260)),     # a tomb
    "ar_stone": (DWA, 81.10, 83.66, 1.0, AV(250)),     # a tall headstone, Chand behind
    "ar_clean": (DWA, 83.86, 86.70, 1.0, "crop=900:506:0:340,fps=30"),     # Chand cleaning a grave with a cloth - STRIP (his head sat on the caption line in 9:16)
    "ar_clean2": (DWA, 86.90, 89.30, 1.0, "crop=1080:608:0:340,fps=30"),    # Chand cleaning, close, evening light - STRIP
    "ar_book": (DWA, 94.70, 96.18, 1.0, AV(260)),      # an open-book headstone, "In loving memory" (before DW's end card)
    # DW English 2023: strips of the top 600 rows
    "dw_star": (DW, 1.92, 2.84, 1.15, DS(300)),        # a Star of David on the cemetery's yellow wall (after DW's logo animation; slowed 1.15x)
    "dw_walk": (DW, 10.56, 14.90, 1.0, DS(500)),       # Chand walking between the graves
    "dw_graves": (DW, 15.04, 18.34, 1.0, DS(400)),     # the graves
    "dw_gershone": (DW, 32.76, 40.20, 1.0, DS(450)),   # "Beloved husband ... Gershone Solomon Oomerdaker ... Magain Shalome Synagogue" gravestone
    "dw_stars": (DW, 78.96, 83.30, 1.0, DS(300)),      # gravestones with Stars of David
    "dw_solomon": (DW, 101.84, 110.08, 1.0, DS(420)),  # "In loving memory of Mr Solomon David, late surveyor of Karachi Municipality & President Jewish Community Karachi ... 1902"
    "dw_book": (DW, 110.24, 117.90, 1.0, DS(500)),     # an open-book gravestone
    "dw_family": (DW, 126.44, 132.76, 1.0, DS(450)),   # Chand with his mother, Mehrunisa (DW names her "Suleiman's mother"), among graves
    "dw_star2": (DW, 151.96, 156.60, 1.0, DS(420)),    # a Star of David gravestone, close
}
Y = "wcard:#FACC27"
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = seg-relative seconds, "word" (its next onset after the last cut, -0.04),
    "word+0.22" (that onset plus seconds), "@+0.22" (the previous cut plus seconds) or None (= the rest).
    No words.json yet -> equal shares (first engine run)."""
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


S_ = "strip"
PLAN = [          # each shot plays UNTIL the onset of its word (None = the rest of the segment)
    _seg("h1", [("muslim", "V", "ar_clean.mp4@0", S_, "flag:pk@Karachi"), ("guards", "V", "ar_face.mp4@0.3", S_, ""), ("jewish", "V", "ar_walk2.mp4@0", 50, ""),
                ("his", "V", "dw_star2.mp4@0.3", S_, ""), ("for", "V", "dw_family.mp4@0", S_, ""), (None, "P", "paper.jpg", 50, Y)]),
    _seg("h2", [("burial", "V", "ar_tombs.mp4@0", 50, ""), ("was", "V", "ar_graves.mp4@0", 50, ""), (None, "P", "paper.jpg", 50, Y)]),
    _seg("n1", [("@+0.22", "V", "ar_face.mp4@0", S_, "hit"), ("@+0.22", "V", "ar_clean2.mp4@0.4", S_, ""), ("he", "V", "b_bE_0.mp4@2.0", 50, ""),
                ("among", "V", "ar_walk3.mp4@0.2", S_, ""), (None, "V", "ar_walk.mp4@0", 50, "")]),          # four portraits on the name
    _seg("n2", [("passed", "V", "ar_hand.mp4@0", 50, ""), ("on", "V", "dw_family.mp4@2.4", S_, ""), (None, "V", "ar_stone.mp4@0", 50, "")]),
    _seg("bA", [(2.0, "V", "b_bA_0.mp4@=", S_, ""), (3.0, "V", "ar_star2.mp4@0", 50, ""), (3.6, "V", "ar_graves.mp4@0.6", 50, ""), (None, "V", "b_bA_0.mp4@=", S_, "")]),          # his face, a carved star over "these graves", back to him for "People of the Book"
    _seg("n3", [("were", "V", "dw_gershone.mp4@3.0", S_, ""), ("jews", "P", "c_bi_family.jpg", S_, "z1.2"), ("came", "P", "c_bi_1855.jpg", 50, "z1.25"),
                (None, "P", "c_bi_map.jpg", 18, "flag:in@India")]),
    _seg("n4", [("date", "V", "ar_1814.mp4@0", 50, ""), (None, "P", "paper.jpg", 50, Y)]),
    _seg("n5", [("about", "P", "c_empress1890.jpg", 50, "z1.2"), ("lived", "P", "c_oldtown1897.jpg", S_, "count:cap|about|0..2,500|_Jews"),
                ("traders", "P", "c_saddar1890.jpg", 45, "z1.3"), ("poets", "P", "c_bi_group.jpg", 50, "z1.15"), (None, "P", "c_bi_teachers.jpg", 50, "z1.2")]),
    _seg("n6", [("a", "P", "c_syn_ext.jpg", 55, "z1.15"), ("magan", "P", "c_syn_int.jpg", 50, "z1.25"), (None, "P", "c_syn_door.jpg", 50, "z1.2")]),
    _seg("n7", [("solomon", "P", "c_syn1893.jpg", 50, "z1.3"), ("rests", "V", "dw_solomon.mp4@0.3", S_, ""), (None, "V", "dw_walk.mp4@2.0", S_, "")]),
    _seg("n9", [("gone", "P", "c_syn_court.jpg", 50, "z1.2"), ("but", "P", "c_fountain.jpg", 50, "z1.2"), (None, "V", "dw_stars.mp4@0", S_, "")]),
    _seg("bE", [(1.0, "V", "dw_gershone.mp4@0.5", S_, ""), (3.4, "V", "b_bE_0.mp4@=", 50, ""), (4.8, "V", "dw_book.mp4@0", S_, ""), (None, "V", "b_bE_0.mp4@=", 50, "")]),
    _seg("n10", [("students", "V", "ar_walk2.mp4@2.0", 50, ""), ("heritage", "V", "dw_walk.mp4@0.3", S_, ""), ("came", "V", "dw_book.mp4@3.0", S_, ""),
                 ("once", "V", "ar_tomb3.mp4@0", 50, ""), ("jewish", "V", "ar_arch.mp4@0", 50, ""), ("grandmothers", "V", "ar_walk2.mp4@3.4", 50, ""),
                 ("grave", "V", "ar_book.mp4@0", 50, ""), (None, "V", "dw_star2.mp4@0.3", S_, "")]),
    _seg("n11", [("how", "V", "ar_clean2.mp4@0", S_, ""), ("keep", "V", "dw_family.mp4@4.2", S_, ""), (None, "V", "ar_walk3.mp4@0", S_, "")]),
    _seg("bP", [(None, "V", "b_bP_0.mp4@=", 50, "")]),          # hand on heart, the whole line on his face
    _seg("n12", [("jews", "V", "dw_star.mp4@0", S_, ""), ("the", "V", "dw_star2.mp4@2.0", S_, ""), ("never", "V", "ar_clean.mp4@0.6", S_, ""),
                 (None, "V", "ar_face.mp4@0.4", S_, "")]),
    ("end", [(1, "V", "dw_family.mp4@0.6", S_, "")]),          # the ending returns to the hook's pictures: the star, the cleaning, his family
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"bA": "KARACHI &middot; DW ARABIC, 2026", "bE": "KARACHI &middot; DW, 2023", "bP": "KARACHI &middot; DW, 2023"}
PC = {"paper.jpg": "",
      "c_bi_family.jpg": "BENE ISRAEL FAMILY, BOMBAY &middot; JEWISH ENCYCLOPEDIA, 1906",
      "c_bi_group.jpg": "BENE ISRAEL &middot; JEWISH ENCYCLOPEDIA, 1906",
      "c_bi_1855.jpg": "BENE ISRAEL, 1850s &middot; W. JOHNSON / SMU LIBRARIES",
      "c_bi_teachers.jpg": "BENE ISRAEL TEACHERS, BOMBAY &middot; W. JOHNSON / SMU LIBRARIES",
      "c_bi_map.jpg": "BENE ISRAEL OF THE KONKAN &middot; NICHALP / C. CAG&Eacute;, CC BY-SA 3.0",
      "c_empress1890.jpg": "EMPRESS MARKET, KARACHI, 1890",
      "c_oldtown1897.jpg": "OLD TOWN, KARACHI, 1897 &middot; WELLCOME COLLECTION, CC BY 4.0",
      "c_saddar1890.jpg": "SADDAR, KARACHI, 1890s",
      "c_syn_ext.jpg": "MAGAIN SHALOME SYNAGOGUE, KARACHI",
      "c_syn_int.jpg": "MAGAIN SHALOME SYNAGOGUE, KARACHI",
      "c_syn_door.jpg": "BENE ISRAEL SYNAGOGUE, KARACHI, 1951 &middot; LAYLE SELBERT",
      "c_syn_court.jpg": "BENE ISRAEL SYNAGOGUE, KARACHI, 1951 &middot; LAYLE SELBERT",
      "c_fountain.jpg": "BENE ISRAEL SYNAGOGUE, KARACHI, 1951 &middot; LAYLE SELBERT"}
_CR = {"ar": "KARACHI JEWISH CEMETERY &middot; DW ARABIC, 2026", "dw": "KARACHI JEWISH CEMETERY &middot; DW, 2023"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a sub on 1987, thin under the history (n3-n7), a gap before the turn ("The synagogue is gone now"), low under every
# bite (DW's own music sits under bE and bP), a boom on the name reveal, the full return on the last line, dead stop on the last word.
MUSIC_CUES = [("boom", "n1@Chand"), ("level", "bA", -7), ("thin", "n3", "n7.end"), ("level", "n3", -2), ("gap", "n9", 0.4), ("level", "n9", -3),
              ("level", "bE", -8), ("level", "n10", -3), ("level", "n11", -3), ("level", "bP", -9),
              ("gap", "n12", 0.3), ("return", "n12", -1), ("cut", "n12.end")]
MUSIC_AUTO = True
GEO = {}
