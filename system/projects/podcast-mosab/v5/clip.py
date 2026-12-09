# V3 2026-11-25: current podcast.py (house look) + HEADLINE. V2 2026-11-23 night, Tal: "Israel is my home - then pop an Israel flag ... When I go to Israel, then put a map of Israel, zoom
# in on Israel." Captions centred (podcast.py), no cream flash, his gold outro after the render.
# Mosab Hassan Yousef, "Israel is not the enemy" (Being Jewish with Jonah Platt, live at the Jewish American Summit;
# YouTube qGjfN5iXPNw). PODCAST CLIP in the DiploAct look (formats/podcast-clip.md section 0).
# Tal's reference: @beingjewishpodcast DeHgDc1ALY9 (47K likes) = this exact passage, source 2527.5-2580.5, run whole
# (ANALYSIS-beingjewish.md section 1). Like the reference, it drops "and Palestinians" (2556.97-2558.58): he blames
# organisations, and Social Accords never blames a people. Pauses over ~0.6 s are trimmed to ~0.45-0.5 s; the
# applause after "It's my greatest ally" and after "Israel is my home" is trimmed as the reference did.
# Camera cuts in the source (ffmpeg scdet): 2531.17 side->front, 2537.42 front->wide, 2543.33 wide->front,
# 2577.04 front->side. Every piece sits inside one angle.
LEVEL = True          # 2026-11-26: rebuilt in the new podcast level (Tal: "fix the other ones and re-upload them")
SRC = "A:/CLAUDE WORK/mosab/src.mp4"
R = "A:/CLAUDE WORK/mosab/raw/"
R2 = "A:/CLAUDE WORK/mosab/raw2/"
# 1920x1080 source, full-height 9:16 crops. Faces measured on stills (work/crops.jpg):
CROPS = {"s": "crop=608:1080:840:0",     # side angle with the US + Israeli flags: face x ~1180 (56% of crop), eyes ~31% height
         "f": "crop=608:1080:596:0",     # front close-up: face x ~900 (centred), eyes ~25% height; Birthright bug (x>1510) cropped off
         "w": "crop=608:1080:896:0"}     # wide stage: him at x ~1200, Israeli flag, audience; coverage, as in the reference
PIECES = [
    (2527.46, 2528.95, "s"),     # America needs to wake up.
    (2529.42, 2531.12, "s"),     # Israel is not the enemy.
    (2531.20, 2533.90, "f"),     # Israel is the greatest ally
    (2534.30, 2537.25, "f"),     # of the United States. It's my greatest ally.
    (2540.62, 2542.55, "w"),     # Israel is my home.            (applause under it, real)
    (2544.08, 2547.36, "f"),     # So is the United States.
    (2547.50, 2550.60, "f"),     # When I go to Israel, I don't feel the difference.
    (2550.86, 2556.94, "f"),     # The only difference is the chaos the Muslim Brotherhood and Hamas and the PLO
    (2558.58, 2563.30, "f"),     # create, that they kept Israel under consistent threat
    (2564.00, 2576.98, "f"),     # and terror attacks for more than 78 years. Imagine if America ... Any democracy would have broken. Any democracy.
    (2577.06, 2580.45, "s"),     # It's a miracle that Israel is still standing.
]
NAME = (0.4, "MOSAB HASSAN YOUSEF", "BEING JEWISH WITH JONAH PLATT")
HEADLINE = "HIS FATHER CO-FOUNDED HAMAS|HE CALLS ISRAEL HOME"          # V3 2026-11-25: the premise at the top, as Luai has it
KEYS = {"wake", "ally", "home", "years", "pressure"}
# B-roll only where a word names or proves something. The named organisations (2551-2557) stay on his face.
MB = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-mosab/broll/"
OVER = [
    (2529.42, 2531.12, "card", {"key": "ENEMY"}),          # "Israel is not the enemy." (2026-11-26: more B-roll for the new level)
    (2531.20, 2533.90, "photo", {"img": MB + "g_rally.jpg", "tag": "ILLUSTRATION &middot; AI IMAGE"}),          # "Israel is the greatest ally of the United States"
    (2558.58, 2563.30, "photo", {"img": MB + "g_jaffa.jpg", "tag": "ILLUSTRATION &middot; AI IMAGE"}),          # "that they kept Israel under consistent threat" - ordinary life under it
    (2540.62, 2542.55, "flag", {"at": 2540.86, "top": 215}),          # "Israel is my home": the flag pops over the wide stage shot
    (2547.50, 2548.85, "geo", {"box": (-15, 70, 5, 62), "view0": (25, 40, 70), "view1": (35.0, 31.5, 5.2),
                               "hl": [("countries.geojson", "NAME", "Israel")], "labels": [("ISRAEL", 35.3, 33.35, 80)]}),          # "When I go to Israel,"
    (2548.85, 2550.60, "photo", {"img": R + "mahane.jpg", "pos": "50% 45%",
                                 "tag": "MAHANE YEHUDA MARKET, JERUSALEM &middot; ADAM JONES, CC BY-SA 2.0"}),          # "I don't feel the difference"
    (2565.80, 2568.90, "photo", {"img": R2 + "decl.jpg", "pos": "47% 50%",
                                 "tag": "DECLARATION OF INDEPENDENCE, 14 MAY 1948 · RUDI WEISSENSTEIN, PUBLIC DOMAIN"}),   # "more than 78 years"
    (2568.90, 2572.45, "photo", {"img": R2 + "capitol.jpg", "pos": "50% 50%",
                                 "tag": "U.S. CAPITOL, WASHINGTON · MARTIN FALBISONER, CC BY-SA 3.0"}),          # "Imagine if America"
    (2577.06, 2580.45, "punch", {"img": None,          # over his own face on the flag angle, as the 47K reference ends
                                 "words": [(2577.26, "It's a"), (2577.64, "miracle"), (2578.06, "that Israel"), (2579.06, "is still"),
                                           (2579.46, "standing.")]}),          # the engine sizes each line to fit (1350 / characters)
]
FIX = []
# out-time keyframes: quiet under the hook, swell after it, a bed under the argument, lift on "Imagine if America",
# then OUT before "It's a miracle" so the payoff lands on his voice alone.
# words.json (Groq, measured on the cut) had 6 word STARTS misplaced; they were corrected by hand against energy onsets in
# voice.wav: Israel 2.00->1.70, Israel 3.60->3.42, create 23.12->23.37, threat 26.66->26.95, and 27.60->28.13,
# Imagine 32.04->32.90. The untouched Groq copy is A:/CLAUDE WORK/mosab/work/words.groq.json. Changing PIECES
# regenerates words.json and drops these corrections: redo them.

MUSIC = "house"          # house levels: ~12 dB under in the hook, ~19 under after, silent before each punch line and under the last line
