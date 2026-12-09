# Yossi Farro (@farroyossi) - AI creator explainer, V1, 2026-12-05. FIX 2026-12-06 (review): "with celebrities" (Jake Paul's Jewishness is disputed),
# MP podcast clips re-cropped above the PZ DEALS mug (src/_orig keeps the old ones), gary.mp4 re-cropped onto Gary, no hit on ackoffice, caplow on faces.
# 22, a Chabad Hasid from Crown Heights who wraps tefillin with
# famous Jews (Lil Dicky, James Franco, Bill Ackman - first time at 58 - Jake Paul: 5.7M views). Research + every source:
# A:/CLAUDE WORK/yossi/RESEARCH.md + clips.md; fact ledger: script.md. Tone: warm, funny, persistent ("300 asked, three said yes" -
# his own words, in his own voice). LEFT OUT (brief): political figures he wrapped, the streamer (Clavicular) controversy, the
# Jake Paul "bar mitzvah" claim (the reel's burned "celebrated his Bar Mitzvah" line is CROPPED OUT), the Ben Shapiro reel, Sneako,
# the Tommy G Gaza answer, the Steinhardt post.
# Brief: system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE + UPDATE 2 (FOUNDED in every detail): rolefont
# captions, Social Accords YELLOW cards (wcard:#FACC27), 4 portraits on the name, GRADE / IMPACTS / SNAPCUTS / PACE, Founded music
# shape, cold open ~4 s on his own voice inside ONE camera shot. Full-bleed 9:16 crops on every shot (no band, no blur bars).
Y = "A:/CLAUDE WORK/yossi/"
CL, LG = Y + "clips/", Y + "long/"
MP = LG + "K8ejZy9BY1Y.mp4"          # Meaningful People podcast, 2026-06-28, 854x480 (body from ~200 s is clean; 0-40 s cold open has burned captions - NOT used)
JC = LG + "64V4AYGS_nk.mp4"          # Jew in the City Speaks, 2025-01-22, 854x480 Zoom (Yossi full-frame webcam on the bites used)
TG = LG + "QnGk6s4F_yE.mp4"          # Tommy G in Crown Heights, 2026-05-28, 854x480 (his photos with James Franco / Lil Dicky; 85-127 Gaza = never used)
CPE = CL + "CPE4yOGQHGc.mp4"          # his own vlog, NYC Diamond District, 2023-11-29, 1920x1080


def V(x0, w=608, h=1080, y0=0):          # full-bleed 9:16 crop out of a wider frame
    return f"crop={w}:{h}:{x0}:{y0}"


S480 = lambda x0: V(x0, 270, 480)          # 854x480 sources -> 270x480
MPC = S480(310)          # MP studio: Yossi's face ~x 444
JCC = S480(292)          # JITC webcam: face ~x 427
PREP_VF = "scale=-2:1080:flags=lanczos,setsar=1"          # every crop to 1080 tall (608x1080); 720p reels are not shrunk to 720
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2: FOUNDED's one small two-font line at y 0.50, each word HARD on its onset
CAPBLUR = False
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
CUTTICK = False          # FOUNDED: no ticks, no whooshes
# GOLD left at the engine default #FACC27: the engine maps it to the story gold; UPDATE 2 wants SA yellow cards (wcard:#FACC27)
END_HOLD = 1.2
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "Now the yeses include Jake Paul. That video has 5.7 million views."),
     ("n2", "Meet Yossi Farro. He's 22, from Crown Heights, Brooklyn, and he wraps tefillin with celebrities."),
     ("n3", "Every Friday since his bar mitzvah, he asked strangers in Manhattan: are you Jewish?"),
     ("n4", "At 14, a shop owner told him he wasn't Jewish. Yossi came back the next week."),
     ("n5", "Three months later, the owner's father wrapped, in that same store. And the owner?"),
     ("n6", "Then, in 2022, in an alleyway in L.A., a stranger said yes."),
     ("n7", "Yossi posted the photo. It went a little viral. Then came James Franco."),
     ("n8", "In 2024, he cold-called billionaire Bill Ackman. Two weeks later: let's do it."),
     ("n9", "Not everyone says yes. Larry David tried to put a price on it."),
     ("n10", "So why keep asking?"),
     ("n11", "Three out of 300. Five, six thousand people since, he guesses. And he's still asking.")]
# Bites: in = 0.12 s before the first word, out in the silence after the last word and BEFORE the next speaker (RMS on the 16 kHz
# wav + Groq whisper-large-v3 re-transcription of each cut alone = the control test; quoted in script.md).
ON = {"c1": (MP, [(420.63, 424.40)], (420.63, 424.60), MPC),          # "If we asked 300 people, if we got three people to wrap, that was a good week." (host speaks at 424.45; one camera shot)
      "s1": (JC, [(701.28, 705.00)], (701.28, 705.30), JCC),          # "He's like, you were here last week. Please never come back again." (next: "So" 706.28)
      "s2": (JC, [(783.78, 785.98)], (783.78, 786.30), JCC),          # "I've done tefillin with him now over a hundred times." (next: "and" 786.05)
      "t1": (JC, [(310.63, 313.15), (315.88, 316.90)], (310.63, 317.20), JCC),          # "And when we were done, he asked me, have you ever heard of Lil Dicky?" + "He's like, that's me." (next: "I'm like" 316.95; the middle "So I'm like, yeah, I think I've heard of the name." cut for length - the picture of the 2nd part is re-synced in PLAN at @5.25)
      "a1": (CL + "Sh8SVj3fxaw.mp4", [(81.40, 85.12)], (81.40, 85.50), V(231, 377, 670)),          # Yossi: "58 years old, first time wrapping tefillin, and I don't think it will be his last." (interviewer's "Wow" 85.18; crop above their burned captions, right of the logo mic)
      "l1": (CL + "Df4287iyvLD.mp4", [(32.05, 34.25)], (32.05, 34.60), V(96, 288, 512)),          # Larry David: "I can't come up with a figure." (audience laugh after; before it: "I'm trying to think of the amount of money it would take for me to do that" - said by the narrator instead, the first half is under laughter)
      "w1": (MP, [(1874.73, 1880.55)], (1874.73, 1880.75), MPC)}          # "I want to make it cool. I want to make it trendy, first of all to be a proud Jew, and second of all, to wrap tefillin."
BITELANG = {}
CLIPS = {
    # Jake Paul reel (DF3vrHWNSc6, 720x1280): crop y 270-896 keeps clear of the burned top box AND the bottom "Bar Mitzvah" line
    "jp_wrap": (CL + "DF3vrHWNSc6.mp4", 9.0, 14.0, 1.0, V(300, 352, 626, 270)),          # the wrap, both in profile, the crowd behind (the sponsor backdrop is mostly out of frame here)
    "jp_face": (CL + "DF3vrHWNSc6.mp4", 15.3, 17.4, 1.0, V(184, 352, 626, 270)),
    "jp_dance": (CL + "DF3vrHWNSc6.mp4", 33.4, 38.0, 1.0, V(184, 352, 626, 270)),          # only its first second is used: after ~34.5 s the betr (betting brand) backdrop fills the frame
    # his own clips, clean, full frame
    "market": (CL + "KsHyhSqQs_M.mp4", 1.0, 29.0, 1.0),          # following him through an LA market
    "wrapold": (CL + "hmilK3Y9kZQ.mp4", 0.5, 18.0, 1.0),          # wrapping an older man at a market stall
    "melrose": (CL + "8W73bYZSqzQ.mp4", 5.0, 120.0, 1.0),          # Melrose Ave, Dec 2022 (the early days)
    "dance": (CL + "L0tArn5Ajqo.mp4", 0.3, 12.0, 1.0),          # dancing after a 49-year-old's first wrap
    "street": (CL + "eUU16FtVlgU.mp4", 0.5, 37.0, 1.0),          # LA street (ends before its Thanks-for-watching card)
    # famous wraps, cropped clear of each reel's burned text
    "gary": (CL + "DJHQQEkNiYS.mp4", 25.5, 31.0, 1.0, V(180, 403, 716, 0)),
    "garyhug": (CL + "DJHQQEkNiYS.mp4", 52.3, 54.4, 1.0),
    "noah": (CL + "DgDORhQycjv.mp4", 7.0, 20.0, 1.0),          # JPMorgan's Noah Wintroub, clean after 6 s
    "benny": (CL + "d1k6p6y8REA.mp4", 0.5, 9.2, 1.0, V(100, 394, 701, 259)),          # Benny Blanco selfie, the "praying for Israel" text cropped off
    "stadium": (CL + "DfxPvwjyux-.mp4", 0.2, 6.4, 1.0, V(150, 417, 742, 100)),          # on the field at MetLife, burned caption cropped off
    "ackoffice": (CL + "Sh8SVj3fxaw.mp4", 16.0, 30.0, 1.0, V(176, 377, 670)),
    "ackphoto": (CL + "Sh8SVj3fxaw.mp4", 38.0, 40.4, 1.0, V(0, 377, 670)),          # Ackman in tefillin (crop-in 1)
    "ackyossi": (CL + "Sh8SVj3fxaw.mp4", 38.0, 40.4, 1.0, V(231, 377, 670)),          # Yossi beside him (crop-in 2)
    "larryhand": (CL + "Df4287iyvLD.mp4", 0.8, 3.6, 1.0, V(40, 288, 512)),          # Yossi's hand up in the audience
    "larrystage": (CL + "Df4287iyvLD.mp4", 11.2, 15.2, 1.0, V(82, 288, 512)),          # Larry David on stage
    # NYC Diamond District vlog (1920x1080 -> 608x1080)
    "arcade": (CPE, 68.0, 74.0, 1.0, V(680)),
    "jfaceA": (CPE, 195.0, 199.0, 1.0, V(400)),
    "jwrap": (CPE, 237.0, 241.0, 1.0, V(520)),
    "jwrap2": (CPE, 243.0, 247.0, 1.0, V(656)),
    "office": (CPE, 329.0, 333.0, 1.0, V(200)),
    "night": (CPE, 554.0, 559.0, 1.0, V(686)),
    "night2": (CPE, 597.0, 601.0, 1.0, V(790)),
    # Tommy G (854x480): Crown Heights street; his photos with James Franco and Lil Dicky
    "crown": (TG, 58.5, 62.5, 1.0, S480(440)),
    "franco": (TG, 19.6, 20.35, 1.0, S480(335)),
    "dicky": (TG, 20.9, 22.0, 1.0, S480(290)),
    # interview faces for the name montage
    "mpface": (MP, 886.0, 889.0, 1.0, MPC),
    "jcface": (JC, 406.0, 409.0, 1.0, JCC),
}
SEQ = [("c1", .05), ("n1", .05), ("n2", .10), ("n3", .05), ("n4", .05), ("s1", .10), ("n5", .05), ("s2", .15), ("n6", .05),
       ("t1", .05), ("n7", .05), ("n8", .05), ("a1", .15), ("n9", .05), ("l1", .20), ("n10", .05), ("w1", .15), ("n11", .30)]
WHO = {}          # FOUNDED: no lower thirds; the narrator names everyone
TEXT = {
    "c1": "If we asked | 300 people, | if we got | three people | to wrap, | that was | a good week.",
    "n1": "Now the yeses | include | Jake Paul. | That video has | 5.7 million views.",
    "n2": "Meet | Yossi Farro. | He&rsquo;s 22, | from Crown Heights, | Brooklyn, | and he wraps | tefillin | with celebrities.",
    "n3": "Every Friday | since his | bar mitzvah, | he asked strangers | in Manhattan: | are you Jewish?",
    "n4": "At 14, | a shop owner | told him | he wasn&rsquo;t Jewish. | Yossi came back | the next week.",
    "s1": "He&rsquo;s like, | you were here | last week. | Please never | come back again.",
    "n5": "Three months later, | the owner&rsquo;s father | wrapped, | in that same store. | And the owner?",
    "s2": "I&rsquo;ve done tefillin | with him now | over a hundred times.",
    "n6": "Then, | in 2022, | in an alleyway | in L.A., | a stranger | said yes.",
    "t1": "And when | we were done, | he asked me, | have you ever heard | of Lil Dicky? | He&rsquo;s like, | that&rsquo;s me.",
    "n7": "Yossi posted | the photo. | It went | a little viral. | Then came | James Franco.",
    "n8": "In 2024, | he cold-called | billionaire | Bill Ackman. | Two weeks later: | let&rsquo;s do it.",
    "a1": "58 years old, | first time | wrapping tefillin, | and I don&rsquo;t think | it&rsquo;ll be | his last.",
    "n9": "Not everyone | says yes. | Larry David | tried to put | a price on it.",
    "l1": "I can&rsquo;t come up | with a figure.",
    "n10": "So why | keep asking?",
    "w1": "I want to | make it cool. | I want to | make it trendy, | first of all | to be a proud Jew, | and second of all, | to wrap tefillin.",
    "n11": "Three out of 300. | Five, six thousand | people since, | he guesses. | And he&rsquo;s | still asking.",
}
CREDIT = {"X": "", "V": ""}
MPN, JCN, FY = "MEANINGFUL PEOPLE PODCAST", "JEW IN THE CITY SPEAKS", "@FARROYOSSI"
BITECREDIT = {"c1": MPN, "w1": MPN, "s1": JCN, "s2": JCN, "t1": JCN, "a1": FY, "l1": FY}
PC = {"paper.jpg": "", "franco.jpg": "VIA TOMMY G", "dicky.jpg": "VIA TOMMY G"}
for c_, cr_ in [("jp_wrap", FY + " &middot; 5.7M VIEWS"), ("jp_face", FY + " &middot; 5.7M VIEWS"), ("jp_dance", FY + " &middot; 5.7M VIEWS"),
                ("market", FY), ("wrapold", FY), ("melrose", FY + " &middot; MELROSE AVE, 2022"), ("dance", FY), ("street", FY),
                ("gary", FY), ("garyhug", FY), ("noah", FY), ("benny", FY), ("stadium", FY), ("ackoffice", FY), ("ackphoto", FY),
                ("ackyossi", FY), ("larryhand", FY), ("larrystage", FY), ("arcade", FY), ("jfaceA", FY), ("jwrap", FY), ("jwrap2", FY),
                ("office", FY), ("night", FY), ("night2", FY), ("crown", "TOMMY G &middot; CROWN HEIGHTS"), ("mpface", MPN), ("jcface", JCN)]:
    PC[f"{c_}.mp4@0"] = cr_
Y_ = "wcard:#FACC27"          # Social Accords yellow card; no text = the running caption is its text (black on yellow)
PLAN = [          # fixed shares (negative = seconds) cut ON the words (words.json); bite shots that return to the speaker use @offset = the
          # shot's start inside the bite, so the mouth stays in sync (SNAPCUTS moves those cuts by <= 0.04 s)
    ("c1", [(-0.56, "V", "b_c1_0.mp4@0", 50, "hit"), (-0.72, "V", "market.mp4@2.0", 50, ""), (-0.76, "V", "street.mp4@3.0", 50, ""),
            (-0.88, "V", "wrapold.mp4@2.0", 50, ""), (1, "V", "b_c1_0.mp4@2.92", 50, "")]),          # ONE camera shot of him: first and last, in sync
    ("n1", [(-0.98, "V", "jp_wrap.mp4@0", 50, "hit caplow"), (-0.42, "V", "jp_face.mp4@0", 50, ""), (-0.98, "V", "jp_dance.mp4@0.2", 50, ""),
            (1, "V", "jp_wrap.mp4@2.4", 50, "count:cap||0..5.7|_million_views")]),
    # glitch hunt 2026-12-06: crown.mp4 has a source cut at 1.07 (5 frames of a close-up flashed) -> crown 0.80 (ends on "and"), jwrap 1.44
    ("n2", [(-0.22, "V", "jfaceA.mp4@0", 50, "hit caplow"), (-0.22, "V", "mpface.mp4@0", 50, "caplow"), (-0.22, "V", "ackyossi.mp4@0.4", 50, "caplow"),          # UPDATE 2: 4 portraits on the name
            (-0.90, "V", "jcface.mp4@0", 50, "caplow"), (-0.86, "V", "night.mp4@0", 50, "caplow"), (-0.80, "V", "crown.mp4@0", 50, "caplow"),
            (-1.44, "V", "jwrap.mp4@0", 50, ""), (-0.62, "V", "benny.mp4@1.0", 50, "caplow"), (1, "V", "garyhug.mp4@0", 50, "")]),
    ("n3", [(-0.58, "P", "paper.jpg", 50, Y_), (-1.42, "V", "arcade.mp4@0", 50, ""), (-1.00, "V", "night2.mp4@0", 50, "caplow"),
            (-1.00, "V", "jwrap2.mp4@0", 50, ""), (1, "V", "jfaceA.mp4@1.5", 50, "caplow")]),
    ("n4", [(-0.76, "P", "paper.jpg", 50, Y_), (-1.02, "V", "arcade.mp4@2.6", 50, ""), (-1.10, "P", "paper.jpg", 50, Y_),
            (1, "V", "night2.mp4@1.5", 50, "caplow")]),
    ("s1", [(-1.00, "V", "b_s1_0.mp4@0", 50, ""), (-0.88, "V", "arcade.mp4@4.5", 50, ""), (1, "V", "b_s1_0.mp4@1.88", 50, "")]),
    ("n5", [(-0.96, "P", "paper.jpg", 50, Y_), (-1.60, "V", "night.mp4@2.4", 50, "caplow"), (-0.94, "V", "arcade.mp4@1.5", 50, ""),
            (1, "P", "paper.jpg", 50, Y_)]),
    ("s2", [(-0.50, "V", "b_s2_0.mp4@0", 50, ""), (1, "P", "paper.jpg", 50, Y_)]),          # the Zoom goes to gallery view at 784.35: face, then the card carries the line
    # glitch hunt 2026-12-06 (local files, originals in src/_orig/): b_s2_0 reframes at 0.13-0.20 (Zoom) -> its first 6 frames hold frame 6;
    # b_c1_0 cut to the host at 3.80 (1 frame flashed before n1) -> frames from 3.80 hold 3.77; larrystage re-cropped 44 px lower (a sliver of
    # the reel's burned yellow title at the top edge, 2.2-2.6 s); vo/l1.wav fades out over its last 0.25 s (the audience laugh was chopped)
    ("n6", [(-1.40, "P", "paper.jpg", 50, Y_), (-1.42, "V", "melrose.mp4@40", 50, ""), (1, "V", "market.mp4@12", 50, "")]),
    ("t1", [(-1.84, "V", "b_t1_0.mp4@0", 50, ""), (-0.71, "P", "dicky.jpg", 50, "hit"), (1, "V", "b_t1_0.mp4@5.28", 50, "")]),          # 2nd sound range starts at bite 2.52 s = source 315.88 = picture @5.25
    ("n7", [(-1.24, "P", "dicky.jpg", 50, "z1.25"), (-1.24, "V", "melrose.mp4@60", 50, ""), (-0.88, "P", "paper.jpg", 50, Y_),
            (1, "P", "franco.jpg", 50, "hit")]),
    ("n8", [(-1.26, "P", "paper.jpg", 50, Y_), (-1.00, "V", "jcface.mp4@1.0", 50, "caplow"), (-1.42, "V", "ackoffice.mp4@6.0", 50, "caplow"),
            (-0.90, "P", "paper.jpg", 50, Y_), (1, "V", "ackphoto.mp4@0", 50, "")]),
    ("a1", [(-1.24, "V", "b_a1_0.mp4@0", 50, ""), (-1.20, "V", "ackphoto.mp4@0.3", 50, ""), (1, "V", "b_a1_0.mp4@2.44", 50, "")]),
    ("n9", [(-1.66, "P", "paper.jpg", 50, Y_), (-0.95, "V", "larrystage.mp4@1.2", 50, "hit"), (1, "V", "larryhand.mp4@0.9", 50, "")]),
    ("l1", [(-1.10, "V", "larrystage.mp4@2.2", 50, ""), (1, "V", "b_l1_0.mp4@1.10", 50, "")]),
    ("n10", [(1, "P", "paper.jpg", 50, Y_)]),
    ("w1", [(-1.04, "V", "b_w1_0.mp4@0", 50, ""), (-1.70, "V", "dance.mp4@0", 50, ""), (-0.72, "V", "stadium.mp4@0", 50, ""),
            (-1.00, "V", "noah.mp4@2.0", 50, ""),          # gary.mp4 dropped (review 2026-12-06: the shot is car ceiling over Gary, his chin sits under any caption slot)
            (1, "V", "b_w1_0.mp4@4.46", 50, "")]),
    ("n11", [(-1.20, "V", "market.mp4@2.0", 50, ""), (-1.84, "P", "paper.jpg", 50, Y_), (-0.86, "V", "jp_wrap.mp4@0.5", 50, ""),          # the ending reuses the hook's pictures
             (1, "V", "market.mp4@18", 50, "")]),
    ("end", [(1, "V", "market.mp4@22", 50, "")]),
]
MUSIC_CUES = [("boom", "n2"), ("thin", "n3", "n4.end"), ("drop", "s1", "s2.end"), ("riser", "n6", 1.2), ("return", "n6", 0),
              ("level", "t1", -3), ("level", "a1", -3), ("level", "l1", -6), ("level", "w1", -3), ("cut", "n11.end")]          # FOUNDED: full under the hook, thin backstory, drop under the obstacle (never come back), riser + full return on the turn (2022), dead stop on the last word
MUSIC_AUTO = False          # FOUNDED: hits only on intros, dates and the end (IMPACTS), not under every card
GEO = {}
