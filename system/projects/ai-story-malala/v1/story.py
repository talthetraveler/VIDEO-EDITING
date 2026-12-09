# MALALA YOUSAFZAI - AI explainer V1 (2026-12-07), Tal's own script (C:/Users/taldo/claude-work/malala/TAL-SCRIPT.md), narrated verbatim.
# Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 (rolefont, SA yellow cards, GRADE, IMPACTS, SNAPCUTS, PACE) and UPDATE 3
# (glitch gate). Fact ledger + sources: script.md. Footage/research: C:/Users/taldo/claude-work/malala/ (dl/ sources, raw/ Commons photos +
# _credits.tsv, tx/ Groq transcripts, gen/ the BBC diary clipping, tools/ sheet/preview/gate scripts, sh/ contact sheets).
# PICTURES: real news/documentary footage, nothing cleared, every broadcaster credited on screen: The New York Times "Class Dismissed"
# (2009), BBC News (2013, 2014, BBC Urdu), AFP (Swat 2013/2014, Nobel 2014), Reuters + Geo News + NRK/Nobel Media (Nobel 2014), CBS +
# ABC News (UN 2013), euronews (QE Birmingham 2012), NoComment (Birmingham school 2013), ODN (Library of Birmingham 2013, UN Messenger
# of Peace 2017), Wochit (Oxford). Photos from Wikimedia Commons (DFID CC BY 2.0, USAID public domain, CC BY / BY-SA place photos).
# Two AI stills (no faces, marked AI IMAGE): an empty hospital corridor and a plane window - no real picture of either exists.
# SENSITIVITY: no attack, bus, blood, hospital bed, wounded, weapons or fighters anywhere; the shooting is told with absences.
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "At just 15 years old, she was shot in the head because she wanted to go to school."),
     ("h2", "She survived, became a United Nations Messenger of Peace and became the youngest Nobel Peace Prize winner in history."),
     ("h3", "Today, we're talking about Malala Yousafzai."),
     ("n1", "Malala was born in 1997 in the Swat Valley of Pakistan."),
     ("n2", "Her father ran a school and raised her to believe that girls deserved the same opportunities as boys."),
     ("n3", "But when the Taliban took control of her region, they banned girls from attending school."),
     ("n4", "Schools were destroyed, and thousands of girls were denied an education."),
     ("n5", "At just 11 years old, Malala began anonymously writing for the BBC, documenting what life was like under Taliban rule."),
     ("n6", "She began publicly speaking out, demanding that girls be allowed to receive an education."),
     ("n7", "But her courage made her a target."),
     ("n8", "In 2012, at just 15 years old, she was shot in the head by the Taliban."),
     ("n9", "She was rushed to the hospital and later flown to England for medical treatment."),
     ("n10", "Against the odds, she survived."),
     ("n11", "But instead of letting fear silence her, she decided to fight even harder."),
     ("n12", "On her 16th birthday, she stood in front of the United Nations and called for every child to have access to education."),
     ("n13", "That same year, in 2013, she and her father founded the Malala Fund."),
     ("n14", "Their mission? To ensure that every girl, regardless of where she was born, has access to 12 years of free, safe and quality education."),
     ("n15", "The organization funds local education initiatives and supports activists fighting to remove the barriers preventing girls from going to school."),
     ("n16", "At 17, Malala became the youngest Nobel Peace Prize winner in history."),
     ("n17", "At 19, she became a UN Messenger of Peace."),
     ("n18", "And at 22, she graduated from Oxford University."),
     ("n19", "The very thing someone tried to take away from her, her education, became the thing she dedicated her life to giving others."),
     ("o1", "Imagine risking your life for something as simple as going to school."),
     ("o2", "Malala took one of the darkest moments of her life and turned it into a global movement to help others."),
     ("o3", "Imagine if stories like hers received as much attention as hateful content on the internet."),
     ("o4", "Imagine how different our world could be."),
     ("o5", "It's time we made kindness go viral.")]
D = "C:/Users/taldo/claude-work/malala/dl/"
ABC, REU = D + "dm_x2gw2c7.mp4", D + "dm_x2c9s6n.mp4"          # ABC News Digital special report 12 Jul 2013 (UN feed); Reuters Nobel 10 Dec 2014
NYT, BBC, URDU = D + "nh7Xi0TIV90.mkv", D + "FnloKzEAX7o.webm", D + "JqhUSbJKmIQ.mkv"          # NYT "Class Dismissed" 2009 (archive.org mirror); BBC News 2013 + "How BBC Urdu discovered Malala" 2014 (archive.org mirrors)
AT, AD, AF = D + "dm_x11tv3v.mp4", D + "dm_x15n4em.mp4", D + "dm_x2c8w2e.mp4"          # AFP (Dailymotion): Swat girls throng to school 12 Jul 2013; Malala divides opinion in Swat Oct 2013; Swat schoolgirls Dec 2014
AN, GEO, EUR, NOC = D + "dm_x2c92wm.mp4", D + "dm_x2cavn1.mp4", D + "dm_xud63y.mp4", D + "dm_xyc4b0.mp4"          # AFP Nobel 10 Dec 2014; Geo News Nobel; euronews Oct 2012 (QE Birmingham aerial); NoComment Mar 2013 (back to school, Birmingham)
A27, LIB, CBS, ODN, WOC = D + "dm_x27ntrz.mp4", D + "dm_x144mu8.mp4", D + "dm_x11v2b0.mp4", D + "dm_x5htg7y.mp4", D + "dm_x7uk0n9.mp4"          # AFP Oct 2014; ODN Library of Birmingham Sep 2013; CBS Evening News 12 Jul 2013; ODN UN Messenger of Peace Apr 2017; Wochit Oxford Jun 2020
# BITES (exact edges from Groq word timings + a 20-50 ms RMS read, tx/un_full.json, tx/reuters_nobel.json):
#  m1 UN Youth Assembly, 12 July 2013 (ABC News Digital live special report of the UN feed, 640x360 29.97): silence -50 dB before
#     "One" (onset 1038.60), "world." decays by 1048.15, next word "Education" 1049.84 -> sound 1038.48-1048.47. Picture = the same
#     medium shot 1036-1050, cropped ABOVE ABC's lower-third banner (y >= 265) and right of its LIVE bug, as a 16:9 strip.
#  m2 Nobel Peace Prize ceremony, Oslo City Hall, 10 Dec 2014 (Reuters, 640x360 25 fps): "Well, in fact," ends 28.02, dip 28.04-28.10,
#     "fact" releases 28.12-28.18, "I'm" from 28.28 (a second Groq pass heard "fact" at 28.07); "award." ends ~37.33, applause rises 38.1 -> sound 28.22-37.75. Picture = her podium shot 27.60-41.04, no logo.
ON = {"m1": (ABC, [(1038.48, 1048.47)], (1038.48, 1048.90), "crop=462:260:150:4"),
      "m2": (REU, [(28.22, 37.75)], (28.22, 38.40), "minterpolate=fps=30:mi_mode=mci")}
BITELANG = {}
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
CLIPS = {
    "nyt_tea": (NYT, 32.90, 36.10, 1.0, "crop=202:360:295:0"),
    "nyt_dad": (NYT, 57.90, 62.40, 1.0, "crop=202:360:187:0"),
    "nyt_book": (NYT, 53.60, 57.40, 1.0, "crop=202:360:219:0"),
    "nyt_radio": (NYT, 83.60, 87.30, 1.0, "crop=202:360:219:0"),
    "nyt_radio2": (NYT, 92.80, 99.50, 1.0, "crop=202:360:187:0"),
    "nyt_room": (NYT, 156.20, 158.30, 1.0, "crop=202:360:219:0"),
    "nyt_desks": (NYT, 158.70, 160.90, 1.0, "crop=202:360:219:0"),
    "nyt_doors": (NYT, 183.00, 194.00, 1.0, "crop=202:360:219:0"),
    "nyt_unif": (NYT, 261.10, 266.90, 1.0, "crop=202:360:187:0"),
    "nyt_gate": (NYT, 306.60, 309.40, 1.0, "crop=202:360:251:0"),
    "nyt_walkup": (NYT, 334.20, 338.40, 1.0, "crop=202:360:251:0"),
    "nyt_bag": (NYT, 338.80, 342.50, 1.0, "crop=202:360:187:0"),
    "nyt_classr": (NYT, 344.50, 347.60, 1.0, "crop=202:360:219:0"),
    "nyt_speak": (NYT, 348.00, 352.00, 1.0, "crop=202:360:251:0"),
    "nyt_girls": (NYT, 378.30, 381.50, 1.0, "crop=202:360:187:0"),
    "nyt_girls2": (NYT, 425.50, 427.20, 1.0, "crop=202:360:219:0"),
    "nyt_mdad": (NYT, 479.10, 482.30, 1.0, "crop=202:360:155:0"),
    "nyt_books": (NYT, 534.20, 536.20, 1.0, "crop=202:360:219:0"),
    "nyt_pc": (NYT, 536.60, 538.60, 1.0, "crop=202:360:187:0"),
    "u_bro": (URDU, 34.30, 38.80, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "u_read": (URDU, 39.20, 42.60, 1.0, "crop=608:1080:464:0,minterpolate=fps=30:mi_mode=mci"),
    "u_read2": (URDU, 42.90, 45.10, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "u_class": (URDU, 45.50, 48.10, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "u_laptop": (URDU, 48.50, 50.40, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "u_mlap": (URDU, 50.80, 55.90, 1.0, "crop=608:1080:752:0,minterpolate=fps=30:mi_mode=mci"),
    "u_page": (URDU, 57.40, 63.60, 1.0, "crop=608:1080:1040:0,minterpolate=fps=30:mi_mode=mci"),
    "u_book": (URDU, 65.40, 68.30, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "u_keys": (URDU, 73.70, 76.90, 1.0, "crop=608:1080:656:0,minterpolate=fps=30:mi_mode=mci"),
    "u_type": (URDU, 84.70, 88.40, 1.0, "crop=608:1080:752:0,minterpolate=fps=30:mi_mode=mci"),
    "b_garden": (BBC, 0.10, 2.85, 1.0, "crop=608:1080:272:0,minterpolate=fps=30:mi_mode=mci"),
    "b_ball": (BBC, 3.20, 19.00, 1.0, "crop=608:1080:368:0,minterpolate=fps=30:mi_mode=mci"),
    "b_dad": (BBC, 125.80, 130.00, 1.0, "crop=608:1080:464:0,minterpolate=fps=30:mi_mode=mci"),
    "b_alley": (BBC, 46.10, 51.10, 1.0, "crop=608:1080:752:0,minterpolate=fps=30:mi_mode=mci"),
    "b_bag": (BBC, 51.40, 54.00, 1.0, "crop=608:1080:752:0,minterpolate=fps=30:mi_mode=mci"),
    "b_young": (BBC, 54.40, 56.90, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "b_gate": (BBC, 103.60, 106.90, 1.0, "crop=608:1080:560:0,minterpolate=fps=30:mi_mode=mci"),
    "b_gate2": (BBC, 107.20, 109.50, 1.0, "crop=608:1080:656:0,minterpolate=fps=30:mi_mode=mci"),
    "b_walk": (BBC, 95.80, 100.90, 1.0, "crop=608:1080:656:0,minterpolate=fps=30:mi_mode=mci"),
    "at_walk": (AT, 1.80, 4.60, 1.0, "crop=404:720:374:0,minterpolate=fps=30:mi_mode=mci"),
    "at_gate": (AT, 4.85, 7.60, 1.0, "crop=404:720:374:0,minterpolate=fps=30:mi_mode=mci"),
    "at_feet": (AT, 10.90, 13.60, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_assy": (AT, 13.90, 18.00, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_rows": (AT, 18.30, 21.00, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_pray2": (AT, 24.40, 27.10, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_pray": (AT, 21.30, 24.10, 1.0, "crop=406:720:437:0,minterpolate=fps=30:mi_mode=mci"),
    "at_faces": (AT, 27.40, 30.10, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_city": (AT, 49.30, 53.90, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_mdad2": (AT, 65.10, 68.00, 1.0, "crop=404:720:310:0,minterpolate=fps=30:mi_mode=mci"),
    "at_alley": (AT, 79.90, 83.10, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_door": (AT, 83.40, 86.20, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_build": (AT, 86.50, 89.20, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "at_class": (AT, 119.30, 122.00, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_flag": (AD, 1.80, 4.60, 1.0, "crop=404:720:118:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_road": (AD, 66.50, 69.30, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_khushal": (AD, 100.40, 102.40, 1.0, "crop=1280:720:0:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_sit": (AD, 13.50, 16.30, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_book": (AD, 21.90, 24.70, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_board": (AD, 18.80, 21.60, 1.0, "crop=404:720:374:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_kids": (AD, 148.20, 150.90, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_girls2": (AD, 154.20, 156.80, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_classr": (AD, 157.10, 159.80, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_classr2": (AD, 188.20, 190.80, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "ad_aerial": (AD, 191.20, 193.60, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "af_class1": (AF, 7.30, 9.40, 1.0, "crop=338:600:471:0,minterpolate=fps=30:mi_mode=mci"),
    "af_class3": (AF, 12.00, 13.90, 1.0, "crop=338:600:471:0,minterpolate=fps=30:mi_mode=mci"),          # 600 rows: AFP lower third below
    "eu_qe": (EUR, 9.10, 12.80, 1.0, "crop=230:408:245:0,minterpolate=fps=30:mi_mode=mci"),
    "noc_close": (NOC, 2.90, 4.90, 1.0, "crop=224:400:204:0,minterpolate=fps=30:mi_mode=mci"),
    "noc_walk2": (NOC, 5.10, 6.90, 1.0, "crop=224:400:240:0,minterpolate=fps=30:mi_mode=mci"),
    "noc_corr": (NOC, 9.10, 11.70, 1.0, "crop=224:400:240:0,minterpolate=fps=30:mi_mode=mci"),
    "lib_red": (LIB, 120.00, 126.00, 1.0, "crop=404:720:335:0,minterpolate=fps=30:mi_mode=mci"),
    "lib_red2": (LIB, 322.00, 328.00, 1.0, "crop=404:720:310:0,minterpolate=fps=30:mi_mode=mci"),
    "cbs_full": (CBS, 87.00, 89.60, 1.0, "crop=152:272:164:0,minterpolate=fps=30:mi_mode=mci"),
    "cbs_ova": (CBS, 117.50, 121.00, 1.0, "crop=152:272:164:0,minterpolate=fps=30:mi_mode=mci"),
    "cbs_write": (CBS, 75.00, 78.50, 1.0, "crop=152:272:164:0,minterpolate=fps=30:mi_mode=mci"),
    "a27_un": (A27, 7.00, 9.50, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "a27_fund": (A27, 24.50, 27.50, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "a27_fund2": (A27, 28.00, 31.70, 1.0, "crop=406:720:590:0,minterpolate=fps=30:mi_mode=mci"),          # right of the "World Bank" backdrop text
    "an_pod": (AN, 37.50, 42.00, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "an_clap": (AN, 45.90, 48.30, 1.0, "crop=348:620:274:0,minterpolate=fps=30:mi_mode=mci"),
    "an_hall": (AN, 48.60, 52.30, 1.0, "crop=348:620:466:0,minterpolate=fps=30:mi_mode=mci"),
    "an_dipl": (AN, 82.80, 84.80, 1.0, "crop=404:720:438:0,minterpolate=fps=30:mi_mode=mci"),
    "an_two": (AN, 85.10, 87.20, 1.0, "crop=326:580:349:0,minterpolate=fps=30:mi_mode=mci"),
    "reu_hall": (REU, 0.20, 4.30, 1.0, "crop=202:360:219:0,minterpolate=fps=30:mi_mode=mci"),
    "reu_hall2": (REU, 17.40, 19.00, 1.0, "crop=202:360:219:0,minterpolate=fps=30:mi_mode=mci"),
    "reu_two": (REU, 4.60, 9.20, 1.0, "crop=202:360:187:0,minterpolate=fps=30:mi_mode=mci"),
    "reu_royal": (REU, 42.50, 44.40, 1.0, "crop=202:360:219:0,minterpolate=fps=30:mi_mode=mci"),
    "geo_pod": (GEO, 124.80, 128.80, 1.0, "crop=220:392:190:46,minterpolate=fps=30:mi_mode=mci"),          # Geo 4:3 letterbox rows 46-438; logo x>540 out of crop
    "geo_medal": (GEO, 49.20, 51.60, 1.0, "crop=270:480:153:0,minterpolate=fps=30:mi_mode=mci"),
    "geo_dipl": (GEO, 137.40, 139.00, 1.0, "crop=220:392:180:46,minterpolate=fps=30:mi_mode=mci"),
    "odn_close": (ODN, 7.00, 13.10, 1.0, "crop=332:590:346:0,minterpolate=fps=30:mi_mode=mci"),
    "odn_talk": (ODN, 15.00, 52.50, 1.0, "crop=332:590:346:0,minterpolate=fps=30:mi_mode=mci"),
    "odn_wide": (ODN, 13.40, 14.50, 1.0, "crop=332:590:474:0,minterpolate=fps=30:mi_mode=mci"),
    "woc_oxf": (WOC, 5.10, 9.50, 1.0, "crop=316:560:482:0"),
}
SEQ = [("h1", .05), ("h2", .05), ("h3", .12), ("n1", .08), ("n2", .08), ("n3", .08), ("n4", .1), ("n5", .08), ("n6", .08), ("n7", .06),
       ("n8", .1), ("n9", .08), ("n10", .06), ("n11", .1), ("n12", .25), ("m1", .25), ("n13", .08), ("n14", .08), ("n15", .1),
       ("n16", .25), ("n17", .08), ("n18", .1), ("n19", .15), ("o1", .08), ("o2", .1), ("o3", .08), ("o4", .08), ("o5", .05)]
TEXT = {
    "h1": "At just 15 | years old, | she was shot | in the head | because she wanted | to go to school.",
    "h2": "She survived, | became a | United Nations | Messenger of Peace | and became the youngest | Nobel Peace Prize | winner in history.",
    "h3": "Today, | we're talking about | Malala Yousafzai.",
    "n1": "Malala was born | in 1997 | in the Swat Valley | of Pakistan.",
    "n2": "Her father | ran a school | and raised her | to believe | that girls deserved | the same opportunities | as boys.",
    "n3": "But when the Taliban | took control | of her region, | they banned girls | from attending school.",
    "n4": "Schools | were destroyed, | and thousands of girls | were denied | an education.",
    "n5": "At just 11 | years old, | Malala began | anonymously writing | for the BBC, | documenting | what life was like | under Taliban rule.",
    "n6": "She began | publicly speaking out, | demanding that girls | be allowed | to receive | an education.",
    "n7": "But her courage | made her a target.",
    "n8": "In 2012, | at just 15 | years old, | she was shot | in the head | by the Taliban.",
    "n9": "She was rushed | to the hospital | and later flown | to England | for medical treatment.",
    "n10": "Against the odds, | she survived.",
    "n11": "But instead of | letting fear | silence her, | she decided | to fight | even harder.",
    "n12": "On her 16th birthday, | she stood in front | of the United Nations | and called for | every child | to have access | to education.",
    "m1": "One child, | one teacher, | one book | and one pen | can change | the world.",
    "n13": "That same year, | in 2013, | she and her father | founded | the Malala Fund.",
    "n14": "Their mission? | To ensure | that every girl, | regardless | of where | she was born, | has access | to 12 years | of free, | safe and quality | education.",
    "n15": "The organization funds | local education | initiatives | and supports activists | fighting to remove | the barriers | preventing girls | from going | to school.",
    "n16": "At 17, | Malala became | the youngest | Nobel Peace Prize | winner in history.",
    "m2": "I'm very proud | to be the first | Pashtun, | the first | Pakistani, | and the youngest person | to receive | this award.",
    "n17": "At 19, | she became | a UN Messenger | of Peace.",
    "n18": "And at 22, | she graduated | from Oxford University.",
    "n19": "The very thing | someone tried | to take away from her, | her education, | became the thing | she dedicated | her life | to giving others.",
    "o1": "Imagine risking | your life | for something | as simple as | going to school.",
    "o2": "Malala took one | of the darkest moments | of her life | and turned it | into a global movement | to help others.",
    "o3": "Imagine if | stories like hers | received | as much attention | as hateful content | on the internet.",
    "o4": "Imagine | how different | our world | could be.",
    "o5": "It's time | we made kindness | go viral.",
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
END_HOLD = 2.0          # the closing yellow card "Let's make kindness go viral." (the gold SA outro is appended after the render)
GEN = {"corridor": "An empty hospital corridor at night, soft green fluorescent light, a gurney parked by the wall, no people, Pakistan 2012, quiet and calm, no text.",
       "plane": "View through the oval window of a small medical jet flying above white clouds at dawn, warm sunrise light on the wing, no people, no text, no logos."}
WHO = {"m1": "MALALA YOUSAFZAI &middot; UNITED NATIONS, 2013", "m2": "NOBEL PEACE PRIZE &middot; OSLO, 2014"}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a seg-relative second, a word ("word" = its next onset after the last cut) or None (= the rest).
    Returns the engine's PLAN parts with negative (seconds) shares; a b_ ref given as "b_xx_0.mp4@=" starts at the cut time (lip sync)."""
    ws, t, out = _W.get(seg, []), 0.0, []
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
    _seg("h1", [("years", "V", "u_read2.mp4@0.2", 50, "hit"), ("she", "V", "nyt_speak.mp4@0.3", 50, ""), ("because", "V", "nyt_unif.mp4@0.3", 50, ""),
                ("go", "V", "b_bag.mp4@0", 50, ""), (None, "V", "at_gate.mp4@0.2", 50, "")]),
    _seg("h2", [("became", "V", "b_garden.mp4@0", 50, ""), ("messenger", "P", "p_unhall2.jpg", 50, ""), ("and", "V", "odn_close.mp4@1.0", 50, ""),
                ("nobel", "V", "reu_hall.mp4@0.3", 50, ""), ("winner", "V", "geo_medal.mp4@0.2", 50, ""), (None, "V", "an_pod.mp4@0.3", 50, "")]),
    _seg("h3", [("malala", "V", "geo_pod.mp4@0.3", 50, ""), (1.38, "P", "p_unga.jpg", 50, "hit"), (1.60, "P", "p_dfid.jpg", 50, ""),
                (1.82, "V", "noc_close.mp4@0.4", 50, ""), (2.04, "V", "an_pod.mp4@1.0", 50, ""), (None, "V", "odn_talk.mp4@20.0", 50, "")]),          # 4 portraits on the name (FOUNDED)
    _seg("n1", [("in", "V", "nyt_tea.mp4@0.3", 50, ""), (1.36, "P", "paper.jpg", 50, Y), ("of", "P", "p_swat.jpg", 50, ""),
                (None, "P", "p_mingora.jpg", 50, "flag:pk@Pakistan")]),
    _seg("n2", [("ran", "V", "nyt_dad.mp4@0.5", 50, "hit"), ("and", "V", "ad_khushal.mp4@0.3", "strip", ""), ("to", "V", "nyt_mdad.mp4@0.3", 50, ""),
                ("that", "V", "nyt_book.mp4@0.5", 50, ""), ("the", "V", "nyt_classr.mp4@0.3", 50, ""), ("as", "V", "af_class1.mp4@1.0", 50, ""),
                (None, "V", "u_bro.mp4@0.5", 50, "")]),
    _seg("n3", [("took", "V", "nyt_radio2.mp4@0.5", 50, ""), ("of", "V", "nyt_radio.mp4@0.5", 50, ""), ("they", "V", "ad_road.mp4@0.3", 50, ""),
                ("girls", "P", "paper.jpg", 50, Y), ("attending", "V", "nyt_gate.mp4@0.2", 50, ""), (None, "V", "nyt_doors.mp4@1.0", 50, "")]),
    _seg("n4", [("and", "V", "nyt_desks.mp4@0", 50, ""), ("thousands", "V", "nyt_room.mp4@0.3", 50, ""), ("were", "V", "nyt_bag.mp4@0.3", 50, ""),
                (None, "V", "b_alley.mp4@0.5", 50, "")]),
    _seg("n5", [("malala", "V", "u_read.mp4@0.3", 50, "hit"), ("anonymously", "V", "u_mlap.mp4@0.5", 50, ""), ("for", "V", "u_type.mp4@2.0", 50, ""),
                ("documenting", "V", "u_page.mp4@0.5", 50, ""), (None, "V", "clip_diary.mp4@0", 50, "nocap")]),
    _seg("n6", [("publicly", "V", "nyt_walkup.mp4@0.5", 50, ""), ("demanding", "V", "nyt_speak.mp4@1.6", 50, ""), ("be", "V", "ad_board.mp4@1.0", 50, ""),
                ("receive", "V", "u_class.mp4@0.3", 50, ""), (None, "V", "at_class.mp4@0.3", 50, "")]),
    _seg("n7", [("made", "P", "paper.jpg", 50, Y), (None, "V", "b_walk.mp4@0.5", 50, "")]),
    _seg("n8", [("at", "P", "paper.jpg", 50, Y), ("she", "V", "nyt_bag.mp4@2.0", 50, ""), ("by", "V", "at_alley.mp4@0.3", 50, ""),
                (None, "V", "at_build.mp4@0.3", 50, "")]),
    _seg("n9", [("and", "P", "g_corridor.jpg", 50, ""), ("to", "P", "g_plane.jpg", 50, ""), ("medical", "V", "eu_qe.mp4@0.2", 50, "flag:gb@England"),
                (None, "P", "p_qe.jpg", 50, "")]),
    _seg("n10", [("she", "V", "noc_close.mp4@0.2", 50, ""), (None, "V", "b_ball.mp4@3.3", 50, "")]),
    _seg("n11", [("letting", "V", "at_mdad2.mp4@0.2", 50, ""), ("silence", "V", "noc_corr.mp4@0.3", 50, ""), ("she", "V", "b_dad.mp4@0.3", 50, ""),
                 ("to", "V", "noc_walk2.mp4@0.2", 50, ""), (None, "V", "geo_pod.mp4@2.0", 50, "")]),
    _seg("n12", [("she", "P", "paper.jpg", 50, Y), ("of", "P", "p_unhall3.jpg", 50, ""), ("and", "V", "cbs_full.mp4@0.2", 50, ""),
                 ("every", "V", "cbs_write.mp4@0.3", 50, ""), ("to", "V", "at_rows.mp4@0.3", 50, ""), (None, "V", "cbs_ova.mp4@0.3", 50, "")]),
    _seg("m1", [(2.86, "V", "b_m1_0.mp4@=", "strip", ""), (5.06, "V", "at_assy.mp4@0.2", 50, ""), (7.56, "V", "u_book.mp4@0.2", 50, ""),
                (None, "V", "b_m1_0.mp4@=", "strip", "")]),          # her on the tape, the Swat schoolgirls the same morning (AFP), back to her for "can change the world"
    _seg("n13", [("in", "V", "a27_un.mp4@0.3", 50, ""), ("she", "P", "paper.jpg", 50, Y), ("founded", "P", "p_dad.jpg", 50, ""),
                 ("the", "V", "at_mdad2.mp4@1.5", 50, ""), (None, "V", "a27_fund.mp4@0.2", 50, "")]),
    _seg("n14", [("to", "P", "paper.jpg", 50, Y), ("that", "V", "at_pray.mp4@0.3", 50, ""), ("regardless", "V", "af_class3.mp4@0.2", 50, ""),
                 ("she", "V", "ad_classr.mp4@0.2", 50, ""), ("has", "V", "nyt_girls2.mp4@0.6", 50, ""), ("to", "V", "ad_classr2.mp4@0.2", 50, ""),
                 ("free", "V", "ad_sit.mp4@0.3", 50, "count:cap||0..12|_years"), ("education", "V", "ad_kids.mp4@0.2", 50, ""),
                 (None, "V", "at_faces.mp4@0.2", 50, "")]),
    _seg("n15", [("local", "V", "a27_fund2.mp4@0.2", 50, ""), ("initiatives", "V", "af_class1.mp4@0.2", 50, ""), ("and", "V", "ad_board.mp4@0.3", 50, ""),
                 ("activists", "P", "p_fund.jpg", 50, ""), ("to", "P", "p_dfid.jpg", 50, ""), ("preventing", "V", "ad_girls2.mp4@0.2", 50, ""),
                 ("from", "V", "at_walk.mp4@0.2", 50, ""), (None, "V", "b_gate.mp4@0.3", 50, "")]),
    _seg("n16", [("malala", "P", "paper.jpg", 50, Y), ("the", "P", "p_oslodusk.jpg", 50, ""), ("prize", "V", "reu_hall2.mp4@0", 50, "flag:no@Nobel"),
                 ("in", "V", "an_dipl.mp4@0.2", 50, ""), (None, "V", "an_two.mp4@0.2", 50, "")]),
    _seg("n17", [("she", "P", "paper.jpg", 50, Y), ("messenger", "V", "odn_talk.mp4@5.0", 50, ""), (None, "V", "odn_close.mp4@3.5", 50, "")]),
    _seg("n18", [("she", "P", "paper.jpg", 50, Y), ("oxford", "V", "woc_oxf.mp4@0.2", 50, ""), (None, "P", "p_radcam.jpg", 50, "")]),
    _seg("n19", [("someone", "V", "nyt_books.mp4@0.2", 50, ""), ("take", "V", "nyt_unif.mp4@2.5", 50, ""), ("her", "V", "nyt_desks.mp4@1.0", 50, ""),
                 ("became", "V", "u_read2.mp4@0.6", 50, ""), ("her", "P", "p_nobel2.jpg", 40, ""), ("to", "V", "ad_kids.mp4@1.4", 50, ""),
                 (None, "V", "af_class3.mp4@0.4", 50, "")]),          # the hook's pictures come back (FOUNDED: the ending rhymes with the hook)
    _seg("o1", [("for", "V", "b_bag.mp4@1.0", 50, ""), ("going", "V", "at_gate.mp4@1.0", 50, ""), (None, "V", "b_gate2.mp4@0.2", 50, "")]),
    _seg("o2", [("of", "V", "odn_talk.mp4@12.0", 50, ""), ("and", "V", "nyt_room.mp4@0.5", 50, ""), ("into", "V", "an_pod.mp4@2.0", 50, ""),
                ("to", "V", "at_rows.mp4@1.2", 50, ""), (None, "V", "ad_classr2.mp4@1.2", 50, "")]),
    _seg("o3", [("stories", "P", "paper.jpg", 50, Y), ("as", "V", "u_type.mp4@0.3", 50, ""), ("hateful", "V", "nyt_pc.mp4@0.2", 50, ""),
                (None, "V", "u_laptop.mp4@0.0", 50, "")]),
    _seg("o4", [("our", "V", "at_pray2.mp4@0.3", 50, ""), (None, "V", "ad_aerial.mp4@0.2", 50, "")]),
    _seg("o5", [("kindness", "V", "a27_fund2.mp4@1.5", 50, ""), (None, "V", "b_ball.mp4@1.0", 50, "")]),
    ("end", [(1, "P", "paper.jpg", 50, "wcard:#FACC27:Let&rsquo;s_make|kindness_go_viral.")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"m1": "ABC NEWS &middot; UN WEB TV FEED", "m2": "REUTERS"}
PC = {"paper.jpg": "", "g_corridor.jpg": "AI IMAGE", "g_plane.jpg": "AI IMAGE",
      "p_unga.jpg": "UN GENERAL ASSEMBLY, 2013 &middot; USAID", "p_nobel2.jpg": "OSLO, 10 DEC 2014 &middot; BAIR175, CC BY-SA 4.0",
      "p_swat.jpg": "SWAT VALLEY &middot; HAMMADASLAM1111, CC BY-SA 4.0",
      "p_mingora.jpg": "MINGORA, SWAT &middot; IMRANRASHID26, CC BY-SA 3.0", "p_qe.jpg": "QUEEN ELIZABETH HOSPITAL, BIRMINGHAM &middot; TONY HISGETT, CC BY 2.0",
      "p_unhall3.jpg": "UN GENERAL ASSEMBLY HALL &middot; BASIL D SOUFI, CC BY-SA 3.0", "p_unhall2.jpg": "UN GENERAL ASSEMBLY HALL &middot; BASIL D SOUFI, CC BY-SA 3.0", "p_dad.jpg": "MALALA &amp; ZIAUDDIN YOUSAFZAI, 2013 &middot; USAID",
      "p_fund.jpg": "MALALA FUND, 2016 &middot; DFID, CC BY 2.0",
      "p_dfid.jpg": "DFID, 2017 &middot; CC BY 2.0", "p_oslodusk.jpg": "OSLO CITY HALL &middot; JORGE L&Aacute;SCAR, CC BY 2.0",
      "p_radcam.jpg": "OXFORD &middot; JULIAN HERZOG, CC BY 4.0"}
_CR = {"nyt": "THE NEW YORK TIMES, 2009", "u_": "BBC NEWS", "b_": "BBC NEWS, 2013", "at": "AFP, 2013", "ad": "AFP, 2013", "af": "AFP, 2014",
       "eu": "EURONEWS, 2012", "no": "NOCOMMENT TV, 2013", "li": "ODN, 2013", "cb": "CBS NEWS, 2013", "a2": "AFP, 2014", "an": "AFP &middot; NRK / NOBEL MEDIA, 2014",
       "re": "REUTERS, 2014", "ge": "GEO NEWS, 2014", "od": "UNITED NATIONS, 2017 &middot; VIA ODN", "wo": "OXFORD &middot; VIA WOCHIT"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:3] if c_[:3] == "nyt" else c_[:2], "")
PC["u_page.mp4@0"] = "BBC URDU, 2009"
PC["clip_diary.mp4@0"] = ""
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, a boom on the name, thin under the backstory, near-silence under the shooting (n7-n10), back on "fight even
# harder" (the turn), the music CUT under both of her own bites so her voice plays dry, back for the Fund and the payoff.
MUSIC_CUES = [("boom", "h3@Malala"), ("thin", "n1", "n6.end"), ("riser", "n7", 1.0), ("drop", "n7", "n10.end"), ("return", "n11", 0),
              ("cut", "n12.end"), ("return", "n13", -4), ("level", "n17", -5), ("level", "o1", -5)]
MUSIC_AUTO = False
GEO = {}
