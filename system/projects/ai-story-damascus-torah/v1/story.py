# Damascus Torah - Rabbi Yusuf Hamra and his son Henry come home to Damascus. AI story, V1, 2026-12-05 (build brief
# system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md + its UPDATE: the @founded DgGWaDZRkwD level target).
# Research, transcripts, sheets: A:/CLAUDE WORK/damascus-torah/ (RESEARCH.md). Facts and their sources: script.md.
# Look: Tal's level target - full-bleed 9:16, ~1 s shots, role-font captions on the word, red cards on turns/dates, impacts on
# person intros and years, one warm grade, music thins / drops / returns / stops dead. UPDATE 2 (Tal): Social Accords YELLOW cards
# (wcard:#FACC27), never red; FOUNDED in every detail (4 portraits on each name at -0.22). AP 360p footage only as a letterbox strip.
# Left out on purpose (brief): Syrian politics - no government, president, minister, war, sanctions; the HTS "Salvation
# Government" shoulder patch (This Is Beirut 0-5 s) and the armed escorts (AFP 10-15 s, 48-52 s) are cropped/never used.
C = "A:/CLAUDE WORK/damascus-torah/clips/"
R = C + "TB8N2x3KF-I.mp4"     # Reuters, 19 Feb 2025, 1080p, no burned text: Torah opened at Al-Faranj, Henry's interview, Old City, Jobar
A = C + "RZI2ByrGT-0.mp4"     # AFP (Arabic channel), 21 Feb 2025, 720p: the rabbi, Henry, the community head, Old City (Arabic name chips 30-35, 75-79 s avoided)
P = C + "MVH2efwojDo.mp4"     # AFP (Arabic channel), 29 Apr 2025, 720p: Henry's next visit - chained door unlocked, prayer, the Torah in the ark
F = C + "zfaINxnXXT8.mp4"     # AP Archive, 19 Feb 2025, 360p: Henry's "after 33 years ... 1992" bite (AP translation), Jobar sign (AP bug top right)
D = C + "xXZvF8mlmsM.mp4"     # AP Archive, 10 Dec 2025, 360p: Henry in tallit, reading, in the synagogue (the foundation week)
J = C + "35XfkrgTybY.mp4"     # AP Archive, 26 Dec 2024, 360p: Jobar synagogue ruins; Jobar resident Barakat Hazroumi's bite (AP translation)
TB = C + "zY5g_7YBca8.mp4"    # This Is Beirut, Feb 2025, 1080p, burned English subtitles (= the publisher's translation): the rabbi's own words
HOP = "A:/CLAUDE WORK/damascus-torah/hop.mp4"     # fx/maphop.py house style, Damascus -> Brooklyn (hop.json)


def V9(cx, W=1920, H=1080, h=None, y=0):          # a 9:16 window centred on cx (0-1 of the source width), full height or h px from y
    h = h or H
    w = int(h * 9 / 16) // 2 * 2
    x0 = int(min(max(cx * W - w / 2, 0), W - w))
    return f"crop={w}:{h}:{x0}:{y}"


def V7(cx, h=None, y=0):          # the same for a 1280x720 source
    return V9(cx, 1280, 720, h, y)


APS = "crop=544:306:0:58"          # AP 640x360 -> 16:9 without the AP bug (top right, rows 0-56; y 36 left its red bar in every strip - review 2026-12-06): letterbox STRIP only, never full frame.
# 2026-12-06: A: offline, so the 8 prepped AP strips in src/ were re-cropped locally to the same window (crop=1792:1008:0:72 of the 1080p strip; originals in src/_orig/)
PREP_VF = "scale=-2:1080,setsar=1"          # keep 1080 lines (Reuters / This Is Beirut are 1080p; 720p AFP upscales once, here)
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # the level target's caption: one small line at y 0.50, content words heavy sans, function words + numbers serif italic, hard on the onset
# GOLD removed 2026-12-05: it turned the Social Accords yellow cards (#FACC27) into gold
GRADE = True          # one warm grade over Reuters, AFP, AP and This Is Beirut so they read as one film
IMPACTS = True          # impact + sub on each person intro (WHO / "hit"), each spoken year, the last word
SNAPCUTS = True          # bite segments: their cut points below are PLACED on (fake, evenly spread) word onsets - 0.04, so the snap moves them 0 s and the speaker stays in sync
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
END_HOLD = 1.4
L = [("h1", "In Damascus, a rabbi and his son opened the Torah."),
     ("n1", "That's Henry Hamra. The rabbi is his father, Yusuf."),
     ("n2", "Almost every Jew in Syria left in the early nineties."),
     ("n2b", "Today, fewer than ten are left."),
     ("n3", "The Hamras built a new life in Brooklyn."),
     ("n4", "But the synagogue waited."),
     ("n4b", "It's over five hundred years old, built by Jews who fled Spain."),
     ("n5", "For years, its doors stayed locked."),
     ("n6", "When they came back, old neighbours came out to greet them."),
     ("n7", "Weeks before, in Jobar, a neighbour put it simply."),
     ("n8", "Henry kept coming back."),
     ("n9", "In December 2025, his foundation became the first Jewish group allowed to restore Syria's Jewish sites. And he got the keys."),
     ("n10", "First on the list: Jobar, a synagogue in ruins."),
     ("n11", "Turns out, that last prayer wasn't the last.")]
# Bites, every one ON CAMERA in sync (picture range runs ~0.5 s past the sound so a bite's last shot covers its slot gap).
# Edges from 50 ms RMS reads (A:/CLAUDE WORK/damascus-torah/RESEARCH.md); each out-point checked against the next voice.
ON = {"e1": (F, [(94.84, 102.25)], (94.84, 102.80), APS),          # Arabic (AP translation): "We are coming here after 33 years. We came here last time in 1992." Next word (ونتمنى) at 102.5
      "r1": (TB, [(21.50, 29.55)], (21.50, 30.10), V9(0.63, h=900)),          # Arabic (This Is Beirut's own English subtitle): "I left the synagogue here and made my last prayer before heading to the United States." Next voice 31.9. Crop: above the subtitles, clear of the SUBSCRIBE button (x 1500+)
      "hz": (J, [(148.82, 158.35)], (148.88, 158.95), APS),          # Arabic (AP translation): "They (Jews) can come back, we have no problem with religions or anyone. They lived here and all were together, Christians, Jews and Muslims." Next word (ما) at 158.45; picture shot runs 148.88-161.72
      "hb": (R, [(18.38, 25.10)], (18.38, 25.60), V9(0.66))}          # English: "I want to see my kids to come and see this beautiful synagogue." Next words "You can see" at 25.0-25.4 (cut before them)
BITELANG = {"e1": "ar", "r1": "ar", "hz": "ar"}
CLIPS = {
    # Reuters, 1080p (shots measured with scene detect)
    "torah": (R, 0.10, 4.05, 1.0, V9(0.62)),          # the Torah opened, the rabbi's hands on it
    "pages": (R, 4.25, 10.75, 1.0, V9(0.60)),         # Henry turns the scroll, the rabbi beside him
    "phones": (R, 10.95, 14.80, 1.0, V9(0.52)),       # everyone filming the ark
    "ext": (R, 14.95, 18.30, 1.0, V9(0.50)),          # the synagogue's stone front
    "ark": (R, 28.45, 31.85, 1.0, V9(0.50)),          # the ark doors, phones up
    "gold": (R, 31.95, 37.30, 1.0, V9(0.70)),         # the rabbi beside the golden Torah case
    "scroll": (R, 37.40, 40.90, 1.0, V9(0.45)),       # a scroll in its case
    "raise": (R, 41.00, 45.55, 1.0, V9(0.52)),        # the Torah held up in front of the ark (the hook picture)
    "aerial": (R, 45.70, 50.10, 1.0, V9(0.42)),       # Old Damascus from above
    "sky": (R, 50.20, 53.45, 1.0, V9(0.36)),          # roofs and a minaret
    "window": (R, 53.60, 57.25, 1.0, V9(0.55)),       # Hebrew plaque with a menorah in the synagogue window
    "doors": (R, 57.40, 62.25, 1.0, V9(0.40)),        # the tall wooden cupboard doors opened
    "book": (R, 62.35, 65.95, 1.0, V9(0.62)),         # an old prayer book found on the floor
    "walk": (R, 77.30, 81.20, 1.0, V9(0.45)),         # father and son walking the Old City
    "alley": (R, 81.35, 87.00, 1.0, V9(0.62)),        # the group in an Old City lane
    "ruin1": (R, 88.95, 93.80, 1.0, V9(0.55)),        # Jobar ruins
    "ruin2": (R, 93.90, 97.65, 1.0, V9(0.50)),        # Jobar: a man walks into the ruined hall
    "ruin3": (R, 101.30, 105.70, 1.0, V9(0.62)),      # Jobar: climbing the rubble
    # AFP Arabic, 21 Feb 2025, 720p
    "rabbi": (A, 36.00, 42.10, 1.0, V7(0.42)),        # Rabbi Yusuf Hamra in the synagogue (name chip gone by 35.6)
    "henry": (A, 80.00, 91.60, 1.0, V7(0.42)),        # Henry in the synagogue (chip gone by 79.5)
    "aark": (A, 103.30, 107.20, 1.0, V7(0.62)),       # the dark ark with its star
    "acase": (A, 107.30, 112.60, 1.0, V7(0.55)),      # a Torah case carried out
    "aphone": (A, 119.10, 122.60, 1.0, V7(0.58)),     # a phone photographs the open Torah
    "embrace": (A, 122.75, 126.05, 1.0, V7(0.50)),    # the rabbi hugs Bakhour Chamntoub, the head of the few Jews still there
    "aalley": (A, 148.70, 154.10, 1.0, V7(0.60)),     # walking an Old City lane
    "plaque": (A, 52.55, 55.55, 1.0, V7(0.75)),       # Hebrew marble plaque
    # AFP Arabic, 29 Apr 2025, 720p (Henry's next visit)
    "chain": (P, 0.30, 5.10, 1.0, V7(0.33)),          # the chained synagogue door unlocked (AFP mark top right stays out of this crop)
    "pwide": (P, 5.20, 10.45, 1.0, V7(0.50)),         # the whole synagogue, people coming in
    "tallit": (P, 10.60, 15.70, 1.0, V7(0.80)),       # a man in tallit and tefillin
    "pscroll": (P, 72.10, 76.90, 1.0, V7(0.45)),      # the Torah open in the ark
    "pgroup": (P, 89.80, 94.90, 1.0, V7(0.45)),       # men around the Torah
    "torahk": (P, 95.05, 99.60, 1.0, V7(0.65)),       # Torah close, a kippah
    "hcase": (P, 104.30, 109.50, 1.0, V7(0.50)),      # Henry's hand on the silver Torah case
    "pwide2": (P, 120.10, 127.20, 1.0, V7(0.50)),     # the synagogue at prayer, wide (AFP fades to black from 5.2 s of this clip: use @0-4.4 only)
    # AP 360p: letterbox STRIP only
    "sign": (F, 211.70, 217.70, 1.0, APS),            # Jobar: "synagogue and shrine of Elijah ... 720 BC"
    "kiss": (F, 81.40, 88.30, 1.0, APS),              # the rabbi kisses the Torah case, Henry beside him
    "dtallit": (D, 0.10, 18.35, 1.0, APS),            # Dec 2025: Henry wraps himself in a tallit
    "dread": (D, 27.50, 32.60, 1.0, APS),             # Dec 2025: Henry reads in the synagogue
    "jhaz": (J, 128.70, 141.85, 1.0, APS),            # Hazroumi shows where the Torah was kept (Jobar)
    "jruin": (J, 46.40, 58.40, 1.0, APS),             # the Jobar synagogue's arches in ruins
    # This Is Beirut, 1080p (burned subtitles below y ~700 and a channel mark top left, both cropped/softened)
    "lead": (TB, 11.95, 16.80, 1.0, V9(0.42, h=700)),          # the rabbi leads the prayer (subtitle cropped off)
    "greet": (TB, 0.30, 5.25, 1.0, "crop=944:531:0:178"),          # Old City lane: a local man greets the rabbi (strip; the HTS shoulder patch at x>1450 is cropped out)
    "hop": (HOP, 0, 3.10, 1.0),
    "alm": ("A:/CLAUDE WORK/damascus-torah/clip_alm.mp4", 0, 2.40, 1.0)}          # fx/clipping.py: the real Al-Monitor headline (Dec 2025), untouched words, SA-yellow highlighter (clip_alm.json)
SEQ = [("h1", .05), ("e1", .15), ("n1", .05), ("r1", .15), ("n2", .05), ("n2b", .05), ("n3", .05), ("n4", .05), ("n4b", .05),
       ("n5", .25), ("n6", .05), ("n7", .10), ("hz", .15), ("n8", .05), ("hb", .15), ("n9", .05), ("n10", .05), ("n11", .30)]
WHO = {"e1": "HENRY HAMRA", "r1": "RABBI YUSUF HAMRA", "hz": "BARAKAT HAZROUMI, JOBAR"}
TEXT = {
    "h1": "In Damascus, | a rabbi and his son | opened the Torah.",
    "e1": "We are coming here | after 33 years. | We came here | last time | in 1992.",
    "n1": "That&rsquo;s Henry Hamra. | The rabbi | is his father, | Yusuf.",
    "r1": "I left | the synagogue here | and made | my last prayer | before heading | to the United States.",
    "n2": "Almost every Jew | in Syria | left | in the early nineties.",
    "n2b": "Today, | fewer than 10 | are left.",
    "n3": "The Hamras | built a new life | in Brooklyn.",
    "n4": "But the synagogue | waited.",
    "n4b": "It&rsquo;s over | 500 years old, | built by Jews | who fled Spain.",
    "n5": "For years, | its doors | stayed locked.",
    "n6": "When they | came back, | old neighbours | came out | to greet them.",
    "n7": "Weeks before, | in Jobar, | a neighbour | put it simply.",
    "hz": "They can come back. | We have no problem | with religions, | or anyone. | They lived here | all together, | Christians, | Jews | and Muslims.",
    "n8": "Henry | kept coming back.",
    "hb": "I want to see | my kids | to come and see | this beautiful | synagogue.",
    "n9": "In December 2025, | his foundation | became the first | Jewish group | allowed to restore | Syria&rsquo;s Jewish sites. | And he got | the keys.",
    "n10": "First on the list: | Jobar, | a synagogue | in ruins.",
    "n11": "Turns out, | that last prayer | wasn&rsquo;t the last.",
}
RC, AF, AP_, TIB = "REUTERS", "AFP", "AP ARCHIVE", "THIS IS BEIRUT"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"e1": AP_ + " &middot; FEB 2025", "r1": TIB, "hz": AP_ + " &middot; DEC 2024", "hb": RC}
PC = {"paper.jpg": ""}
for c_, cr_ in [("torah", RC), ("pages", RC), ("phones", RC), ("ext", RC), ("ark", RC), ("gold", RC), ("scroll", RC), ("raise", RC),
                ("aerial", RC), ("sky", RC), ("window", RC), ("doors", RC), ("book", RC), ("walk", RC), ("alley", RC), ("ruin1", RC),
                ("ruin2", RC), ("ruin3", RC), ("rabbi", AF), ("henry", AF), ("aark", AF), ("acase", AF), ("aphone", AF), ("embrace", AF),
                ("aalley", AF), ("plaque", AF), ("chain", AF + ", APRIL 2025"), ("pwide", AF + ", APRIL 2025"), ("tallit", AF + ", APRIL 2025"),
                ("pscroll", AF + ", APRIL 2025"), ("pgroup", AF + ", APRIL 2025"), ("torahk", AF + ", APRIL 2025"), ("hcase", AF + ", APRIL 2025"),
                ("pwide2", AF + ", APRIL 2025"), ("sign", AP_), ("kiss", AP_), ("dtallit", AP_ + " &middot; DEC 2025"), ("dread", AP_ + " &middot; DEC 2025"),
                ("jhaz", AP_), ("jruin", AP_), ("lead", TIB), ("greet", TIB), ("hop", ""), ("alm", "")]:
    PC[f"{c_}.mp4@0"] = cr_
# PLAN: (share, kind, file@offset, position, flags). Negative share = fixed seconds. Bite segments: the speaker first and last,
# cutaways in the middle with fixed lengths so the last speaker shot is back in sync (its @offset = the time already spent).
PLAN = [
    ("h1", [(1, "V", "raise.mp4@0.6", 50, ""), (1, "V", "torah.mp4@0.3", 50, ""), (.8, "V", "pages.mp4@1.0", 50, ""), (1, "V", "gold.mp4@2.0", 50, "")]),
    ("e1", [(-2.01, "V", "b_e1_0.mp4@0", "strip", "caplow"), (-1.0, "V", "kiss.mp4@0.5", "strip", "caplow"), (-1.0, "V", "acase.mp4@0.5", 50, ""),
            (-1.0, "V", "ext.mp4@0.3", 50, ""), (1, "V", "b_e1_0.mp4@5.01", "strip", "caplow")]),
    ("n1", [(-0.22, "V", "henry.mp4@1.0", 50, "hit caplow"), (-0.22, "V", "b_hb_0.mp4@1.5", 50, "caplow"), (-0.22, "V", "hcase.mp4@1.2", 50, ""), (-0.22, "V", "henry.mp4@6.0", 50, "caplow"),
            (.6, "V", "henry.mp4@2.0", 50, "caplow"), (-0.22, "V", "rabbi.mp4@0.5", 50, "hit caplow"), (-0.22, "V", "b_r1_0.mp4@3.0", 50, "caplow"), (-0.22, "V", "lead.mp4@3.0", 50, "caplow"),
            (-0.22, "V", "rabbi.mp4@4.0", 50, "caplow"), (1, "V", "rabbi.mp4@2.0", 50, "caplow")]),
    ("r1", [(-2.56, "V", "b_r1_0.mp4@0", 50, ""), (-0.7, "V", "lead.mp4@0.3", 50, "caplow"), (-1.55, "V", "book.mp4@0.4", 50, ""), (-0.65, "V", "aphone.mp4@0.3", 50, ""),
            (1, "V", "b_r1_0.mp4@5.46", 50, "")]),
    ("n2", [(1, "V", "aerial.mp4@0.3", 50, ""), (.9, "V", "sky.mp4@0.5", 50, "flag:sy@Syria"), (1.1, "V", "aalley.mp4@1.0", 50, "")]),
    ("n2b", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "V", "embrace.mp4@0.2", 50, "caplow")]),
    ("n3", [(1, "V", "hop.mp4@0", 50, "nocap flag:us@Brooklyn@540,1450")]),
    ("n4", [(-0.5, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "V", "ext.mp4@1.4", 50, "")]),
    ("n4b", [(1.2, "V", "aark.mp4@0.3", 50, "count:cap|over|0..500|_years"), (.8, "V", "window.mp4@0.4", 50, ""), (.8, "V", "scroll.mp4@0.5", 50, ""),
             (1, "V", "plaque.mp4@0.2", 50, "flag:es@Spain")]),
    ("n5", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "V", "aark.mp4@2.0", 50, ""), (1.2, "V", "chain.mp4@0", 50, "")]),
    ("n6", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "V", "walk.mp4@2.0", 50, ""), (1.3, "V", "greet.mp4@3.0", "strip", "caplow"), (1, "V", "alley.mp4@0.6", 50, "")]),
    ("n7", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "V", "ruin1.mp4@3.0", 50, ""), (.9, "V", "ruin2.mp4@0.3", 50, ""), (1.1, "V", "jhaz.mp4@1.0", "strip", "caplow")]),
    ("hz", [(-2.56, "V", "b_hz_0.mp4@0", "strip", "caplow"), (-0.8, "V", "aalley.mp4@3.0", 50, ""), (-1.15, "V", "sky.mp4@2.0", 50, ""),
            (-0.85, "V", "pwide2.mp4@3.4", 50, ""), (-1.35, "V", "b_hz_0.mp4@5.36", "strip", "caplow"),
            (-1.0, "V", "alley.mp4@4.5", 50, ""), (1, "V", "b_hz_0.mp4@7.71", "strip", "caplow")]),
    ("n8", [(1, "V", "dtallit.mp4@2.0", "strip", "caplow"), (1, "V", "hcase.mp4@0.5", 50, "")]),
    ("hb", [(-2.66, "V", "b_hb_0.mp4@0", 50, "caplow"), (-0.58, "V", "pscroll.mp4@0.3", 50, ""), (-1.72, "V", "hcase.mp4@3.0", 50, ""),
            (1, "V", "b_hb_0.mp4@4.96", 50, "caplow")]),
    ("n9", [(-1.25, "P", "paper.jpg", 50, "wcard:#FACC27"), (1, "V", "dread.mp4@0.5", "strip", "caplow"), (-2.2, "V", "alm.mp4@0", 50, "nocap"),
            (1, "V", "doors.mp4@0.5", 50, ""), (1.2, "V", "chain.mp4@2.4", 50, "")]),
    ("n10", [(-0.85, "P", "paper.jpg", 50, "wcard:#FACC27"), (-0.85, "V", "sign.mp4@0.5", "strip", ""), (1, "V", "ruin1.mp4@0.3", 50, ""), (1, "V", "ruin3.mp4@0.5", 50, "")]),
    ("n11", [(-0.6, "P", "paper.jpg", 50, "wcard:#FACC27"), (.8, "V", "phones.mp4@2.0", 50, ""), (1, "V", "torah.mp4@1.6", 50, ""), (1, "V", "raise.mp4@2.2", 50, "")]),
    ("end", [(1, "V", "torah.mp4@2.5", 50, "")]),
]
# Sound shape (level target): bed full under the hook, a boom on the name, thinned under the backstory, near-silent under
# "For years, its doors stayed locked", back on the return (n6), a gap + FULL return + boom on the turn (n9, the keys, review
# 2026-12-06: it was ducked -7/-10 there), full to the stop dead on the last word.
MUSIC_CUES = [("boom", "n1"), ("level", "e1", -4), ("level", "r1", -4), ("thin", "n2", "n4b.end"), ("drop", "n5", "n5.end"),
              ("gap", "n6", 0.3), ("return", "n6", -2), ("level", "hz", -4), ("level", "hb", -4), ("gap", "n9", 0.3), ("return", "n9", -4), ("boom", "n9"), ("level", "n10", -10), ("level", "n11", -6), ("cut", "n11.end")]
MUSIC_AUTO = True
GEO = {}
