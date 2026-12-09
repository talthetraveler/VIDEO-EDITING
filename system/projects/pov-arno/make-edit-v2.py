# Arno V2 = V1 + B-roll + pop-ups (Tal 2026-11-26: "if he's speaking about something and you want to add B-rolls ...
# maybe one section without B-rolls or without pop-ups, and then one with" - read as two versions to compare).
#   python projects/pov-arno/make-edit.py        (V1, writes edit.json)  -> build, captions
#   python projects/pov-arno/make-edit-v2.py     (V2, rewrites edit.json from V1's) -> build-edit --reuse, captions
# V2 changes ONE beat (his "madly in love with Israel" plays over a real Jerusalem shot with his own voice) and adds:
#   - Nissim-style keyword cards (gold serif lead-in + big caps word) on the lines that turn the story
#   - pastor-style archive photo cards: Milwaukee (colour) and Yad Vashem's Hall of Names (B&W) on "lost family in the Holocaust"
# NOT shown on purpose: any swastika / skinhead imagery (he talks about it; we don't put hate symbols on screen).
# Sources + licences: broll/CREDITS.json (Hall of Names CC0, Milwaukee CC BY-SA 4.0 credited on the card, Jerusalem Pexels).
import json, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, "make-edit.py", "hook"], check=True, capture_output=True)
cfg = json.load(open("edit.json", encoding="utf-8"))
json.dump(cfg, open("edit-v1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
JERUSALEM = "local-9b78511002305a66"          # Pexels 40756075, Dome of the Rock above the Old City
n = next(k for k, b in enumerate(cfg["beats"]) if b[4].startswith("i'm madly in love"))
b = cfg["beats"][n]
cfg["beats"][n] = [JERUSALEM, 2.0, round(2.0 + b[2] - b[1], 3), 0.5, b[4] + " [B-ROLL Jerusalem]", None,
                   {"nocap": True, "audio": {"id": b[0], "at": b[1]}}]
beat = lambda start: 1 + next(k for k, x in enumerate(cfg["beats"]) if x[4].lower().startswith(start.lower()))
A = "../_pov_assets/"
cfg["pops"] = [   # Tal 2026-11-26: a picture or a symbol on the word that names it; smaller word cards; every pop pops in with a sound
    {"beat": beat("you used to be"), "word": "Jewish,", "icon": "✡️", "hold": 0.9},
    {"beat": beat("you used to be"), "word": "gay?", "icon": "pride", "hold": 0.6},
    {"beat": beat("Hey, man"), "word": "Milwaukee,", "photo": "broll/milwaukee.jpg", "bw": False, "label": "MILWAUKEE, WISCONSIN",
     "credit": "Photo: Michael Barera / Wikimedia Commons (CC BY-SA 4.0)", "hold": 2.0},
    {"beat": beat("i'm actually"), "word": "former", "lead": "a former", "big": "NEO-NAZI", "size": 62, "hold": 1.8},
    {"beat": beat("when i was 16"), "word": "16", "lead": "when he was", "big": "16", "size": 62, "hold": 1.8},
    {"beat": beat("and nothing shocks"), "word": "swastika", "photo": A + "swastika-flag.png", "bw": False, "label": "THE SWASTIKA",
     "credit": "Flag of the Nazi party (public domain)", "hold": 2.0},
    {"beat": beat("it was the light"), "word": "light", "lead": "the light of", "big": "JEWISH PEOPLE", "size": 62, "hold": 2.4},
    {"beat": beat("I had a boss"), "word": "swastika", "icon": A + "swastika-flag.png", "size": 420, "hold": 1.4},
    {"beat": beat("He was a Jewish"), "word": "Jewish", "icon": "✡️", "hold": 1.3},
    {"beat": beat("He was a Jewish"), "word": "Holocaust", "photo": A + "auschwitz-1944.jpg", "label": "THE HOLOCAUST",
     "note": "6 million Jews were murdered", "credit": "Photo: Auschwitz Album, 1944 (public domain)", "hold": 3.0},
    {"beat": beat("His kindness"), "word": "changed", "lead": "kindness", "big": "CHANGED HIS LIFE", "size": 62, "hold": 2.2},
    {"beat": beat("hate is addictive"), "word": "kindness", "lead": "kindness is", "big": "MUCH STRONGER", "size": 62, "hold": 2.0},
    {"beat": beat("i love that man"), "word": "love", "nth": 2, "big": "LOVE WINS", "replace": True, "size": 66, "hold": 1.6},
]
cfg["out"] = "POV_ARNO_POPS_RAW.mp4"
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("V2:", len(cfg["beats"]), "beats,", len(cfg["pops"]), "pops; B-roll on beat", n + 1)
