# THE PESHAWAR SYNAGOGUE - the synagogue by Peshawar's clock tower that nobody can agree on, and the people who remember.
# "The Story You Never Knew", AI explainer V1, 2026-12-07. Tal: "make a video about the synagogue in Pakistan, in Peshawar."
# HONEST STORY (fact ledger with every URL: script.md): Jewish traders from Central Asia (Bukhara) and Afghanistan lived in Peshawar
# from about a century ago and kept a synagogue near the clock tower (Diarna; Asia Times 2017). Almost all left around 1948. What is
# left of the building is DISPUTED: Diarna says it was torn down for a shopping centre once called "Serai Suleiman or Solomons'
# Caravanserai"; Asia Times (2017) says "the remains ... still exist". Both are ATTRIBUTED on screen (real wording in clippings).
# No photo of the Peshawar synagogue was found anywhere - none is shown or implied. Karachi (Pakistan's wider story) only for the
# warm ending: Chand Suleiman, caretaker of Karachi's Jewish cemetery (DW, Jan 2023), in his own words (Urdu, DW's English subtitles).
# Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 + 3 and BUILD-BRIEF-COMMON-2026-12-07.md.
# Footage/research: C:/Users/taldo/claude-work/peshawar-synagogue/ (dl/ sources, raw/ Commons + _credits.tsv, tx/ transcripts + pages, sh/ sheets).
# PICTURES (nothing cleared; every source credited on screen): Rising Pakistan TV "Qissa Khwani Bazaar Peshawar" (2026, Dailymotion
# xak6v4e - the clock tower and the old city, moving), DW "Pakistan: Preserving a piece of Jewish heritage in Karachi" (11 Jan 2023,
# Dailymotion x8h4dzq), Unpacked / OpenDor Media "The Jews Who Survived 2,500 Years in Isolation" (2025, archive.org mirror: Bukhara
# aerial + a Bukhara synagogue), Wikimedia Commons (Peshawar clock tower, Qissa Khwani, Sethi Mohallah, old Peshawar; Bukharan Jews;
# Prokudin-Gorsky's Samarkand photo - credits in raw/_credits.tsv). Clippings (fx/clipping.py) carry the real wording of Diarna,
# Asia Times and Dr Ali Jan's page, untouched. No AI pictures. Flags: Pakistan, Afghanistan, Uzbekistan, Israel (national flags only).
import json as _json, os as _os
D = "C:/Users/taldo/claude-work/peshawar-synagogue/dl/"
FX = "fxsrc/"
QK = D + "dm_xak6v4e.mp4"        # Rising Pakistan TV, Qissa Khwani Bazaar, 2026, 720x1280 30 fps, logo top-left (crop y >= 142), fade-through-black between shots
DW = D + "dm_x8h4dzq.mp4"        # DW English, 11 Jan 2023, 1920x1080 25 fps, burned subtitles/text from y ~630 down (strips keep rows 0-600), name chip x 840-1480
UNP = D + "ia_bukhara.webm"      # Unpacked (OpenDor Media), 2025, archive.org mirror youtube-06SijY1cxb0, 1920x1080 25 fps
MI = ",minterpolate=fps=30:mi_mode=mci"          # 25 fps news sources -> 30 without a repeated frame every 6th (LESSONS 2026-12-06)
QV = "crop=640:1138:40:142"                       # Qissa Khwani: the logo (top-left, to y ~135) cropped off, full width kept


def DS(x=0):          # DW 1920x1080 -> a 16:9 STRIP of the top rows (above DW's burned subtitles and lower-left text)
    return f"crop=1066:600:{x}:0" + MI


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
L = [("h1", "Near this clock tower in Peshawar, Pakistan, there was a synagogue."),
     ("h2", "Today, nobody agrees on what's left of it."),
     ("n1", "A century ago, Jewish traders settled here, from Afghanistan and from Bukhara, in today's Uzbekistan."),
     ("n2", "Many had left Central Asia after the Russian Revolution."),
     ("n3", "They traded cloth, carpets and furs."),
     ("n4", "Peshawar had two small synagogues."),
     ("n5", "After 1948, almost all of them left, many for Israel."),
     ("n6", "So what happened to the one by the clock tower?"),
     ("n7", "A Jewish heritage archive says the rabbi lived inside, and that it was torn down for a shopping centre."),
     ("n8", "Its old name: Serai Suleiman. Solomon's Caravanserai."),
     ("n9", "But a 2017 report says its remains still stand."),
     ("n10", "And a Peshawar historian, Doctor Ali Jan, asked anyone whose family once lived there to write to him."),
     ("n11", "In Karachi, Chand Suleiman has looked after a Jewish cemetery for decades. About 300 graves."),
     ("n12", "And he's not stopping."),
     ("n13", "So what's left? The people who remember.")]
# BITES (DW, Karachi, Jan 2023; Chand Suleiman, cemetery caretaker; Urdu - captions = DW's own English subtitles, spread evenly by fix_words.py):
#  m1 "aur bade bade log the, yeh engineer the, pilot the, doctor the": silence -52 dB 24.32-24.76, first word onset 24.78, last word
#     decays 29.06, silence to 29.48, next word ("to matlab") 29.50 -> sound 24.66-29.40 (0.12 s lead, 0.34 s tail - the next word
#     starts 0.44 s after the last one ends, so the tail stops 0.08 s short of it). Picture prepped (his medium shot) but NOT used: DW's corner bug overlaps his head - m1 plays over B-roll.
#  m2 "Of course, I will take care of this cemetery until my last breath.": the shot starts at 141.286 (cut from a grave), speech onset
#     141.28 under DW's music bed, last word ends 145.86, dip -40 dB 145.88-146.12, next line ("I am sick") 146.18 -> sound 141.27-146.10,
#     picture from 141.30 (first frame after the cut). Name chip x 840-1480 stays out of the 478 px crop.
ON = {"m1": (DW, [(24.66, 29.40)], (24.66, 29.90), "crop=450:800:40:152" + MI),          # m1: DW's corner bug (x 120-240, y 90-150) sits beside his head - a tighter crop from y 152 leaves it out (a delogo smeared his forehead); subtitles start y ~950
      "m2": (DW, [(141.27, 146.10)], (141.30, 146.60), "crop=472:840:274:0" + MI)}          # m2: bug (x < 240) and name chip (x > 1150) outside the crop, subtitles start y ~870
BITELANG = {"m1": "ur", "m2": "ur"}
WHO = {"m2": "CHAND SULEIMAN, CARETAKER"}
SEQ = [("h1", .05), ("h2", .12), ("n1", .08), ("n2", .08), ("n3", .08), ("n4", .08), ("n5", .15), ("n6", .10), ("n7", .08),
       ("n8", .10), ("n9", .12), ("n10", .15), ("n11", .10), ("m1", .15), ("n12", .08), ("m2", .20), ("n13", .05)]
TEXT = {
    "h1": "Near this | clock tower | in Peshawar, | Pakistan, | there was | a synagogue.",
    "h2": "Today, | nobody agrees | on what&rsquo;s left | of it.",
    "n1": "A century ago, | Jewish traders | settled here, | from Afghanistan | and from Bukhara, | in today&rsquo;s | Uzbekistan.",
    "n2": "Many had left | Central Asia | after the | Russian Revolution.",
    "n3": "They traded | cloth, | carpets | and furs.",
    "n4": "Peshawar had | two small | synagogues.",
    "n5": "After 1948, | almost all | of them left, | many for Israel.",
    "n6": "So what happened | to the one | by the | clock tower?",
    "n7": "A Jewish | heritage archive | says the rabbi | lived inside, | and that | it was torn down | for a | shopping centre.",
    "n8": "Its old name: | Serai Suleiman. | Solomon&rsquo;s | Caravanserai.",
    "n9": "But a | 2017 report | says its remains | still stand.",
    "n10": "And a | Peshawar historian, | Dr Ali Jan, | asked anyone | whose family | once lived there | to write | to him.",
    "n11": "In Karachi, | Chand Suleiman | has looked after | a Jewish cemetery | for decades. | About 300 | graves.",
    "m1": "&ldquo;They were | educated people, | including engineers, | pilots | and doctors.&rdquo;",
    "n12": "And he&rsquo;s | not stopping.",
    "m2": "&ldquo;Of course, | I will take care | of this cemetery | until my | last breath.&rdquo;",
    "n13": "So what&rsquo;s left? | The people | who remember.",
}
CLIPS = {
    # Rising Pakistan TV, Qissa Khwani Bazaar 2026 (every range inside one shot, clear of the 0.3 s fade-through-black on both sides)
    "q_house": (QK, 0.70, 3.30, 1.0, QV),          # carved old house on the bazaar corner, two children
    "q_tower": (QK, 3.90, 6.10, 1.0, QV),          # walking up the street to the Cunningham clock tower (Ghanta Ghar)
    "q_bike": (QK, 6.75, 9.15, 1.0, QV),           # bazaar street, a motorbike
    "q_arch": (QK, 9.80, 12.25, 1.0, QV),          # a carved wooden arch over a cloth shop
    "q_fruit": (QK, 12.80, 15.05, 1.0, QV),        # old house front, a fruit cart
    "q_crowd": (QK, 15.70, 18.05, 1.0, QV),        # people walking in the bazaar
    "q_carved": (QK, 18.65, 21.12, 1.0, QV),       # carved windows above a shop
    "q_onions": (QK, 21.70, 24.05, 1.0, QV),       # onion and potato sellers
    "q_tall": (QK, 24.65, 25.58, 1.0, QV),         # a tall old house
    "q_cloth": (QK, 26.20, 27.88, 1.0, QV),        # a cloth shop under a carved arch
    "q_brick": (QK, 28.45, 30.05, 1.0, QV),        # brick houses, motorbikes
    "q_balc": (QK, 30.65, 32.75, 1.0, QV),         # a house of wooden balconies
    # DW, Karachi Jewish cemetery 2023: strips of the top 600 rows (DW's text sits below), every range inside one shot (scdet cuts listed in script.md)
    "dw_star": (DW, 1.92, 2.84, 1.15, DS(300)),      # a Star of David on the cemetery's yellow wall (after DW's logo animation, 0.1-1.88 s; slowed 1.15x)
    "dw_walk": (DW, 10.56, 14.90, 1.0, DS(500)),     # Chand Suleiman walking between the graves
    "dw_graves": (DW, 15.04, 18.34, 1.0, DS(400)),   # the graves
    "dw_solomon": (DW, 32.76, 40.20, 1.0, DS(450)),  # "Beloved husband ... Gershone Solomon Umerdekar" gravestone
    "dw_stars": (DW, 78.96, 83.30, 1.0, DS(300)),    # gravestones with Stars of David
    "dw_book": (DW, 110.24, 117.90, 1.0, DS(500)),   # an open-book gravestone
    "dw_star2": (DW, 151.96, 156.60, 1.0, DS(420)),  # a Star of David gravestone, close
    # Unpacked (OpenDor Media) 2025: Bukhara
    "u_aerial": (UNP, 395.20, 397.60, 1.0, "crop=608:1080:656:0" + MI),     # Bukhara from the air
    "u_syn": (UNP, 397.84, 399.96, 1.0, "crop=608:1080:500:0" + MI),        # a Bukhara synagogue, the ark and menorah
    "u_jlm": (UNP, 728.40, 730.52, 1.0, "crop=608:1080:656:0" + MI),        # Jerusalem from the air (the Bukharan Quarter passage)
    "u_sign": (UNP, 730.76, 732.24, 1.0, "crop=608:1080:656:0" + MI),       # street sign "Rehov HaBucharim", the Bukharan Quarter, Jerusalem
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


PLAN = [          # each shot plays UNTIL the onset of its word (None = the rest of the segment)
    _seg("h1", [("in", "V", "q_tower.mp4@0", 50, ""), ("pakistan", "P", "c_clocktower1.jpg", 50, "z1.25"), ("there", "P", "c_clocktower2.jpg", 50, "flag:pk@Pakistan"),
                ("a", "V", "q_crowd.mp4@0", 50, ""), (None, "P", "paper.jpg", 50, Y)]),
    _seg("h2", [("nobody", "V", "q_house.mp4@0.2", 50, ""), ("on", "P", "c_sethi_court.jpg", 50, "z1.3"), ("left", "V", "q_balc.mp4@0", 50, ""),
                (None, "P", "c_clocktower3.jpg", 50, "z1.4")]),
    _seg("n1", [("jewish", "P", "c_qk_pano2.jpg", 50, ""), ("settled", "P", "c_bukharan_sukkot.jpg", "strip", ""), ("from", "V", "q_carved.mp4@0", 50, ""),
                ("and", "P", "c_caravan1880.jpg", "strip", "flag:af@Afghanistan"), ("in", "V", "u_aerial.mp4@0", 50, ""),
                (None, "P", "c_samarkand_kids.jpg", 50, "flag:uz@Uzbekistan@540,1560")]),
    _seg("n2", [("central", "P", "c_bukharan1899.jpg", 50, ""), ("after", "V", "u_syn.mp4@0", 50, ""), (None, "P", "c_bokhara_syn.jpg", 50, "z1.3")]),
    _seg("n3", [("cloth", "V", "q_bike.mp4@0", 50, ""), ("carpets", "V", "q_cloth.mp4@0", 50, ""), ("and", "V", "q_arch.mp4@0", 50, ""),
                (None, "V", "q_crowd.mp4@0.8", 50, "")]),
    _seg("n4", [("two", "P", "c_sethi_window.jpg", 50, "z1.2"), (None, "P", "paper.jpg", 50, Y)]),
    _seg("n5", [("almost", "P", "paper.jpg", 50, Y), ("many", "V", "q_brick.mp4@0", 50, ""), ("israel", "V", "u_jlm.mp4@0", 50, ""),
                (None, "V", "u_sign.mp4@0", 50, "flag:il@Israel")]),
    _seg("n6", [("to", "V", "q_tower.mp4@0.8", 50, ""), ("clock", "P", "c_clocktower4.jpg", 50, "z1.15"), (None, "P", "c_clocktower3.jpg", 50, "z1.5")]),
    _seg("n7", [("shopping", "V", "c_diarna1.mp4@0", 50, "nocap"), (None, "V", "q_onions.mp4@0.3", 50, "")]),
    _seg("n8", [(None, "V", "c_diarna2.mp4@0", 50, "nocap")]),          # Diarna's own sentence; "Serai Suleiman" lights on the word, the underline on "Solomon's"
    _seg("n9", [(None, "V", "c_asiatimes.mp4@0", 50, "nocap")]),
    _seg("n10", [(1.36, "P", "c_sethi_street.jpg", 50, "z1.2"), ("asked", "V", "q_carved.mp4@0.8", 50, ""), (None, "V", "c_alijan.mp4@0", 50, "nocap")]),
    _seg("n11", [(0.86, "V", "dw_star.mp4@0", "strip", ""), ("has", "V", "dw_walk.mp4@0.3", "strip", "hit"), ("for", "V", "dw_graves.mp4@0", "strip", ""),
                 ("about", "V", "dw_stars.mp4@0", "strip", ""), (None, "V", "dw_book.mp4@0.5", "strip", "count:cap|about|0..300|_graves")]),
    _seg("m1", [(1.85, "V", "dw_walk.mp4@2.0", "strip", ""), (3.30, "V", "dw_solomon.mp4@0.3", "strip", ""), (None, "V", "dw_book.mp4@5.4", "strip", "")]),          # his voice over him at work and his graves (DW's corner bug overlaps his head in this shot: a delogo smeared his forehead, a crop cut it - so no face here; m2 is on camera)
    _seg("n12", [(None, "V", "dw_stars.mp4@2.0", "strip", "")]),
    _seg("m2", [(1.75, "V", "b_m2_0.mp4@=", 50, ""), (3.25, "V", "dw_book.mp4@3.5", "strip", ""), (None, "V", "b_m2_0.mp4@=", 50, "")]),          # face, a gravestone, back to him (hand on heart) for "until my last breath"
    _seg("n13", [("the", "V", "dw_star2.mp4@0.3", "strip", ""), ("who", "V", "q_tower.mp4@0", 50, ""), (None, "P", "c_clocktower2.jpg", 50, "z1.3")]),
    ("end", [(1, "P", "c_clocktower1.jpg", 50, "z1.3")]),          # the ending returns to the hook's clock tower
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"m1": "KARACHI &middot; DW, 2023", "m2": "KARACHI &middot; DW, 2023"}
PC = {"paper.jpg": "",
      "c_clocktower1.jpg": "CUNNINGHAM CLOCK TOWER, PESHAWAR &middot; WISALAHMAD523, CC BY-SA 4.0",
      "c_clocktower2.jpg": "CUNNINGHAM CLOCK TOWER, PESHAWAR &middot; WISALAHMAD523, CC BY-SA 4.0",
      "c_clocktower3.jpg": "CUNNINGHAM CLOCK TOWER, PESHAWAR &middot; WISALAHMAD523, CC BY-SA 4.0",
      "c_clocktower4.jpg": "CUNNINGHAM CLOCK TOWER, PESHAWAR &middot; MAHAMALIZAHID1, CC BY-SA 4.0",
      "c_qk_pano2.jpg": "QISSA KHWANI BAZAAR, PESHAWAR &middot; FRANEK2, CC BY-SA 3.0",
      "c_sethi_court.jpg": "SETHI HOUSE, PESHAWAR &middot; MARAIMSM, CC BY-SA 3.0",
      "c_sethi_street.jpg": "SETHI MOHALLAH, PESHAWAR &middot; TESEUM, CC BY-SA 4.0",
      "c_sethi_window.jpg": "SETHI HOUSE, PESHAWAR &middot; IBRAHIM ZAUQ, CC BY-SA 4.0",
      "c_caravan1880.jpg": "CARAVAN, PESHAWAR, 1880s &middot; BOURNE &amp; SHEPHERD",
      "c_bukharan_sukkot.jpg": "BUKHARAN JEWS &middot; MATSON COLLECTION, LIBRARY OF CONGRESS",
      "c_bukharan1899.jpg": "JEWS FROM BUKHARA, 1899 &middot; GERTRUDE BELL",
      "c_bokhara_syn.jpg": "SYNAGOGUE IN BUKHARA &middot; E. N. ADLER, JEWS IN MANY LANDS",
      "c_samarkand_kids.jpg": "SAMARKAND, c. 1910 &middot; PROKUDIN-GORSKY, LIBRARY OF CONGRESS"}
_CR = {"q_": "PESHAWAR &middot; RISING PAKISTAN TV", "dw": "KARACHI JEWISH CEMETERY &middot; DW, 2023", "u_": "BUKHARA &middot; UNPACKED / OPENDOR MEDIA",
       "c_": ""}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
PC.update({"u_jlm.mp4@0": "JERUSALEM &middot; UNPACKED / OPENDOR MEDIA", "u_sign.mp4@0": "BUKHARAN QUARTER, JERUSALEM &middot; UNPACKED / OPENDOR MEDIA", "c_diarna1.mp4@0": "", "c_diarna2.mp4@0": "", "c_asiatimes.mp4@0": "", "c_alijan.mp4@0": ""})
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, thin under the backstory (Bukhara, the trade), a sub on 1948, near drop-out under the mystery (n6-n7), a boom
# on "Serai Suleiman", low under the bites (DW's own music sits under m2), the full return on the last line, dead stop on the last word.
MUSIC_CUES = [("thin", "n1", "n3.end"), ("sub", "n5@1948"), ("gap", "n6", 0.4), ("drop", "n6", "n6.end"), ("thin", "n7", "n7.end"), ("boom", "n8+1.0"),
              ("level", "n9", -2), ("level", "n11", -3), ("level", "m1", -7), ("level", "n12", -3), ("level", "m2", -8),
              ("gap", "n13", 0.3), ("return", "n13", -2), ("cut", "n13.end")]
MUSIC_AUTO = True
GEO = {}
