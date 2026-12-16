# V7 GLITCH-GATE REBUILD 2026-12-15 (AUDIT-2026-12-15.md 1): meet_nf.mp4 = meet.mp4 with the 5 camera-strobe frames (6,13,36,38,43) dropped;
# wing/alt/tab3 shortened to their files; gaps after yb2/sw1/yt cut so the in-sync clips no longer freeze past their file end.
# Flydubai FZ1073, 30 Sep 2026: Yaniv Hayun (Israeli plumber) and Captain Smit Machchhar (India). V2, 2026-12-04.
# Tal on V1: "when someone's speaking, you want to see them, like the video we did with Yossi ... 1 minute and 6 seconds ...
# Israeli plumber put an Israel flag pop up, a pilot from India an Indian flag ... a flight from Dubai to Tel Aviv, then put an
# airplane flight on 'an hour before landing' ... for the chart put the aircraft ... make it the best."
# So every bite is now the speaker ON CAMERA, in sync: the captain in Hindi (his call with PM Modi), Yaniv in Hebrew (GPO) and
# in English (India Today), a passenger in Hebrew (i24). V1 (phone-call audio over B-roll) is story.py.v1.
# REAL-IMAGE STORY (format B), template ai-story-yossi-uzan/v1. Facts + sources: script.md. Footage NOT cleared, credited on screen.
#   QSC = QScNQ10Jd7g  IsraeliPM / GPO, 30 Sep: Netanyahu meets Hayun at Ben Gurion (Hebrew)
#   M   = REmnuDhRZuE  ANI / PMO India: Modi's video call with the captain (his half of the split screen, Hindi)
#   TJ  = tjcbiDEYXG8  India Today, 1 Oct: Hayun and his daughter, Hayun in English (top half of a stacked vertical; burned subs below his face are cropped out)
#   LV  = lvyo4W8mJWI  News Central: a passenger's phone video at Tabuk;  K9 = k9eRxzU9uhU  i24NEWS: passengers home at Ben Gurion
#   NT  = Tf2vWK4_QPo  The National / NDTV: the captain in hospital (smiling, no words used)
# AI stills (Agnes 2.5 flash, realistic film-still prompt, hands/backs/aircraft only, no faces): photos/g_*.jpg, credited AI RECREATION.
W = "A:/CLAUDE WORK/hayun/"
QSC, M, LV, K9, NT, TJ = (W + f + ".mp4" for f in ("QScNQ10Jd7g", "REmnuDhRZuE", "lvyo4W8mJWI", "k9eRxzU9uhU", "Tf2vWK4_QPo", "tjcbiDEYXG8"))
def C(x0): return f"crop=607:1080:{x0}:0"
SMIT = "crop=607:1080:150:0"          # the captain's half of the Modi call
TJC = "crop=478:850:545:0"            # Hayun in the India Today vertical (his face; the burned subtitle line starts below 850)
LOOK = "deploy"
CAPLOOK = "rolefont"          # V7 2026-12-15: the deploy captions (y 1150, no face check) sat on the faces of every in-sync bite (Smit, the girl, Hayun):
                              # rolefont goes through the engine's face gate (each line placed off every face, proof in _facesheet.jpg)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "An Israeli plumber, and a pilot from India,"),
     ("h2", "came together to save nearly two hundred strangers. This is the story of Flight ten seventy-three."),
     ("n1", "Yaniv Hayun was flying home from Dubai to Tel Aviv with his family."),
     ("n2", "An hour before landing, Captain Smit was attacked in the cockpit by his co-pilot."),
     ("n3", "The plane dived about seventeen thousand feet. Bleeding, the captain crawled to the locked cockpit door."),
     ("n4", "Yaniv was the first one in."),
     ("n5", "Then he saw that no one was flying the plane."),
     ("nT", "Yes, you heard that right. He learned it from a TV show."),
     ("n6", "Then a dentist stepped in, and stopped the captain's bleeding. Off-duty pilots landed the plane in Tabuk, Saudi Arabia."),
     ("nS", "There, in a Muslim country, medical teams and airport staff came together to help the Jewish passengers."),
     ("n7", "Everyone survived. And Yaniv said:"),
     ("n8", "It was a moment of humanity. A reminder that we all fight the same enemy: extremism.")]
# Bites, every one ON CAMERA. Ranges from Groq whisper-large-v3 word timings (A:/CLAUDE WORK/hayun/tr/).
ON = {"mc": (M, [(178.80, 183.95), (191.20, 192.62)], (178.80, 183.95), SMIT),       # Hindi: "Then I felt the plane was going down, and I knew completely: one last push, Smit, do it." + "I just opened it, sir."
      "yb1": (QSC, [(50.30, 56.05)], (50.30, 55.78), C(1150)),                      # Hebrew: "I grabbed the attacker, put him in a chokehold and pulled him out, first of all." (source cut 55.84)
      "yb2": (QSC, [(58.85, 64.92)], (58.85, 64.92), C(1150)),                      # Netanyahu: "You pulled the yoke?" "Yes." "Back?" "Back. I watch Air Crash Investigation, Mr. Prime Minister."
      "sw1": (K9, [(151.00, 153.95), (155.10, 158.30)], (151.00, 153.95), "crop=405:720:1135:5"),      # Hebrew, the girl at Ben Gurion: "The people there were so sweet and so helpful. When I had a panic attack there, everyone helped, brought water, food, everything." (source cut 158.80)
      "yt": (TJ, [(0.30, 3.60), (51.90, 56.85)], (0.30, 3.60), TJC)}                # English: "Captain Smit is a hero." + "I told him yesterday: you're not going to die today."
BITELANG = {"mc": "hi", "mc2": "hi", "yb1": "he", "yb1b": "he", "yb2": "he", "sw1": "he", "yt": "en"}
CLIPS = {"meet": (QSC, 2.20, 9.00, 1.0, C(1000)),            # Netanyahu's hands on Hayun's shoulders, Hayun smiling (one handheld shot 0-26.7; the scene hits are camera flashes)
         "wife": (QSC, 24.60, 26.62, 1.0, C(1313)),          # his wife and daughter (source cut 26.72)
         "smit": (M, 149.0, 153.2, 1.0, SMIT),
         "wing": (LV, 0.30, 2.05, 1.0, C(656)),              # a passenger's window: the wing of FZ1073 (phone video inside a 16:9 frame)
         "tarmac": (LV, 21.92, 25.90, 1.0, C(656)),          # the wing on the ground at Tabuk (source cut 21.80)
         "lounge": (LV, 39.42, 44.60, 1.0, C(656)),          # the passengers in the Tabuk terminal
         "hug1": (K9, 101.10, 104.90, 1.0, "crop=470:836:725:20"),    # hugs at Ben Gurion (crop keeps the i24 logo and the burned Hebrew subtitles out)
         "hay4": (QSC, 44.80, 48.05, 1.0, C(1150)),          # Hayun at the meeting (source cuts 44.70 / 48.12)
         "yt2": (TJ, 51.90, 56.85, 1.0, TJC),                # his second English line, in sync (source cut 50.27 before it)
         "sw2": (K9, 155.10, 158.30, 1.0, "crop=405:720:1250:5"),    # the girl's second line, in sync
         "tab1": (W + "arabnews_tabuk.mp4", 4.45, 5.22, 1.0, "crop=702:1248:80:336"),     # the nurse in a niqab, gloved   # Arab News (also posted on IG Dd6hZCglewZ, Tal sent both): a Saudi nurse in a niqab and a Saudi crew member, gloved, checking an Israeli passenger's blood pressure in the Tabuk terminal (title text ends 3.5 s; crop is inside the picture band, clear of the logo and the date tag)
         "tab3": (W + "arabnews_tabuk.mp4", 5.60, 8.35, 1.0, "crop=702:1248:200:336"),   # a Saudi crew member with the monitor (an IG handle sits at x~36 from 5.5 s: cropped out)
         "tab2": (W + "arabnews_tabuk.mp4", 10.45, 13.00, 1.0, "crop=702:1248:200:336"),  # ... a passenger smiling with the cuff on (the logo end card starts 13.1)
         "tfc": (NT, 50.40, 54.40, 1.0, "crop=540:960:815:0")}     # the captain smiling in his hospital bed
SEQ = [("h1", .05), ("h2", .25), ("n1", .15), ("n2", .15), ("n3", .15), ("mc", 0.0), ("mc2", .20), ("n4", .11), ("yb1", 0.0), ("yb1b", .15), ("n5", .10), ("yb2", .05), ("nT", .15), ("n6", .10), ("nS", .15), ("sw1", .03), ("n7", .10), ("yt", .03), ("n8", .20)]
WHO = {"mc": "CAPTAIN SMIT MACHCHHAR &middot; FLYDUBAI", "yb1": "YANIV HAYUN &middot; PLUMBER, NESS ZIONA", "sw1": "A PASSENGER ON FLIGHT 1073"}
TEXT = {
    "h1": "An Israeli *plumber, | and a pilot | from *India,",
    "h2": "came together | to save nearly | 200 *strangers. | !This is the story of Flight 1073.",
    "n1": "Yaniv Hayun | was flying home | from Dubai | to *Tel Aviv | with his family.",
    "n2": "An hour | before landing, | Captain Smit | was attacked | in the cockpit | by his *co-pilot.",
    "n3": "The plane dived | ~about 17,000 feet. | Bleeding, | the captain crawled | to the locked | cockpit *door.",
    "mc": "And I knew: | one last push. | *Smit, do it.",
    "mc2": "I just | *opened it, sir.",
    "n4": "Yaniv was | the *first one in.",
    "yb1": "I grabbed | the attacker, | put him in | a *chokehold, | and pulled him",
    "yb1b": "out first.",
    "n5": "Then he saw | that *no one | was flying the plane.",
    "yb2": "You pulled the yoke? | Yes. | Back? | Back. | I watch | *Air Crash Investigation, | Mr. Prime Minister.",
    "nT": "Yes, | you heard that *right. | He learned it | from a *TV show.",
    "n6": "Then a dentist | stepped in, | and stopped | the captain&rsquo;s | *bleeding. | Off-duty pilots | landed the plane | in Tabuk, | *Saudi Arabia.",
    "nS": "There, | in a Muslim country, | medical teams | and airport staff | *came together | to help | the Jewish passengers.",
    "sw1": "The people there | were so sweet | and so *helpful. | Everyone helped, | brought water, | food, | *everything.",
    "n7": "Everyone | *survived. | And Yaniv said:",
    "yt": "Captain Smit | is a *hero. | I told him: | you&rsquo;re not going | to *die today.",
    "n8": "It was a moment | of *humanity. | A reminder | that we all fight | the same enemy: | !Extremism.",
}
GPO = "GPO / ISRAELIPM"
PMOI = "SOURCE: PMO INDIA / ANI"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"mc": PMOI, "mc2": PMOI, "yb1": GPO, "yb1b": GPO, "yb2": GPO, "sw1": "I24NEWS / KAN 11", "yt": "INDIA TODAY"}
AI = "AI RECREATION"
PC = {"plane_a6fkf_dxb.jpg": "FLYDUBAI A6-FKF &middot; ULF BOIE, CC BY-SA 4.0",
      "plane_a6fmn_takeoff.jpg": "FLYDUBAI 737 MAX &middot; WIKIMEDIA COMMONS",
      "tabuk_airport.jpg": "TABUK AIRPORT, SAUDI ARABIA &middot; WIKIMEDIA COMMONS",
      "paper.jpg": "", "hook_still.jpg": GPO}
for g_ in ("tv", "attack", "hurt", "cruise", "dive", "plunge", "door", "handle", "open", "aisle", "seats", "dentist", "yoke", "cabin"):
    PC[f"g_{g_}.jpg"] = AI
for c_, o_, cr_ in [("meet", 0, GPO), ("meet_nf", 0, GPO), ("wife", 0, GPO), ("hay4", 0, GPO), ("smit", 0, PMOI), ("yt2", 0, "INDIA TODAY"), ("sw2", 0, "I24NEWS / KAN 11"),
                    ("wing", 0, "PASSENGER VIDEO &middot; NEWS CENTRAL"), ("tarmac", 0, "TABUK &middot; PASSENGER VIDEO, NEWS CENTRAL"), ("lounge", 0, "FZ1073 PASSENGERS &middot; NEWS CENTRAL"),
                    ("hug1", 0, "BEN GURION AIRPORT &middot; I24NEWS"), ("route", 0, ""), ("tab1", 0, "TABUK, 30 SEPT &middot; ARAB NEWS"), ("tab2", 0, "ARAB NEWS"), ("tab3", 0, "ARAB NEWS"), ("alt", 0, "AI RECREATION"), ("tfc", 0, "THE NATIONAL / NDTV")]:
    PC[f"{c_}.mp4@{o_}"] = cr_
PC["tfc.mp4@2.6"] = "THE NATIONAL / NDTV"          # V7: the hook's "pilot from India" (smit.mp4 filled the frame: no caption slot off his face)
# Picture plan. Shares: negative = fixed seconds, positive = share of what is left. x = object-position %.
PLAN = [
    ("h1", [(.55, "V", "meet_nf.mp4@0", 50, "cuts:cut_il"), (.45, "V", "tfc.mp4@2.6", 50, "cuts:cut_in")]),          # Tal: Israel flag on "Israeli plumber", India flag on "pilot from India"
    ("h2", [(.46, "P", "plane_a6fkf_dxb.jpg", 30, ""), (.54, "P", "g_cabin.jpg", 50, "z1.3"), (-1.75, "V", "wing.mp4@0", 50, "")]),
    ("n1", [(.76, "V", "route.mp4@0", 50, ""), (.24, "V", "wife.mp4@0", 50, "")]),          # Tal 2026-12-04: "From Dubai to Tel Aviv ... make like a nice animation" (_route/make_route.py)
    ("n2", [(.45, "P", "plane_a6fmn_takeoff.jpg", 55, ""), (.55, "P", "g_attack.jpg", 50, "flash")]),          # Tal: "make an AI shot of someone getting attacked ... from the back"                # Tal: an airplane in flight on "an hour before landing"
    ("n3", [(-2.58, "V", "alt.mp4@0", 50, ""), (.52, "P", "g_hurt.jpg", 50, ""), (.48, "P", "g_door.jpg", 50, "")]),          # Tal: "graphics of 17,000 feet, then show bleeding" (_route/make_alt.py)                      # Tal: the aircraft, not the altitude chart
    ("mc", [(1, "V", "b_mc_0.mp4@0", "tall50", "z0.7")]),          # 12-16 face gate: Smit's full-frame close-up (face to y 1457) left no caption slot between his chin and the name label for "And I knew: / one last push. / Smit, do it." -> the approved picture-in-blur window for this bite only, z0.7 (Sugihara precedent)          # V7: the bite's 2nd sound range (vo/_orig_mc.wav split at 5.15 s) is its own segment mc2, so the WHO label ends with his shot
    ("mc2", [(1, "P", "g_open.jpg", 50, "")]),                            # his face for everything he says in sync; "I just opened it" = the door
    ("n4", [(1, "P", "g_aisle.jpg", 50, "")]),
    ("yb1", [(1, "V", "b_yb1_0.mp4@0", 50, "")]),          # V7: split at 4.80 s (vo/_orig_yb1.wav) before "kodem kol", so the WHO label ends with his shot (his picture ends at the source cut 5.48 anyway)
    ("yb1b", [(1, "P", "g_seats.jpg", 50, "")]),
    ("n5", [(1, "P", "g_seats.jpg", 50, "z1.3")]),
    ("yb2", [(1, "V", "b_yb2_0.mp4@0", 50, "")]),
    ("nT", [(1, "P", "g_tv.jpg", 50, "")]),          # Tal 2026-12-04: "say yes, that's right, he watched a TV show and that's how he learned ... then a dentist stepped in"
    ("n6", [(.50, "P", "g_dentist.jpg", 50, "flash"), (.24, "V", "tarmac.mp4@0", 50, ""), (.26, "P", "paper.jpg", 50, "geo:TABUK cuts:cut_sa")]),          # Tal: "when you say Saudi Arabia, put it there, and put a flag"
    ("nS", [(-0.82, "V", "tab1.mp4@0", 50, ""), (-2.76, "V", "tab3.mp4@0", 50, ""), (1, "V", "tab2.mp4@0", 50, "")]),          # Tal 2026-12-04: "you can see how the Muslims help the Jews here"
    ("sw1", [(-2.95, "V", "b_sw1_0.mp4@0", "tall50", "z0.6"), (1, "V", "sw2.mp4@0", 50, "")]),          # 12-16 face gate: full frame put her face (to y 1844) under the name label "A PASSENGER ON FLIGHT 1073" -> picture-in-blur window for this bite only, z0.6 so the window ends (y 1561) above the label
    ("n7", [(.50, "V", "hug1.mp4@0", 50, ""), (.50, "V", "hay4.mp4@0", 50, "")]),
    ("yt", [(-3.30, "V", "b_yt_0.mp4@0", 50, ""), (1, "V", "yt2.mp4@0", 50, "")]),
    ("n8", [(.45, "V", "tfc.mp4@0", 50, ""), (.55, "P", "hook_still.jpg", 71, "z1.5")]),
    ("end", [(1, "P", "hook_still.jpg", 71, "z1.7")]),          # callback to the FIRST picture, a tight punch-in on Hayun (LESSONS 261)
]
GEO = {"TABUK": {"box": (30, 56, 14, 34), "view0": (44, 24, 34), "view1": (40.0, 26.5, 22.0), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Saudi Arabia")], "labels": [("TABUK", 36.57, 28.38, 66), ("SAUDI ARABIA", 45.0, 23.5, 54)]},
       "ROUTE": {"box": (26, 64, 16, 40), "view0": (45, 28.5, 40), "view1": (44.0, 28.7, 31.0), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Israel"), ("countries.geojson", "NAME", "United Arab Emirates")],
                 "labels": [("TEL AVIV", 34.8, 32.1, 62), ("DUBAI", 55.3, 25.25, 62)]}}
