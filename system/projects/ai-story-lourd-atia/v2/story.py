# LOURD ATIA - AI story V1 (2026-12-07). Tal: "make a video about her too" / "this Muslim woman from Israel grew up with Jews and they are
# her best friends, but no one knew she was Muslim." Built to ai-story-kit/BUILD-BRIEF-COMMON-2026-12-07.md + BUILD-BRIEF-2026-12-05.md
# UPDATE 2/3 (rolefont, SA yellow cards, GRADE/IMPACTS/SNAPCUTS, PACE, glitch gate). NOT rendered.
# Fact ledger + every source: script.md. Research/footage: C:/Users/taldo/claude-work/lourd-atia/ (dl/ sources, tx/ Groq transcripts of
# the whole 59-min interview + the Channel 13 report, cm/ Wikimedia Commons clips, sh/ contact sheets, tools/).
# SENSITIVITY: the viral TV moment was an exchange with an MK about politics - NONE of that is in the film (no MK, no party, no war,
# no army). Only the human story: the hidden identity, the reveal, her friends, her promise. Her parents/family as Channel 13 aired them.
# PICTURES: her own voice from Jonathan Sacerdoti's interview (YouTube 75oIHPlwFbE, Dec 2026); Channel 13 "HaTzinor" report on her
# (27 May 2026, via the X post of reporter Bar Shem-Ur) incl. her school, family, graduation speech, her Instagram photos (@lourdatia1,
# other faces already blurred by Channel 13) and the Knesset Channel set; i24NEWS (Dailymotion, 2017) MDA ambulance + training;
# Wikimedia Commons: Jerusalem Light Rail (Dudva, CC BY-SA 3.0), Liverpool Street, London (Acabashi, CC BY-SA 4.0). Nothing cleared.
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "For twelve years, her best friends were Jewish."),
     ("h2", "And almost none of them knew she was Muslim."),
     ("h3", "This is Lord Ateeya."),          # TTS spelling: she and the interviewer say "Lord A-TEE-ya"; the caption says Lourd Atia
     ("n1", "When she was little, her family moved to a Jewish neighborhood of Jerusalem, and chose Jewish schools for her."),
     ("n2", "She didn't want to be put in a box, as the Arab girl. So she kept it to herself."),
     ("n3", "Hebrew became her first language."),
     ("n4", "As a teenager, she volunteered on Jerusalem's ambulances."),
     ("n5", "Out with her parents, she'd ask them to speak only Hebrew."),
     ("n6", "Then, at eighteen, on a youth show on Israel's parliament channel, she said it out loud."),
     ("n7", "The next day, the clip was all over TikTok."),
     ("n8", "A few months later, at her school graduation, she said it again. This time, on stage."),
     ("n9", "Today, she's nineteen and studies in London. And she made herself one promise."),
     ("o1", "And her best friend? She cried, and told her:"),
     ("o2", "I love all of you, Lord. The Arab, the Muslim, and the Israeli.")]
D = "C:/Users/taldo/claude-work/lourd-atia/"
I = D + "dl/yt-75oIHPlwFbE.mp4"          # Jonathan Sacerdoti interview, YouTube 75oIHPlwFbE (1280x720 25 fps, 59:22)
H = D + "dl/x_hatzinor.mp4"          # Channel 13 "HaTzinor" report, 27 May 2026, X post 2059741440696070268 (1024x576 25 fps, 5:27; burned Hebrew subtitles y >= 435, logo bottom-left)
M = D + "dl/dm_x59s8ow.mp4"          # i24NEWS (Dailymotion x59s8ow, Jan 2017): MDA training (640x360 25 fps; "JOURNAL" bug bottom-left, i24 logo bottom-right)
RAIL = D + "cm/jlm_rail.ogv"          # Wikimedia Commons "Jerusalem Light Rail, Israel.ogv" (Dudva, CC BY-SA 3.0), 1280x720 25 fps
LST = D + "cm/ldn_lst.webm"          # Wikimedia Commons "Liverpool Street Station ... City of London" (Acabashi, CC BY-SA 4.0), 1920x1080 29.97
MI = "minterpolate=fps=30:mi_mode=mci"
# BITES (exact edges from Groq whisper-large-v3 word timings of the whole interview, tx/p*.json, + 20 ms RMS reads, tools/rms.py):
#  five  "I was hiding it since I was five years old."  onset 1956.70 (silence -74..-79 dB from 1956.52), "old." decays by 1959.0, silence to
#        1959.40, next "I had to" 1959.50 -> 1956.58-1959.38.
#  fr    "My last name, Atia, is also a Moroccan last name. My name, Lourd, is a French name, so I was French Moroccan."  onset 361.90
#        (silence 361.50-361.88); the INTERVIEWER cuts in with "And you were born in Israel?" at 367.04 - out at the dip 367.00 (-52 dB),
#        so the tail is only ~0.1 s (no room for 0.45). Picture 363.0-364.9 is the interviewer: B-roll covers it.
#  tt    "Yeah, everyone found out."  the interviewer's "truth?" ends 772.64 (silence -65/-76 dB 772.60-772.66), "Yeah" from 772.68;
#        "out." decays by 773.9, silence -68..-80 dB to 774.20, then "My" -> 772.60-774.18. Picture is the interviewer to ~772.9: B-roll first.
#  worst "But it was ... the absolute worst feeling of my life."  dip -54..-61 dB 921.80-921.88 after "feeling", "but" from 921.90;
#        "life" decays by 924.64, silence to 924.92, then "like" -> 921.82-924.88.
#  never "I'm never hiding anything again, like, ever again."  silence -78..-83 dB 1244.5-1244.99, "I'm" from 1245.01; "again." to
#        1247.66, dip 1247.68-1247.70 (-65), her own "And that..." from 1247.72 -> 1244.89-1247.68.
#  grad  (Channel 13, Hebrew, her graduation speech) "ולמי שזה כן סוד, אני ערבייה מוסלמית" - "And for whoever this is a secret: I'm an
#        Arab Muslim."  starts 101.42 after the teacher's "toda raba" (dip 101.40-101.48), ends 104.30, room tone to 104.9 ("ve-ken") ->
#        101.44-104.75. Picture 101.4-103.2 is a far wide shot: the plan opens on other pictures and cuts to her at the podium.
ON = {"five": (I, [(1956.58, 1959.38)], (1956.58, 1959.75), "crop=405:720:290:0," + MI),
      "fr": (I, [(361.80, 367.00)], (361.80, 367.40), "crop=405:720:335:0," + MI),
      "tt": (I, [(772.60, 774.18)], (772.60, 774.55), "crop=405:720:330:0," + MI),
      "worst": (I, [(921.82, 924.88)], (921.82, 925.25), "crop=405:720:265:0," + MI),
      "never": (I, [(1244.89, 1247.68)], (1244.89, 1248.05), "crop=405:720:358:0," + MI),
      "grad": (H, [(101.44, 104.75)], (101.44, 105.10), "crop=242:430:262:0," + MI)}
BITELANG = {"five": "en", "fr": "en", "tt": "en", "worst": "en", "never": "en", "grad": "he"}
PREP_VF = "scale=-2:1280:flags=lanczos,setsar=1"
C9 = lambda x, y=0: f"crop=242:430:{x}:{y}," + MI          # Hatzinor 9:16 above its burned subtitles
CS = lambda x=0: f"crop=764:430:{x}:0," + MI          # Hatzinor 16:9 strip above its subtitles
CI = lambda x: f"crop=405:720:{x}:0," + MI          # interview 9:16
C9U = lambda x, y=60, h=374: f"crop={round(h * 9 / 16)}:{h}:{x}:{y}," + MI          # Hatzinor 9:16 taken lower, so a face sits ABOVE the middle caption line
CLIPS = {
    # her, the interview (London, Dec 2026) - portraits / listening shots, never under a bite of someone else
    "i_smile": (I, 1676.40, 1679.40, 1.0, CI(330)),
    "i_laugh": (I, 1440.20, 1443.20, 1.0, CI(330)),
    "i_hands": (I, 2160.20, 2163.20, 1.0, CI(330)),
    "i_think": (I, 3300.20, 3303.20, 1.0, CI(330)),
    "i_a": (I, 1500.20, 1503.20, 1.0, CI(300)),
    "i_b": (I, 2100.20, 2103.20, 1.0, CI(360)),
    "i_c": (I, 1560.20, 1563.60, 1.0, CI(240)),          # before the camera cut at 1563.80
    "i_d": (I, 1620.20, 1623.20, 1.0, CI(260)),
    "i_e": (I, 3480.20, 3483.20, 1.0, CI(240)),
    "i_wide": (I, 2520.20, 2524.20, 1.0, "crop=1280:720:0:0," + MI),          # the two-shot (strip)
    # Channel 13 HaTzinor (27 May 2026)
    "h_selfie": (H, 141.90, 143.56, 1.0, CS(0)),          # her Instagram selfie with three friends (no subtitle in her crop)
    "h_lead1": (H, 231.20, 234.40, 1.0, CS(130)),          # her youth leadership programme friends, sitting (strip)
    "h_lead2": (H, 235.00, 237.90, 1.0, CS(130)),          # the same group standing (strip)
    "h_park": (H, 134.30, 136.00, 1.0, CS(200)),          # her in a Jerusalem park, looking out
    "h_prof": (H, 136.16, 137.44, 1.0, CS(260)),          # her profile, close
    "h_view": (H, 132.60, 134.18, 1.0, C9(560)),          # a Jerusalem hillside view
    "h_walk": (H, 137.62, 141.76, 1.0, C9U(76)),          # walking in the park
    "h_school": (H, 68.20, 70.00, 1.0, C9(300)),          # her school, walking in
    "h_flag": (H, 84.10, 85.40, 1.0, C9(600)),          # the Israeli flag over her school
    "h_gate": (H, 85.60, 87.60, 1.0, C9(640)),          # past the school gate
    "h_lounge": (H, 75.28, 76.96, 1.0, C9(440)),          # the school lounge
    "h_sofa": (H, 77.10, 79.50, 1.0, CS(200)),          # on the school sofa
    "h_class": (H, 80.30, 83.60, 1.0, CS(0)),          # her in a classroom, close
    "h_class2": (H, 88.10, 89.80, 1.0, CS(0)),          # classroom, eyes closed, smiling
    "h_teach": (H, 93.19, 94.62, 1.0, CS(0)),          # V2: ends before a passer-by's head crosses the lens (old file 1.4-1.9)
             # her old teacher greets her
    "h_podw": (H, 101.50, 103.05, 1.12, C9(262)),          # V2: 12% slower so it holds 1.65 s to the bite (source cut at 101.44 / 103.08)
             # graduation, the wide
    "h_mda1": (H, 182.22, 183.74, 1.0, "crop=242:430:380:0," + MI),          # @lourdatia1: her certificate in ambulance uniform (others blurred by Channel 13)
    "h_mda2": (H, 184.00, 185.66, 1.0, "crop=242:430:273:0," + MI),          # @lourdatia1: mirror selfie in uniform
    "h_mda3": (H, 186.00, 187.34, 1.0, C9(470)),          # @lourdatia1: with a friend in volunteer T-shirts
    "h_family": (H, 147.00, 148.84, 1.0, CS(130)),          # her family at home (strip)
    "h_parents": (H, 238.10, 239.46, 1.0, CS(0)),          # her parents (strip)
    "h_home": (H, 239.85, 240.82, 1.0, CS(0)),          # her at home, smiling (V2: starts 0.15 s earlier, the 0.74 s shot ran to the last frame; source cut at 240.88)
    "h_stairs": (H, 226.46, 228.76, 1.0, C9(480)),          # climbing the stairs home
    "h_car": (H, 175.60, 177.80, 1.0, C9(560)),          # walking along the street
    "h_set": (H, 44.20, 48.60, 1.0, "crop=460:259:296:100," + MI),          # on the Knesset Channel youth show (Channel 13 shows it "courtesy of Knesset Channel")
    "h_studio": (H, 34.25, 35.22, 1.0, C9(391)),          # V2: the show's round-table studio, wide (the old two-shot was a face-filling crop)
    "h_stage": (H, 54.91, 56.38, 1.0, C9(390)),          # speaking on a stage abroad
    "h_ent": (H, 318.00, 320.60, 1.0, "crop=324:576:300:0," + MI),          # walking out of her school (one continuous shot, no subtitle)
    "h_talk": (H, 210.20, 215.00, 1.0, CS(260)),          # talking at home (Hebrew), close
    "h_end": (H, 324.10, 326.50, 1.0, "crop=324:576:400:0," + MI),          # outside her school, smiling (no subtitle here)
    # i24NEWS MDA (Jan 2017)
    "m_amb": (M, 21.00, 22.38, 1.0, "crop=186:330:300:0," + MI),
    "m_vest": (M, 24.98, 25.92, 1.0, "crop=186:330:230:0," + MI),
    "m_cpr": (M, 54.20, 57.00, 1.0, "crop=186:330:230:0," + MI),
    # Wikimedia Commons
    "c_rail": (RAIL, 20.20, 24.20, 1.0, "crop=405:720:430:0," + MI),          # the light rail on Jaffa Road, Jerusalem
    "c_rail2": (RAIL, 4.20, 7.20, 1.0, "crop=405:720:500:0," + MI),
    "c_ldn": (LST, 18.20, 22.20, 1.0, "crop=608:1080:500:0"),          # City of London street
}
SEQ = [("h1", .05), ("h2", .12), ("five", .15), ("h3", .10), ("n1", .06), ("n2", .10), ("n3", .08), ("fr", .15), ("n4", .08), ("n5", .12),
       ("n6", .08), ("n7", .08), ("tt", .10), ("worst", .20), ("n8", .10), ("grad", .20), ("n9", .10), ("never", .25), ("o1", .06), ("o2", .05)]
TEXT = {
    "h1": "For 12 years, | her best friends | were Jewish.",
    "h2": "And almost none | of them knew | she was Muslim.",
    "five": "I was hiding it | since I was like | five years old.",
    "h3": "This is | Lourd Atia.",
    "n1": "When she was little, | her family moved | to a Jewish neighborhood | of Jerusalem, | and chose | Jewish schools | for her.",
    "n2": "She didn&rsquo;t want | to be put in a box, | as the Arab girl. | So she kept it | to herself.",
    "n3": "Hebrew became | her first language.",
    "fr": "And my last name, | Atia, | is like also | a Moroccan last name. | My name, Lourd, | is like a French name. | So I was like | French Moroccan.",
    "n4": "As a teenager, | she volunteered | on Jerusalem&rsquo;s | ambulances.",
    "n5": "Out with her parents, | she&rsquo;d ask them | to speak | only Hebrew.",
    "n6": "Then, at 18, | on a youth show | on Israel&rsquo;s | parliament channel, | she said it | out loud.",
    "n7": "The next day, | the clip was | all over TikTok.",
    "tt": "Yeah, | everyone found out.",
    "worst": "But it was | the absolute worst | feeling of my life.",
    "n8": "A few months later, | at her school graduation, | she said it again. | This time, | on stage.",
    "grad": "And for whoever | this is a secret: | I&rsquo;m an Arab Muslim.",
    "n9": "Today, | she&rsquo;s 19 | and studies in London. | And she made herself | one promise.",
    "never": "I&rsquo;m never hiding | anything again, | like, ever again.",
    "o1": "And her best friend? | She cried, | and told her:",
    "o2": "&ldquo;I love all of you, | Lourd. | The Arab, | the Muslim, | and the Israeli.&rdquo;",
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
END_HOLD = 1.0
WHO = {"five": "LOURD ATIA, 19", "grad": "HER GRADUATION &middot; JERUSALEM"}
Y = "wcard:#FACC27"
import json as _json, os as _os
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = a seg-relative second, a word (cut 0.04 s before its next onset after the last cut) or
    None (= the rest). Before words.json exists (first engine run) every shot gets an equal share. A b_ ref "b_xx_0.mp4@=" starts at the
    cut time (lip sync)."""
    ws, t, out = _W.get(seg), 0.0, []
    if ws is None:
        return (seg, [(1, k, ref.replace("@=", "@0"), x, fl) for _, k, ref, x, fl in shots])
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


V, P_ = "V", "P"
FL = lambda c, w: f"flag:{c}@{w}@540,1250"          # flag sticker centre under the middle caption, never on a face (LESSONS 2026-12-06)
PLAN = [          # V2 glitch rebuild 2026-12-15: no strips (full frame; TV close-ups in the approved tall window), counter holds 12, re-cut h_studio/h_mda1/h_mda2 9:16
    _seg("h1", [("her", V, "h_lead1.mp4@0.3", "strip", "hit count:cap||12..12|_years"), ("were", V, "h_selfie.mp4@0", "tall62", "z0.7"),
                (None, V, "h_lead2.mp4@0.3", "strip", "")]),
    _seg("h2", [("none", V, "i_a.mp4@0.3", 50, "capok"), ("she", V, "h_sofa.mp4@0.3", "strip", ""), (None, V, "h_school.mp4@0.2", 50, "")]),
    _seg("five", [(None, V, "b_five_0.mp4@0", 50, "")]),
    _seg("h3", [(0.52, P_, "paper.jpg", 50, Y + ":This_is"), (0.74, V, "i_b.mp4@0.3", 50, "hit"), (0.96, V, "h_car.mp4@1.0", 50, ""),
                (1.18, V, "i_laugh.mp4@0.3", 50, ""), (1.40, V, "h_mda3.mp4@0.6", 50, ""), (None, V, "h_park.mp4@0.2", "strip", "")]),          # 4 portraits on the name (FOUNDED)
    _seg("n1", [("moved", V, "h_stairs.mp4@0.2", 50, ""), ("jerusalem", V, "h_family.mp4@0.25", "strip", ""),
                ("chose", V, "c_rail.mp4@1.35", 50, FL("il", "Jerusalem")), ("schools", V, "h_flag.mp4@0.1", 50, ""), (None, V, "h_ent.mp4@0.2", 50, "")]),
    _seg("n2", [("put", V, "h_walk.mp4@0.3", 50, ""), ("as", V, "i_think.mp4@0.3", 50, ""), ("so", V, "h_class.mp4@0.3", "tall50", "z0.7"),
                (None, P_, "paper.jpg", 50, Y)]),
    _seg("n3", [("her", V, "i_c.mp4@0.3", 50, "capok"), (None, V, "h_lounge.mp4@0.1", 50, "")]),
    _seg("fr", [(0.86, V, "b_fr_0.mp4@0", 50, ""), (2.20, V, "h_stage.mp4@0", 50, ""), ("name", V, "i_hands.mp4@0.3", 50, FL("ma", "Moroccan")), ("french", V, "h_park.mp4@0.1", "strip", ""),
                (None, V, "b_fr_0.mp4@=", 50, FL("fr", "French"))]),
    _seg("n4", [("she", P_, "paper.jpg", 50, Y + ":As_a_teenager,"), ("on", V, "h_mda1.mp4@0.2", 50, ""), ("ambulances", V, "h_mda2.mp4@0.2", 50, ""),
                (3.00, V, "m_amb.mp4@0.02", 50, ""), (None, V, "m_vest.mp4@0.05", 50, "")]),
    _seg("n5", [("she'd", V, "h_parents.mp4@0.2", "strip", ""), ("to", V, "h_home.mp4@0.0", "strip", ""), (None, V, "c_rail2.mp4@0.3", 50, "")]),
    _seg("n6", [("on", P_, "paper.jpg", 50, Y + ":Then,_at_18,"), ("on", V, "h_studio.mp4@0.05", 50, ""),
                ("she", V, "h_set.mp4@1.65", "tall10", "z0.55"), (None, V, "i_e.mp4@0.3", 50, "")]),          # 12-16: the flag sticker sat on her mouth and chin in the window (render V2 at 38 s): removed          # h_set has Channel 13's own cut at 1.567: play after it
    _seg("n7", [("the", P_, "paper.jpg", 50, Y + ":The_next_day,"), ("all", V, "i_d.mp4@0.3", 50, ""), (None, V, "h_car.mp4@0.2", 50, "")]),
    _seg("tt", [(0.30, V, "h_car.mp4@1.70", 50, ""), (None, V, "b_tt_0.mp4@=", 50, "")]),          # the source cuts to her at 772.633: never its first frame
    _seg("worst", [("the", V, "h_walk.mp4@2.6", 50, ""), (None, V, "b_worst_0.mp4@=", 50, "")]),
    _seg("n8", [("at", P_, "paper.jpg", 50, Y + ":A_few_months_later,"), ("again,", V, "h_ent.mp4@0.5", 50, ""), ("time", V, "h_teach.mp4@0.05", "strip", ""),
                (None, V, "h_podw.mp4@0", 50, "")]),
    _seg("grad", [(1.74, V, "h_class.mp4@1.2", "tall50", "z0.7"), (None, V, "b_grad_0.mp4@=", 50, "")]),          # the podium close-up starts after Channel 13's cut at 103.08 (bite 1.64)
    _seg("n9", [("and", P_, "paper.jpg", 50, Y), ("london", V, "i_laugh.mp4@1.6", 50, ""), ("she", V, "c_ldn.mp4@1.9", 50, FL("gb", "London")),
                ("one", V, "i_wide.mp4@0.3", "strip", ""), (None, V, "h_talk.mp4@2.5", "strip", "")]),
    _seg("never", [(None, V, "b_never_0.mp4@0", 50, "")]),
    _seg("o1", [(1.40, V, "h_selfie.mp4@0.1", "tall62", "z0.7"), ("told", V, "h_mda3.mp4@0.2", 50, ""), (None, V, "h_lead1.mp4@0.6", "strip", "")]),
    _seg("o2", [("the", P_, "paper.jpg", 50, Y + ":I_love_all_of_you,|Lourd."), ("the", V, "h_lead1.mp4@1.8", 40, ""), ("and", V, "i_smile.mp4@1.5", 50, ""),
                (None, V, "h_lead2.mp4@0.2", "strip", "")]),          # the ending returns to the hook's friends
    ("end", [(1, V, "h_lead2.mp4@1.32", "strip", "")]),
]
# ---------------------------------------------------------------- credits ----------------------------------------------------------------
CREDIT = {"X": "", "V": ""}
SAC = "JONATHAN SACERDOTI &middot; YOUTUBE"
C13 = "CHANNEL 13 &middot; HATZINOR"
BITECREDIT = {"five": SAC, "fr": SAC, "tt": SAC, "worst": SAC, "never": SAC, "grad": C13}
PC = {"paper.jpg": ""}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = {"i": SAC, "h": C13, "m": "i24NEWS, 2017", "c": ""}[c_[0]]
for c_ in ("h_selfie", "h_mda1", "h_mda2", "h_mda3"):
    PC[f"{c_}.mp4@0"] = "@LOURDATIA1 &middot; VIA CHANNEL 13"
for c_ in ("h_set", "h_studio"):
    PC[f"{c_}.mp4@0"] = "KNESSET CHANNEL &middot; VIA CHANNEL 13"
PC["c_rail.mp4@0"] = PC["c_rail2.mp4@0"] = "JERUSALEM &middot; DUDVA, CC BY-SA 3.0"
PC["c_ldn.mp4@0"] = "LONDON &middot; ACABASHI, CC BY-SA 4.0"
# ---------------------------------------------------------------- sound (FOUNDED shape) ----------------------------------------------------------------
MUSIC_CUES = [("level", "h1", -2),          # bed under the hook
              ("boom", "h3@Lord"),          # the name
              ("thin", "n1", "n5.end"),          # backstory thinned
              ("riser", "n6", 1.0), ("gap", "n6"),          # the breath before the turn (the TV show)
              ("drop", "tt", "n8"),          # near-silence under "everyone found out" / "the worst feeling of my life"
              ("cut", "grad"), ("return", "n9", -2),          # her graduation line plays dry
              ("cut", "never"), ("return", "o1", 0),          # her promise plays dry, the bed returns for the best friend
              ("level", "o2.end", -7), ("level", "o2.end+0.25", -10), ("level", "o2.end+0.5", -14), ("level", "o2.end+0.75", -20)]          # V2 2026-12-15: no dead stop, the bed eases out under the hold
MUSIC_AUTO = False
GEO = {}
