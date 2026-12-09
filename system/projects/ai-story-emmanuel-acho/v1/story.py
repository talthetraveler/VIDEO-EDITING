# EMMANUEL ACHO - AI story V1 (2026-12-07). Tal: "make an AI video about Emmanuel Acho, about him coming to Israel and meeting Holocaust
# survivors". Built to ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md + BUILD-BRIEF-2026-12-05.md (UPDATE 2/3: rolefont, SA yellow cards,
# GRADE / IMPACTS / SNAPCUTS / PACE, glitch gate). Fact ledger + every source URL: script.md. Footage/research: C:/Users/taldo/claude-work/
# emmanuel-acho/ (dl/ sources, raw/ Commons photos + _credits.tsv, tx/ Groq transcripts + cut lists, sh/ contact sheets, tools/).
# WHAT IS TRUE (and what Tal's brief assumed): the survivor meeting was NOT in Israel. Acho sat down with Auschwitz survivor Tova Friedman
# in New York (MTV News special "With One Voice", aired 31 May 2021, filmed at the Museum of Jewish Heritage). His first trip to Israel
# was a week with Noa Tishby in February 2025. The script keeps the two apart ("in New York" ... "In February 2025, Noa took him").
# TONE: no war. Noa's trip films also show Nir Oz, the Nova site, Hostage Square and the hostage families - none of those shots, words or
# shirts are used; only Jerusalem, the Western Wall, a church, dinners, the hotel arrival. No political flags.
# PICTURES (nothing cleared, every source credited on screen): MTV News interview clips as posted on Acho's own TikTok (@emmanuelacho),
# Acho's TikTok behind-the-scenes clip of Tova showing him her arm, Noa Tishby's TikToks (@noatishby: the Israel trip, the hotel arrival,
# the book promo, the NYT bestseller post), GQ (Dailymotion, 2020), Wikimedia Commons photos (CC BY / BY-SA / public domain Soviet 1945).
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "At five years old, she had a number tattooed on her arm at Auschwitz."),
     ("h2", "Decades later, she told a former NFL linebacker what she thought while hiding as a child."),
     ("h3", "Today, we're talking about Emmanuel Acho."),
     ("n1", "Born in Dallas to Nigerian parents, he played linebacker for the Philadelphia Eagles."),
     ("n2", "In 2020, he started a show called Uncomfortable Conversations with a Black Man."),
     ("n3", "Then, in New York, he sat down with Tova Friedman, one of the youngest survivors of Auschwitz."),
     ("n4", "Born in Poland in 1938, she was six when the camp was freed."),
     ("n5", "In 2024, he and Israeli writer Noa Tishby wrote Uncomfortable Conversations with a Jew. It became a New York Times bestseller."),
     ("n6", "But he had never been to Israel. In February 2025, Noa took him."),
     ("o1", "The little girl who thought she was the last Jewish child on earth raised four children."),
     ("o2", "And the man who listened to her says: being ignorant is one thing. Staying ignorant, that's the crime.")]
D = "C:/Users/taldo/claude-work/emmanuel-acho/dl/"
MTVB = D + "acho_7470338561703709998.mp4"          # @emmanuelacho TikTok 2025-02-12: the MTV interview as a 16:9 band (y 656-1259) with captions BELOW it
MTVV = D + "acho_7083960536550968619.mp4"          # @emmanuelacho TikTok 2022-04-07: MTV interview reframed 9:16, burned captions from y ~0.62
TAT = D + "acho_7086603847111560491.mp4"           # @emmanuelacho TikTok 2022-04-14: the tattoo (480x854, big kinetic captions mid-frame)
OUT = D + "acho_7328881940801621291.mp4"           # @emmanuelacho TikTok 2024-01-27: behind the scenes, Tova shows him her arm outdoors (clean)
TRIP = D + "noa_7476148716479548703.mp4"           # @noatishby TikTok 2025-02-27: "For a week, @Emmanuel Acho explored the Holy Land with me" (captions y >= 1200)
ARR = D + "noa_7472447019668344095.mp4"            # @noatishby TikTok 2025-02-17: "@Emmanuel Acho is in Israel for the first time." (hotel arrival)
BOOK = D + "acho_7332560364682399019.mp4"          # @emmanuelacho TikTok 2024-02-06: book announcement with Noa (captions y ~0.75)
NYT = D + "noa_7367078275962719530.mp4"            # @noatishby TikTok 2024-05-09: "made it on the New York Times best-selling list" (1080x1354)
GQ = D + "dm_x7waxth.mp4"                          # GQ "Emmanuel Acho Goes Undercover on YouTube, Twitter and Instagram", 2020-09-18 (Dailymotion, 1280x720 23.976)
BAND = "crop=1024:576:28:670"                      # the MTV 16:9 band, inside its black borders
TRIPC = "crop=664:1180:{}:0"                       # Noa's trip film: 9:16 above her burned captions (top at y ~1205)
TRIPL = "crop=579:1030:{}:150"                     # the same, 150 px lower: lifts a face above the middle caption line
# BITES (edges from Groq whisper-large-v3 word timings, tx/*.json, + a 20 ms RMS read, tools/rms.py):
#  t1 Tova (MTV, band): "said," ends 87.52 (-37 dB floor 87.54-87.82), "I" from 87.84 -> in 87.72; "survive." decays to -45 dB by 94.58,
#     -48 at 94.80 (file ends 94.97, nothing after) -> out 94.80. Picture 87.72-94.96 = ONE shot (source cuts 83.97, 87.00 only).
#  a1 Tova (tattoo clip): "You" onset 17.56 (17.28-17.40 is a breath at -39) -> in 17.46; "tattoo." ends 20.68, file ends 20.71 -> out 20.70.
#     Its picture carries big burned kinetic captions: the whole bite plays under the clean outdoor shots (her arm, him looking).
#  a2 Acho (Noa's trip film): "This" onset 0.06 (file starts there) -> in 0.00; "born" decays by 4.36 (-41), "because" from 4.48 -> out 4.40.
#  a3 Acho (same film): "I" onset 66.78 -> in 66.64; "beautiful." (the food) releases by 71.24, dip -43 dB 71.26-71.30, "The culture"
#     from 71.32 -> out 71.27 (a 0.03 s tail: "The culture" follows with no pause; Groq re-check of the cut, see script.md). Cut for length:
#     "The culture. ... Every individual is hopeful." (75.56-78.25; its picture is a hostage-photo shirt - never used). Picture: all B-roll.
ON = {"t1": (MTVB, [(87.72, 94.80)], (87.72, 94.96), BAND),
      "a1": (TAT, [(17.46, 20.70)], (17.46, 20.70)),
      "a2": (TRIP, [(0.00, 4.40)], (0.00, 4.40), TRIPL.format(20)),
      "a3": (TRIP, [(66.64, 71.27)], (66.64, 71.27), TRIPC.format(202))}
BITELANG = {}
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
# Source cuts (tools/cuts.py, tx/cuts.txt): every range below sits between two cuts with >= 2 frames of margin.
CLIPS = {
    # the hook: Tova shows him her arm (outdoor, NYC) - cuts 2.03, 9.94, file 14.31
    "o_arm": (OUT, 2.12, 9.84, 1.0),
    "o_wide": (OUT, 10.04, 14.25, 1.0),
    "tat": (TAT, 9.45, 11.30, 1.0, "crop=480:270:0:548"),          # tattoo close-up BELOW the burned "SEE HOW HOW SMALL IT IS AND HOW NEAT" (bottom ~y 534) - strip
    # MTV interview, the band (strip)
    "mtv_acho1": (MTVB, 29.90, 32.70, 1.0, BAND),          # him listening (cuts 29.80, 32.80)
    "mtv_acho2": (MTVB, 47.77, 51.05, 1.0, BAND),          # him listening (band cuts 47.67, 51.13)
    "mtv_acho3": (MTVB, 71.10, 73.20, 1.0, BAND),          # him listening (band cuts 71.03, 73.27)
    "mtv_wide": (MTVB, 54.87, 56.03, 1.0, BAND),           # the two-shot in the studio (cuts 54.77, 56.13)
    "mtv_tova": (MTVB, 9.00, 14.00, 1.0, BAND),            # Tova talking (8.47 -> 29.80 one shot)
    "mtv_tova2": (MTVB, 22.65, 29.70, 1.0, BAND),          # (band cuts 22.53, 29.80)
    "mtv_achoV": (MTVV, 0.10, 5.60, 1.0, "crop=466:828:127:0"),          # his close-up, above the burned caption (cut 5.73)
    # Israel, February 2025 (Noa's film, above its captions)
    "i_tower": (TRIP, 0.05, 1.20, 1.0, TRIPC.format(0)),          # Tower of David (cut 1.27)
    "i_tear": (TRIP, 10.75, 11.90, 1.0, TRIPC.format(416)),       # his face by the stones, a tear (cuts 10.67, 11.97)
    "i_tower3": (TRIP, 18.30, 19.15, 1.0, TRIPC.format(200)),     # with Noa, Old City walls (cuts 18.23, 19.23)
    "i_wwalk": (TRIP, 38.30, 40.50, 1.0, TRIPC.format(202)),      # walking to the Western Wall (cuts 38.20, 40.60)
    "i_wtouch": (TRIP, 40.70, 41.95, 1.0, "crop=1080:608:0:300"),     # his hand on the Wall (cuts 40.60, 42.03) - a 16:9 STRIP cut from y 300-908: his face is mid-frame     # his hand on the Wall (cuts 40.60, 42.03)
    "i_umb": (TRIP, 42.17, 43.70, 1.0, TRIPC.format(150)),        # laughing under an umbrella (cuts 42.10, 43.80)
    "i_church": (TRIP, 43.90, 46.85, 1.0, TRIPL.format(500)),     # inside a church, "where Jesus walked" (cuts 43.80, 46.93)
    "i_stones": (TRIP, 47.00, 48.15, 1.0, TRIPC.format(202)),     # the Wall's stones, no people (cuts 46.93, 48.23)
    "i_selfie": (TRIP, 48.32, 49.78, 1.0, TRIPC.format(330)),     # smiling with Noa (cuts 48.23, 49.87)
    "i_jeru2": (TRIP, 49.95, 50.75, 1.0, TRIPC.format(100)),      # Old City (cuts 49.87, 50.83)
    "i_rest": (TRIP, 52.02, 53.10, 1.0, TRIPC.format(150)),       # laughing at dinner (cuts 51.93, 53.20)
    "i_tower2": (TRIP, 55.92, 57.17, 1.0, TRIPC.format(100)),     # Tower of David with Noa (cuts 55.83, 57.27)
    "i_pano": (TRIP, 66.78, 69.07, 1.0, TRIPC.format(202)),       # Jerusalem hills (cuts 66.70, 69.17)
    "i_dinner": (TRIP, 69.21, 70.52, 1.0, "crop=478:850:300:330"),          # lifted twice: a diner's face sat on the caption line     # a long dinner table (cuts 69.17, 70.57)
    "i_food": (TRIP, 70.62, 72.10, 1.0, "crop=478:850:193:330"),       # the food (cuts 70.57, 72.20)
    "i_flower": (TRIP, 81.07, 82.50, 1.0, TRIPL.format(340)),     # smelling a flower (cuts 80.97, 82.60)
    "i_hug": (TRIP, 82.70, 86.07, 1.0, TRIPC.format(200)),        # "We finally did this" - the hug at the Tower of David (cuts 82.60, 86.17)
    "arr_hug": (ARR, 28.43, 33.63, 1.0, TRIPC.format(202)),       # the hotel arrival hug (cuts 28.33, 33.73)
    "arr_two": (ARR, 38.43, 46.17, 1.0, TRIPL.format(180)),       # "Emmanuel Acho. In Israel." (cuts 38.33, 46.27)
    "arr_laugh": (ARR, 47.37, 52.17, 1.0, TRIPL.format(330)),     # laughing (cuts 47.27, 52.27)
    # the book (2024)
    "k_acho": (BOOK, 0.05, 1.80, 1.0, "crop=776:1376:0:0"),           # his close-up (flash cut 1.87)
    "k_noa": (BOOK, 12.10, 14.85, 1.0, "crop=776:1376:304:0"),        # "Hi everyone, I'm Noa Tishby" (cuts 11.98, 14.91)
    "k_two": (BOOK, 19.85, 25.00, 1.0, "crop=776:1376:150:0"),        # the two of them on the couch (cuts 19.75, 25.06)
    "k_books": (BOOK, 31.23, 34.80, 1.0, "crop=776:1376:150:0"),      # the books on the table (cuts 31.13, 34.87)
    "k_card": (BOOK, 34.95, 36.40, 1.0),                              # the title card, full frame (nocap: the card says the words)
    "nyt_badge": (NYT, 0.10, 2.90, 1.0, "crop=762:1354:280:0"),       # the NYT BESTSELLER badge (cut 3.00)
    "nyt_list": (NYT, 3.10, 5.90, 1.0, "crop=762:1354:160:0"),        # the list page + the book (cut 6.00)
    # 2020 (GQ)
    "gq1": (GQ, 40.30, 47.10, 1.0, "crop=405:720:437:0,minterpolate=fps=30:mi_mode=mci"),          # at his desk, a football on the shelf
    "gq2": (GQ, 54.00, 63.80, 1.0, "crop=405:720:437:0,minterpolate=fps=30:mi_mode=mci"),
    "gq3": (GQ, 64.10, 73.10, 1.0, "crop=405:720:290:0,minterpolate=fps=30:mi_mode=mci"),          # close
    "gq4": (GQ, 73.45, 83.10, 1.0, "crop=405:720:437:0,minterpolate=fps=30:mi_mode=mci"),
}
SEQ = [("h1", .05), ("h2", .12), ("t1", .12), ("h3", .10), ("n1", .08), ("n2", .12), ("n3", .12), ("a1", .12), ("n4", .10), ("n5", .10),
       ("n6", .12), ("a2", .12), ("a3", .05), ("o1", .10), ("o2", .05)]
TEXT = {
    "h1": "At five | years old, | she had a number | tattooed | on her arm | at Auschwitz.",
    "h2": "Decades later, | she told | a former | NFL linebacker | what she thought | while hiding | as a child.",
    "t1": "I am the last child, | the last | Jewish child | on earth. | I better survive.",
    "h3": "Today, | we're talking about | Emmanuel Acho.",
    "n1": "Born in Dallas | to Nigerian parents, | he played linebacker | for the | Philadelphia Eagles.",
    "n2": "In 2020, | he started a show | called | Uncomfortable Conversations | with a Black Man.",
    "n3": "Then, | in New York, | he sat down | with Tova Friedman, | one of the youngest | survivors | of Auschwitz.",
    "a1": "You can't feel | a tattoo, | but I feel | my tattoo.",
    "n4": "Born in Poland | in 1938, | she was six | when the camp | was freed.",
    "n5": "In 2024, | he and Israeli writer | Noa Tishby | wrote | Uncomfortable Conversations | with a Jew. | It became | a New York Times | bestseller.",
    "n6": "But he had | never been | to Israel. | In February 2025, | Noa took him.",
    "a2": "This is a trip | that I feel like | I needed to take | the day I was born.",
    "a3": "I didn't realize | how beautiful | Israel was. | The people are beautiful. | The food is beautiful.",
    "o1": "The little girl | who thought | she was the last | Jewish child | on earth | raised | four children.",
    "o2": "And the man | who listened | to her says: | being ignorant | is one thing. | Staying ignorant, | that's the crime.",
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
END_HOLD = 1.0          # a 1 s hold on the hook's picture (Tova and Emmanuel outdoors), then the gold SA outro
WHO = {"t1": "TOVA FRIEDMAN &middot; AUSCHWITZ SURVIVOR", "a2": "EMMANUEL ACHO &middot; ISRAEL, 2025"}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a seg-relative second, a word (= its onset after the last cut) or None (= the rest).
    Returns the engine's PLAN parts with negative (seconds) shares; a b_ ref given as "b_xx_0.mp4@=" starts at the cut time (lip sync)."""
    ws, t, out = _W.get(seg, []), 0.0, []
    for until, k, ref, x, fl in shots:
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        elif not ws:          # before words.json exists (voice.py / prep.py import this file): a placeholder
            e = t + 1.0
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


V, P_, C = "V", "P", "paper.jpg"
PLAN = [
    _seg("h1", [("number", V, "o_arm.mp4@1.5", 50, "hit"), ("on", V, "tat.mp4@0.1", "strip", ""), ("at", V, "o_arm.mp4@3.2", 50, ""),
                (None, P_, "p_kids1.jpg", 50, "")]),          # Soviet photo, January 1945: children freed at Auschwitz
    _seg("h2", [("she", P_, C, 50, Y), ("former", V, "o_wide.mp4@0.2", 50, ""), ("what", P_, "p_eagles.jpg", 50, ""),
                ("while", V, "mtv_acho1.mp4@0.2", "strip", ""), (None, V, "mtv_tova.mp4@0.3", "strip", "")]),
    _seg("t1", [(3.05, V, "b_t1_0.mp4@=", "strip", ""), (4.90, V, "mtv_acho2.mp4@0.3", "strip", ""), (None, V, "b_t1_0.mp4@=", "strip", "")]),
    _seg("h3", [("about", V, "gq1.mp4@0.3", 50, ""), (1.18, V, "arr_laugh.mp4@1.5", 50, "hit"), (1.40, V, "i_umb.mp4@1.2", 50, ""),
                (1.62, V, "gq2.mp4@6.0", 50, ""), (1.84, V, "mtv_acho1.mp4@1.5", "strip", ""), (None, V, "gq4.mp4@5.0", 50, "")]),          # faces sit above the middle caption (mtv_achoV, k_acho and the Peabody headshot put it on his mouth - dropped)          # 4 portraits on the name (FOUNDED)
    _seg("n1", [("to", P_, "p_dallas.jpg", 50, "flag:us@Dallas"), ("he", P_, C, 50, Y + " flag:ng@Nigerian"),
                ("for", P_, "p_eagles.jpg", 30, ""), (None, P_, "p_linc.jpg", 50, "")]),
    _seg("n2", [("he", P_, C, 50, Y), ("uncomfortable", V, "gq2.mp4@0.3", 50, ""), ("black", V, "gq4.mp4@0.3", 50, ""),
                (None, V, "gq1.mp4@3.0", 50, "")]),          # gq3 (close) put the caption on his mouth
    _seg("n3", [("he", P_, "p_mjh.jpg", 50, ""), ("tova", V, "mtv_wide.mp4@0.1", "strip", ""), ("one", P_, "p_tova.jpg", "strip", "hit"),
                ("survivors", V, "mtv_tova.mp4@2.5", "strip", ""), (None, P_, "p_kids2.jpg", "strip", "")]),
    _seg("a1", [(None, V, "o_wide.mp4@0.6", 50, "")]),          # her own words under the outdoor shot of her arm (its own picture carries burned captions)
    _seg("n4", [("in", P_, "p_gdynia.jpg", 50, "flag:pl@Poland"), ("she", P_, C, 50, Y), ("when", V, "mtv_tova2.mp4@0.4", "strip", ""),
                (None, P_, "p_kids3.jpg", "strip", "")]),
    _seg("n5", [("he", P_, C, 50, Y), ("noah", V, "k_two.mp4@0.3", 50, ""), ("wrote", V, "k_noa.mp4@0.3", 50, ""),
                ("with", V, "k_books.mp4@0.3", 50, ""), ("it", V, "k_card.mp4@0.0", 50, "nocap"), ("new", V, "nyt_list.mp4@0.3", 50, ""),
                (None, V, "nyt_badge.mp4@0.3", 50, "")]),          # Groq spells Noa "Noah" in words.json; the caption (TEXT) says Noa
    _seg("n6", [("israel", V, "i_pano.mp4@1.3", 50, ""), ("in", V, "i_tower2.mp4@0.02", 50, "flag:il@Israel"), ("noah", P_, C, 50, Y), (None, V, "arr_hug.mp4@0.3", 50, "")]),
    _seg("a2", [(1.10, V, "b_a2_0.mp4@=", 50, ""), (2.30, V, "i_wtouch.mp4@0.05", "strip", ""), (3.40, V, "i_stones.mp4@0.0", 50, ""),
                (None, V, "i_hug.mp4@1.7", 50, "")]),          # i_church put the caption on his beard
    _seg("a3", [(1.15, V, "i_pano.mp4@0.1", 50, ""), (2.10, V, "i_wwalk.mp4@0.3", 50, ""), (3.40, V, "i_dinner.mp4@0.0", 50, ""),
                (None, V, "i_food.mp4@0.02", 50, "")]),          # "The people are beautiful" on the dinner table, "The food is beautiful" on the food
    _seg("o1", [("last", V, "mtv_tova.mp4@3.6", "strip", ""), ("raised", P_, "p_kids1.jpg", 50, ""), (None, P_, "p_tova.jpg", "strip40", "")]),
    _seg("o2", [("being", V, "mtv_acho3.mp4@0.1", "strip", ""), ("one", V, "i_umb.mp4@0.2", 50, ""), ("staying", V, "k_books.mp4@2.0", 50, ""),
                ("that's", V, "i_hug.mp4@0.3", 50, ""), (None, V, "o_arm.mp4@5.5", 50, "")]),          # the ending returns to the hook's picture
    ("end", [(1, V, "o_arm.mp4@6.83", 50, "")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
MTV = "MTV NEWS, 2021 &middot; VIA @EMMANUELACHO"
BITECREDIT = {"t1": MTV, "a1": MTV, "a2": "@NOATISHBY", "a3": "@NOATISHBY"}
WC = " &middot; WIKIMEDIA COMMONS"
PC = {"paper.jpg": "",
      "p_acho.jpg": "PEABODY AWARDS, CC BY-SA 4.0",
      "p_tova.jpg": "TOVA FRIEDMAN, 2010 &middot; SASHAW, CC BY 2.0",
      "p_mjh.jpg": "MUSEUM OF JEWISH HERITAGE, NEW YORK &middot; KIDFLY182, CC BY-SA 4.0",
      "p_kids1.jpg": "AUSCHWITZ, JANUARY 1945 &middot; A. VORONTSOV, PUBLIC DOMAIN",
      "p_kids2.jpg": "AUSCHWITZ, 1945 &middot; A. VORONTSOV, PUBLIC DOMAIN",
      "p_kids3.jpg": "AUSCHWITZ, JANUARY 1945 &middot; PUBLIC DOMAIN",
      "p_dallas.jpg": "DALLAS &middot; MATTHEW T RADER, CC BY-SA 4.0",
      "p_eagles.jpg": "EAGLES, 2014 &middot; KEITH ALLISON, CC BY-SA 2.0",
      "p_linc.jpg": "LINCOLN FINANCIAL FIELD &middot; JJONAHJACKALOPE, CC BY-SA 4.0",
      "p_gdynia.jpg": "GDYNIA, 1930s &middot; HENRYK PODDĘBSKI, PUBLIC DOMAIN"}
_CR = {"o_": "@EMMANUELACHO", "ta": MTV, "mt": MTV, "i_": "@NOATISHBY", "ar": "@NOATISHBY", "k_": "@EMMANUELACHO", "ny": "@NOATISHBY", "gq": "GQ, 2020"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:2], "")
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
# Full under the hook, the music CUT under Tova's own words (t1) so her voice plays dry, back with a boom on his name, thin under the
# backstory, near-silent under the survivor meeting and her tattoo line (n3-n4), return on the turn (the book, Israel), level under his
# Israel bites, then the payoff.
MUSIC_CUES = [("cut", "t1-0.08"), ("return", "h3", -3), ("boom", "h3@Emmanuel"), ("thin", "n1", "n2.end"), ("drop", "n3", "n4.end"),
              ("level", "n5", -6), ("level", "a2", -7), ("level", "o1", -5), ("cut", "o2.end")]
MUSIC_AUTO = False
GEO = {}
