# Women in Afghanistan and Iran - what these governments' laws do to women. AI explainer V1, 2026-12-05/06.
# Brief: system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md + UPDATE + UPDATE 2 (FOUNDED: rolefont captions, SA yellow cards,
# GRADE / IMPACTS / SNAPCUTS / PACE). Facts + sources + dates: script.md. Research + downloads: A:/CLAUDE WORK/women-af-ir/.
# SAFETY (brief): faces shown are only women who chose to speak publicly (Fazila Soroush on DW, Narges Mohammadi, Mahsa Amini's
# widely published photos, the exiled Afghan national team at a FIFA event). Every other woman inside Afghanistan/Iran is from
# behind, far away, or fully covered. No violence, no injuries, no politicians' faces, no war, no Israel angle. Afghanistan gets
# a MAP WITHOUT A FLAG (no neutral, certain flag); Iran gets its official flag; Egypt its flag.
# Sources: FRANCE 24 / DW / AFP / euronews / beIN news reports via Dailymotion (YouTube refused automated downloads), short
# excerpts, credited on every shot. Three proof clippings recreate real headlines word for word (fxsrc/*.json).
import os
CW = "A:/CLAUDE WORK/women-af-ir/clips/"          # 1080p downloads (Dailymotion, 2026-12-05)
if not os.path.exists(CW + "x8qd5n7.mp4"):          # A: was unmounted during the build (2026-12-06): the 480p/288p copies of the SAME ids
    CW = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/waf/clips/"
FX = "fxsrc/"
B = "\\,"          # an escaped comma inside an ffmpeg expression


def V(cx, top=0.0, hf=1.0):          # a full-bleed 9:16 window, any source size: hf of the height from top, centred on cx of the width
    return f"crop=trunc(ih*{hf}*9/16/2)*2:trunc(ih*{hf}/2)*2:min(max(iw*{cx}-ow/2{B}0){B}iw-ow):ih*{top}"


def S16(cx, top=0.0, hf=1.0):          # a 16:9 window for "strip" shots (letterbox on black)
    return f"crop=trunc(ih*{hf}*16/9/2)*2:trunc(ih*{hf}/2)*2:min(max(iw*{cx}-ow/2{B}0){B}iw-ow):ih*{top}"


def K(i):
    return CW + i + ".mp4"


PREP_VF = "scale=-2:1080:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"
CAPBLUR = False
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
CUTTICK = -12
END_HOLD = 1.2
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "In Afghanistan, a girl's school ends at grade six."),
     ("h2", "Next door in Iran, a woman died after police arrested her over her headscarf."),
     ("n1", "In 2021, the Taliban took back power. Girls' high schools stayed shut."),
     ("n2", "In December 2022, universities closed to women."),
     ("n6", "Muslim scholars push back. Egypt's Al-Azhar said the ban goes against Islamic law."),
     ("n3", "The bans kept coming. Parks. Gyms. Beauty salons. Aid jobs. Nursing school."),
     ("n4", "A 2024 law says a woman's voice shouldn't be heard in public."),
     ("n5", "Today, 2.4 million girls are out of school. No other country does this."),
     ("n7", "In Iran, covering your hair has been the law since the 1980s."),
     ("n8", "Her name was Mahsa Amini. She was 22. The UN later called her death unlawful."),
     ("n9", "Women answered with three words."),
     ("n10", "The state answered with street cameras to catch unveiled women."),
     ("n11", "Narges Mohammadi won the Nobel Peace Prize in 2023, from a prison cell."),
     ("n13", "But girls still learn, in secret schools."),
     ("n14", "In Tehran this year, AP found women at cafés, hair uncovered. The law hasn't changed."),
     ("n15", "And in June, Afghanistan's women's team played football again, from exile."),
     ("n16", "Her school ends at grade six. Her voice doesn't.")]
# Real voices. Edges from 0.1 s RMS reads + Groq (A:/CLAUDE WORK/women-af-ir or the scratch copy: rms.py, tr/).
ON = {"fz": (K("x8qd5n7"), [(55.85, 59.25)], (55.85, 59.75), V(0.43, 0, 0.80)),          # Fazila Soroush, women's rights activist, Kabul (DW, 8 Dec 2023), Dari; DW's subtitle: "Not allowing girls to attend school is equivalent to erasing a nation." Next word 59.45 (cut before it); crop above DW's burned subtitle, clear of the name chip (x > 0.6)
      "wl": (K("x8dtyjw"), [(123.95, 127.35)], (123.95, 127.85), S16(0.5, 0, 0.62))}          # the chant in a Tehran street, Sept 2022 (FRANCE 24, 20 Sept 2022, its own subtitle: "Woman! Life! Freedom!"). Crowd audio 121.8-131.2; strip crop above F24's subtitle line
BITELANG = {"fz": "fa", "wl": "fa"}
CLIPS = {
    # AFGHANISTAN
    "k_aer": (K("x94ovyg"), 0.2, 3.6, 1.0, V(0.50)),          # Kabul from above (F24, Aug 2024)
    "k_bus": (K("x94ovyg"), 4.2, 7.6, 1.0, V(0.40)),          # women in burqas cross a Kabul street, wide
    "k_street": (K("x94ovyg"), 10.2, 13.4, 1.0, V(0.30)),          # women walking away, market street
        "uni_gate": (K("x8gieir"), 5.8, 7.8, 1.0, V(0.50)),          # women queue at Kabul University (Oct 2021, wide; the close masked faces before 5.6 s left out)
    "uni_sign": (K("x8gieir"), 8.4, 12.8, 1.0, V(0.55)),          # Kabul University plaque
    "decree": (K("x8gieir"), 14.2, 23.0, 1.0, V(0.50)),          # the ministry's ban letter, 20 Dec 2022 (F24, 21 Dec 2022)
    "boys": (K("x8v62bs"), 10.2, 16.8, 1.0, V(0.50)),          # boys walking to school, Khost (AFP, Mar 2024: "but only for boys")
    "boys_class": (K("x8v62bs"), 24.2, 27.6, 1.0, V(0.45)),          # boys in class
    "girl_back": (K("x89ay73"), 45.9, 47.95, 1.0, V(0.40)),          # a schoolgirl walks home alone, from behind (F24, 23 Mar 2022)
    "girls_away": (K("x89ay73"), 6.2, 7.8, 1.0, V(0.50)),          # schoolgirls walk away from the gate (backs)
    "corridor": (K("x89ay73"), 80.4, 83.6, 1.0, V(0.50)),          # girls leave down a school corridor (backs)
    "schoolyard": (K("x89ay73"), 90.2, 93.8, 1.0, V(0.50)),          # a schoolyard, wide
    "park_wheel": (K("x8fdlv5"), 18.2, 21.6, 1.0, V(0.75)),          # Kabul amusement park (AFP, 10 Nov 2022)
    "salon_poster": (K("x8mrnrp"), 26.2, 29.6, 1.0, V(0.40, 0, 0.74)),          # the salon poster comes down
    "ngo": (K("x8go53e"), 60.2, 63.6, 1.0, V(0.74, 0, 0.74)),          # a woman at an aid desk, Kabul (F24, 27 Dec 2022); clear of the PiP (left)
    "med_signs": (K("x9acjns"), 34.2, 40.0, 1.0, V(0.50, 0, 0.74)),          # Purple Saturdays: women hold signs, faces covered (AFP, 6 Dec 2024)
    "burqa_view": (K("x9gf670"), 4.6, 5.95, 1.0, V(0.50)),          # the view from under a burqa (AFP, Mar 2025)
    "burqa_stand": (K("x9gf670"), 38.2, 41.0, 1.0, V(0.50, 0, 0.76)),          # a woman in a burqa
    "sc_stairs": (K("x8dejrt"), 114.2, 117.6, 1.0, V(0.45)),          # going in, from behind
    "sc_backs": (K("x8dejrt"), 122.2, 123.8, 1.0, V(0.45)),          # a class from behind
    "sc_write": (K("x8dejrt"), 152.2, 155.6, 1.0, V(0.55)),          # a hand writing in a notebook
    # IRAN
    "ir_mural": (K("x9avacy"), 66.2, 73.8, 1.0, V(0.62, 0, 0.72)),          # Tehran: a woman walks past a flag mural (F24, Dec 2024); clear of the PiP
    "ir_back": (K("x9wmop0"), 6.2, 7.8, 1.0, V(0.50, 0, 0.80)),          # a woman's uncovered hair, from behind (DW, 29 Dec 2025)
    "ir_back2": (K("x9wmop0"), 70.2, 77.6, 1.0, V(0.45, 0, 0.80)),          # the same, a garden
        "ir_walk": (K("x9wmop0"), 20.2, 25.0, 1.0, V(0.62, 0, 0.80)),          # people from behind at a kiosk
        "ir_cafe": (K("x9wmop0"), 90.2, 95.0, 1.0, V(0.50, 0, 0.80)),          # a Tehran café, wide
    "camera": (K("x8k5rqg"), 2.2, 3.8, 1.0, V(0.25, 0, 0.72)),          # a street camera on a pole, Tehran (F24, 17 Apr 2023)
    "protest": (K("x8dtyjw"), 20.2, 24.8, 1.0, V(0.50, 0, 0.78)),          # a march, far and wide (F24, 20 Sep 2022)
    "protest2": (K("x8k5rqg"), 38.2, 46.0, 1.0, V(0.70, 0, 0.75)),          # a crowd, far (F24, Apr 2023 report, archive 2022)
    "m1": (K("x8dtyjw"), 6.2, 9.4, 1.0, V(0.50, 0, 0.75)),          # Mahsa Amini, her widely published photo
    "m2": (K("x95qg60"), 12.2, 15.6, 1.0, V(0.66, 0.06, 0.70)),          # Mahsa Amini, published portrait
    "n_p1": (K("x8om3hq"), 22.2, 25.6, 1.0, V(0.50)),          # Narges Mohammadi portraits (F24, 6 Oct 2023)
    "n_p2": (K("x8om3hq"), 12.2, 15.6, 1.0, V(0.45)),
    "n_p3": (K("x8om3hq"), 0.2, 3.6, 1.0, V(0.40)),
    "n_p4": (K("x8om3hq"), 16.2, 21.0, 1.0, V(0.55)),
    "medal": (K("x8om3hq"), 8.2, 11.6, 1.0, V(0.50)),          # the Nobel medal
    "nyt": (K("x8om3hq"), 72.2, 75.6, 1.0, S16(0.5, 0.05, 0.9)),          # her NYT op-ed from prison, 16 Sep 2023 ("The More They Lock Us Up, the Stronger We Become")
    # THE TEAM IN EXILE (FIFA Unites, Morocco, Oct 2025 - beIN / FIFA pictures)
    "team1": (K("x9sy7nc"), 16.2, 19.6, 1.0, V(0.15, 0.05, 0.78)),          # players celebrating, left of the group (FIFA's president, centre, cropped out)
    "team2": (K("x9sy7nc"), 16.2, 19.6, 1.0, V(0.86, 0.05, 0.78)),          # players, right of the group
    # PROOF CLIPPINGS (fx/clipping.py, real headlines, words untouched)
    "c_azhar": (FX + "clip_azhar.mp4", 0, 3.8, 1.0),
    "c_unesco": (FX + "clip_unesco.mp4", 0, 2.6, 1.0),
    "c_un": (FX + "clip_un.mp4", 0, 2.8, 1.0)}
SEQ = [("fz", .10), ("h1", .05), ("h2", .15), ("n1", .05), ("n2", .05), ("n6", .10), ("n3", .05), ("n4", .05), ("n5", .20),
       ("n7", .05), ("n8", .15), ("n9", .05), ("wl", .10), ("n10", .05), ("n11", .25), ("n13", .05), ("n14", .05), ("n15", .05), ("n16", .05)]
WHO = {"fz": "FAZILA SOROUSH, ACTIVIST"}
TEXT = {
    "fz": "Not allowing girls | to attend school | is equivalent | to erasing a nation.",
    "h1": "In Afghanistan, | a girl&rsquo;s school | ends at | grade six.",
    "h2": "Next door in Iran, | a woman died | after police | arrested her | over her headscarf.",
    "n1": "In 2021, | the Taliban | took back power. | Girls&rsquo; high schools | stayed shut.",
    "n2": "In December 2022, | universities | closed to women.",
    "n6": "Muslim scholars | push back. | Egypt&rsquo;s Al-Azhar | said the ban | goes against | Islamic law.",
    "n3": "The bans | kept coming. | Parks. | Gyms. | Beauty salons. | Aid jobs. | Nursing school.",
    "n4": "A 2024 law | says a woman&rsquo;s voice | shouldn&rsquo;t be heard | in public.",
    "n5": "Today, | 2.4 million girls | are out of school. | No other country | does this.",
    "n7": "In Iran, | covering your hair | has been the law | since the 1980s.",
    "n8": "Her name was | Mahsa Amini. | She was 22. | The UN later | called her death | unlawful.",
    "n9": "Women answered | with three words.",
    "wl": "Woman. | Life. | Freedom.",
    "n10": "The state answered | with street cameras | to catch | unveiled women.",
    "n11": "Narges Mohammadi | won the Nobel | Peace Prize | in 2023, | from a prison cell.",
    "n13": "But girls | still learn, | in secret schools.",
    "n14": "In Tehran this year, | AP found women | at caf&eacute;s, | hair uncovered. | The law | hasn&rsquo;t changed.",
    "n15": "And in June, | Afghanistan&rsquo;s | women&rsquo;s team | played football again, | from exile.",
    "n16": "Her school ends | at grade six. | Her voice | doesn&rsquo;t.",
}
F24, DW, AFP, EN, BEIN = "FRANCE 24", "DW", "AFP", "EURONEWS", "BEIN SPORTS / FIFA"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"fz": DW + " &middot; DEC 2023", "wl": F24 + " &middot; SEPT 2022"}
CR = {"k_aer": F24 + " &middot; 2024", "k_bus": F24 + " &middot; 2024", "k_street": F24 + " &middot; 2024",
      "uni_gate": F24 + " &middot; 2022", "uni_sign": F24 + " &middot; 2022", "decree": F24 + " &middot; DEC 2022",
      "boys": AFP + " &middot; 2024", "boys_class": AFP + " &middot; 2024", "boys_write": AFP + " &middot; 2024",
      "girl_back": F24 + " &middot; 2022", "girls_away": F24 + " &middot; 2022", "corridor": F24 + " &middot; 2022", "schoolyard": F24 + " &middot; 2022",
      "park_wheel": AFP + " &middot; 2022", "park_empty": AFP + " &middot; 2022", "park_women": AFP + " &middot; 2022",
      "med_signs": AFP + " &middot; DEC 2024", "burqa_view": AFP + " &middot; 2025", "burqa_shop": AFP + " &middot; 2025",
      "burqa_stand": AFP + " &middot; 2025", "burqa_sew": AFP + " &middot; 2025", "dw_walk": DW + " &middot; 2023",
      "ir_mural": F24 + " &middot; 2024", "ir_back": DW + " &middot; DEC 2025", "ir_back2": DW + " &middot; DEC 2025",
      "ir_walk": DW + " &middot; DEC 2025", "ir_cafe": DW + " &middot; DEC 2025",
      "camera": F24 + " &middot; 2023", "protest": F24 + " &middot; SEPT 2022", "protest2": F24 + " &middot; ARCHIVE",
      "m1": F24, "m2": F24 + " &middot; FARS", "m3": F24 + " &middot; FAMILY PHOTO",
      "n_p1": F24, "n_p2": F24, "n_p3": F24, "n_p4": F24, "medal": F24, "nyt": F24 + " &middot; NYT, SEPT 2023",
      "salon_poster": F24 + " &middot; 2023", "ngo": F24 + " &middot; DEC 2022",
      "sc_stairs": F24 + " &middot; 2022", "sc_backs": F24 + " &middot; 2022", "sc_write": F24 + " &middot; 2022",
      "team1": BEIN + " &middot; OCT 2025", "team2": BEIN + " &middot; OCT 2025",
      "c_azhar": "", "c_unesco": "", "c_un": ""}
PC = {"paper.jpg": ""}
for c_, cr_ in CR.items():
    PC[f"{c_}.mp4@0"] = cr_
Y = "wcard:#FACC27"          # Social Accords yellow card; the running caption prints dark on it
PLAN = [
    ("fz", [(1, "V", "b_fz_0.mp4@0", 50, "")]),          # cold open: ONE camera shot of her saying it
    ("h1", [(-0.85, "P", "paper.jpg", 50, "geo:AFGHANISTAN"), (-0.75, "V", "girl_back.mp4@0", 50, ""), (-0.6, "V", "girls_away.mp4@0", 50, ""),
            (1, "P", "paper.jpg", 50, Y)]),
    ("h2", [(-1.05, "P", "paper.jpg", 50, "geo:IRAN flag:ir@Iran"), (-1.0, "V", "m1.mp4@0.3", 50, ""), (-0.9, "V", "ir_back.mp4@0", 50, ""),
            (1, "V", "ir_mural.mp4@0.5", 50, "")]),
    ("n1", [(-0.7, "P", "paper.jpg", 50, Y), (-1.1, "V", "k_aer.mp4@0.4", 50, ""), (-0.9, "V", "boys.mp4@0.5", 50, ""), (-0.8, "V", "boys_class.mp4@0.3", 50, ""),
            (1, "V", "corridor.mp4@1.6", 50, "")]),
    ("n2", [(-1.25, "P", "paper.jpg", 50, Y), (-0.8, "V", "uni_sign.mp4@0.5", 50, ""), (-0.75, "V", "uni_gate.mp4@0.2", 50, ""), (1, "V", "decree.mp4@1.0", 50, "")]),
    ("n6", [(-1.4, "V", "uni_sign.mp4@2.4", 50, ""), (1, "V", "c_azhar.mp4@0", 50, "nocap flag:eg@Egypt's")]),
    ("n3", [(-1.05, "V", "k_street.mp4@0.3", 50, ""), (-0.55, "V", "park_wheel.mp4@0.4", 50, ""), (-0.5, "P", "paper.jpg", 50, Y),
            (-0.75, "V", "salon_poster.mp4@0.3", 50, ""), (-0.65, "V", "ngo.mp4@0.3", 50, ""), (1, "V", "med_signs.mp4@0.5", 50, "")]),
    ("n4", [(-0.75, "P", "paper.jpg", 50, Y), (-0.9, "V", "burqa_stand.mp4@0.2", 50, ""), (-0.95, "V", "burqa_view.mp4@0", 50, ""),
            (1, "V", "k_bus.mp4@0.4", 50, "")]),
    ("n5", [(-0.5, "V", "corridor.mp4@0.3", 50, ""), (-1.3, "V", "girls_away.mp4@0.1", 50, "count:cap||0..2.4|_million"), (-0.8, "V", "schoolyard.mp4@0.4", 50, ""),
            (1, "V", "c_unesco.mp4@0", 50, "nocap")]),
    ("n7", [(-0.9, "V", "ir_mural.mp4@2.0", 50, ""), (-0.95, "V", "ir_back2.mp4@0.3", 50, ""), (-0.8, "V", "ir_walk.mp4@0.3", 50, ""), (1, "P", "paper.jpg", 50, Y)]),
    ("n8", [(-0.3, "V", "m2.mp4@0.2", 50, "hit"), (-0.3, "V", "m1.mp4@0.2", 50, ""), (-0.3, "V", "m2.mp4@1.0", 50, ""), (-0.35, "V", "m1.mp4@1.4", 50, ""),
            (-1.0, "V", "m2.mp4@1.4", 50, "z1.3"), (1, "V", "c_un.mp4@0", 50, "nocap")]),
    ("n9", [(-1.0, "V", "protest.mp4@0.4", 50, ""), (1, "V", "protest2.mp4@1.0", 50, "")]),
    ("wl", [(1, "V", "b_wl_0.mp4@0", "strip", "")]),
    ("n10", [(-1.3, "V", "camera.mp4@0", 50, ""), (-0.9, "V", "ir_walk.mp4@2.0", 50, ""), (1, "V", "ir_back2.mp4@3.5", 50, "")]),
    ("n11", [(-0.22, "V", "n_p1.mp4@0.3", 50, "hit"), (-0.22, "V", "n_p2.mp4@0.3", 50, ""), (-0.22, "V", "n_p3.mp4@0.3", 50, ""), (-0.22, "V", "n_p4.mp4@0.3", 50, ""),
             (-1.3, "V", "medal.mp4@0.3", 50, ""), (-0.75, "P", "paper.jpg", 50, Y), (1, "V", "nyt.mp4@0.3", "strip", "nocap")]),
    ("n13", [(-0.8, "V", "sc_stairs.mp4@0.3", 50, ""), (-0.9, "V", "sc_backs.mp4@0.1", 50, ""), (1, "V", "sc_write.mp4@0.3", 50, "")]),
    ("n14", [(-1.2, "V", "ir_walk.mp4@3.2", 50, ""), (-1.2, "V", "ir_cafe.mp4@0.4", 50, ""), (-1.0, "V", "ir_back.mp4@0.2", 50, ""), (-0.9, "V", "ir_back2.mp4@5.5", 50, ""),
             (1, "V", "ir_mural.mp4@4.0", 50, "")]),
    ("n15", [(-0.75, "P", "paper.jpg", 50, Y), (-1.4, "V", "team2.mp4@0.3", 50, ""), (1, "V", "team1.mp4@1.6", 50, "")]),
    ("n16", [(-0.85, "V", "girl_back.mp4@1.0", 50, ""), (-0.75, "V", "schoolyard.mp4@2.0", 50, ""), (1, "V", "med_signs.mp4@1.5", 50, "")]),          # "Her voice doesn't": Purple Saturdays women holding their signs
    ("end", [(1, "V", "med_signs.mp4@3.4", 50, "")]),
]
# Sound (brief: restrained, no booms on painful facts; impacts only on dates/turns): the bed full under the hook, thin under the
# Afghanistan bans, near drop-out under Mahsa Amini and the UN finding, a breath before the chant, back up on "But girls still
# learn" (the turn), dead stop on the last word.
MUSIC_CUES = [("level", "fz", -6), ("thin", "n1", "n5.end"), ("drop", "n8", "n8.end"), ("level", "wl", -8), ("level", "n10", -6),
              ("gap", "n13", 0.35), ("return", "n13", -5), ("level", "n14", -7),
              ("level", "n15", -10), ("level", "n16", -10), ("cut", "n16.end")]          # levels set so the voice stays >= 10 dB over the bed (the theme swells late)
MUSIC_AUTO = False          # no sub-drops under every card (brief: no booms on painful facts)
GEO = {"AFGHANISTAN": {"box": (40, 80, 15, 50), "view0": (58, 33, 40), "view1": (66.0, 34.0, 15.0), "lines": [],
                       "hl": [("countries.geojson", "NAME", "Afghanistan")], "labels": [("AFGHANISTAN", 66.0, 33.8, 60)]},
       "IRAN": {"box": (35, 80, 15, 50), "view0": (60, 33, 40), "view1": (56.5, 32.8, 22.0), "lines": [],
                "hl": [("countries.geojson", "NAME", "Iran")], "ring": [("countries.geojson", "NAME", "Afghanistan")],
                "labels": [("IRAN", 54.0, 32.4, 66), ("AFGHANISTAN", 66.0, 33.8, 40)]}}
# credits: the engine looks credits up by the exact shot ref ("name.mp4@offset"), so every planned ref gets its source's credit
for _seg, _shots in PLAN:
    for _sh in _shots:
        _ref = _sh[2]
        _nm = _ref.split(".mp4")[0]
        if _nm in CR and _ref not in PC:
            PC[_ref] = CR[_nm]
