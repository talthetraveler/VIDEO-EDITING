# Elizabeth Taylor offered herself as a hostage at Entebbe. V1, 2026-11-24. REAL-IMAGE STORY (format B): narrator + archive, no bites.
# LOOK = "deploy", George narrator. Theme HUMANITY WITHOUT BORDERS. Script + fact ledger + sources: script.md. No AI shots (every beat has a real picture).
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Elizabeth Taylor offered herself as a hostage."),
     ("h2", "Hollywood's biggest star, for the passengers of a hijacked plane. And this is her story."),
     ("n1", "In 1959, she converted to Judaism. People said it was for a husband. She said she had wanted it for a long time."),
     ("n3", "That same year she bought a hundred thousand dollars of Israel Bonds. Egypt and Syria banned all her films."),
     ("n4", "Egypt even barred her from the country, while she was playing its most famous queen: Cleopatra."),
     ("n5", "In June 1976, hijackers took an Air France plane to Entebbe, in Uganda. More than a hundred hostages were held there, most of them Israelis."),
     ("n6", "Elizabeth Taylor offered to become a hostage herself, for them."),
     ("n7", "On July fourth, Israeli commandos flew in and brought one hundred and two of them home."),
     ("n8", "A year later, Israel's ambassador, Simcha Dinitz, revealed it. He said: the Jewish people will always remember it."),
     ("n9", "Years later, when her friend Rock Hudson was dying of AIDS, she co-founded Amfar, and helped raise more than two hundred and seventy million dollars."),
     ("n10", "Of the trees she planted in Israel with her own hands, she said: they are a new hope, that the whole world, Christian, Jew and Arab, will live as one.")]
SEQ = [("h1", .12), ("h2", .30), ("n1", .25), ("n3", .25), ("n4", .30), ("n5", .25), ("n6", .40), ("n7", .30), ("n8", .35), ("n9", .30), ("n10", .40)]
WHO = {}
TEXT = {
    "h1": "!Elizabeth Taylor | offered herself | !as a hostage.",
    "h2": "Hollywood&rsquo;s | biggest *star, | for the passengers | of a hijacked *plane. | !And this is her story.",
    "n1": "In *1959, | she converted | to *Judaism. | People said | it was for | a *husband. | She said | she had wanted it | for a long | *time.",
    "n3": "That same year | she bought | *$100,000 | of Israel Bonds. | Egypt and Syria | *banned | all her films.",
    "n4": "Egypt even | *barred her | from the country, | while she was | playing its | most famous | queen: | *Cleopatra.",
    "n5": "In | June *1976, | hijackers took | an Air France | plane to | *Entebbe, | in Uganda. | More than | a hundred | hostages | were held there, | most of them | Israelis.",
    "n6": "Elizabeth Taylor | offered to become | a *hostage | herself, | for them.",
    "n7": "On July | *fourth, | Israeli | commandos | flew in | and brought | 102 | of them | home.",
    "n8": "A year later, | Israel&rsquo;s | ambassador, | Simcha *Dinitz, | revealed it. | He said: | the Jewish people | will always | *remember it.",
    "n9": "Years later, | when her friend | Rock *Hudson | was dying | of AIDS, | she co-founded | amfAR, | and helped raise | more than | *$270 million.",
    "n10": "Of the *trees | she planted | in Israel | with her | own hands, | she said: | they are | a new *hope, | that the | whole world, | Christian, | Jew | and Arab, | will live | as *one.",
}
CREDIT = {"X": "", "V": ""}
BITECREDIT = {}
IP = "IPPA, DAN HADANI COLLECTION, NATIONAL LIBRARY OF ISRAEL (CC BY 4.0)"
PC = {"posed-1955.jpg": "ELIZABETH TAYLOR, C.1955 &middot; STUDIO PUBLICITY (PUBLIC DOMAIN), WIKIMEDIA COMMONS",
      "af-a300.jpg": "AIR FRANCE A300 F-BVGG, THE AIRCRAFT HIJACKED IN 1976 &middot; G B_NZ (CC BY-SA 2.0), FLICKR",
      "temple-israel.jpg": "TEMPLE ISRAEL OF HOLLYWOOD (RECENT PHOTO) &middot; ADAM JONES (CC BY-SA 2.0), WIKIMEDIA COMMONS",
      "todd-belgrade.jpg": "WITH HUSBAND MIKE TODD, BELGRADE &middot; STEVAN KRAGUJEVI&#262; (CC BY-SA 3.0 RS)",
      "late-1950s.jpg": "ELIZABETH TAYLOR, LATE 1950S &middot; MGM PUBLICITY (PUBLIC DOMAIN), WIKIMEDIA COMMONS",
      "cleopatra-1963.jpg": "CLEOPATRA (1963), FILM STILL &middot; PUBLIC DOMAIN, WIKIMEDIA COMMONS",
      "entebbe-hostages-1976.jpg": "RESCUED HOSTAGES ARRIVE IN ISRAEL, 4 JULY 1976 &middot; MOSHE MILNER / GPO (CC BY-SA 3.0)",
      "israel-1976-a.jpg": "ELIZABETH TAYLOR ARRIVES IN ISRAEL, 1976 &middot; " + IP,
      "israel-1976-b.jpg": "ELIZABETH TAYLOR ARRIVES IN ISRAEL, 1976 &middot; " + IP,
      "israel-1976-c.jpg": "ELIZABETH TAYLOR ARRIVES IN ISRAEL, 1976 &middot; " + IP,
      "dinitz-ford-1974.jpg": "AMBASSADOR SIMCHA DINITZ AT THE WHITE HOUSE, 9 AUG 1974 &middot; WHITE HOUSE PHOTO (PUBLIC DOMAIN)",
      "hudson-taylor.jpg": "WITH ROCK HUDSON IN GIANT (1956) &middot; FILM STAR VINTAGE (CC BY 2.0), FLICKR",
      "taylor-1981.jpg": "FILMEX TRIBUTE, LOS ANGELES, NOV 1981 &middot; PHOTO BY ALAN LIGHT (CC BY 2.0)",
      "navon-1982.jpg": "WITH OFIRA NAVON, JERUSALEM, 28 DEC 1982 &middot; " + IP,
      "af-a300-jfk-1976.jpg": "AIR FRANCE A300 F-BVGG, THE AIRCRAFT HIJACKED IN 1976, NEW YORK, FEB 1976 &middot; LARS SODERSTROM (CC BY-SA 3.0), WIKIMEDIA COMMONS"}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
PLAN = [
    ("h1", [(1, "P", "posed-1955.jpg", 50, "")]),
    ("h2", [(.40, "P", "posed-1955.jpg", 50, "z1.25"), (1, "P", "af-a300.jpg", 27, "")]),
    ("n1", [(.30, "P", "temple-israel.jpg", 42, "flash"), (.35, "P", "todd-belgrade.jpg", 50, ""), (.35, "P", "late-1950s.jpg", 50, "")]),
    ("n3", [(.45, "P", "late-1950s.jpg", 50, "z1.15 title:Israel_Bonds|$100,000"), (.55, "P", "late-1950s.jpg", 50, "geo:UAR")]),
    ("n4", [(.5, "P", "cleopatra-1963.jpg", 50, "geo:EGYPT"), (.5, "P", "cleopatra-1963.jpg", 50, "z1.15")]),
    ("n5", [(.348, "V", "g_plane.mp4@0", 50, "flash"), (.213, "P", "g_terminal.jpg", 50, "geo:ENTEBBE"), (.439, "P", "g_terminal.jpg", 50, "z1.1 num:100+")]),          # 2026-11-24c: the plane in 1976 + the terminal they were held in (af-a300.jpg was a repeat of h2)
    ("n6", [(.5, "P", "israel-1976-a.jpg", 56, ""), (.5, "P", "israel-1976-b.jpg", 62, "z1.2")]),
    ("n7", [(.5, "P", "entebbe-hostages-1976.jpg", 45, ""), (.5, "P", "entebbe-hostages-1976.jpg", 55, "z1.15 num:102")]),
    ("n8", [(.4, "P", "dinitz-ford-1974.jpg", 5, ""), (.6, "P", "israel-1976-c.jpg", 78, "z1.15")]),
    ("n9", [(.42, "P", "hudson-taylor.jpg", 50, "flash"), (.24, "P", "taylor-1981.jpg", 52, "z1.1"), (.34, "P", "taylor-1981.jpg", 52, "z1.35")]),
    ("n10", [(.22, "P", "g_planting.jpg", 50, "geo:ISRAEL"), (.16, "V", "g_planting.mp4@0", 50, ""), (.62, "P", "posed-1955.jpg", 57, "z1.6")]),          # callback: tight z1.6 on her face, x57 (first use x50); trees: israel-1976-c.jpg was a repeat of n8
    ("end", [(1, "P", "navon-1982.jpg", 80, "")]),
]
GEO = {"UAR": {"box": (15, 55, 15, 42), "view0": (36, 29, 26), "view1": (33.5, 30.5, 12), "lines": [],
               "hl": [("countries.geojson", "NAME", "Egypt"), ("countries.geojson", "NAME", "Syria")],
               "labels": [("EGYPT", 30.0, 26.5, 80), ("SYRIA", 38.5, 35.0, 70)]},
       "EGYPT": {"box": (15, 55, 15, 42), "view0": (36, 29, 26), "view1": (30.5, 27.0, 11), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Egypt")], "labels": [("EGYPT", 30.0, 26.5, 84)]},
       "ENTEBBE": {"box": (10, 55, -15, 35), "view0": (33, 15, 40), "view1": (32.4, 1.0, 9), "lines": [],
                   "hl": [("countries.geojson", "NAME", "Uganda")], "labels": [("ENTEBBE", 32.46, 0.05, 70), ("UGANDA", 32.6, 2.4, 56)]},
       "ISRAEL": {"box": (10, 55, -15, 40), "view0": (33, 15, 40), "view1": (35.0, 31.4, 5), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 34.9, 31.3, 70)]}}
