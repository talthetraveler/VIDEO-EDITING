# THE MILWAUKEE MOSQUE SHOOTING - AI explainer V1, 2026-12-12 (built 2026-12-12). Tal: "make an AI explainer video ... about the shooting
# that just happened recently in the Muslim mosque ... how hate speech ... figures that left also the cause and how it's possible to leave,
# and hate against any people is bad." + (coordinator, Tal's words) the last line n13 "We must use social media to speak out against all
# forms of hate." over thesocialaccords.org.
# HARD RULES: the attacker is never named or shown; nothing from his livestream or his document (ABC7's report carries livestream frames at
# ~36-38, 76, 94-100 s and a photo of him at ~40 s - none of those ranges is used); no graphic images; no politicians (the mayor's press
# conference is not used; the police chief is not shown either). No picket sign (Megan's TED slides at 40/72 s are not used); no skinhead
# photos from Picciolini's TEDx slides (30, 240, 360, 730 s not used).
# Facts + every source and credit: ../script.md. Research + downloads: C:/Users/taldo/claude-work/milwaukee-mosque/ (dl/ YouTube 720p,
# tx/ Groq word timings, sh/ contact sheets, tools/ cuts.py rms.py sheet.sh tx.sh).
# Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE 2 + 3 and BUILD-BRIEF-COMMON-2026-12-07.md; model: ai-story-karachi-jewish-cemetery/v1.
import json as _json, os as _os
D = "C:/Users/taldo/claude-work/milwaukee-mosque/dl/"
EL = "C:/Users/taldo/Downloads/videos to edit/assets/references/ig-Dg1BZDEB6FF/Dg1BZDEB6FF.mp4"      # TMJ4 / Ben Jordan IG reel, 720x1280 30 fps
FOX = D + "yt_ipu2hywXIt8.mp4"      # FOX6 News Milwaukee, 12 Dec 2026 "Who is the shooting victim?" 1280x720 29.97; ticker y >= 600
WISN = D + "yt_oyiTP843e_I.mp4"     # WISN 12 News, 12 Dec 2026 team coverage, 1280x720 30; lower third y >= 640
ABC = D + "yt_6qDKs9O5adY.mp4"      # ABC7, 12 Dec 2026 "What we know"; lower third y >= 545
TMJ = D + "yt_pqst6UWjfEs.mp4"      # TMJ4 News, 11 Dec 2026, the aunt; L-frame: weather panel x < 214, LIVE x 220-320, lower third y >= 470
CBS = D + "yt_ZnKPGK3yb5Y.mp4"      # CBS Sunday Morning, 11 Dec 2022 "Stranger at the Gate" (the New Yorker film's footage)
WTHR = D + "yt_m2pfTO0b90c.mp4"     # WTHR, 13 Aug 2023, McKinney at St. Luke's, Indianapolis
TED = D + "yt_bVV2Zk88beY.mp4"      # TED 2017, Megan Phelps-Roper, 1280x720 30
TEDX = D + "yt_SSH5EY-W5oM.mp4"     # TEDxMileHigh 2017, Christian Picciolini, 1280x720 23.976
FX = "C:/Users/taldo/claude-work/milwaukee-mosque/fx/"
F30 = ",fps=30"
MI = ",minterpolate=fps=30:mi_mode=mci"          # 23.976/24 fps -> 30 without a repeated frame every 4th/5th (LESSONS 2026-12-06)


def ST(x=0, y=0, w=1066):      # a 16:9 STRIP from a 1280x720 news frame: the top rows only (clear of tickers/lower thirds)
    return f"crop={w}:{int(w * 9 / 16) // 2 * 2}:{x}:{y}"


PREP_VF = "scale=-2:720:flags=lanczos,setsar=1"          # sources are 720p: no upscale (bites + the first 12 clips were cut at 1080 before this change; the engine covers either)
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"          # Social Accords yellow
CAPLOOK = "rolefont"
CAPBLUR = False
GRADE = True
IMPACTS = False          # no booms on the shooting lines (brief): the automatic hits would land on the aunt's chip (n1/bA); one "hit" on the 2009 card instead
SNAPCUTS = True
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
END_HOLD = 0.8
L = [("h1", "On Friday, during prayers, a 19-year-old opened fire outside a mosque in Milwaukee."),
     ("h2", "He wore body armor with a swastika on it."),
     ("n1", "David Alston, twenty-one, a volunteer security guard, was killed."),
     ("n2", "An armed guard stopped the attacker. Police called it a targeted attack on the Muslim community."),
     ("n3", "The imam's answer: No act of violence or terror should turn us away from our faith, or our masjid."),
     ("n4", "It didn't come from nowhere. Last year, America's largest Muslim civil rights group logged eight thousand, six hundred and eighty-three complaints. The most ever."),          # number spelled out: the "8,683" take was heard as 8,183 / 8,783 by two models
     ("n5", "That same week, mosques in at least 14 states got threats."),
     ("n6", "Hate usually starts as words: posts that call your neighbors a threat. Then someone believes them."),
     ("n7", "But people do walk away from hate."),
     ("n8", "In 2009, a Marine veteran planned to bomb a mosque in Muncie, Indiana. The people inside welcomed him."),
     ("n9", "He dropped the plan, became a Muslim, and later served as the mosque's president."),
     ("n10", "Megan Phelps-Roper grew up picketing with the Westboro Baptist Church. Conversations with strangers online changed her mind."),
     ("n11", "Christian Picciolini led a neo-Nazi skinhead group at sixteen. He left, and now helps others get out."),
     ("n12", "Hate against Muslims, Jews, Christians, against anyone, is still hate. And if they could walk away from it, anyone can."),
     ("n13", "We must use social media to speak out against all forms of hate.")]
# BITES (on camera, in sync; every edge measured in the source RMS, 20 ms windows, and inside one source shot):
#  bA  the aunt, TMJ4 11 Dec 2026: "He's a person that likes to help people and be there for people." voice 32.54-35.36; silence -43 dB at 32.48-32.52
#      ("does." ends 32.46), -39..-41 dB 35.38-35.80, next word ("He") 35.82 -> sound 32.49-35.60. Replaces the script's "His aunt says he just
#      wanted to help people" (her own words, same fact). TMJ4 has no cut in the whole clip.
#  bM  McKinney, WTHR 2023: "They embraced me. Even though I wasn't one of them, they welcomed me." onset 39.76 (floor -33 dB before), "me" ends 44.46,
#      pause -35..-41 dB 44.48-45.60 -> sound 39.70-44.62. Shot 28.16-52.79.
#  bG  Megan, TED 2017: "We'd started to see each other as human beings, and it changed the way we spoke to one another." onset 194.94 (floor -50),
#      ends 199.06, silence -55..-61 to 199.5 -> sound 194.88-199.40. Shot 194.30-213.90.
#  bW  Elliot, TMJ4 / Ben Jordan: "We would have welcomed this kid with open arms, giving him a nice meal, giving him a jacket if he needed a jacket."
#      onset 113.14 (floor -39 before); "jacket" ends 119.32, its t-release 119.35-119.37, -35 dB 119.38-119.40, "That's" 119.41 -> sound
#      113.06-119.395 (the tightest cut in the film: 15 ms before the next word, in the only dip). No cut 109.2-124 (a pan at 108.9-109.2 only).
ON = {"bA": (TMJ, [(32.49, 35.60)], (32.49, 35.95), "crop=800:450:420:0" + F30),
      "bM": (WTHR, [(39.70, 44.62)], (39.70, 44.95), ST(214, 0) + F30),
      "bG": (TED, [(194.88, 199.40)], (194.88, 199.70), ST(107, 0)),
      "bW": (EL, [(113.06, 119.395)], (113.06, 119.70), "crop=496:880:80:0")}          # 2026-12-13 full-frame: whole face above the TMJ4 caption band
BITELANG = {"bA": "en", "bM": "en", "bG": "en", "bW": "en"}
WHO = {"bA": "DAVID ALSTON&rsquo;S AUNT", "bM": "RICHARD &ldquo;MAC&rdquo; McKINNEY", "bG": "MEGAN PHELPS-ROPER", "bW": "ELLIOT, WORSHIPPER"}
# bM (McKinney) and bG (Megan) are cut and ready (ON, TEXT, PLAN keep them); left out of SEQ for length (narration alone runs ~81 s at George 1.1).
SEQ = [("h1", .05), ("h2", .10), ("n1", .08), ("bA", .12), ("n2", .10), ("n3", .10), ("n4", .10), ("n5", .08), ("n6", .10),
       ("n7", .45), ("n8", .08), ("n9", .10), ("n10", .10), ("n11", .10), ("bW", .15), ("n12", .10), ("n13", .08)]
TEXT = {
    "h1": "On Friday, | during prayers, | a 19-year-old | opened fire | outside a mosque | in Milwaukee.",
    "h2": "He wore | body armor | with a swastika | on it.",
    "n1": "David Alston, | 21, | a volunteer | security guard, | was killed.",
    "bA": "&ldquo;He&rsquo;s a person | that likes to | help people | and be there | for people.&rdquo;",
    "n2": "An armed guard | stopped the attacker. | Police called it | a targeted attack | on the Muslim | community.",
    "n3": "The imam&rsquo;s answer: | &ldquo;No act | of violence | or terror | should turn us away | from our faith, | or our masjid.&rdquo;",
    "n4": "It didn&rsquo;t come | from nowhere. | Last year, | America&rsquo;s largest | Muslim civil rights group | logged | 8,683 complaints. | The most ever.",
    "n5": "That same week, | mosques | in at least | 14 states | got threats.",
    "n6": "Hate usually | starts as words: | posts that call | your neighbors | a threat. | Then someone | believes them.",
    "n7": "But people | do walk away | from hate.",
    "n8": "In 2009, | a Marine veteran | planned to bomb | a mosque | in Muncie, Indiana. | The people inside | welcomed him.",
    "bM": "&ldquo;They embraced me. | Even though | I wasn&rsquo;t one of them, | they welcomed me.&rdquo;",
    "n9": "He dropped | the plan, | became a Muslim, | and later served | as the mosque&rsquo;s | president.",
    "n10": "Megan Phelps-Roper | grew up picketing | with the Westboro | Baptist Church. | Conversations | with strangers online | changed her mind.",
    "bG": "&ldquo;We&rsquo;d started | to see each other | as human beings, | and it changed | the way we spoke | to one another.&rdquo;",
    "n11": "Christian Picciolini | led a neo-Nazi | skinhead group | at 16. | He left, | and now helps | others get out.",
    "bW": "&ldquo;We would have | welcomed this kid | with open arms, | giving him | a nice meal, | giving him a jacket | if you needed | a jacket.&rdquo;",
    "n12": "Hate against | Muslims, | Jews, | Christians, | against anyone, | is still hate. | And if they could | walk away from it, | anyone can.",
    "n13": "We must use | social media | to speak out | against all | forms of hate.",
}
# Source shot cuts (tools/cuts.py, mean 64x64 grey diff > 25; plus finer checks where a range sits close):
#  FOX6 47.45 61.19 65.13 72.24 84.38 90.86 91.9 100.27 106.34 110.81 115.58 124.39 134.17 143.94 | WISN 92.7 109.53 | ABC7 map 122.50-122.63 in,
#  127.73 out | CBS 50.58 52.35 55.39 84.95 88.42 90.56 97.1 100.3 104.77 106.41 109.41 109.81 110.48 115.55 115.58 118.25 120.82 124.36 129.4 131.97
#  134.5 136.27 139.34 199.53 203.5 206.71 | TED 213.9 239.23 257.97 | TEDx 103.97 112.4 1179.38 1185.47 | TMJ4/Elliot 1.7 4.13 13.3 38.23.
CLIPS = {
    # Milwaukee
    "fx_drone": (FOX, 52.0, 61.05, 1.0, ST(107, 0) + F30),      # drone onto the MILWAUKEE ISLAMIC DAWAH CENTER sign, police cars (day)
    "fx_tape": (FOX, 65.25, 72.10, 1.0, ST(107, 0) + F30),      # police tape across the street
    "fx_tape2": (FOX, 72.35, 84.25, 1.0, ST(107, 0) + F30),     # tape, police cars, an officer
    "fx_hug": (FOX, 124.50, 134.05, 1.0, ST(0, 0) + F30),       # women in hijab embracing at the tape
    "fx_street": (FOX, 134.30, 143.80, 1.0, ST(107, 0) + F30),  # the street, police lights
    "fx_people": (FOX, 61.30, 65.03, 1.0, ST(107, 0) + F30),   # people gathered near the center (backs, hoodies, hijab)
    "ws_sign": (WISN, 92.85, 106.50, 1.0, ST(0, 0)),            # the center's sign at night, police lights
    "abc_david": (ABC, 62.70, 66.10, 1.0, "crop=880:494:170:40" + F30),   # DAVID ALSTON - family photo (ABC7 credits "LEROY SCARBOROUGH", his uncle;
                                                                            # ABC7 narrates "21-year-old security guard David Alston" over it); dissolve out from 66.30
    "f7_cars": (D + "yt_7sEUnyYCfDk.mp4", 2.0, 12.5, 1.0, ST(107, 0) + F30),   # FOX6, 11 Dec: a line of police cars on Teutonia Ave
    "f7_line": (D + "yt_7sEUnyYCfDk.mp4", 62.0, 72.5, 1.0, ST(107, 0) + F30),  # FOX6: officers at the red police line
    # ws_air (WISN aerial 307.7-315.5) dropped: an unidentified dark object on the ground at the scene - no risk of a graphic picture
    "nb_quran": (D + "yt_CWYlsxrIhQE.mp4", 27.95, 30.98, 1.0, ST(107, 0) + F30),   # NBC 26, 12 Dec 2026: a Quran on its stand (Oshkosh mosque)
    "nb_pray": (D + "yt_CWYlsxrIhQE.mp4", 48.60, 53.78, 1.0, ST(107, 0) + F30),    # NBC 26: men at prayer (Oshkosh mosque)
    "abc_map": (ABC, 122.80, 127.60, 1.0, "crop=990:557:120:0" + F30),     # ABC7's "THREATS TO ISLAMIC ORGANIZATIONS" map (17 states lit)
    "el_hug": (EL, 1.85, 4.00, 1.0, "crop=720:404:0:250"),      # TMJ4: two people embracing at night - a STRIP of rows 250-654 (above TMJ4's caption at y >= 890; a 9:16 crop put our caption across her face)
    # Muncie (CBS Sunday Morning / Stranger at the Gate)
    "cb_marine": (CBS, 52.45, 55.30, 1.0, ST(107, 0) + F30),    # young McKinney, Marine portrait
    "cb_air": (CBS, 85.05, 88.32, 1.0, ST(107, 0) + F30),       # aerial, Muncie
    "cb_sign": (CBS, 88.52, 90.46, 1.0, ST(107, 0) + F30),      # ISLAMIC CENTER OF MUNCIE sign
    "cb_bldg": (CBS, 97.20, 100.20, 1.0, ST(107, 0) + F30),     # the Islamic Center building
    "cb_walk": (CBS, 110.58, 115.45, 1.0, ST(107, 0) + F30),    # McKinney walking, from behind
    "cb_pray": (CBS, 118.35, 120.72, 1.0, ST(107, 0) + F30),    # prayer inside the center, wide (115.6-116.0 is a white flash in CBS's cut)
    "cb_saber": (CBS, 120.92, 124.26, 1.0, ST(107, 0) + F30),   # Saber, who welcomed him
    "cb_mac": (CBS, 124.46, 129.30, 1.0, ST(107, 0) + F30),     # McKinney today, interview
    "cb_kitchen": (CBS, 129.50, 131.87, 1.0, ST(107, 0) + F30), # Bibi cooking
    "cb_dinner": (CBS, 136.37, 139.24, 1.0, ST(107, 0) + F30),  # the community at dinner, a hug
    "cb_wed": (CBS, 199.63, 203.40, 1.0, ST(107, 0) + F30),     # McKinney's wedding, Bibi and Saber
    "cb_wed2": (CBS, 203.60, 206.61, 1.0, ST(107, 0) + F30),
    # Megan (TED 2017) and Christian Picciolini (TEDxMileHigh 2017)
    "ted_wide": (TED, 214.10, 220.5, 1.0, ST(107, 0)),          # Megan on the TED stage, wide
    "ted_close": (TED, 240.0, 246.8, 1.0, ST(107, 0)),          # Megan, close
    "tx_young": (TEDX, 100.20, 103.85, 1.0, ST(107, 0) + MI),   # Picciolini's school photo (his slide)
    "tx_stage": (TEDX, 112.60, 117.8, 1.0, ST(107, 0) + MI),    # Picciolini on stage
    "tx_wide": (TEDX, 996.0, 1004.0, 1.0, ST(107, 0) + MI),     # Picciolini, wide, on the TEDx stage
    "tx_slide": (TEDX, 1179.55, 1185.30, 1.0, ST(107, 0) + MI), # his slide: EMPATHY / COMPASSION
    # designed
    "posts": (FX + "posts.mp4", 0.0, 4.6, 1.0),                 # generic hateful posts, invented accounts, text blurred (fx/socialcard.py)
    "posts2": (FX + "posts2.mp4", 0.0, 3.0, 1.0),               # generic friendly replies, invented accounts (fx/posts2.json) - "conversations with strangers online"
}
Y = "wcard:#FACC27"
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = seg-relative seconds, "word" (its next onset after the last cut, -0.04),
    "word+0.22" (that onset plus seconds), "@+0.22" (the previous cut plus seconds) or None (= the rest).
    No words.json yet -> equal shares (first engine run)."""
    ws, t, out = _W.get(seg, []), 0.0, []
    for until, k, ref, x, fl in shots:
        if not ws:
            out.append((1, k, ref, x, fl))
            continue
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        else:
            wd, _, add = until.partition("+")
            if wd.startswith("@"):
                e = t + float(add)
            else:
                e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(wd) and w["start"] - 0.04 > t + 0.2), None)
                if e is None:
                    print(f"story: no word {wd!r} after {t:.2f} in {seg} - equal shares for {seg}")
                    return (seg, [(1, k_, r_, x_, f_) for _, k_, r_, x_, f_ in shots])
                e += float(add or 0)
        if ref.endswith("@="):
            ref = ref[:-1] + f"{max(0.0, t):.2f}"
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


S_ = 50          # 2026-12-13 Tal: "they weren't vertical" - full-frame 9:16, no letterbox strips
PLAN = [          # each shot plays UNTIL the onset of its word (None = the rest of the segment)
    _seg("h1", [("during", "V", "ws_sign.mp4@2.0", S_, ""), ("a", "V", "fx_hug.mp4@0.5", S_, ""), ("opened", "V", "fx_tape.mp4@0", S_, ""),
                ("outside", "V", "fx_street.mp4@0.5", S_, ""), ("in", "V", "fx_drone.mp4@2.4", S_, ""), (None, "P", "paper.jpg", 50, "geo:MILWAUKEE flag:us@Milwaukee")]),
    _seg("h2", [("with", "V", "f7_cars.mp4@1.0", S_, ""), (None, "P", "paper.jpg", 50, Y)]),
    _seg("n1", [("a", "V", "abc_david.mp4@0", S_, ""), ("was", "V", "fx_drone.mp4@6.0", S_, ""), (None, "V", "fx_tape.mp4@3.5", S_, "")]),
    _seg("bA", [(None, "V", "b_bA_0.mp4@=", S_, "")]),
    _seg("n2", [("stopped", "V", "fx_tape2.mp4@0", S_, ""), ("police", "V", "f7_line.mp4@1.0", S_, ""), ("a", "V", "fx_street.mp4@7.5", S_, ""),
                ("on", "V", "f7_line.mp4@9.0", S_, ""), ("community", "V", "fx_hug.mp4@4.0", S_, ""), (None, "V", "fx_people.mp4@0.3", S_, "")]),
    _seg("n3", [("no", "V", "ws_sign.mp4@11.0", S_, ""), ("should", "P", "quote.jpg", 50, Y + ":&ldquo;No_act|of_violence|or_terror"), (None, "P", "quote.jpg", 50, Y + ":should_turn_us_away|from_our_faith,|or_our_masjid.&rdquo;")]),
    _seg("n4", [("last", "V", "fx_tape2.mp4@6.0", S_, ""), ("americas", "V", "f7_cars.mp4@6.5", S_, ""), ("muslim", "V", "nb_quran.mp4@0", S_, ""), ("8683", "V", "nb_pray.mp4@0.5", S_, ""), ("the", "P", "paper.jpg", 50, Y),
                (None, "V", "f7_line.mp4@5.0", S_, "")]),
    _seg("n5", [("mosques", "V", "fx_street.mp4@5.0", S_, ""), ("14", "V", "abc_map.mp4@0", S_, ""), ("got", "P", "paper.jpg", 50, Y), (None, "V", "ws_sign.mp4@5.0", S_, "")]),
    _seg("n6", [("posts", "P", "paper.jpg", 50, Y), ("then", "V", "posts.mp4@0", 50, "nocap"), (None, "P", "paper.jpg", 50, Y)]),
    _seg("n7", [("walk", "V", "ted_close.mp4@5.6", S_, ""), (None, "V", "cb_walk.mp4@0", S_, "")]),
    _seg("n8", [("a", "P", "paper.jpg", 50, Y + " hit"), ("planned", "V", "cb_marine.mp4@0", S_, ""), ("in", "V", "cb_sign.mp4@0", S_, ""),
                ("the", "P", "paper.jpg", 50, "geo:MUNCIE flag:us@Indiana"), ("welcomed", "V", "cb_saber.mp4@0", S_, ""), (None, "V", "cb_dinner.mp4@0", S_, "")]),
    # _seg("bM", [(None, "V", "b_bM_0.mp4@=", S_, "")]),          # ready; add back with its SEQ entry
    _seg("n9", [("became", "V", "cb_bldg.mp4@0", S_, ""), ("and", "V", "cb_pray.mp4@0", S_, ""), ("as", "V", "cb_wed.mp4@0", S_, ""), ("president", "V", "cb_air.mp4@0", S_, ""), (None, "V", "cb_mac.mp4@0.5", S_, "")]),
    _seg("n10", [("grew", "V", "ted_close.mp4@0", S_, ""), ("westboro", "V", "ted_wide.mp4@0", S_, ""), ("conversations", "P", "wbc_sign.jpg", S_, "z1.1"), ("changed", "V", "posts2.mp4@0", 50, "nocap"),
                 (None, "V", "ted_close.mp4@3.0", S_, "")]),
    # _seg("bG", [(None, "V", "b_bG_0.mp4@=", S_, "")]),          # ready; add back with its SEQ entry
    _seg("n11", [("led", "V", "tx_stage.mp4@0", S_, ""), ("at", "V", "tx_young.mp4@0", S_, ""), ("he", "P", "paper.jpg", 50, Y), ("and", "V", "tx_stage.mp4@3.0", S_, ""),
                 ("others", "V", "tx_wide.mp4@0", S_, ""), (None, "V", "tx_slide.mp4@0", S_, "")]),
    _seg("bW", [(2.55, "V", "b_bW_0.mp4@=", S_, ""), (4.3, "V", "fx_people.mp4@1.5", S_, ""), (None, "V", "b_bW_0.mp4@=", S_, "")]),          # his face, people at the center over "a nice meal", his face again for the jacket
    _seg("n12", [("muslims", "V", "fx_hug.mp4@2.0", S_, ""), ("against", "P", "paper.jpg", 50, Y), ("is", "V", "cb_kitchen.mp4@0", S_, ""),
                 ("and", "V", "ted_wide.mp4@4.0", S_, ""), ("walk", "V", "tx_slide.mp4@2.5", S_, ""), ("anyone", "V", "cb_walk.mp4@3.2", S_, ""), (None, "V", "fx_drone.mp4@4.0", S_, "")]),
    _seg("n13", [(None, "P", "sa_home.jpg", 50, "")]),
    ("end", [(1, "P", "sa_home.jpg", 50, "")]),          # the gold URL holds into the end (and, via the runner, over the outro - see script.md)
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"bA": "MILWAUKEE &middot; TMJ4 NEWS, DEC 2026", "bM": "INDIANAPOLIS &middot; WTHR, 2023", "bG": "TED, 2017",
              "bW": "ELLIOT, WORSHIPPER &middot; TMJ4 / BEN JORDAN"}
PC = {"paper.jpg": "", "wbc_sign.jpg": "WESTBORO BAPTIST CHURCH, TOPEKA &middot; WIKIMEDIA COMMONS, CC BY 2.0", "quote.jpg": "IMAM MOHAMED CAMARA &middot; VIA NBC NEWS", "sa_home.jpg": "THESOCIALACCORDS.ORG"}
_CR = {"fx_": "MILWAUKEE &middot; FOX6 NEWS", "ws_": "MILWAUKEE &middot; WISN 12 NEWS", "abc": "ABC7, DEC 2026", "el_": "MILWAUKEE &middot; TMJ4 / BEN JORDAN",
       "cb_": "MUNCIE &middot; CBS SUNDAY MORNING / &ldquo;STRANGER AT THE GATE&rdquo;", "ted": "MEGAN PHELPS-ROPER &middot; TED, 2017",
       "tx_": "CHRISTIAN PICCIOLINI &middot; TEDxMILEHIGH, 2017", "pos": "ILLUSTRATION &middot; INVENTED POSTS", "nb_": "OSHKOSH, WIS. &middot; NBC 26"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:3], "")
# ---------------------------------------------------------------- sound ----------------------------------------------------------------
# Calm, serious bed (Hand Covers Bruise, The Social Network score, from Tal's Drive library). Low under the shooting lines, no boom/sub there
# (MUSIC_AUTO off: it would drop subs on the cards in h1-n5); thin under the hate section; a DROP before n7 "But people do walk away from
# hate"; the turn returns the bed; low under every bite; full return on n12-n13, dead stop on the last word.
MUSIC_CUES = [("level", "h1", -3), ("level", "n1", -4), ("level", "bA", -8), ("level", "n3", -3), ("thin", "n4", "n6.end"),
              ("gap", "n7", 0.5), ("level", "n8", -7), ("level", "bW", -9),
              ("level", "n12", -1), ("level", "n13", -3), ("cut", "n13.end")]          # the track grows louder after ~45 s: n8-n13 held down for >= 10 dB speech margin
MUSIC_AUTO = False
GEO = {"MILWAUKEE": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-87.95, 43.04, 7), "lines": ["us_states.geojson"],
                     "hl": [("us_states.geojson", "name", "Wisconsin")], "labels": [("MILWAUKEE", -87.95, 42.5, 70), ("WISCONSIN", -89.8, 44.6, 44)]},
       "MUNCIE": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-85.39, 40.19, 7), "lines": ["us_states.geojson"],
                  "hl": [("us_states.geojson", "name", "Indiana")], "labels": [("MUNCIE", -85.39, 39.65, 70), ("INDIANA", -86.3, 41.2, 44)]}}
