# Warren Buffett: the billionaire who gave almost all of it away (died 1 Dec 2026, aged 96). V1, 2026-12-04. REAL-IMAGE STORY
# (format B), built EXACTLY like ai-story-yossi-uzan/v1 (Tal: "It should be like Yossi Uzan ... Warren Buffett died ... gave his
# whole life to charity. This is the story of Warren Buffett" + "Talk about his connection to Israel, maybe to Jews").
# His own real voice carries four bites; the George narrator joins them up. Script + fact ledger + sources: script.md.
# Footage, NOT cleared, credited on screen. All downloads in A:/CLAUDE WORK/buffett/:
#   CUQLmon3nOI  Forbes, "Warren Buffett Reflects On The Value Of Money ..." (his 2013 Forbes 400 Lifetime Achievement Award speech), 1080p
#   GTDY5esPTQA  ABC News "This Week" (Christiane Amanpour), 2010, via valueinvestorsportal, 640x360
#   OrBfMGLKm_0  Israeli TV interview during his first visit to Israel, Sept 2006 (Hebrew subtitles burned in at the bottom: cropped off), 480x360
#   5ShGDttOfek  Iscar press conference at Tefen, Israel, Sept 2006 (Buffett, Munger, Wertheimers), 1080p, 4:3 content pillarboxed
#   0z66db4U_mY  C-SPAN 2, the 26 June 2006 pledge press conference with Bill and Melinda Gates, New York Sheraton, 480x360
#   PzFEs_9eNsU  Business Insider, his Omaha house, 1080p (burned captions: only the ranges without them are used)
B = "A:/CLAUDE WORK/buffett/"
FORBES, ABC, ISR, TEF, CSPAN, BI = B + "CUQLmon3nOI.mp4", B + "GTDY5esPTQA.mp4", B + "OrBfMGLKm_0.mp4", B + "5ShGDttOfek.mp4", B + "0z66db4U_mY.mp4", B + "PzFEs_9eNsU.mp4"
def C(x0): return f"crop=608:1080:{x0}:0"          # 9:16 out of a 1920x1080 source
ISRC = "crop=480:250:0:0"                           # Israeli TV: the top of the frame, above the burned Hebrew subtitles
TEFC = "crop=1400:1050:260:15"                      # Tefen: the 4:3 picture inside the pillarbox
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Warren Buffett just died, worth about a hundred and sixty billion dollars."),          # hook rewritten 2026-12-04 with tal-scriptwriting (big number next to small, Deel shape): Tal "the hook should be way better"
     ("h2", "Yet he lived in the house he bought in 1958 for thirty-one thousand five hundred dollars, and gave nearly all his billions away. This is his story."),
     ("n2", "In 2006, he pledged most of his fortune to charity: about thirty-one billion dollars to the Gates Foundation, to fight disease around the world."),
     ("n3", "Then he promised more than ninety-nine percent of everything he had. By the end, he had given away more than seventy-two billion dollars."),
     ("n4", "At home in Omaha, the city's top club would not take Jewish members. So Buffett joined the Jewish country club instead."),
     ("n5", "He believed in Israel, too. His first big company outside America was Israeli: Iscar, bought in 2006 for four billion dollars."),
     ("n6", "Later, he helped raise hundreds of millions of dollars for Israel through Israel Bonds."),
     ("n7", "So why give it all away? He told an Israeli interviewer:"),
     ("n8", "In one of his last letters, he wrote: kindness is costless, but also priceless.")]
# His bites. Sound ranges: Groq whisper-large-v3 words, every edge checked on a 20 ms RMS read and by re-transcribing the cut twice (script.md).
ON = {"b1": (FORBES, [(0.34, 6.28)], (0.34, 6.28), C(500)),          # face at x 0.35-0.50 on the 10% grid (V1 crop 780 cut his face, sheet 19-20 s)
               # "I have never given a penny away that had any utility to me, if you think about it." (V1 also had "I've had everything in life that I want that money could buy." 7.14-12.50: cut for length)
      # b2 (ABC This Week 2010, "male or female or black or white or Americans or Africans", GTDY5esPTQA 9.80-12.10 + 13.62-20.42) cut for length after the kindness ending was added
#     "b2": (ABC, [(9.80, 12.10), (13.62, 20.42)], (9.80, 12.10)),                   # "I want to do the most intelligent job I can" + "without respect to whether the recipients are male or female or black or white or Americans or Africans." (the stalled "to, in effect," between is dropped; source cuts 9.14 / 18.45)
      "b3": (ISR, [(116.66, 121.66)], (116.66, 121.53), ISRC),                      # "Some people come to the Middle East for oil. We come for brains. You've got brains here, and you've got talent." (source cut 121.60 to the interviewer)
      "b4": (ISR, [(214.06, 219.12)], (214.06, 219.12), ISRC)}                      # "And in the end, one way or another, you give it all back anyway. Nobody's figured out a way to take it with them." (source cuts 216.72 / 217.84: the interviewer laughing, covered)
CLIPS = {"cswide": (CSPAN, 26.50, 29.50, 1.0),            # C-SPAN 2006: the stage, the Gateses and Buffett at the table, the room (no source cut 20-59.66)
         "cswb": (CSPAN, 82.00, 86.00, 1.0),              # Buffett at the 2006 table, C-SPAN lower third "WARREN BUFFET, Berkshire Hathaway CEO" (source cut 80.25)
         "cs31": (CSPAN, 309.60, 314.40, 1.0),            # C-SPAN graphic "About $31 billion will go to the Bill & Melinda Gates Foundation" over the three of them
         "csdis": (CSPAN, 317.20, 321.40, 1.0),           # C-SPAN graphic "Bill & Melinda Gates Foundation: specializes in finding cures for diseases that plague impoverished countries"
         "house1": (BI, 28.65, 29.95, 1.0, "crop=506:900:651:150"),          # starts after BI's burned "$250,000 in today's dollars" fades (V2 strip 8.0 s); tighter crop keeps white sky off the logo
                # his Omaha house from the street (no burned caption here; source cuts 23.83 / 30.04)
         "house2": (BI, 81.80, 86.40, 1.0, "crop=428:760:750:320"),          # tighter crop: the white sky made THE / SOCIAL unreadable (LESSONS 260)
                # the house, the lawn, a walker passing (the producer credit top-left is outside the crop; source cut 81.67)
         "abc2": (ABC, 28.06, 30.06, 1.0),                 # ABC This Week two-shot, Buffett and Amanpour (source cuts 27.99 / 30.13)
         "teflogo": (TEF, 2.70, 5.58, 1.0, TEFC),          # Tefen 2006: the ISCAR logo wall over the press panel (source cuts 2.64 / 5.64; V1 used a soft poster of the building)
         "tefwide": (TEF, 7.35, 15.50, 1.0, TEFC),         # Tefen 2006: the press panel under the Iscar logo
         "tefduo": (TEF, 98.30, 104.50, 1.0, TEFC),        # Tefen 2006: Buffett beside Eitan Wertheimer
         "teflaugh": (TEF, 2082.50, 2088.50, 1.0, TEFC),   # Tefen 2006: Buffett laughing, nothing in front of him (no source cut 2080-2111.98; V1's 2151 range had a press camera over his face)
         "tefclose": (TEF, 386.20, 389.40, 1.0, TEFC),     # Tefen 2006: Buffett close (source cuts 385.65 / 395.60)
         "isrq": (ISR, 145.00, 149.15, 1.0, ISRC)}         # the Israeli interviewer asking "why would you give so much money to charity?" (source cuts 144.92 / 149.24)
SEQ = [("h1", .10), ("h2", .30), ("n2", .25), ("b1", .10), ("n3", .30), ("n4", .30), ("n5", .25), ("b3", .30), ("n6", .25), ("n7", .15), ("b4", .10), ("n8", .25)]
WHO = {"b1": "WARREN BUFFETT &middot; FORBES 400 SUMMIT, 2013"}
TEXT = {
    "h1": "Warren Buffett | just died, | worth about | *$160 billion.",
    "h2": "Yet he lived | in the house | he bought in 1958 | for *$31,500, | and gave | nearly all | his billions *away. | !This is his story.",
    "n2": "In 2006, | he pledged | most of his *fortune | to charity: | about $31 billion | to the Gates Foundation, | to fight | *disease | around the world.",
    "n3": "Then he promised | more than 99% | of everything | he had. | By the end, | he had given away | more than | *$72 billion.",
    "b1": "I have never | given a *penny away | that had | any utility | to me, | if you think about it.",
    "b2": "I want to do | the most | intelligent job | I can | without respect | to whether | the recipients | are male | or female | or black | or white | or Americans | or *Africans.",
    "n4": "At home in *Omaha, | the city's top club | would not take | Jewish members. | So Buffett joined | the *Jewish | country club | instead.",
    "n5": "He believed | in *Israel, too. | His first big company | outside America | was Israeli: | Iscar, | bought in 2006 | for $4 *billion.",
    "b3": "Some people | come to the Middle East | for *oil. | We come | for *brains. | You've got | brains here, | and you've got | talent.",
    "n6": "Later, | he helped raise | hundreds of *millions | for Israel | through | Israel Bonds.",
    "n7": "So why | give it all *away? | He told | an Israeli interviewer:",
    "n8": "In one of | his last letters, | he wrote: | Kindness is costless, | but also | *priceless.",
    "b4": "And in the end, | one way | or another, | you give it | all *back | anyway. | Nobody's figured out | a way | to take it | with them.",
}
CSP = "C-SPAN 2, 26 JUNE 2006"
TEFS = "ISCAR PRESS CONFERENCE, TEFEN, ISRAEL, 2006 (YOUTUBE)"
ISRS = "ISRAELI TV INTERVIEW, 2006 (YOUTUBE)"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"b1": "FORBES", "b3": ISRS, "b4": ISRS}
PC = {"selectusa.jpg": "WARREN BUFFETT, 2015 &middot; PHOTO: U.S. INTERNATIONAL TRADE ADMINISTRATION (PUBLIC DOMAIN)",
      "ku-portrait.jpg": "PHOTO: MARK HIRSCHEY, CC BY-SA 2.0",
      "moneynever.jpg": "PHOTO: ANTHONY QUINTANO, CC BY 4.0",
      "gates-2015.jpg": "WITH BILL GATES, BERKSHIRE MEETING 2015 &middot; PHOTO: JON CARRASCO, CC BY-SA 4.0",
      "cdc-dr-diaha.jpg": "POLIO VACCINATION &middot; PHOTO: CDC GLOBAL, CC BY 2.0",
      "cdc-families.jpg": "PHOTO: CDC GLOBAL, CC BY 2.0",
      "cdc-child-polio.jpg": "POLIO VACCINATION &middot; PHOTO: CDC GLOBAL, CC BY 2.0",
      "fisher-student.jpg": "WITH A STUDENT, 2010 &middot; PHOTO: AARON FRIEDMAN, CC BY 2.0",
      "g_cityclub.jpg": "AI IMAGE", "g_country.jpg": "AI IMAGE",
      "paper.jpg": ""}
for _c, _o in [("cswide", 0), ("cswb", 0), ("cs31", 0), ("csdis", 0)]:
    PC[f"{_c}.mp4@{_o}"] = CSP
PC["house1.mp4@0"] = "HIS HOUSE IN OMAHA &middot; BUSINESS INSIDER"
PC["house2.mp4@0"] = "HIS HOUSE IN OMAHA &middot; BUSINESS INSIDER"
PC["abc2.mp4@0"] = "ABC NEWS &ldquo;THIS WEEK&rdquo;, 2010"
for _c in ("teflogo", "tefwide", "tefduo", "teflaugh", "tefclose"):
    PC[f"{_c}.mp4@0"] = TEFS
PC["isrq.mp4@0"] = ISRS
# AI stills (Agnes, free) only where no camera existed: Omaha's clubs in the 1960s. No faces, no text, realistic film still.
GENSTYLE = "A still frame from real filmed 35mm documentary footage, Kodak film grain, natural light, realistic, not CGI, not illustration, vertical 9:16 frame, no text, no signs with words, no logos, no visible faces. "
GEN = {"cityclub": "Exterior of a grand old private gentlemen's club in an American Midwestern city in the 1960s: heavy brick and stone facade, a closed dark wooden front door with brass handles, a doorman's empty bench, warm late-afternoon light, a 1960s car parked at the curb, quiet and exclusive mood.",
       "country": "A 1960s American country club seen across a green golf course at golden hour: a low white clubhouse with a long porch, two golfers seen from behind walking with their bags, a flag on the green, soft warm Kodachrome colours."}
# Picture plan. Shares: negative = fixed seconds, positive = share of what is left. x = object-position % or a mode ("band" = 4:3 window over a blurred copy, "wide" = 16:9 window).
# Photo x from the grid: selectusa face 0.50 -> 50; ku-portrait face 0.55 -> 55; moneynever face 0.45 -> 45; gates-2015 Buffett 0.30 -> 30;
# cdc-dr-diaha (portrait) 50; cdc-families (portrait) 50; cdc-child-polio child 0.45 -> 45.
# Bite offsets: b1 sound joins at 5.94 s (picture runs on, so it is covered from 5.80); b4 source cuts at offsets 2.66 / 3.78 (interviewer), covered 2.55-3.90.
PLAN = [
    ("h1", [(1, "P", "selectusa.jpg", 50, "")]),
    ("h2", [(-4.55, "V", "house2.mp4@0", 50, ""), (-1.28, "V", "house1.mp4@0", 50, ""), (-1.85, "V", "cswide.mp4@0", "band", ""), (1, "P", "moneynever.jpg", 45, "")]),          # Tal 2026-12-05 "the effect at 12 is weird": the gold title popped over C-SPAN, then the picture cut under it; the portrait now starts just before the title          # the house holds through "$31,500" (V2 sheet: the number landed on the C-SPAN stage)          # the real $31,500 house, then the 2006 pledge stage
    ("n2", [(.30, "V", "cswb.mp4@0", "band", "flash"), (.40, "V", "cs31.mp4@0", "band", ""), (.30, "V", "csdis.mp4@0", "band", "")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "")]),          # his own face, in sync, the whole line (the house is in the hook now: shown once)
    ("n3", [(.52, "P", "ku-portrait.jpg", 55, "num:99%"), (.48, "P", "black.jpg", 50, "still")]),          # Tal 2026-12-05: "put a black screen and make $72 billion, in the same font as GIVEN AWAY" (the CDC photo of children came out)          # Forbes estimate via Fortune 28 Nov 2026
    # ("b2", [(-2.25, "V", "b_b2_0.mp4@0", "wide", ""), (-1.95, "V", "abc2.mp4@0", "wide", ""), (-2.40, "P", "cdc-families.jpg", 50, ""), (1, "P", "cdc-child-polio.jpg", 45, "")]),
    ("n4", [(.26, "P", "paper.jpg", 50, "geo:OMAHA flash"), (.34, "P", "g_cityclub.jpg", 50, ""), (.40, "P", "g_country.jpg", 50, "")]),
    ("n5", [(.45, "P", "paper.jpg", 50, "geo:ISRAEL flash"), (-2.80, "V", "teflogo.mp4@0", "band", ""), (.55, "V", "tefduo.mp4@0", "band", "")]),
    ("b3", [(-2.90, "V", "b_b3_0.mp4@0", "wide", ""), (1, "V", "tefwide.mp4@0", "band", "")]),
    ("n6", [(1, "V", "teflaugh.mp4@0", "band", "")]),          # tefclose dropped: soft, face half out of frame on the V1 sheet
    ("n7", [(1, "V", "isrq.mp4@0", "wide", "")]),
    ("b4", [(1, "V", "b_b4_0.mp4@0", "wide", "")]),          # Tal 2026-12-05: the vaccination photo out; the bite plays through in sync, with the interviewer's own laugh (source cuts 2.66 / 3.78)
    ("n8", [(1, "P", "fisher-student.jpg", 50, "")]),          # his own written line (Thanksgiving letters, Nov 2025 and Nov 2026)
    ("end", [(1, "P", "selectusa.jpg", 50, "z1.5")]),          # callback to the FIRST picture, a tight punch-in (LESSONS 261)
]
BIGTXT = {"$72 BILLION": ("$72<br>BILLION", 300, 640)}          # the black card: two lines, big, centred (engine.py BIGTXT)
GEO = {"OMAHA": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-95.94, 41.26, 7), "lines": ["us_states.geojson"],
                 "hl": [("us_states.geojson", "name", "Nebraska")], "labels": [("OMAHA", -95.94, 40.6, 70), ("NEBRASKA", -97.6, 41.9, 44)]},
       "ISRAEL": {"box": (20, 50, 20, 40), "view0": (38, 31, 22), "view1": (35.1, 32.3, 3.2), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("TEFEN", 35.28, 33.05, 56), ("ISRAEL", 34.9, 31.3, 64)]}}
