# Nathan Straus: "Humanity is my kin. To save babies is my religion." V1, 2026-11-24. REAL-IMAGE STORY (format B): narrator + archive, no bites (he died 1931).
# LOOK = "deploy", George narrator. Theme HUMANITY WITHOUT BORDERS. Script + fact ledger + sources: script.md. AI-shot placeholders: AI-SHOTS.md.
# g_*.jpg are PLACEHOLDERS (cream cards labelled with the shot): replace with the OpenArt result (same filename) before rendering.
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "He co-owned Macy's. And he saved thousands of babies."),
     ("h2", "Not as a doctor. With milk. This is Nathan Straus's story."),
     ("n1", "In 1890, about one American baby in four did not survive infancy. The killer was often the milk."),
     ("n2", "Nathan Straus had buried children of his own. Then a cow of his died of tuberculosis, and he saw what milk could carry."),
     ("n3", "In 1893, at his own expense, he opened the first of eighteen milk depots across New York. Clean milk for a few cents. Free, if you couldn't pay."),
     ("n4", "That same winter of depression, he sold coal for five cents, or gave it away, and found beds for sixty-four thousand people."),
     ("n5", "Infant deaths around his depots dropped sharply. In Manhattan and the Bronx alone, thousands of children lived."),
     ("n6", "Later, he and his wife gave nearly two thirds of their wealth to improve life for Arabs and Jews in Palestine."),
     ("n7", "An Israeli city took his name: Netanya. Its founders hoped for his money. He had nothing left to give."),
     ("n8", "He once said: humanity is my kin. To save babies is my religion.")]
SEQ = [("h1", .12), ("h2", .30), ("n1", .25), ("n2", .30), ("n3", .30), ("n4", .25), ("n5", .30), ("n6", .25), ("n7", .30), ("n8", .40)]
WHO = {}
TEXT = {
    "h1": "!He co-owned Macy's. | And he saved | thousands of *babies.",
    "h2": "Not as a doctor. | With *milk. | This is | Nathan Straus&rsquo;s story.",
    "n1": "In 1890, | about one | American baby | in *four | did not survive | infancy. | The killer | was often | the *milk.",
    "n2": "Nathan Straus | had buried | *children | of his own. | Then a cow | of his died | of *tuberculosis, | and he saw | what milk | could carry.",
    "n3": "In *1893, | at his own | expense, | he opened | the first of | *eighteen | milk depots | across | New York. | Clean milk | for a few *cents. | Free, if | you couldn&rsquo;t | *pay.",
    "n4": "That same | winter of | depression, | he sold coal | for *five cents, | or gave | it away, | and found | beds for | *sixty-four thousand | people.",
    "n5": "Infant deaths | around | his depots | *dropped | sharply. | In Manhattan | and the Bronx | alone, | *thousands | of children | lived.",
    "n6": "Later, | he and | his wife | gave nearly | *two thirds | of their wealth | to improve | life for | Arabs | and *Jews | in Palestine.",
    "n7": "An Israeli | city took | his name: | *Netanya. | Its founders | hoped | for his money. | He had | *nothing left | to give.",
    "n8": "He once said: | *humanity | is my kin. | To save | *babies | is my *religion.",
}
CREDIT = {"X": "", "V": ""}
BITECREDIT = {}
LC = "LIBRARY OF CONGRESS (PUBLIC DOMAIN)"
PC = {"portrait-1915-c.jpg": "NATHAN STRAUS, C.1915 &middot; BAIN NEWS SERVICE, " + LC,
      "half-length.jpg": "NATHAN STRAUS &middot; " + LC,
      "three-brothers.jpg": "THE THREE STRAUS BROTHERS, BEFORE 1912 &middot; PUBLIC DOMAIN, WIKIMEDIA COMMONS",
      "hester.jpg": "NORFOLK AND HESTER STREET, NEW YORK, C.1898 &middot; PUBLIC DOMAIN, WIKIMEDIA COMMONS",
      "bayard.jpg": "BAYARD STREET TENEMENT &middot; JACOB RIIS (PUBLIC DOMAIN)",
      "milk-lab-c.jpg": "STRAUS PASTEURIZED MILK LABORATORY, WASHINGTON DC (NOT A NEW YORK DEPOT) &middot; BAIN, " + LC,
      "with-wife.jpg": "NATHAN STRAUS AND HIS WIFE &middot; BAIN NEWS SERVICE, " + LC,
      "jerusalem-center-c.jpg": "NATHAN STRAUS HEALTH CENTER, JERUSALEM &middot; MATSON COLLECTION, " + LC,
      "jerusalem-center.jpg": "NATHAN STRAUS HEALTH CENTER, JERUSALEM &middot; MATSON COLLECTION, " + LC,
      # 2026-11-24c, no repeated pictures (LESSONS 261): plates from *Disease in Milk* (Lina Straus, 1917, Internet Archive
      # diseaseinmilkrem00strarich, NOT_IN_COPYRIGHT) and Commons/LoC files; originals in A:/CLAUDE WORK/nathan-straus/dl2/
      "first-station-1893.jpg": "FIRST STRAUS MILK STATION, EAST THIRD STREET PIER, 1893 &middot; DISEASE IN MILK (1917), PUBLIC DOMAIN",
      "milk-depot-ny.jpg": "MILK DEPOT, NEW YORK &middot; NEW STUDENT&rsquo;S REFERENCE WORK, 1914 (PUBLIC DOMAIN)",
      "mothers-babies.jpg": "MOTHERS AND BABIES AT THE STRAUS LABORATORY, AVENUE C &middot; DISEASE IN MILK (1917), PUBLIC DOMAIN",
      "tompkins-station.jpg": "STRAUS MILK STATION, TOMPKINS SQUARE &middot; DISEASE IN MILK (1917), PUBLIC DOMAIN",
      "tompkins-glass.jpg": "TOMPKINS SQUARE PARK STATION, MILK BY THE GLASS &middot; DISEASE IN MILK (1917), PUBLIC DOMAIN",
      "nathanya-1930s.jpg": "NATHANYA (NETANYA), 1930s POSTCARD &middot; PUBLIC DOMAIN, WIKIMEDIA COMMONS",
      "straus-smiling.jpg": "NATHAN STRAUS &middot; BAIN NEWS SERVICE, " + LC}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
PLAN = [
    ("h1", [(.42, "P", "portrait-1915-c.jpg", 50, ""), (1, "P", "mothers-babies.jpg", 30, "")]),          # the 18 ends before "Thousands" (1.46 s), so that caption still shows
    ("h2", [(.38, "P", "three-brothers.jpg", 50, ""), (1, "P", "milk-lab-c.jpg", 38, "")]),
    ("n1", [(.5, "P", "hester.jpg", 70, "flash"), (.5, "P", "hester.jpg", 18, "z1.15")]),
    ("n2", [(.5, "P", "half-length.jpg", 50, ""), (.5, "P", "g_rawmilk.jpg", 50, "")]),
    ("n3", [(.28, "P", "first-station-1893.jpg", 45, ""), (.30, "P", "hester.jpg", 50, "geo:NY"), (.42, "P", "milk-depot-ny.jpg", 60, "")]),
    ("n4", [(-5.3, "P", "bayard.jpg", 25, ""), (1, "P", "bayard.jpg", 75, "z1.2 title:People_given_a_bed|64,000")]),
    ("n5", [(.5, "P", "tompkins-station.jpg", 50, ""), (.5, "P", "tompkins-glass.jpg", 15, "")]),
    ("n6", [(.5, "P", "jerusalem-center-c.jpg", 50, "flash"), (.5, "P", "with-wife.jpg", 56, "")]),
    ("n7", [(.62, "P", "jerusalem-center.jpg", 50, "geo:NETANYA"), (.38, "P", "nathanya-1930s.jpg", 48, "")]),
    ("n8", [(1, "P", "straus-smiling.jpg", 72, "")]),          # not a callback: z1.5 on portrait-1915-c puts his face above the frame (zoom origin 34%, face at 11%)
    ("end", [(1, "P", "straus-smiling.jpg", 72, "z1.2")]),          # back-to-back punch-in on n8
]
GEO = {"NY": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-74.0, 40.7, 4.2), "lines": ["us_states.geojson"],
              "hl": [("us_states.geojson", "name", "New York")], "labels": [("NEW YORK", -74.0, 40.0, 84)]},
       "NETANYA": {"box": (20, 50, 20, 40), "view0": (38, 31, 22), "view1": (34.86, 32.33, 2.2), "lines": [],
                   "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("NETANYA", 34.85, 32.33, 70), ("ISRAEL", 34.9, 31.3, 56)]}}
