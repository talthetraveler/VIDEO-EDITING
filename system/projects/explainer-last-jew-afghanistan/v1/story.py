# THE LAST JEW OF AFGHANISTAN: Zablon Simintov. EXPLAINER (AI-VIDEO-GUIDE C + D): George narrator, a Blender vanishing crowd
# (../blender_crowd.py) for the population countdown, OpenArt AI shots (hall, door, leaving; Nano Banana 2 -> Gemini Flash 3 s),
# real photos. Script + sources + flags: ../SCRIPT.md. Agency photos (Reuters / Getty / AFP / JDN) are NOT licensed: credited on
# screen as news use; Tal decides before posting. Left out on purpose: the Tashkent rabbi detail, the feud, jailings, divorce.
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "This was the last Jew in Afghanistan."),
     ("n2", "The Taliban jailed him, beat him, and tried to make him convert. He refused. And this is his story."),
     ("n3", "Zablon Simintov was born in Herat in nineteen fifty-nine, and became a carpet trader."),
     ("n4", "In nineteen forty-eight, more than five thousand Jews lived in Afghanistan. By nineteen sixty-nine, about three hundred. By nineteen ninety-six, ten. By two thousand and five..."),
     ("n4b", "one."),
     ("n5", "So he lived in the Kabul synagogue, and he looked after it. He kept the door open."),
     ("n6", "Every Passover, Afghan Jews in New York sent him matzah and kosher food."),
     ("n7", "Jewish groups abroad supported him. So did his Muslim neighbours."),
     ("n8", "In September twenty twenty-one, with help from rescuers, he finally left Afghanistan."),
     ("n9", "Today he lives in Ashdod, in Israel, where a rabbi fixed a mezuzah to his door."),
     ("n10", "One man kept a door open for decades. Now there's a mezuzah on his.")]
SEQ = [("n1", .30), ("n2", .25), ("n3", .25), ("n4", .80), ("n4b", .45), ("n5", .25), ("n6", .25), ("n7", .30), ("n8", .25), ("n9", .45), ("n10", .40)]
TEXT = {
    "n1": "This was | !the last Jew in Afghanistan.",
    "n2": "The *Taliban | jailed him, | beat him, | and tried to make him | *convert. | He refused. | !And this is his story.",
    "n3": "*Zablon Simintov | was born | in *Herat | in 1959, | and became | a carpet *trader.",
    "n4": "In 1948, | more than | *5,000 Jews | lived in Afghanistan. | By 1969, | about *300. | By 1996, | *ten. | By 2005...",
    "n4b": "*one.",
    "n5": "So he lived | in the Kabul *synagogue, | and he looked | after it. | He kept the door | *open.",
    "n6": "Every *Passover, | Afghan Jews | in New York | sent him matzah | and kosher *food.",
    "n7": "Jewish groups | abroad | supported him. | So did his | Muslim *neighbours.",
    "n8": "In September 2021, | with help | from rescuers, | he finally *left | Afghanistan.",
    "n9": "Today he lives | in *Ashdod, | in Israel, | where a rabbi | fixed a mezuzah | to his *door.",
    "n10": "One man | kept a door open | for *decades. | Now there&rsquo;s | a *mezuzah | on his.",
}
CREDIT = {"X": "", "V": ""}
AI = "AI RECREATION &middot; NOT A REAL PHOTO"
PC = {"simintov-everman-kabul-synagogue-2005.jpg": "ZABLON SIMINTOV, KABUL SYNAGOGUE, 2005 &middot; GEORGECARLINN, CC0",
      "simintov-shofar-cover.jpg": "OMAR SOBHANI / REUTERS VIA RFE/RL",
      "simintov-jewish-cemetery-kabul-reuters.jpg": "KABUL &middot; OMAR SOBHANI / REUTERS VIA RFE/RL",
      "simintov-prayer-book-kabul-2009-getty.jpg": "KABUL, 2009 &middot; PAULA BRONSTEIN / GETTY VIA JTA",
      "simintov-room-passover-matzos-kabul-afp.jpg": "AFP VIA YNET",
      "simintov-mezuzah-ashdod-2026-jdn.jpg": "ASHDOD &middot; JDN",
      "hall.mp4@0": AI, "door.mp4@0": AI, "leaving.mp4@0": AI,
      "kabul-synagogue-voa-2021.mp4@0": "KABUL SYNAGOGUE, 2021 &middot; VOICE OF AMERICA",
      "synagogue-door-voa-2021.mp4@0": "KABUL SYNAGOGUE, 2021 &middot; VOICE OF AMERICA",
      "packing-kabul-afp-2021.mp4@0.6": "KABUL, APRIL 2021 &middot; AFP",
      "crowd.mp4@0": "3D ILLUSTRATION &middot; NUMBERS: WIKIPEDIA, JEWISH VIRTUAL LIBRARY", "crowd.mp4@3.0": "3D ILLUSTRATION",
      "crowd.mp4@6.0": "3D ILLUSTRATION", "crowd.mp4@9.0": "3D ILLUSTRATION", "crowd.mp4@10.95": "3D ILLUSTRATION"}
PLAN = [
    ("n1", [(-1.15, "P", "simintov-shofar-cover.jpg", 50, ""), (1, "P", "simintov-everman-kabul-synagogue-2005.jpg", 50, "geo:AF")]),          # rescript 2026-11-24: hook tells the story (Tal)
    ("n2", [(-3.3, "V", "g_cell.mp4@0", 50, ""), (1, "V", "hall.mp4@0", 50, "")]),
    ("n3", [(.45, "P", "simintov-prayer-book-kabul-2009-getty.jpg", 50, "flash tag:ZABLON SIMINTOV"), (1, "P", "simintov-everman-kabul-synagogue-2005.jpg", 50, "geo:HE")]),
    ("n4", [(-4.36, "V", "crowd.mp4@0", 50, "title:1948|5,000+_JEWS"), (-2.52, "V", "crowd.mp4@3.0", 50, "title:1969|ABOUT_300"),
            (-2.40, "V", "crowd.mp4@6.0", 50, "title:1996|10"), (1, "V", "crowd.mp4@9.0", 50, "title:By|2005")]),
    ("n4b", [(1, "V", "crowd.mp4@10.95", 50, "title:2005|ONE")]),
    ("n5", [(.55, "V", "kabul-synagogue-voa-2021.mp4@0", 50, ""), (1, "V", "door.mp4@0", 50, "")]),
    ("n6", [(1, "P", "simintov-room-passover-matzos-kabul-afp.jpg", 50, "")]),
    ("n7", [(.5, "X2", "paper.jpg", 50, "map:NEW_YORK,-74.0,40.7;KABUL,69.2,34.5@-80,78,10,60"), (1, "P", "simintov-jewish-cemetery-kabul-reuters.jpg", 50, "")]),
    ("n8", [(.35, "V", "packing-kabul-afp-2021.mp4@0.6", 50, "flash title:September|2021"), (-2.0, "V", "leaving.mp4@0", 50, ""), (1, "V", "g_kplane.mp4@0", 50, "")]),          # Veo: the plane out of Kabul (leaving.mp4 is only 3 s)
    ("n9", [(.45, "P", "simintov-mezuzah-ashdod-2026-jdn.jpg", 50, "geo:IL flash"), (1, "P", "simintov-mezuzah-ashdod-2026-jdn.jpg", 50, "")]),
    ("n10", [(.4, "V", "synagogue-door-voa-2021.mp4@0", 60, ""), (1, "P", "simintov-mezuzah-ashdod-2026-jdn.jpg", 40, "z1.6")]),          # callback: tight on the mezuzah, x40 (n9 is x50 z1)
    ("end", [(1, "P", "simintov-mezuzah-ashdod-2026-jdn.jpg", 40, "z1.6")]),
]
GEO = {"AF": {"box": (50, 80, 22, 42), "view0": (66, 33, 40), "view1": (67.5, 33.8, 12),
              "ring": [("countries.geojson", "NAME", "Afghanistan")], "hl": [("countries.geojson", "NAME", "Afghanistan")],
              "labels": [("AFGHANISTAN", 66.0, 33.0, 72), ("KABUL", 69.2, 34.9, 54)]},
       "HE": {"box": (50, 80, 22, 42), "view0": (66, 33, 16), "view1": (62.6, 34.0, 6),
              "ring": [("countries.geojson", "NAME", "Afghanistan")],
              "labels": [("HERAT", 62.2, 34.6, 62)]},
       "IL": {"box": (25, 75, 20, 45), "view0": (50, 33, 46), "view1": (34.8, 31.6, 5.0),
              "ring": [("countries.geojson", "NAME", "Afghanistan")], "hl": [("countries.geojson", "NAME", "Israel")],
              "labels": [("ASHDOD", 33.4, 32.1, 60), ("ISRAEL", 36.2, 30.6, 72)]}}
