# Nicholas Winton: "669 children. He didn't talk about it for 50 years." V1, 2026-11-24 (folder v2 = the 2026-12-15 glitch-gate rebuild of Frame.io V3). REAL-IMAGE STORY (format B):
# George narrator + his own real bites (CBS 60 Minutes, 2014) + the real BBC That's Life! studio moment (1988) as the turn.
# LOOK = "deploy". Theme HUMANITY WITHOUT BORDERS. Script + fact ledger + sources: script.md. No AI shots.
# M = "Saving the children from the Holocaust | 60 Minutes Archive", CBS 60 Minutes channel (YouTube AKe0SMPzIVQ), 1920x1080,
#     a "60 MINUTES OVERTIME" bug bottom-left (x 60-560, y 980-1060): every M crop stays clear of it (x0 >= 565 or height 960).
# T = "BBC TV's That's Life - Nicholas Winton - 28/02/1988 and 03/07/1988", "That's Life!" channel (YouTube zcGKvkjlDME), 1280x720,
#     4:3 picture at x 160-1120, a BBC bug top-left (x 205-313, y 40-70): every T crop stays clear of it.
# Neither is cleared for reuse (CBS and BBC copyright). See script.md "Rights".
# 12-15b FACE GATE (live engine): the CBS bites are extreme close-ups (chin at ~0.88 of the frame; A: sources offline, so no wider re-crop):
#   b0, b2, b3 (both shots) play in the "tall50" picture-in-blur window at z0.58 so every caption sits under the window (b0 caplow).
#   The deploy big word does not fit under that window: secret / talk / impossible / way / children / anymore are plain caption words now
#   (each line is still captioned in full). "a British family" likewise (v_photos sheet, the big block landed on a child photo).
#   669 moved off the boy's eyes onto v_list@3.35 (the list of the children); the b3 cover v_faces (a wall of big faces, no clear slot)
#   is now v_photos@2.9 (the children's 1939 photo sheets).
#   Tal 12-15 ending rule: new last line n5 "Follow for more stories." (voice.py, George): v_greet, then the boy from the hook again.
LOOK = "deploy"
END_HOLD = 1.40          # V2 2026-12-15 glitch gate: v_greet is 1.47 s long; 1.8 s froze its last frame for 0.33 s (AUDIT 74.62-74.95)
M = "A:/CLAUDE WORK/nicholas-winton/AKe0SMPzIVQ.mp4"
T = "A:/CLAUDE WORK/nicholas-winton/zcGKvkjlDME.mp4"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Nicholas Winton saved six hundred and sixty-nine children from the Nazis."),
     ("h2", "And for fifty years, almost no one knew. Until one night, on a TV show."),
     ("n1", "December 1938. A young London stockbroker skipped a ski trip, and went to Prague. Refugee parents there were desperate to get their children out."),
     ("n2", "With a few volunteers, he found a British family for every child. When the papers ran late, he had them forged."),
     ("n3", "From March 1939, the trains he organised carried them across Europe, to London."),
     ("n4", "In 1988, his wife found his old scrapbook in the attic. The BBC show That's Life went looking for his children, and sat him in the audience."),
     ("n5", "Follow for more stories.")]          # Tal 2026-12-15: the last spoken line, exactly (sa-story-style.md 2.9)
ON = {"b0": (M, [(654.50, 657.85)], (654.50, 658.30), "crop=540:960:440:0"),       # "I didn't really keep it secret. I just didn't talk about it."
      "b2": (M, [(135.30, 141.70)], (135.30, 142.20), "crop=540:960:385:0"),       # "I work on the motto that if something's not impossible, there must be a way of doing it."
      "t2": (T, [(603.85, 617.00)], (603.85, 617.50), "crop=405:720:600:0"),       # Esther Rantzen: "Can I ask, is there anyone in our audience tonight who owes their life to Nicholas Winton? If so, could you stand up, please?" ... "Mr Winton, would you like to turn around?" + the audience standing
      "b3": (M, [(720.25, 732.15)], (720.25, 732.60), "crop=540:960:520:0")}       # "I suppose it was the most emotional moment of my life, suddenly being confronted with all these children who weren't by any means children anymore."
CLIPS = {"v_win": (M, 100.30, 103.40, 1.0, "crop=608:1080:810:0"),          # archive film: young Winton holding a little boy (his face)
         "v_boy": (M, 103.40, 106.90, 1.0, "crop=540:960:262:0"),          # the same film: the boy in his arms
         "v_hank": (T, 381.40, 385.60, 1.0, "crop=348:620:268:110"),        # That's Life, Feb 1988 (y 110: the BBC bug sits at y 76-98 here): Winton wipes his eyes beside Vera Gissing
         "v_prague": (M, 356.10, 358.90, 1.0, "crop=608:1080:760:0"),       # archive film: Charles Bridge, Prague
         "v_parents": (M, 91.00, 96.00, 1.0, "crop=608:1080:620:0"),        # archive film: parents and children, Prague
         "v_photos": (M, 325.30, 331.80, 1.0, "crop=608:1080:700:0"),       # the children's photo sheets (sent out to find families)
         "v_doc": (M, 333.40, 339.20, 1.0, "crop=608:1080:880:0"),          # a child's British travel document, 1939
         "v_book": (T, 116.00, 118.05, 1.0, "crop=405:720:460:0"),          # That's Life: the scrapbook opened
         "v_page": (T, 118.40, 122.40, 1.0, "crop=405:720:418:0"),          # the scrapbook page: Winton with a child
         "v_list": (T, 139.20, 144.00, 1.0, "crop=405:720:500:0"),          # the scrapbook list of children and families
         "v_seat": (T, 601.90, 603.85, 1.0, "crop=405:720:600:0"),          # July 1988: Winton in the audience, the shot the bite continues
         "v_faces": (T, 625.60, 629.40, 1.0, "crop=405:720:500:0"),         # the people he saved, standing, smiling
         "v_greet": (T, 621.60, 623.00, 1.0, "crop=405:720:400:0")}         # July 1988: a man from the standing audience greets Winton (x 400: clear of the BBC bug). The END shot; cut by hand 2026-11-24c, prep.py not re-run (it would remake vo/)
SEQ = [("h1", .15), ("h2", .25), ("b0", .30), ("n1", .25), ("b2", .25), ("n2", .25), ("n3", .25), ("n4", .30), ("t2", .35), ("b3", .40), ("n5", .30)]
TEXT = {
    "h1": "!Nicholas Winton | saved 669 children | from the Nazis.",
    "h2": "And for *fifty years, | almost no one knew. | !Until one night, on a TV show.",
    "b0": "I didn&rsquo;t really | keep it secret. | I just didn&rsquo;t | talk about it.",
    "n1": "December 1938. | A young London | *stockbroker | skipped a ski trip, | and went to | *Prague. | Refugee parents | there were desperate | to get their | *children out.",
    "b2": "I work on | the motto | that if something&rsquo;s | not impossible, | there must be | a way | of doing it.",
    "n2": "With a few | volunteers, | he found | a British family | for every child. | When the papers | ran late, | he had them | *forged.",
    "n3": "From March 1939, | the *trains | he organised | carried them | across Europe, | to London.",
    "n4": "In 1988, | his wife found | his old *scrapbook | in the attic. | The BBC show | That&rsquo;s Life | went looking | for his children, | and sat him | in the *audience.",
    "t2": "Can I ask, | is there anyone | in our audience | tonight | who owes | their *life | to Nicholas Winton? | If so, | could you | *stand up, | please? | Mr Winton, | would you like | to turn around?",
    "n5": "Follow for | more stories.",
    "b3": "I suppose | it was the most | *emotional moment | of my life, | suddenly | being confronted | with all | these children | who weren&rsquo;t | by any means | children anymore.",
}
CBS = "CBS 60 MINUTES, 2014"
BBC = "BBC THAT&rsquo;S LIFE!, 1988"
CREDIT = {"X": ""}
BITECREDIT = {"b0": "SIR NICHOLAS WINTON, AGED 105 &middot; " + CBS, "b2": CBS, "b3": CBS,
              "t2": "HOST ESTHER RANTZEN &middot; " + BBC}
PC = {"v_win.mp4@0": "NICHOLAS WINTON, ARCHIVE FILM &middot; VIA " + CBS,
      "v_boy.mp4@0": "ARCHIVE FILM &middot; VIA " + CBS,
      "v_hank.mp4@0": "WINTON, 1988 &middot; BBC THAT&rsquo;S LIFE!",
      "v_hank.mp4@1.75": "WINTON, 1988 &middot; BBC THAT&rsquo;S LIFE!",
      "v_prague.mp4@0": "PRAGUE, ARCHIVE FILM &middot; VIA " + CBS,
      "winton-ap-1938.jpg": "NICHOLAS WINTON, 1938 &middot; ASSOCIATED PRESS (PUBLIC DOMAIN, WIKIMEDIA COMMONS)",
      "v_parents.mp4@0.21": "ARCHIVE FILM &middot; VIA " + CBS,
      "v_photos.mp4@0": "CHILDREN&rsquo;S PHOTO SHEETS &middot; VIA " + CBS,
      "v_doc.mp4@0": "A CHILD&rsquo;S BRITISH TRAVEL DOCUMENT, 1939 &middot; VIA " + CBS,
      "prague-memorial.jpg": "WINTON MEMORIAL, PRAGUE MAIN STATION (2009) &middot; LUD&Ecaron;K KOV&Aacute;&Rcaron;, CC BY-SA 3.0",
      "fur-das-kind.jpg": "KINDERTRANSPORT MEMORIAL, LIVERPOOL STREET, LONDON &middot; LOCO STEVE, CC BY-SA 2.0",
      "v_book.mp4@0": "WINTON&rsquo;S SCRAPBOOK &middot; " + BBC,
      "v_page.mp4@0": "WINTON&rsquo;S SCRAPBOOK &middot; " + BBC,
      "v_list.mp4@0": "THE LIST OF CHILDREN AND FAMILIES &middot; " + BBC,
      "v_seat.mp4@0": "SIR NICHOLAS WINTON &middot; " + BBC,
      "v_faces.mp4@0.52": "THE PEOPLE HE SAVED &middot; " + BBC,
      "v_studio.mp4@0.43": "THAT&rsquo;S LIFE! STUDIO, 1988 &middot; BBC", "v_greet.mp4@0": "SIR NICHOLAS WINTON, 1988 &middot; " + BBC}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
PLAN = [
    ("h1", [(-1.10, "V", "v_win.mp4@0", 50, ""), (-1.50, "V", "v_list.mp4@3.35", 50, "num:669"), (1, "V", "v_boy.mp4@0", 50, "")]),          # V2 12-15b face gate: the big 669 sat on the boy's eyes (bignum is fixed at y 640-870); it now lands on the scrapbook list of the children (no face), the boy follows          # 12-16 face gate: v_list -1.45 -> -1.50, so the boy (face to y 1608) comes in after "Nicholas Winton" leaves (it overlapped him by 0.04 s and had no slot)
    ("h2", [(-1.75, "V", "v_hank.mp4@0", 50, ""), (-1.9, "V", "v_hank.mp4@1.75", 50, ""), (1, "V", "v_studio.mp4@0.43", 50, "")]),          # "Until one night, on a TV show": the That's Life studio, T 560.0-563.2, crop clear of the BBC logo
    ("b0", [(1, "V", "b_b0_0.mp4@0", "tall50", "z0.58 caplow tag:SIR NICHOLAS WINTON")]),
    ("n1", [(-1.00, "V", "v_prague.mp4@0", 50, "flash"), (-1.92, "P", "winton-ap-1938.jpg", 90, ""), (-2.40, "P", "prague-memorial.jpg", 40, "geo:PRAGUE"), (-1.74, "V", "v_parents.mp4@0.21", 50, ""), (1, "V", "v_parents.mp4@3.3", 50, "")]),          # 12-16 face gate: the mother's and the man's faces in v_parents@0.21 filled y 300-1527 - no slot for "children OUT."; the clip's next shot (after its source cut at 3.17: a mother kissing her child goodbye, faces turned away) comes in on "children"
    ("b2", [(1, "V", "b_b2_0.mp4@0", "tall50", "z0.58")]),
    ("n2", [(-2.85, "V", "v_photos.mp4@0", 50, ""), (1, "V", "v_doc.mp4@0", 50, "")]),
    ("n3", [(-2.40, "P", "prague-memorial.jpg", 40, ""), (1, "P", "fur-das-kind.jpg", 40, "map:PRAGUE,14.42,50.08;LONDON,-0.13,51.51@-6,22,44,56")]),
    ("n4", [(-1.90, "V", "v_book.mp4@0", 50, "flash"), (-1.55, "V", "v_page.mp4@0", 50, ""), (-3.35, "V", "v_list.mp4@0", 50, ""), (1, "V", "v_seat.mp4@0", "tall50", "z0.58")]),          # 12-16 face gate: Winton in the audience filled the frame (face to y 1436) - no slot for "in the AUDIENCE." -> the same picture-in-blur window (z0.58) as his bites in this story
    ("t2", [(-3.64, "V", "b_t2_0.mp4@0", 50, ""), (1, "V", "b_t2_0.mp4@3.84", 50, "")]),          # V2 2026-12-15: the CBS/BBC source cuts Winton -> audience at file 3.733; split there (audience picture 0.2 s ahead of the off-screen host's voice)
    ("b3", [(-2.80, "V", "b_b3_0.mp4@0", "tall50", "z0.58"), (-3.25, "V", "v_photos.mp4@2.9", 50, ""), (1, "V", "b_b3_0.mp4@6.05", "tall50", "z0.58")]),          # V2 2026-12-15: the source cuts 1988 profile -> 2014 close-up at file 2.9: the profile ends at 2.80, the faces cover the cut, the close-up comes back in real time (lip sync)
    ("n5", [(-1.40, "V", "v_greet.mp4@0", 50, ""), (1, "V", "v_boy.mp4@1.45", 50, "")]),          # 12-15b: "Follow for more stories." - the audience greeting him (1.47 s clip), then the boy from the hook again (callback; the memorial photo was already used twice)
    ("end", [(1, "V", "v_boy.mp4@1.88", 50, "")]),          # was b_t2_0 @12.9, a repeat of the t2 bite (task 2026-11-24c): now a new shot, one of the audience greeting him
]
GEO = {"PRAGUE": {"box": (-12, 32, 40, 60), "view0": (8, 51, 26), "view1": (14.42, 50.08, 6.0), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Czechia")], "labels": [("PRAGUE", 14.42, 50.08, 70)]}}
