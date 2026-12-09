# The Muslim families who hold the key to the Church of the Holy Sepulchre - AI explainer, V1, 2026-12-05.
# Scout pick #3 (A:/CLAUDE WORK/scout/CANDIDATES.md); Tal's own source: CNEWA (cnewa.org/meet-the-muslim-family-who-holds-the-key-...).
# Research, sources, footage map: A:/CLAUDE WORK/holy-sepulchre-key/ (clips/, sheets/, commons/); fact ledger: script.md.
# Recipe: BUILD-BRIEF-2026-12-05.md + its UPDATE (FOUNDED @founded level target): full-bleed 9:16 on every shot, a picture per noun,
# moving footage, red cards on dates, booms on each family/name, music thin -> back on the door ritual -> dead stop on the last word,
# the ending reuses the hook's own pictures (the doors swinging open). CAPLOOK obsession + CAPBLUR (explainer, not an Arno story).
# Left out on purpose (script.md): politics around Jerusalem, the 2018 Joudeh house sale, the Joudeh-vs-Nuseibeh "who holds it"
# question, the Ethiopian/Coptic roof dispute, every "occupied" framing in the source films (we use our own words).
# BUILD ORDER: voice.py -> prep.py -> engine.py -> python fix_words.py -> engine.py -> musicshape.py. Any story.py edit makes engine.py
# re-transcribe words.json (Groq turbo invents "This key opened it." after j2 and drops "holy place,"), so fix_words.py must run again
# after it - or `touch voice.wav` after an edit that does not change the voice, and the fixed words.json is kept.
CL = "A:/CLAUDE WORK/holy-sepulchre-key/clips/"
Y = CL + "y3kBt7hO_wg.mp4"     # Al Jazeera English 2018 "Muslim guardians of Jerusalem's holy sites", 1080p: the whole door ritual at night
CNN = CL + "ru2LA6utZ4s.mp4"   # CNN 2016 (Oren Liebermann), 720p: Adeeb Joudeh, the key, the 1517 contract, his great-grandfather
T = CL + "4N39r7bTezg.mp4"     # JerusalemExperience.com 2015, 1080p: daytime door ceremony (Holy Thursday)
G = CL + "gmLIKoR1Oic.mp4"     # AP 2026 "a night locked inside", 1080p: Edicule, dome, Greek priest, candles, prayer
U = CL + "UXXHB1hMXQ4.mp4"     # AP 11 Apr 2026, 360p: Holy Fire Saturday, the key holder unlocking the top lock
J = CL + "PrsqNJIRGPU.mp4"     # Al Jazeera English doc "Holding The Key" (uploaded 2018), 1080p: services, Wajeeh Nuseibeh locking up
A11 = CL + "fKqIMIyqEcU.mp4"   # AP Archive 21 Apr 2011, 360p: Wajeeh Nuseibeh soundbite (English)
A10 = CL + "FJhTkuA0QRc.mp4"   # AP Archive 1 Apr 2010, 360p: pilgrims at the Stone of Anointing
N = CL + "rD7O69R8e_8.mp4"     # National Geographic (re-upload), 360p: aerial of the church
def C9(x, w=608, h=1080, y=0): return f"crop={w}:{h}:{x}:{y}"          # 9:16 out of 1920x1080
# Logo bugs measured on full frames (A:/CLAUDE WORK/holy-sepulchre-key/stills/_bugs.jpg) and kept OUT of every crop:
#   Y (AJ 2018) x 306-444 / y 845-1046 -> x >= 460;  J (AJ doc) x 57-195 -> x >= 210;  T logo x >= 1400, y >= 860 -> x + w <= 1400;
#   G "THE ASSOCIATED PRESS" x 200-490 top -> x >= 500;  CNN x 1134-1244 -> x + 405 <= 1130;  AP 360p bug x >= 502 -> x + 202 <= 495;
#   NatGeo bug x >= 590.
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # FOUNDED caption system (engine 2026-12-05 audit): function words + numbers in serif italic, content words Inter 800, 51 px, y 0.50, hard on the onset. Fallback: CAPLOOK = "obsession" + CAPBLUR = True
PACE = (45, 60)
GRADE = True          # UPDATE 2 / FOUNDED: one warm grade over every source (review 2026-12-06: V1 had none)
IMPACTS = True        # FOUNDED: impact + sub on person intros, each spoken year, the last word
SNAPCUTS = True
# GOLD removed 2026-12-05: it turned the Social Accords yellow cards (#FACC27) into gold
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "A Muslim man unlocks the church where Christians believe Jesus was buried."),
     ("h2", "And it's been that way for over 800 years."),
     ("h3", "So why would Christians hand their holiest door to Muslims?"),
     ("n1", "This is the Church of the Holy Sepulchre, in Jerusalem."),
     ("n2", "Six Christian churches share it, and nothing changes unless all six agree."),
     ("n3", "In 1187, Saladin took Jerusalem."),
     ("n4", "Tradition says he gave the key to one family, the Joudehs."),
     ("n5", "Their oldest contract at home dates to 1517."),
     ("n6", "A second family, the Nuseibehs, opens the door."),
     ("n7", "The doorkeeper knocks. A priest passes a ladder through a little window, and he climbs to the top lock."),
     ("n8", "Adeeb Joudeh got the key from his father at eight."),
     ("n9", "Christians pray inside. A Muslim keeps the key.")]
ON = {"w1": (A11, [(86.24, 100.95)], (86.24, 100.95), "crop=202:360:285:0"),   # "My name is Wajeeh Jacob Nuseibeh, a Muslim, who is in charge of opening and closing the church. And everything goes inherited, from father to son, generation to the next, to be neutral between all the Christian communities."  (next sound: none, he walks away)
      "j1": (CNN, [(64.10, 68.45)], (64.10, 68.45), "crop=405:720:150:0"),      # "And this is not only an honor for our family, this is an honor for all Muslims in the world."  (before: reporter "...he says. It's all we own as a family."; after: silence to 68.99, then the reporter)
      "j2": (CNN, [(76.72, 82.20)], (76.72, 82.20), "crop=405:720:200:0")}      # "This is the key to one of the holy place, holiest places in Christianity. And every morning, this key opens the door."  (next: reporter "For 500 years?" at 82.68)
BITELANG = {}
CLIPS = {
    # Y - Al Jazeera 2018, the ritual (1920x1080 -> 608x1080, x >= 460)
    "y_adeeb": (Y, 2.0, 8.0, 1.0, C9(650)),
    "y_alley": (Y, 10.0, 16.5, 1.0, C9(700)),
    "y_hand": (Y, 26.0, 31.5, 1.0, C9(660)),          # Adeeb puts the key in the doorkeeper's hand
    "y_keyh": (Y, 52.0, 55.8, 1.0, C9(650)),          # the key in his hand, close
    "y_priest": (Y, 56.0, 59.8, 1.0, C9(600)),        # a priest and Adeeb at the great door
    "y_hatch": (Y, 60.0, 71.4, 1.0, C9(600)),         # the little window in the door opens, a priest inside
    "y_ladder": (Y, 71.4, 74.0, 1.0, C9(640)),        # the ladder comes out through the window
    "y_climb": (Y, 74.0, 79.8, 1.0, C9(470)),         # he climbs; Adeeb hands the key up
    "y_top": (Y, 80.0, 86.8, 1.0, C9(650)),           # on the ladder at the top lock
    "y_turn": (Y, 87.0, 99.8, 1.0, C9(470)),          # the key turning in the top lock, close
    "y_open": (Y, 111.5, 124.5, 1.0, C9(460)),        # the doors swing open, light inside
    # CNN 2016 (1280x720 -> 405x720, x <= 725)
    "c_walk": (CNN, 4.0, 12.0, 1.0, "crop=405:720:300:0"),
    "c_face": (CNN, 17.6, 19.9, 1.0, "crop=405:720:600:0"),
    "c_door": (CNN, 14.0, 28.0, 1.0, "crop=405:720:520:0"),
    "c_book": (CNN, 42.0, 48.0, 1.0, "crop=405:720:450:0"),     # his family cupboard: a Quran and a Bible
    "c_scroll": (CNN, 50.0, 52.0, 1.0, "crop=405:720:300:0"),
    "c_doc": (CNN, 55.5, 61.0, 1.0, "crop=405:720:420:0"),      # the oldest contract, 1517, Ottoman tughra
    "c_gg": (CNN, 68.6, 73.8, 1.0, "crop=405:720:440:0"),       # his great-grandfather, who kept the key ~1900
    "c_fam": (CNN, 74.0, 76.0, 1.0, "crop=405:720:300:0"),
    "c_key": (CNN, 84.5, 93.5, 1.0, "crop=405:720:600:0"),      # the iron key in his hands
    "c_armen": (CNN, 95.8, 98.8, 1.0, "crop=405:720:725:0"),    # an Armenian Orthodox priest reading, 4 a.m. Holy Thursday
    "c_armen2": (CNN, 99.0, 101.5, 1.0, "crop=405:720:470:0"),   # Armenian clergy at prayer
    "c_candle": (CNN, 112.0, 117.0, 1.0, "crop=405:720:450:0"),
    # 4N39 JerusalemExperience 2015 (x + w <= 1400, or y < 860)
    "t_knock": (T, 114.5, 119.0, 1.0, "crop=484:860:1100:0"),  # the doorkeeper knocks (y < 860 keeps the logo out; the priest's burned name label ends before 112)
    "t_climb": (T, 162.0, 180.0, 1.0, C9(700)),
    "t_crowd": (T, 189.0, 207.0, 1.0, C9(700)),
    # G AP 2026 night (x >= 500)
    "g_edicule": (G, 26.0, 28.0, 1.0, C9(700)),       # the Edicule, the tomb
    "g_dome": (G, 28.0, 31.5, 1.0, C9(650)),
    "g_greek": (G, 42.0, 47.0, 1.0, C9(700)),
    "g_candles": (G, 22.0, 25.5, 1.0, C9(650)),
    "g_pray": (G, 64.0, 71.0, 1.0, C9(600)),
    "g_inside": (G, 14.0, 21.0, 1.0, C9(650)),        # a monk closing the doors from inside, the ladder
    # U AP 2026 Holy Fire (640x360 -> 202x360, x + 202 <= 495)
    "u_proc": (U, 6.0, 16.0, 1.0, "crop=202:360:220:0"),
    "u_unlock": (U, 50.0, 62.0, 1.0, "crop=202:360:140:0"),
    # J Al Jazeera doc (x >= 210)
    "j_choir": (J, 10.0, 15.0, 1.0, C9(650)),
    "j_orange": (J, 22.0, 27.0, 1.0, C9(210)),
    "j_elder": (J, 54.0, 56.0, 1.0, C9(880)),
    "j_women": (J, 72.0, 75.5, 1.0, C9(500)),
    "j_kneel": (J, 285.0, 289.0, 1.0, C9(700)),
    "j_lock": (J, 1236.0, 1241.0, 1.0, C9(400)),
    "j_wajeeh": (J, 1220.5, 1222.4, 1.0, C9(840)),    # Wajeeh Nuseibeh at the door (older footage)
    # AP 2010 / 2011 / NatGeo (360p)
    "a_stone": (A10, 58.0, 72.0, 1.0, "crop=202:360:250:0"),
    "a11_door": (A11, 12.0, 21.0, 1.0, "crop=202:360:250:0"),
    "n_aerial": (N, 0.0, 1.9, 1.0, "crop=202:360:120:0"),
}
SEQ = [("h1", .05), ("h2", .05), ("h3", .15), ("n1", .1), ("n2", .1), ("n3", .05), ("n4", .1), ("n5", .1), ("n6", .1), ("n7", .15),
       ("w1", .15), ("n8", .1), ("j1", .15), ("n9", .1), ("j2", .2)]
WHO = {"w1": "WAJEEH NUSEIBEH &middot; DOORKEEPER", "j1": "ADEEB JOUDEH &middot; KEYHOLDER"}
TEXT = {
    "h1": "A Muslim man | *unlocks the church | where Christians believe | Jesus was *buried.",
    "h2": "And it&rsquo;s been that way | for over *800 years.",
    "h3": "So why would Christians | hand their *holiest door | to Muslims?",
    "n1": "This is the Church | of the *Holy Sepulchre, | in *Jerusalem.",
    "n2": "*Six Christian churches | share it, | and nothing changes | unless all six *agree.",
    "n3": "In *1187, | *Saladin | took Jerusalem.",
    "n4": "Tradition says | he gave the key | to one family, | the *Joudehs.",
    "n5": "Their oldest contract | at home | dates to *1517.",
    "n6": "A second family, | the *Nuseibehs, | opens the *door.",
    "n7": "The doorkeeper *knocks. | A priest passes | a *ladder | through a little window, | and he climbs | to the *top lock.",
    "w1": "My name is | *Wajeeh Jacob Nuseibeh, | a Muslim, | who is in charge | of opening and closing | the church. | And everything | goes from *heritage, | from *father to son, | generation | to the next, | to be *neutral | between all | the Christian communities.",
    "n8": "*Adeeb Joudeh | got the key | from his father | at *eight.",
    "j1": "And this is not only | an honor | for our family, | this is an honor | for all Muslims | in the *world.",
    "n9": "Christians | pray inside. | A Muslim | keeps the *key.",
    "j2": "This is the key | to one of the holy place, | holiest places | in Christianity. | And *every morning, | this key | opens the *door.",
}
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"w1": "AP ARCHIVE, 2011", "j1": "CNN, 2016", "j2": "CNN, 2016"}
PC = {"paper.jpg": "", "ladder_wide.jpg": "THE IMMOVABLE LADDER &middot; FALLANER, CC BY-SA 4.0",
      "ladder_close.jpg": "FALLANER, CC BY-SA 4.0", "saladin_dore.jpg": "SALADIN &middot; GUSTAVE DOR&Eacute;",
      "saladin_giovio.jpg": "SALADIN &middot; PAOLO GIOVIO, 1575", "facade_1834.jpg": "THE CHURCH IN 1834 &middot; C. STANFIELD"}
for pre_, cr_ in [("y_", "AL JAZEERA, 2018"), ("c_", "CNN, 2016"), ("t_", "JERUSALEMEXPERIENCE.COM"), ("g_", "AP, 2026"), ("u_", "AP, HOLY FIRE 2026"),
                  ("j_", "AL JAZEERA"), ("a_", "AP ARCHIVE, 2010"), ("a11", "AP ARCHIVE, 2011"), ("n_", "NATIONAL GEOGRAPHIC")]:
    for c_ in CLIPS:
        if c_.startswith(pre_):
            PC[f"{c_}.mp4@0"] = cr_
PLAN = [
    # HOOK: the most surprising true picture first - a man on a ladder unlocking the church of Jesus's tomb
    ("h1", [(.27, "V", "y_top.mp4@0", 50, ""), (.23, "V", "y_turn.mp4@4", 50, ""), (.25, "V", "y_open.mp4@1.5", 50, ""), (.25, "V", "g_edicule.mp4@0", 50, "")]),
    # glitch hunt 2026-12-06: the counter cut sat at 5.37, after "for over 800 years." had already printed (5.19) - "800" showed, then
    # both texts for 2 frames, then the counter restarted at 0. The cut now lands on "for" (5.15), so that caption is hidden by the counter.
    ("h2", [(-1.02, "V", "u_unlock.mp4@0", 50, ""), (1, "V", "c_key.mp4@2.05", 50, "count:cap|over|0..800|_years")]),
    ("h3", [(.25, "V", "j_orange.mp4@1", 50, ""), (.22, "V", "g_greek.mp4@1.5", 50, ""), (.28, "V", "y_priest.mp4@0", 50, ""), (.25, "V", "y_hand.mp4@1.5", 50, "")]),
    # BACKSTORY in one-second pictures (music thinned)
    ("n1", [(.2, "V", "n_aerial.mp4@0.6", 50, ""), (.2, "V", "g_dome.mp4@0.35", 50, ""), (.6, "P", "paper.jpg", 50, "geo:JERUSALEM flag:il@Jerusalem")]),
    ("n2", [(.17, "V", "j_choir.mp4@0.6", 50, ""), (.16, "V", "t_crowd.mp4@8", 50, ""), (.16, "V", "c_armen.mp4@0", 50, ""), (.17, "V", "j_women.mp4@0", 50, ""),
            (.17, "P", "ladder_wide.jpg", 50, ""), (.17, "P", "ladder_close.jpg", 50, "")]),
    ("n3", [(-0.8, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "P", "saladin_dore.jpg", 50, "")]),
    ("n4", [(-0.64, "P", "paper.jpg", 50, "wcard:#FACC27"), (-0.70, "P", "saladin_giovio.jpg", 50, "caplow"), (-0.92, "V", "y_keyh.mp4@0.1", 50, ""), (1, "V", "c_fam.mp4@0", 50, "caplow")]),          # card = "Tradition says"
    # c_scroll @0.5 (was @0): CNN's own dissolve from the previous shot ghosts over its first 0.45 s (glitch hunt 2026-12-06)
    ("n5", [(.45, "V", "c_scroll.mp4@0.5", 50, ""), (.55, "V", "c_doc.mp4@1.1", 50, ""), (-1.65, "P", "paper.jpg", 50, "wcard:#FACC27")]),          # the red card lands on "to 1517"
    # THE RITUAL (music back)
    ("n6", [(-0.80, "P", "paper.jpg", 50, "wcard:#FACC27"), (-1.05, "V", "j_wajeeh.mp4@0", 50, ""), (-0.55, "V", "a11_door.mp4@0", 50, ""), (1, "V", "y_open.mp4@6", 50, "")]),          # card = "A second family,"
    ("n7", [(.15, "V", "t_knock.mp4@1", 50, ""), (.18, "V", "y_hatch.mp4@1", 50, ""), (.16, "V", "y_hatch.mp4@6", 50, ""), (.15, "V", "y_ladder.mp4@0", 50, ""),
            (.18, "V", "y_climb.mp4@0", 50, ""), (.18, "V", "y_top.mp4@2.5", 50, "")]),
    # Wajeeh on camera first and last (caplow: the caption sits under his mouth, his face fills the 9:16 crop); B-roll over the middle (bite-clip offsets = time into the bite, so he stays in sync)
    ("w1", [(-2.6, "V", "b_w1_0.mp4@0", 50, "caplow"), (-1.2, "V", "y_turn.mp4@6", 50, ""), (-1.1, "V", "t_climb.mp4@4", 50, ""), (-0.6, "V", "g_inside.mp4@2", 50, ""),
            (-1.38, "V", "b_w1_0.mp4@5.5", 50, "caplow"), (-1.0, "V", "u_unlock.mp4@4", 50, ""), (-1.2, "P", "facade_1834.jpg", 50, ""),
            (-1.0, "V", "c_candle.mp4@1", 50, ""), (-0.94, "V", "j_women.mp4@2.0", 50, ""), (-0.92, "V", "t_crowd.mp4@12", 50, ""), (1, "V", "b_w1_0.mp4@11.94", 50, "caplow"),
            (-0.13, "V", "y_adeeb.mp4@1.37", 50, "caplow")]),          # glitch hunt 2026-12-06: b_w1_0 ends 0.13 s before the slot (4 frozen frames); n8's first shot (y_adeeb@1.5) starts here instead, continuous
    ("n8", [(-0.22, "V", "y_adeeb.mp4@1.5", 50, "caplow"), (-0.22, "V", "c_face.mp4@0.8", 50, "caplow"), (-0.22, "V", "b_j2_0.mp4@0.4", 50, "caplow"), (-0.22, "V", "b_j1_0.mp4@3.0", 50, "caplow"),
            (-0.72, "V", "c_walk.mp4@2", 50, ""), (-0.30, "V", "y_alley.mp4@1", 50, ""), (1, "P", "paper.jpg", 50, "wcard:#FACC27")]),          # 4 portraits on "Adeeb Joudeh"; card = "at eight."
    # Adeeb: CNN's reporter-shoulder shot runs 0.30-2.40 s into the bite (review 2026-12-06: SNAPCUTS pulled a 2.4 cut back to 2.34 = 2 shoulder frames, so the cut sits at 2.55)
    # Adeeb: the reporter's reaction shot opens CNN's bite, so B-roll first, Adeeb on camera for the end of his line (from 66.4 s)
    ("j1", [(-1.2, "V", "c_book.mp4@0", 50, ""), (-1.35, "V", "c_doc.mp4@3", 50, ""), (1, "V", "b_j1_0.mp4@2.55", 50, ""),
            (-0.13, "V", "j_kneel.mp4@0", 50, "")]),          # glitch hunt 2026-12-06: b_j1_0 ends 0.13 s before the slot (4 frozen frames); n9's first shot starts here, continuous
    ("n9", [(.25, "V", "j_kneel.mp4@0.13", 50, ""), (.25, "V", "g_pray.mp4@1", 50, ""), (.25, "V", "g_candles.mp4@0.4", 50, ""), (.25, "V", "c_key.mp4@5", 50, "")]),
    # PAYOFF in his own voice, then the hook's own picture: the doors open
    ("j2", [(-2.87, "V", "b_j2_0.mp4@0", 50, ""), (-1.33, "V", "b_j2_0.mp4@2.87", 50, ""), (1, "V", "y_open.mp4@1.5", 50, "")]),
    ("end", [(1, "V", "y_open.mp4@4", 50, "")]),
]
END_HOLD = 1.5
MUSIC_CUES = [("thin", "n1", "n5.end"), ("boom", "n3@Saladin"), ("boom", "n4@Joudehs"), ("gap", "n6", 0.35), ("level", "n6", -1),
              ("boom", "n6@Nuseibehs"), ("level", "w1", -5), ("level", "n8", 0), ("boom", "n8@Adeeb"), ("level", "j1", -5), ("level", "n9", -1),
              ("level", "j2", -4), ("cut", "j2.end")]
MUSIC_AUTO = False          # FOUNDED: hits only on intros, years and the end (IMPACTS + the booms above), not a sub under every key word
GEO = {"JERUSALEM": {"box": (25, 50, 22, 42), "view0": (38, 32, 22), "view1": (35.2, 31.8, 5.0), "lines": [],
                     "hl": [], "labels": [("JERUSALEM", 35.23, 31.78, 66)]}}

# Review 2026-12-06: the engine looks credits up by the exact "name@offset" ref, and a "g_" ref with no PC entry is labelled
# "ILLUSTRATION . AI IMAGE" (g_greek/g_inside/g_pray are REAL AP 2026 footage). Give every offset ref its clip's credit.
for _sg, _shots in PLAN:
    for _sh in _shots:
        _r = _sh[2]
        if "@" in _r and _r not in PC and _r.split("@")[0] + "@0" in PC:
            PC[_r] = PC[_r.split("@")[0] + "@0"]
