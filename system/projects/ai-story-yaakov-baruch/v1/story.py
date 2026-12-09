# RABBI YAAKOV BARUCH (Tondano, North Sulawesi, Indonesia) - AI explainer V1 (2026-12-07), built to ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md
# (+ BUILD-BRIEF-2026-12-05 UPDATE 2 and 3: rolefont, SA yellow cards, GRADE, IMPACTS, SNAPCUTS, PACE, the glitch gate).
# Fact ledger + sources: script.md. Footage/research: C:/Users/taldo/claude-work/yaakov-baruch/ (dl/ sources, raw/ Commons photos +
# _credits.tsv, tx/ Groq transcripts, tools/ sheet/shot/rms scripts, sh/ contact sheets).
# Low-resolution photos (the 2011 synagogue, c.1875 Tondano, his own 2019/2021 photos) run as 16:9 strips, not blown up full-bleed.
# PICTURES (nothing cleared, every source credited on screen): AFP "In Muslim Indonesia, tiny Jewish community lives on" (27 Apr 2017,
# Dailymotion x5jvbot), DW "Why is Indonesia's first-ever Holocaust Museum sparking backlash?" (17 Feb 2022, Dailymotion x87z4dt),
# VOA Indonesia "Gak Biasa: Yahudi di Indonesia" (21 Jul 2022, voaindonesia.com/a/6666124 - a US-government broadcaster), Wikimedia
# Commons photos (CC BY-SA / CC0 / public domain, credited). No AI images.
# HIS OWN VOICE: m1 English (AFP 2017), on camera in sync as a 16:9 strip; m2 Indonesian (DW 2022) with DW's own English subtitle as the
# caption (timed evenly over his speech), played over silent pictures of him (DW's close-up would put the caption on his glasses).
# VOA's interviews were NOT used as bites: VOA mixed a music bed under them (-25 dB between words) that would fight our bed.
# SENSITIVITY: no politics, no Israel/Gaza talk, nothing from the 2022 backlash coverage on screen (DW/VOA shots with protest or
# criticism captions, the MUI official and the comment screenshots are skipped); no atrocity archive pictures (VOA 784-800 s, 825-844 s
# skipped) - the Holocaust is told with the museum's own panels and his family's memory.
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "In the country with the most Muslims on Earth, there is only one synagogue."),
     ("h2", "And the rabbi who runs it grew up with a Muslim mother and a Christian father."),
     ("h3", "This is Yaakov Baruch."),
     ("n1", "As a schoolboy in North Sulawesi, Indonesia, he learned a family secret from his grandmother."),
     ("n2", "She was Jewish, and the family's roots went back to the Netherlands."),
     ("n3", "So he started studying Judaism."),
     ("n4", "In 2004, he opened a synagogue in the town of Tondano."),
     ("n5", "His neighbours there are mostly Christian, and he says they look out for it."),
     ("n6", "One Ramadan, he invited Muslims to break their fast inside the synagogue."),
     ("n7", "Then, in 2022, he opened Southeast Asia's first Holocaust museum, at his synagogue."),
     ("n8", "It remembers his grandmother's family, who died in the Holocaust."),
     ("n9", "But he says the lesson is for everyone."),
     ("n10", "Today, about three dozen people pray with him, in a country of over 280 million."),
     ("n11", "His whole message fits in one line.")]
D = "C:/Users/taldo/claude-work/yaakov-baruch/dl/"
AFP, DW, VOA = D + "dm_x5jvbot.mp4", D + "dm_x87z4dt.mp4", D + "voa_6666124.mp4"          # AFP 1280x720 25p; DW 1280x720 25p; VOA 1920x1080 25p
MI = "minterpolate=fps=30:mi_mode=mci"          # 25 fps sources -> 30 without a repeated frame every 6th (LESSONS 2026-12-06)


def A9(x):          # AFP full-height 9:16
    return f"crop=404:720:{x}:0,{MI}"


def D9(x, h=560):          # DW: rows above its bottom-left captions / subtitles
    w = int(round(h * 9 / 16 / 2)) * 2
    return f"crop={w}:{h}:{x}:0,{MI}"


def V9(x, h=1080, y=0):          # VOA: full height, or rows above its burned subtitles (h 820); logos at top-left (x<300,y<170) + bottom-right (x>1640,y>900)
    w = int(round(h * 9 / 16 / 2)) * 2
    return f"crop={w}:{h}:{x}:{y},{MI}"


# BITES (edges from Groq word timings + 20-40 ms RMS reads, tx/afp2017.json, tx/dw_rabbi.json):
#  m2 DW 2022, Indonesian: silence (DW's own edit, -180 dB) before 96.46, "...sejak kini" ends 106.30, next word "ini" 106.66 -> sound
#     96.34-106.52. Caption = DW's English subtitle on that shot, verbatim. Picture = his close-up 95.65-105.05 (DW cuts to the menorah at
#     105.05), cropped above DW's subtitles and right of its name chip; we cut away to his menorah shot before 105.0.
#  m1 AFP 2017, English: room tone -60 dB before "We" (onset 85.88) -> in 85.76; "bad." decays by 91.86, AFP narrator from 92.42 -> out 92.32.
#     Picture = the same interview shot, which AFP cuts at 91.81 -> picture range ends 91.75; the edit leaves the face at "or" (rel 5.0 s).
ON = {"m2": (DW, [(96.34, 106.52)], (96.34, 105.00), "crop=320:568:616:0," + MI),
      "m1": (AFP, [(85.76, 92.32)], (85.76, 91.75), MI)}          # full 16:9 frame -> shown as a STRIP above the middle caption (no caption on his face)
BITELANG = {"m2": "id", "m1": "en"}
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
CLIPS = {
    # AFP 2017 (shots: 0-5.37 ext, 5.37-9.09 star rail, 9.09-13.01 through the star, 13.01-22.93 interview, 22.93-26.73 street, 33.41-36.73
    # drivers, 47.17-51.37 Torah, 51.37-56.29 ark, 66.97-77.73 tallit x3, 77.73-91.81 interview)
    "a_ext": (AFP, 0.30, 5.20, 1.0, A9(520)),
    "a_star": (AFP, 5.60, 8.90, 1.0, A9(438)),
    "a_through": (AFP, 9.25, 12.85, 1.0, MI),          # 16:9 strip (his face would sit under the middle caption in a 9:16 crop)
    "a_int1": (AFP, 13.15, 14.40, 1.0, MI),          # 16:9 strip; AFP's lower third appears at ~15.0
    "a_street": (AFP, 23.10, 26.55, 1.0, A9(438)),
    "a_torah": (AFP, 47.35, 51.20, 1.0, A9(438)),
    "a_ark": (AFP, 51.55, 56.10, 1.0, A9(438)),
    "a_tallit": (AFP, 67.15, 70.00, 1.0, A9(438)),
    "a_tallit2": (AFP, 70.35, 73.75, 1.0, A9(438)),
    "a_tallit3": (AFP, 74.10, 77.55, 1.0, A9(438)),
    # DW 2022 (captions bottom-left; "Tondano, North Sulawesi" tag top-right 4-8 s)
    "d_door": (DW, 1.60, 2.40, 1.0, D9(500)),
    "d_ext": (DW, 15.10, 16.55, 1.0, D9(480)),
    "d_meno": (DW, 23.90, 25.10, 1.0, D9(480)),
    "d_crowd": (DW, 72.15, 73.30, 1.0, D9(480)),
    "d_point": (DW, 71.25, 72.00, 1.0, D9(480)),
    "d_kids": (DW, 51.65, 52.65, 1.0, D9(480)),
    "d_annef": (DW, 135.10, 136.00, 1.0, D9(480)),
    "d_rabbimeno": (DW, 105.10, 111.40, 1.0, D9(560)),
    # VOA Indonesia 2022, 1920x1080
    "v_baby": (VOA, 69.40, 74.00, 1.0, "crop=1340:754:300:66," + MI),          # 16:9 strip above VOA's subtitles, inside both VOA marks
    "v_teff": (VOA, 163.50, 171.20, 1.0, V9(660)),
    "v_teff2": (VOA, 182.00, 186.00, 1.0, V9(660)),
    "v_road": (VOA, 236.90, 240.30, 1.0, V9(660, 820)),
    "v_extwide": (VOA, 240.70, 244.40, 1.0, V9(900, 820)),
    "v_door": (VOA, 248.70, 253.40, 1.0, V9(660)),
    "v_torah": (VOA, 335.60, 339.20, 1.0, V9(660)),          # VOA prints a price over it from ~340
    "v_ext2": (VOA, 387.10, 391.50, 1.0, V9(660)),
    "v_gate": (VOA, 391.90, 395.10, 1.0, V9(660)),
    "v_yenny": (VOA, 408.95, 412.10, 1.0, V9(700)),          # full height: her chin sits at ~0.39, above the caption line
    "v_visitors": (VOA, 426.40, 430.70, 1.0, V9(660)),
    "v_shab2": (VOA, 440.40, 445.20, 1.0, V9(660, 820)),
    "v_shab": (VOA, 455.10, 461.00, 1.0, V9(660)),
    "v_int": (VOA, 536.90, 542.40, 1.0, V9(660)),
    "v_meal": (VOA, 768.60, 770.60, 1.0, V9(660)),          # Reuters pictures inside VOA's film: the shared table (no faces); x 660-1268 = clear of the VOA/Reuters/GAK marks
    "v_meal2": (VOA, 771.00, 773.10, 1.0, V9(560, 750, 280)),          # rows 280-1030: faces above the caption line
    "v_mus_in": (VOA, 801.10, 806.80, 1.0, V9(660, 820)),
    "v_mus_walk": (VOA, 810.70, 813.60, 1.0, V9(660, 820)),
    "v_annef": (VOA, 844.40, 851.20, 1.0, V9(660)),
    "v_hijab": (VOA, 1034.00, 1036.30, 1.0, "crop=1340:754:300:160," + MI),          # a 16:9 strip of the whole group, inside both VOA marks
    "v_int2": (VOA, 1088.00, 1090.30, 1.0, V9(660)),
    "v_cong": (VOA, 1107.90, 1113.70, 1.0, V9(660)),
}
SEQ = [("h1", .05), ("h2", .05), ("h3", .12), ("n1", .08), ("n2", .08), ("n3", .06), ("n4", .08), ("n5", .08), ("n6", .08), ("n7", .08),
       ("n8", .06), ("n9", .25), ("m2", .25), ("n10", .08), ("n11", .25), ("m1", .05)]
TEXT = {
    "h1": "In the country | with the most Muslims | on Earth, | there is | only one synagogue.",
    "h2": "And the rabbi | who runs it | grew up | with a Muslim mother | and a Christian father.",
    "h3": "This is | Yaakov Baruch.",
    "n1": "As a schoolboy | in North Sulawesi, | Indonesia, | he learned | a family secret | from his grandmother.",
    "n2": "She was Jewish, | and the family's roots | went back | to the Netherlands.",
    "n3": "So he started | studying Judaism.",
    "n4": "In 2004, | he opened | a synagogue | in the town | of Tondano.",
    "n5": "His neighbours there | are mostly Christian, | and he says | they look out | for it.",
    "n6": "One Ramadan, | he invited Muslims | to break their fast | inside | the synagogue.",
    "n7": "Then, in 2022, | he opened | Southeast Asia's | first | Holocaust museum, | at his synagogue.",
    "n8": "It remembers | his grandmother's family, | who died | in the Holocaust.",
    "n9": "But he says | the lesson | is for everyone.",
    # m2: DW's English subtitle, laid over his 20 Indonesian words (Groq, words.json) one unit per word ("&nbsp;" keeps a phrase one unit, "~" phrases are
    # silent spacers), so each English phrase starts on the Indonesian word it translates: bukan hanya antisemitisme / tapi / islamofobia /
    # anti kristen / anti hindu / budha / itu harus kita lawan / sejak dini.
    "m2": "Not&nbsp;only | ~x x x x x | anti-Semitism, | but&nbsp;also | Islamophobia, | anti-Christian | or&nbsp;anti-Hindu, | anti-Buddhist&nbsp;beliefs. | ~x x | We&nbsp;have&nbsp;to&nbsp;fight&nbsp;those | ~x x x | from&nbsp;the&nbsp;beginning. | ~x",
    "n10": "Today, | about three dozen people | pray with him, | in a country | of over 280 million.",
    "n11": "His whole message | fits in one line.",
    "m1": "We cannot choose | our race, | but we can choose | to be good | or to be bad.",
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
END_HOLD = 1.6          # the synagogue from the hook holds after his last word (the gold SA outro is appended after the render)
WHO = {"m2": "RABBI YAAKOV BARUCH", "m1": "RABBI YAAKOV BARUCH"}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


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


PLAN = [
    _seg("h1", [("most", "P", "p_istiq.jpg", 50, "hit"), ("on", "P", "p_mosque.jpg", 50, ""), ("only", "V", "a_star.mp4@0.3", 50, ""),
                (None, "V", "a_ext.mp4@0.3", 50, "")]),          # the most Muslims -> a rabbi behind a Star of David -> the synagogue
    _seg("h2", [("grew", "V", "a_through.mp4@0.3", "strip", ""), ("with", "V", "v_baby.mp4@0.3", "strip", ""), ("and", "P", "p_manado.jpg", 50, ""),
                (None, "P", "p_kakas.jpg", 50, "")]),
    _seg("h3", [(0.56, "V", "v_door.mp4@0.5", 50, ""), (0.78, "V", "a_int1.mp4@0.1", "strip", "hit"), (1.00, "V", "v_int.mp4@0.5", 50, ""),
                (1.22, "P", "p_rabbi01.jpg", 70, ""), (None, "P", "p_peres.jpg", "strip", "")]),          # 4 portraits on the name (FOUNDED)
    _seg("n1", [("in", "V", "v_baby.mp4@2.0", "strip", ""), ("indonesia", "P", "p_lake2.jpg", 50, ""), ("learned", "P", "p_tdn.jpg", 50, "flag:id@Indonesia"),
                ("from", "V", "a_torah.mp4@0.4", 50, ""), (None, "P", "p_tisha.jpg", "strip", "")]),
    _seg("n2", [("and", "V", "d_meno.mp4@0.1", 50, ""), ("went", "P", "p_tropen.jpg", "strip", ""), (None, "P", "p_esnoga.jpg", 50, "flag:nl@Netherlands")]),
    _seg("n3", [("studying", "V", "v_teff.mp4@4.8", 50, ""), (None, "V", "v_torah.mp4@0.8", 50, "")]),
    _seg("n4", [("he", "P", "paper.jpg", 50, Y), ("in", "P", "p_ohel.jpg", "strip", ""), ("of", "V", "v_road.mp4@0.2", 50, ""), (None, "P", "p_lake1.jpg", 50, "")]),
    _seg("n5", [("are", "V", "v_extwide.mp4@0.2", 50, ""), ("and", "V", "a_street.mp4@0.3", 50, ""), ("they", "P", "p_kakas.jpg", 40, ""),
                (None, "V", "v_yenny.mp4@0.3", 50, "")]),          # Yenny Mamengko, the synagogue's Christian neighbour (VOA)
    _seg("n6", [("he", "V", "v_meal2.mp4@0.1", 50, ""), ("to", "V", "v_visitors.mp4@0.3", 50, ""), ("inside", "V", "v_meal.mp4@0.1", 50, ""),
                (None, "V", "a_star.mp4@1.5", 50, "")]),
    _seg("n7", [("he", "P", "paper.jpg", 50, Y), ("museum", "V", "v_mus_in.mp4@0.3", 50, ""), ("at", "V", "d_point.mp4@0.0", 50, ""),
                ("synagogue", "V", "v_gate.mp4@0.3", 50, ""), (None, "V", "v_door.mp4@1.4", 50, "")]),
    _seg("n8", [("who", "V", "v_mus_walk.mp4@0.2", 50, ""), ("holocaust", "V", "d_kids.mp4@0.05", 50, ""), (None, "V", "v_annef.mp4@1.0", 50, "")]),
    _seg("n9", [("the", "V", "d_annef.mp4@0.0", 50, ""), (None, "V", "v_hijab.mp4@0.1", "strip", "")]),
    _seg("m2", [(2.9, "V", "d_rabbimeno.mp4@0.2", 50, ""), (5.1, "V", "v_visitors.mp4@2.0", 50, ""), (6.2, "P", "p_cath.jpg", 50, ""),
                (8.1, "V", "v_mus_in.mp4@2.5", 50, ""), (None, "V", "a_ark.mp4@0.3", 50, "")]),          # his voice over pictures of him that do not talk (no false lip sync): DW's 9:16 crop of his close-up put the middle caption on his glasses, and its 16:9 frame carries DW's name chip + subtitles
    _seg("n10", [("three", "V", "v_shab.mp4@0.5", 50, ""), ("pray", "V", "v_cong.mp4@0.3", 50, ""), ("in", "V", "a_tallit.mp4@0.3", 50, ""),
                 ("of", "P", "p_lake3.jpg", 50, ""), (None, "P", "p_istiq.jpg", 50, "count:cap|over|0..280|_million")]),
    _seg("n11", [("fits", "V", "a_tallit3.mp4@0.3", 50, ""), (None, "V", "v_int.mp4@2.0", 50, "")]),
    _seg("m1", [(4.92, "V", "b_m1_0.mp4@=", "strip", ""), (None, "V", "a_ext.mp4@2.0", 50, "")]),          # the hook's synagogue comes back on "or to be bad"
    ("end", [(1, "V", "v_ext2.mp4@0.3", 50, "")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"m2": "DW, 2022", "m1": "AFP, 2017"}
PC = {"paper.jpg": "",
      "p_istiq.jpg": "ISTIQLAL MOSQUE, JAKARTA &middot; AISHA TANDUK, CC BY-SA 4.0",
      "p_mosque.jpg": "SOUTH BOLAANG MONGONDOW, N. SULAWESI &middot; PUBLIC DOMAIN",
      "p_manado.jpg": "MASJID RAYA, MANADO &middot; SI GAM, CC BY-SA 4.0",
      "p_kakas.jpg": "KAKAS, MINAHASA &middot; SUNDAWN, CC BY-SA 4.0",
      "p_lake1.jpg": "LAKE TONDANO &middot; SUNDAWN, CC BY-SA 4.0",
      "p_lake2.jpg": "LAKE TONDANO &middot; SUNDAWN, CC BY-SA 4.0",
      "p_tdn.jpg": "TONDANO &middot; SUNDAWN, CC BY-SA 4.0",
      "p_lake3.jpg": "LAKE TONDANO &middot; THEAPRILSEVENTEEN, CC BY-SA 4.0",
      "p_ohel.jpg": "THE FIRST SYNAGOGUE BUILDING, 2011 &middot; ISA ANSHAR JUSUF, CC BY-SA 4.0",
      "p_tisha.jpg": "SHA&rsquo;AR HASHAMAYIM &middot; YAAKOV BARUCH, CC BY-SA 4.0",
      "p_esnoga.jpg": "PORTUGUESE SYNAGOGUE, AMSTERDAM &middot; TXLLXT TXLLXT, CC BY-SA 4.0",
      "p_tropen.jpg": "TONDANO, c.1875 &middot; TROPENMUSEUM, CC BY-SA 3.0",
      "p_cath.jpg": "JAKARTA CATHEDRAL &middot; AISHA TANDUK, CC BY-SA 4.0",
      "p_rabbi01.jpg": "YAAKOV BARUCH &middot; EZRAABRAHAM, CC BY-SA 4.0",
      "p_peres.jpg": "TONDANO, 2019 &middot; YAAKOV BARUCH, CC BY-SA 4.0"}
_CR = {"a_": "AFP, 2017", "d_": "DW, 2022", "v_": "VOA INDONESIA, 2022"}
_CR_MEAL = "REUTERS &middot; VIA VOA INDONESIA"
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
PC["v_meal.mp4@0"] = PC["v_meal2.mp4@0"] = _CR_MEAL
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a boom on his name, thin under the backstory (grandmother, Dutch roots), back on the synagogue (n4), a riser into the
# museum year, the bed CUT under his DW words so his voice plays dry, back for the community, out again under his last line and the end.
MUSIC_CUES = [("level", "h1", -3), ("boom", "h3@Yaakov"), ("thin", "n1", "n3.end"), ("level", "n4", -6), ("sub", "n4@2004"), ("riser", "n7", 1.0),
              ("sub", "n7@2022"), ("cut", "n9.end"), ("return", "n10", -6), ("level", "n11", -8), ("cut", "n11.end")]
MUSIC_AUTO = False
GEO = {}
