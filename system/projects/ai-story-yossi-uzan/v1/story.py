# Yossi Uzan: a bar mitzvah boy's gift of water to a Muslim village (Atunda, Nigeria). V1, 2026-11-24. REAL-IMAGE STORY (format B):
# his own real voice carries the decision and the ending; the George narrator joins them up. Theme HUMANITY WITHOUT BORDERS.
# LOOK = "deploy". Script + fact ledger + sources: script.md. No AI shots (every beat has a real picture).
# Footage, NOT cleared, credited on screen:
#   cexi8qbFLgU  "Yossi Uzan Bar mitsva Gifts for Humanity", ChabadAid International (YouTube, uploaded 10 Mar 2025; also posted by
#                Chabad Nigeria as 8U4N5dzk4Vg), film by ACENAIJA. 1280x720. In A:/CLAUDE WORK/yossi-uzan/.
#   Photos: Chabad.org (Nancy K. S. Hochman, 4 Apr 2024, "Photo: Chabad of Abuja") and Ynetnews (Itamar Eichner, Mar 2024, no credit shown).
#   tal-drilling-cement.jpg is Tal's copy of the Chabad.org photo uNEB12739629 (pixel-identical), so that photo is used once.
# Every clip is pre-cropped to 9:16 (405x720 out of 1280x720; crop x measured on stills with a 10% grid, fr/ and frames.jpg in the
# download folder). The source film's burned text (ACENAIJA, the ATUNDA title at 4-11 s, the yellow 2023 lower third after 208 s) is outside every crop/range.
SRC = "A:/CLAUDE WORK/yossi-uzan/cexi8qbFLgU.mp4"
def C(x0): return f"crop=405:720:{x0}:0"
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "A thirteen-year-old Jewish boy in Nigeria took his bar mitzvah money,"),
     ("h2", "and helped bring clean water to a Muslim village. This is his story."),
     ("n1", "Yossi Uzan grew up in Abuja, where his parents lead the Jewish community."),
     ("n2", "Not far away, in Atunda village, families walked for miles to find safe water."),
     ("n4", "He even helped build the well. Today, it brings water near the homes of six hundred and seventy adults, and one thousand and forty children."),
     ("n5", "When the water came on, about two thousand neighbours, most of them Muslim, came to celebrate with him."),
     ("n6", "His parents were sent to Nigeria with a mission:")]
# His bites. Sound ranges: Groq whisper-large-v3 words, every edge checked on a 50 ms RMS read (speech about -17 dB, the source film's
# music bed about -30 dB between words) and by re-transcribing the cut (script.md).
ON = {"b1": (SRC, [(102.36, 118.65)], (102.36, 118.20), C(348)),                 # "With part of the money that I got from my bar mitzvah, I decided to take a little part of it to do this water for these people in this Fulani village, so that they will have pure water to drink." (black frames in the source at 118.25-119.15: picture stops at 118.20)
      "b2": (SRC, [(63.42, 65.72), (70.08, 75.33)], (63.42, 65.72), C(438)),     # "So we come with a big truck," + "and then we go to the water and we make them pure water." (the stammered "we do a hole in the, in the, in the ground, few meters" between is dropped; his voice is over B-roll in the source, so no lip sync to keep)
      "b3": (SRC, [(91.85, 98.35)], (91.85, 98.62), C(374))}                     # "to not only help the Jewish people here, but also to help the local people." (he goes on "in every tzedakah and charity that they need" after a 0.3 s pause)
CLIPS = {"b1a": (SRC, 102.36, 118.20, 1.0, C(438)),     # b1's own source picture, played at the offset it is heard: drill close-up, drill, pipe (crop on the rig)
         "b1k": (SRC, 102.36, 118.20, 1.0, C(118)),     # ... the girl holding the pipe (112.21-113.81)
         "b1c": (SRC, 102.36, 118.20, 1.0, C(374)),     # ... the drone shot of the crowd with Yossi (114.78-116.62)
         "b3k": (SRC, 91.85, 98.62, 1.0, C(284)),       # b3's own source picture: the village children (97.00-98.63) on "the local people"
         "spr1": (SRC, 149.30, 151.36, 1.0, C(284)),    # water spraying from the new pipe, children reaching into it
         "spr2": (SRC, 153.84, 156.44, 1.0, C(400)),    # the crowd at the tap, the spray
         "spr3": (SRC, 156.48, 158.57, 1.0, C(350)),    # children under the spray
         "vill": (SRC, 12.00, 17.00, 1.0, C(438)),      # drone over Atunda's huts (the source's ATUNDA VILLAGE title ends at 11 s)
         "pit": (SRC, 0.30, 4.20, 1.0, C(566)),         # top-down: someone scooping water from a hand-dug pit (the film's opening shot; ACENAIJA mark at left is cropped out)
         "truck": (SRC, 26.10, 29.10, 1.0, C(336)),     # drone: the drilling truck driving in
         "rig": (SRC, 36.75, 38.68, 1.0, C(400)),       # drone: the rig set up, people around it
         "crowd": (SRC, 151.42, 153.78, 1.0, C(310)),   # drone: the crowd at the tank and the red ribbon
         "dance1": (SRC, 135.80, 136.93, 1.0, C(310)),  # village women dancing, hands up (the source whips in at 135.40-135.74: start after it; Tal 2026-11-25 "glitches")
         "mix": (SRC, 139.55, 142.75, 1.0, C(540)),     # the guests dancing among the village women (replaces "dance2", which crossed two source cuts at 134.40/134.60)
         "walk": (SRC, 44.65, 46.65, 1.0, C(310)),       # Yossi walking in with the rabbis
         "greet": (SRC, 50.00, 52.05, 1.0, C(438)),     # the rabbis walking among the village women
         "jews": (SRC, 129.25, 131.15, 1.0, C(374)),    # the Jewish guests arriving (rabbis, a woman with her phone)
         "jw": (SRC, 142.85, 144.50, 1.0, C(438))}      # Jewish and village women dancing together
SEQ = [("h1", .10), ("h2", .30), ("n1", .20), ("n2", .30), ("b1", .25), ("b2", .30), ("n4", .25), ("n5", .30), ("n6", .15), ("b3", .25)]
WHO = {"b1": "YOSSI UZAN, 13 &middot; ATUNDA VILLAGE, NIGERIA"}
TEXT = {
    "h1": "A 13-year-old | Jewish boy | in Nigeria | took his | bar mitzvah | *money,",
    "h2": "and helped bring | clean water | to a | *Muslim village. | !This is his story.",
    "n1": "Yossi Uzan | grew up | in *Abuja, | where his parents | lead the | Jewish community.",
    "n2": "Not far away, | in Atunda village, | families walked | for *miles | to find | safe water.",
    "b1": "With part | of the money | that I got | from my *bar mitzvah, | I decided | to take | a little part | of it | to do | this *water | for these people | in this | Fulani *village, | so that | they will have | pure water | to *drink.",
    "b2": "So we come | with a big *truck, | and then | we go to | the water, | and we make them | *pure water.",
    "n4": "He even helped | build the *well. | Today, | it brings water | near the homes | of 670 adults, | and 1,040 | *children.",
    "n5": "When the water | came on, | about | 2,000 neighbours, | most of them | *Muslim, | came to | celebrate | with *him.",
    "n6": "His parents | were sent | to Nigeria | with a *mission:",
    "b3": "To not only | help | the *Jewish people | here, | but also | to help | the *local people.",
}
FILM = "CHABADAID / CHABAD NIGERIA (YOUTUBE), FILM ACENAIJA"
CA = "CHABAD OF ABUJA / CHABAD.ORG"
YN = "YNETNEWS, MARCH 2024"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"b1": FILM, "b2": FILM, "b3": FILM}
PC = {"shoulders.jpg": "YOSSI UZAN&rsquo;S BAR MITZVAH &middot; PHOTO: " + CA,
      "mazaltov-kids.jpg": "ATUNDA VILLAGE &middot; PHOTO: " + CA,
      "tank-family.jpg": "YOSSI UZAN, 13 &middot; PHOTO: " + CA,
      "mazaltov-hut.jpg": "ATUNDA VILLAGE &middot; PHOTO: " + CA,
      "tal-drilling-cement.jpg": "YOSSI HELPS BUILD THE WELL &middot; PHOTO: " + CA,
      "ynet-tank.jpg": "THE NEW WATER TANK, ATUNDA &middot; " + YN,
      "ynet-celebration.jpg": "YOSSI UZAN&rsquo;S BAR MITZVAH CELEBRATION &middot; " + YN,
      "paper.jpg": ""}
for _c, _o in [("spr1", 0.08), ("spr2", 0.06), ("spr3", 0.05), ("vill", 0), ("pit", 0), ("pit", 2.71), ("truck", 0), ("rig", 0.05), ("crowd", 0.05), ("dance1", 0), ("mix", 0), ("walk", 0.04), ("greet", 0), ("jews", 0), ("jw", 0.07)]:
    PC[f"{_c}.mp4@{_o}"] = FILM
PC["vill.mp4@0"] = "ATUNDA VILLAGE, NIGERIA &middot; " + FILM
# Picture plan. Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
# Photo x from the 10% grid (gphotos.jpg): shoulders boy 0.52 (portrait, x 50); tank-family boy 0.61 -> 69; cement boy 0.55 -> 58;
# ynet-tank tank text 0.40 -> 34; mazaltov-kids sign 0.52 -> 52; mazaltov-hut sign 0.65 -> 74; ynet-celebration boy 0.50 -> 50.
# Bite b1 follows its own source edit, so each cutaway is in sync with his voice: offsets = source cut - 102.36
# (cuts at 102.87 Yossi, 107.64 drill, 110.01 pipe, 112.21 girl, 113.81 Yossi, 114.78 drone, 116.62 sign -> our hut photo instead).
PLAN = [
    ("h1", [(1, "P", "shoulders.jpg", 50, "")]),
    ("h2", [(-1.90, "V", "spr1.mp4@0.08", 50, ""), (1, "P", "mazaltov-kids.jpg", 52, "")]),
    ("n1", [(.40, "P", "ynet-celebration.jpg", 50, ""), (.60, "P", "paper.jpg", 50, "geo:ABUJA")]),
    ("n2", [(.50, "V", "vill.mp4@0", 50, "flash"), (.50, "V", "pit.mp4@0", 50, "")]),
    # glitch fix 2026-11-25 (Tal: "on 30 seconds there's glitches"): every cut sat ON a source cut and showed a frame of the
    # neighbouring shot. Each shot now starts >= 2 frames after its source cut and ends >= 2 frames before the next (source cuts
    # 102.869 107.641 109.977 110.010 112.212 113.814 114.748 116.617). The 0.51 s drill flash at the start is the pit shot running
    # on; his 0.97 s "so that" shot is gone (too short to be anything but a flash).
    ("b1", [(-0.58, "V", "pit.mp4@2.71", 50, ""), (-4.66, "V", "b_b1_0.mp4@0.58", 50, ""), (-2.23, "V", "b1a.mp4@5.35", 50, ""),
            (-2.07, "V", "b1a.mp4@7.72", 50, ""), (-1.47, "V", "b1k.mp4@9.92", 50, ""),
            (-1.70, "V", "b1c.mp4@12.49", 50, ""), (1, "P", "mazaltov-hut.jpg", 74, "")]),
    ("b2", [(-2.37, "V", "truck.mp4@0", 50, ""), (-1.85, "V", "rig.mp4@0.05", 50, ""), (-1.65, "V", "spr2.mp4@0.06", 50, ""), (1, "V", "spr3.mp4@0.05", 50, "")]),
    ("n4", [(.30, "P", "tal-drilling-cement.jpg", 58, "flash"), (.70, "P", "ynet-tank.jpg", 34, "")]),
    ("n5", [(-2.25, "V", "crowd.mp4@0.05", 50, "flash"), (-1.10, "V", "dance1.mp4@0", 50, ""), (1, "V", "mix.mp4@0", 50, "")]),
    ("n6", [(.5, "V", "walk.mp4@0.04", 50, ""), (.5, "V", "greet.mp4@0", 50, "")]),
    ("b3", [(-1.50, "V", "jews.mp4@0", 50, ""), (-1.44, "V", "jw.mp4@0.07", 50, ""), (-2.21, "V", "b_b3_0.mp4@2.94", 50, ""), (1, "V", "b3k.mp4@5.15", 50, "")]),
    ("end", [(1, "P", "shoulders.jpg", 50, "z1.5")]),          # callback to the FIRST picture, a tight punch-in (LESSONS 261)
]
GEO = {"ABUJA": {"box": (-20, 40, -12, 30), "view0": (12, 8, 40), "view1": (8.3, 9.06, 14.0), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Nigeria")], "labels": [("ABUJA", 7.49, 9.06, 70), ("NIGERIA", 8.7, 11.6, 56)]}}
