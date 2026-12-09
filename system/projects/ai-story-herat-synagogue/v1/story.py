# THE HERAT SYNAGOGUE - Yu Aw, the last Jew of Afghanistan, and the Taliban-approved plan to save a synagogue nobody prays in.
# "The Story You Never Knew", AI explainer V1, 2026-12-07. Tal: "a 2,000-year-old synagogue where the Taliban helped restore
# something ... the last Jew of Afghanistan". CORRECTED (told to Tal): Yu Aw is NOT 2,000 years old (19th / turn of the 20th
# century) - "2,000 years" is never said or shown. NO source confirms the 2022 project was finished: the script says the plan was
# APPROVED and what it is TO do, never "restored it" (2022). Fact ledger with every URL: script.md.
# Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 (rolefont, SA yellow cards, GRADE, IMPACTS, SNAPCUTS, PACE) + UPDATE 3.
# Footage/research: C:/Users/taldo/claude-work/herat-synagogue/ (dl/ sources, raw/ Commons + _credits.tsv, tx/ transcripts, sh/ sheets).
# PICTURES (nothing cleared; every source credited on screen): TRT Avaz "Kokler - Herat" 2014 (Herat old city, citadel, Friday Mosque,
# lanes; via Dailymotion), Reuters 2013 + AFP 2021 (Zablon Simintov in Kabul; via Dailymotion), VOA 2021 + AFP 2021 (from our
# explainer-last-jew-afghanistan/v1/src), Unpacked/OpenDor Media (a manuscript fragment, Afghan Jewish family photos; archive.org),
# Aga Khan Trust for Culture photos of Yu Aw 2005-2010 (Google Arts & Culture), The Art Newspaper 2022 (Sarvy Geranpayeh; ACHCO),
# Wikimedia Commons (cemetery PD, Ghor CC BY-SA, NLI genizah letter PD), the agency photos of Simintov from the earlier explainer.
# Left out on purpose: no fighters, no Taliban flag, no politics; the Taliban are neither praised nor attacked - Safa's own words speak.
# No AI pictures in this one.
import json as _json, os as _os
D = "C:/Users/taldo/claude-work/herat-synagogue/dl/"
TRT = D + "dm_x4vecnp.mp4"        # TRT Avaz, "Afganistan Herat - Kokler", 2014, 1280x720 25 fps (logos top-left + bottom-left: every crop x >= 310)
REU = D + "dm_x173wnv.mp4"        # Reuters, 12 Nov 2013, 640x360 25 fps: Simintov in Kabul (Reuters bug bottom corners: strips keep rows 0-306)
AFP = D + "dm_x80yh7e.mp4"        # AFP, 29 Apr 2021, 1280x720 25 fps, burned English subtitles from y ~470: strips keep rows 0-460
UNP = D + "ia_unpacked.webm"      # Unpacked (OpenDor Media), "Who Was the Last Jew in Afghanistan?" 2023, archive.org mirror, 1080p 25 fps
VOA = D + "voa_syn.mp4"           # VOA 3 Jun 2021, the Kabul synagogue (cut for explainer-last-jew-afghanistan; VOA bug top right stays out of the crop)
APK = D + "afp_pack.mp4"          # AFP 29 Apr 2021, Simintov packing (clean, no subtitles; from explainer-last-jew-afghanistan)
MI = ",minterpolate=fps=30:mi_mode=mci"          # 25 fps news sources -> 30 without a repeated frame every 6th (LESSONS 2026-12-06)


def T9(cx):          # a 9:16 window out of TRT 1280x720, centred on cx (0-1), never over the TRT logos (x >= 310)
    return f"crop=404:720:{int(min(max(cx * 1280 - 202, 310), 876))}:0" + MI


def RS(x=48):          # Reuters 640x360 -> 16:9 STRIP above its bug
    return f"crop=544:306:{x}:0" + MI


def AS(x=230):          # AFP 1280x720 -> 16:9 STRIP above its burned subtitles
    return f"crop=818:460:{x}:0" + MI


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
L = [("h1", "In 2022, the Taliban approved a plan to save a synagogue."),
     ("h2", "In a country with no Jews left."),
     ("n1", "This is Yu Aw, in Herat, Afghanistan."),
     ("n2", "Jews lived here for centuries. Jewish letters about a thousand years old turned up in mountain caves."),
     ("n3", "Herat had four synagogues. By 1948, about 280 Jewish families."),
     ("n4", "Then they began to leave. By the 1970s, they were gone."),
     ("n5", "One Herat-born man stayed: Zablon Simintov, a carpet trader."),
     ("n6", "For years the last known Jew in Afghanistan, he lived in the Kabul synagogue, alone."),
     ("n7", "A month after the Taliban returned in 2021, he left. Today he lives in Israel."),
     ("n8", "Restored in 2009, it became a centre for local children. Later, water seeped into its walls."),
     ("n9", "Then came the plan: almost half a million dollars from a Swiss foundation, and sixty local workers."),
     ("n10", "Herat's heritage chief said:"),
     ("q1", "We want to prove that we are tolerant and accepting of one another."),
     ("n11", "The synagogue is to become a museum. The Jewish bathhouse, a bathhouse again."),
     ("n12", "No congregation left. Just neighbours who want to keep it standing.")]
SEQ = [("h1", .05), ("h2", .12), ("n1", .10), ("n2", .10), ("n3", .08), ("n4", .12), ("n5", .08), ("n6", .08), ("n7", .15),
       ("n8", .15), ("n9", .10), ("n10", .05), ("q1", .15), ("n11", .10), ("n12", .05)]
TEXT = {
    "h1": "In 2022, | the Taliban | approved a plan | to save | a synagogue.",
    "h2": "In a country | with no Jews | left.",
    "n1": "This is | Yu Aw, | in Herat, | Afghanistan.",
    "n2": "Jews lived here | for centuries. | Jewish letters | about 1,000 | years old | turned up | in mountain caves.",
    "n3": "Herat had | four synagogues. | By 1948, | about 280 | Jewish families.",
    "n4": "Then they began | to leave. | By the 1970s, | they were gone.",
    "n5": "One Herat-born man | stayed: | Zablon Simintov, | a carpet trader.",
    "n6": "For years | the last known Jew | in Afghanistan, | he lived | in the Kabul | synagogue, | alone.",
    "n7": "A month after | the Taliban returned | in 2021, | he left. | Today he lives | in Israel.",
    "n8": "Restored | in 2009, | it became a centre | for local children. | Later, | water seeped | into its walls.",
    "n9": "Then came | the plan: | almost half | a million dollars | from a Swiss | foundation, | and 60 | local workers.",
    "n10": "Herat&rsquo;s | heritage chief | said:",
    "q1": "&ldquo;We want | to prove | that we are | tolerant | and accepting | of one another.&rdquo;",
    "n11": "The synagogue | is to become | a museum. | The Jewish bathhouse, | a bathhouse | again.",
    "n12": "No congregation | left. | Just neighbours | who want to keep it | standing.",
}
ON = {}
BITELANG = {}
CLIPS = {
    # TRT Avaz, Herat 2014 (each range checked on 3 stills: no dissolve, no logo in the crop)
    "t_aer": (TRT, 13.50, 15.20, 1.0, T9(0.55)),          # Herat from the hills
    "t_tower": (TRT, 34.40, 37.30, 1.0, T9(0.66)),        # a minaret against the sky (tilt)
    "t_street": (TRT, 43.40, 46.50, 1.0, T9(0.55)),       # a street of the old city, a minaret at the end
    "t_citwall": (TRT, 53.50, 55.30, 1.0, T9(0.45)),      # the citadel walls over the traffic
    "t_mosqfl": (TRT, 81.00, 83.60, 1.0, T9(0.66)),       # Friday Mosque minarets behind flowers
    "t_arcade": (TRT, 85.00, 87.60, 1.0, T9(0.50)),       # a tiled arcade
    "t_roofs": (TRT, 92.20, 93.30, 1.0, T9(0.60)),        # the old city's mud roofs
    "t_roofs2": (TRT, 94.20, 96.50, 1.0, T9(0.55)),       # old city roofs, the Friday Mosque behind
    "t_ruins": (TRT, 102.30, 104.70, 1.0, T9(0.72)),      # ruins, a minaret and a dome
    "t_friends": (TRT, 134.60, 136.30, 1.0, T9(0.55)),    # two Herati men arm in arm
    "t_tunnel": (TRT, 144.20, 148.60, 1.0, T9(0.55)),     # a brick passage, people walk out into the light
    "t_musalla": (TRT, 156.50, 160.40, 1.0, T9(0.80)),    # a Musalla minaret
    "t_arches": (TRT, 161.80, 164.40, 1.0, T9(0.50)),     # brick arches, tilt up to a tower
    "t_citadel": (TRT, 172.20, 175.40, 1.0, T9(0.50)),    # the citadel of Herat
    "t_doorway": (TRT, 189.30, 191.80, 1.0, T9(0.50)),    # men smiling in a vaulted doorway
    "t_cupola": (TRT, 193.20, 194.90, 1.0, T9(0.50)),     # a domed rooftop pavilion
    "t_domes": (TRT, 223.00, 225.50, 1.0, T9(0.55)),      # domed roofs of the old city
    "t_rooftops": (TRT, 227.00, 229.50, 1.0, T9(0.50)),   # the old city from above
    "t_friday": (TRT, 250.00, 252.60, 1.0, T9(0.50)),     # the Friday Mosque
    "t_tiles": (TRT, 259.00, 262.50, 1.0, T9(0.50)),      # tile calligraphy
    "t_minar": (TRT, 265.00, 267.50, 1.0, T9(0.60)),      # tiled minarets
    "t_lane": (TRT, 268.60, 270.20, 1.0, T9(0.60)),       # an old-city lane, a man walks into a covered passage
    "t_court": (TRT, 274.00, 275.60, 1.0, T9(0.50)),      # an old courtyard house
    "t_arch": (TRT, 284.00, 286.60, 1.0, T9(0.50)),       # a man walks his bicycle out through a dark arch into the light
    "t_walk2": (TRT, 287.90, 289.60, 1.0, T9(0.55)),      # two men walking
    "t_domes2": (TRT, 291.00, 293.00, 1.0, T9(0.50)),     # domed roofs, two men cross
    "t_waving": (TRT, 347.20, 349.60, 1.0, T9(0.55)),     # neighbours waving at the camera
    "t_oldman": (TRT, 355.00, 356.60, 1.0, T9(0.55)),     # an old Herati man smiling
    # Reuters 2013 (Kabul): strips
    "r_tallit": (REU, 2.30, 4.90, 1.0, RS(48)),           # Simintov puts on his tallit
    "r_tef": (REU, 8.00, 14.50, 1.0, RS(48)),             # tefillin
    "r_read": (REU, 16.90, 25.50, 1.0, RS(48)),           # reading, close
    "r_kabul2": (REU, 33.20, 36.10, 1.0, RS(48)),         # Kabul, a mosque in the rain
    "r_door": (REU, 78.90, 82.80, 1.0, RS(0)),            # reading at a blue door
    "r_page": (REU, 82.90, 86.10, 1.0, RS(48)),           # the Hebrew page
    # AFP 2021 (the Kabul synagogue): strips above the burned subtitles
    "a_torah": (AFP, 0.10, 5.40, 1.0, AS(0)),             # reading the Torah (AFP bug top right stays out: x < 818)
    "a_wide": (AFP, 28.90, 31.40, 1.0, AS(230)),          # the synagogue, the reading desk
    "a_tal": (AFP, 36.00, 39.90, 1.0, AS(230)),           # tzitzit over the prayer book
    "a_ark": (AFP, 40.10, 45.80, 1.0, AS(300)),           # the bimah with its menorah cloth
    "a_close": (AFP, 46.10, 50.80, 1.0, AS(230)),         # Simintov, close, in tefillin
    "a_stairs": (AFP, 93.80, 99.00, 1.0, AS(230)),        # walking along the balcony
    "voa_syn": (VOA, 0.00, 2.95, 1.0, "crop=608:1080:560:0"),          # the Kabul synagogue, him praying alone (VOA 2021)
    "afp_pack": (APK, 0.00, 2.95, 1.0, "crop=404:720:520:0"),          # packing, April 2021
    # Unpacked (OpenDor Media)
    "u_frag": (UNP, 128.12, 129.30, 1.5, "crop=608:1080:560:0" + MI),          # a torn Hebrew-script manuscript fragment (in the film's Afghan Genizah passage)
    "u_fam": (UNP, 617.30, 624.00, 1.0, "crop=1066:600:400:240" + MI),         # Afghan Jewish family photos, scrolling
}
Y = "wcard:#FACC27"
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = seg-relative seconds, "word" (its next onset after the last cut, -0.04),
    "word+0.22" (that onset plus seconds) or None (= the rest). No words.json yet -> equal shares (first engine run)."""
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
            if wd.startswith("@"):          # "@+0.22" = the previous cut plus seconds
                e = t + float(add)
            else:
                e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(wd) and w["start"] - 0.04 > t + 0.2), None)
                if e is None:          # words.json just re-transcribed and not yet fixed (fix_words.py): equal shares, the 2nd engine run is exact
                    print(f"story: no word {wd!r} after {t:.2f} in {seg} - equal shares for {seg} (run fix_words.py, then the engine again)")
                    return (seg, [(1,) + tuple(p[1:]) for p in [(0, k_, r_, x_, f_) for _, k_, r_, x_, f_ in shots]])
                e += float(add or 0)
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


PLAN = [
    _seg("h1", [("the", "P", "p_tan_hall22.jpg", 50, "hit"), ("approved", "P", "p_ak_ceil10.jpg", 50, ""), ("to", "P", "p_tan_court22.jpg", 50, ""),
                ("synagogue", "V", "t_tunnel.mp4@0.3", 50, ""), (None, "P", "p_ak_prayer09.jpg", 50, "")]),
    _seg("h2", [("no", "V", "t_aer.mp4@0", 50, ""), ("left", "P", "p_cemetery.jpg", 62, ""), (None, "P", "p_tan_mikveh22.jpg", 50, "")]),
    _seg("n1", [("yu", "V", "t_lane.mp4@0", 50, ""), ("@+0.22", "P", "p_tan_court22.jpg", 40, "hit"), ("@+0.22", "P", "p_ak_hall09.jpg", 50, ""),
                ("@+0.22", "P", "p_ak_ceil10b.jpg", 50, ""), ("herat", "P", "p_tan_hall22.jpg", 30, "z1.3"), ("afghanistan", "V", "t_roofs2.mp4@0", 50, ""),
                (None, "V", "t_rooftops.mp4@0", 50, "flag:af@Afghanistan")]),
    _seg("n2", [("for", "V", "t_domes.mp4@0", 50, ""), ("jewish", "V", "t_street.mp4@0.5", 50, ""), ("about", "V", "u_frag.mp4@0", 50, ""),
                ("in", "P", "p_genizah.jpg", 50, "count:cap|about|0..1,000|_years_old"), ("caves", "P", "p_jam2.jpg", 50, ""),
                (None, "P", "p_jam3.jpg", 40, "")]),
    _seg("n3", [("four", "V", "t_court.mp4@0", 50, ""), ("by", "P", "p_ak_prayer09.jpg", 50, "z1.3"), ("about", "P", "paper.jpg", 50, Y),
                (None, "V", "u_fam.mp4@0.3", "strip", "count:cap|about|0..280|_families")]),
    _seg("n4", [("to", "V", "t_tunnel.mp4@1.5", 50, ""), ("by", "V", "t_arch.mp4@0.4", 50, ""), ("they", "P", "paper.jpg", 50, Y),
                ("gone", "P", "p_ak_ruin05.jpg", 50, ""), (None, "P", "p_tan_ruin07.jpg", 50, "")]),
    _seg("n5", [("stayed", "V", "t_mosqfl.mp4@0", 50, ""), ("zablon", "V", "r_page.mp4@0.3", "strip", ""),
                ("@+0.22", "P", "simintov-everman-kabul-synagogue-2005.jpg", 88, "hit"), ("@+0.22", "V", "r_door.mp4@0.5", "strip", ""),
                ("@+0.22", "V", "a_close.mp4@0.4", "strip", ""), ("a", "V", "r_read.mp4@1.0", "strip", ""),
                (None, "P", "simintov-room-passover-matzos-kabul-afp.jpg", 40, "")]),
    _seg("n6", [("the", "V", "r_tef.mp4@2.0", "strip", ""), ("in", "V", "a_torah.mp4@0.5", "strip", ""), ("he", "V", "r_kabul2.mp4@0", "strip", ""),
                ("kabul", "V", "voa_syn.mp4@0", 50, ""), ("alone", "V", "a_ark.mp4@0.5", "strip", ""),
                (None, "P", "simintov-prayer-book-kabul-2009-getty.jpg", 55, "")]),
    _seg("n7", [("in", "V", "a_stairs.mp4@0.3", "strip", ""), ("he", "P", "paper.jpg", 50, Y), ("today", "V", "afp_pack.mp4@0", 50, ""),
                (None, "P", "simintov-mezuzah-ashdod-2026-jdn.jpg", 21, "flag:il@Israel@540,1300")]),
    _seg("n8", [("in", "P", "p_ak_roof07.jpg", 50, ""), ("it", "P", "paper.jpg", 50, Y),
                ("later", "P", "p_ak_kids09.jpg", 40, ""), ("into", "P", "p_tan_mikveh22.jpg", 50, "z1.3"), (None, "P", "p_tan_hall22.jpg", 70, "z1.4")]),
    _seg("n9", [("almost", "P", "paper.jpg", 50, Y), ("from", "V", "t_cupola.mp4@0", 50, "count:cap|almost|$0..$500,000|"),
                ("and", "V", "t_friday.mp4@0", 50, "flag:ch@Swiss"), ("60", "V", "t_walk2.mp4@0", 50, ""), (None, "V", "t_ruins.mp4@0", 50, "count:cap||0..60|_local_workers")]),
    _seg("n10", [(None, "V", "t_citadel.mp4@0.5", 50, "")]),
    _seg("q1", [(None, "P", "paper.jpg", 50, Y)]),          # Safa's own words on their own card (review 2026-12-05: a quote by someone not on screen gets its own card)
    _seg("n11", [("a", "P", "p_tan_hall22.jpg", 50, ""), ("the", "P", "p_ak_prayer09.jpg", 50, "z1.25"), (None, "P", "p_tan_hammam.jpg", 45, "z1.2")]),
    _seg("n12", [("just", "P", "p_ak_ceil10.jpg", 50, "z1.3"), ("who", "V", "t_friends.mp4@0", 50, ""), ("standing", "P", "p_tan_court22.jpg", 50, ""),
                 (None, "P", "p_tan_hall22.jpg", 50, "")]),
    ("end", [(1, "P", "p_tan_hall22.jpg", 50, "z1.25")]),          # the ending returns to the hook's first picture
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {}
AK = "AGA KHAN TRUST FOR CULTURE"
PC = {"paper.jpg": "",
      "p_tan_hall22.jpg": "YU AW, 2022 &middot; SARVY GERANPAYEH / THE ART NEWSPAPER",
      "p_tan_court22.jpg": "YU AW, HERAT, 2022 &middot; SARVY GERANPAYEH / THE ART NEWSPAPER",
      "p_tan_mikveh22.jpg": "THE MIKVEH, 2022 &middot; SARVY GERANPAYEH / THE ART NEWSPAPER",
      "p_tan_ruin07.jpg": "YU AW, 2007 &middot; ACHCO", "p_tan_hammam.jpg": "THE JEWISH BATHHOUSE, HERAT &middot; ACHCO",
      "p_ak_ceil10.jpg": "YU AW, 2010 &middot; AKTC / SIMON NORFOLK", "p_ak_ceil10b.jpg": "YU AW, 2010 &middot; AKTC / SIMON NORFOLK",
      "p_ak_hall09.jpg": "YU AW, 2009 &middot; AKTC / CHRISTIAN RICHTERS", "p_ak_prayer09.jpg": "YU AW, 2009 &middot; AKTC / CHRISTIAN RICHTERS",
      "p_ak_kids09.jpg": "YU AW, 2009 &middot; " + AK, "p_ak_tiles08.jpg": "YU AW, 2008 &middot; " + AK, "p_ak_roof07.jpg": "YU AW, 2007 &middot; " + AK,
      "p_ak_ruin05.jpg": "YU AW, 2005 &middot; " + AK, "p_ak_vault.jpg": "YU AW &middot; " + AK, "p_ak_plaster.jpg": "YU AW &middot; " + AK,
      "p_cemetery.jpg": "JEWISH CEMETERY, HERAT &middot; WIKIMEDIA COMMONS, PUBLIC DOMAIN",
      "p_genizah.jpg": "AFGHAN GENIZAH LETTER &middot; NATIONAL LIBRARY OF ISRAEL",
      "p_jam2.jpg": "GHOR PROVINCE &middot; AHMADELHAN, CC BY-SA 4.0", "p_jam3.jpg": "GHOR PROVINCE &middot; AHMADELHAN, CC BY-SA 4.0",
      "simintov-everman-kabul-synagogue-2005.jpg": "ZABLON SIMINTOV, KABUL, 2005 &middot; GEORGECARLINN, CC0",
      "simintov-shofar-cover.jpg": "OMAR SOBHANI / REUTERS VIA RFE/RL",
      "simintov-prayer-book-kabul-2009-getty.jpg": "KABUL, 2009 &middot; PAULA BRONSTEIN / GETTY VIA JTA",
      "simintov-room-passover-matzos-kabul-afp.jpg": "AFP VIA YNET",
      "simintov-mezuzah-ashdod-2026-jdn.jpg": "ASHDOD &middot; JDN"}
_CR = {"t_": "HERAT &middot; TRT AVAZ, 2014", "r_": "KABUL &middot; REUTERS, 2013", "a_": "KABUL SYNAGOGUE &middot; AFP, 2021"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
PC.update({"voa_syn.mp4@0": "KABUL SYNAGOGUE, 2021 &middot; VOICE OF AMERICA", "afp_pack.mp4@0": "KABUL, APRIL 2021 &middot; AFP",
           "u_frag.mp4@0": "MANUSCRIPT FRAGMENT &middot; VIA UNPACKED / OPENDOR MEDIA",
           "u_fam.mp4@0": "AFGHAN JEWISH FAMILIES &middot; VIA UNPACKED / OPENDOR MEDIA", "r_kabul2.mp4@0": "KABUL &middot; REUTERS, 2013"})
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a boom on the synagogue's name, thin under the backstory, a boom on Simintov's name, near drop-out under the
# leaving and the decay (n7 "he left" ... n8 water), a gap and the FULL return on the turn ("Then came the plan"), low under the quote,
# dead stop on the last word.
MUSIC_CUES = [("boom", "n1@Yu"), ("thin", "n2", "n4.end"), ("boom", "n5@Zablon"), ("level", "n6", -3), ("drop", "n8@Later", "n8.end"),
              ("gap", "n9", 0.3), ("return", "n9", 0), ("level", "n10", -4), ("level", "q1", -6), ("level", "n11", -5), ("level", "n12", -3), ("cut", "n12.end")]
MUSIC_AUTO = True
GEO = {}
