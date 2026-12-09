# Parastoo Ahmadi: an Iranian singer flogged 74 times for a concert she sang without a hijab. V1, 2026-11-26.
# Tal 2026-11-25/26: "Let's make a video about this" (Builders of the Middle East reel DgK4cCHNUBT, measured in
# assets/references/ig-DgK4cCHNUBT-2026-11-25/) ... "do it in our own way. Do not copy the exact same as builders. It cannot look
# the same" ... "point and say like this woman ... is being lashed ... 74 times for singing without a hijab. Her name is Parastoo."
# OUR version: her REAL concert footage and her REAL voice (her own words to camera at 57.5 s of the concert), the house look,
# the gold arrow hook, realistic AI shots (OpenArt Nano Banana 2 + Veo 3.1) only where no real picture exists.
# Facts (CBS News 24 Nov 2026, Wikipedia oldid 1387804709, her YouTube upload; Al Jazeera/CNN did not load):
#   concert: Dayr-Gachin Caravanserai, posted on her YouTube 11 Dec 2024 ("Karvansara Concert", oYcaDHEnhbU, 3,571,232 views on
#   26 Nov 2026), no live audience, sleeveless black dress, no hijab. Arrested 14 Dec 2024 in Mazandaran (WP), released next day.
#   Convicted of "outraging public decency" (CBS); 74 lashes + two-year bans on artistic activity and on leaving Iran (CBS, WP).
#   Flogged Monday 23 Nov 2026 in Qom with four members of her team (CBS: four production team members; WP/BBC: three
#   musicians and a producer). Her written statement at the start of the concert: "I, Parastoo, the girl who wants to sing for
#   the people I love" (WP; the Persian card is on screen at 2-22 s of the concert).
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-parastoo/raw/oYcaDHEnhbU.mp4"
def C(x0): return f"crop=608:1080:{x0}:0"
LOOK = "deploy"
END_HOLD = 0.4          # it ends on her own singing: no silent hold before the outro
PREP_VF = "scale=-2:1080,setsar=1"          # the concert is 1080p: keep it (the kit default scales to 720)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "This woman in Iran was just lashed seventy-four times,"),
     ("h2", "for singing without a hijab."),
     ("h3", "Her name is Parastoo Ahmadi. This is her story."),
     ("n1", "In December 2024, she sang a concert for YouTube. No audience. Just her band, a black dress, and no hijab."),
     ("n2", "She posted it online. It was watched more than three and a half million times."),
     ("n3", "Three days later, she was arrested."),
     ("n4", "This year, a court convicted her of outraging public decency. Her sentence: seventy-four lashes, and two years banned from performing, and from leaving Iran."),
     ("n5", "On November twenty-third, in the city of Qom, the sentence was carried out. Four members of her team were flogged with her."),
     ("n6", "In Iran, a woman may not sing alone in front of men, or show her hair in public."),
     ("n7", "Before the first song, she wrote: I am Parastoo, a girl who wants to sing for the people I love."),
     ("n8", "All she did was sing.")]
# Her own voice: the concert opens with her speaking to camera (57.5-67.6 s). Groq whisper-large-v3 (fa) word timings, raw/speak-words.txt:
#   b1a "آخ یادم رفت، منم پرستو احمدی هستم، خواننده" 57.52-60.44 = "Oh, I forgot! I'm Parastoo Ahmadi, a singer."   close-up, hand on her chest
#   b1b "و هر جای این دنیا که هستید حالتون خوب باشه و شاد باشین" 63.60-67.58 = "And wherever in this world you are, be well and be happy."  wide
#   b2  her singing, close-up, 700-704.5 (a sung passage, no cut 692-708)
# Crops: 608x1080 out of 1920x1080, x from stills with a 10% grid (raw/cands.png).
ON = {"b1a": (SRC, [(57.42, 60.56)], (57.42, 60.56), C(416)),
      "b1b": (SRC, [(63.48, 67.72)], (63.48, 67.72), C(608)),
      "b2": (SRC, [(700.0, 707.0)], (700.0, 708.0), C(736))}          # her singing to the end (Tal: "the ending is wrong" - she sang on screen with no sound under the 1.8 s hold)
CLIPS = {"c343": (SRC, 343.2, 347.8, 1.0, C(688)),      # her close-up singing, eyes on the mic: the hook (arrow)
         "c300": (SRC, 299.0, 302.0, 1.0, C(536)),      # close-up, eyes closed, singing
         "c980": (SRC, 979.0, 983.6, 1.0, C(656)),      # close-up at the mic, red lips
         "c24": (SRC, 24.0, 28.0, 1.0, C(616)),         # wide: the stage on a rug in the caravanserai courtyard, the red arch
         "c800": (SRC, 799.32, 802.6, 1.0, C(776)),     # her with the band, no one watching (the source cuts at 799.22: start after it, LESSONS 266)
         "c1040": (SRC, 1039.0, 1042.2, 1.0, C(336)),   # her in the black dress with drummer and guitarist
         "c1400": (SRC, 1399.0, 1402.2, 1.0, C(576)),   # the guitarist (one of the four flogged with her)
         "c12": (SRC, 8.0, 20.0, 1.0, "crop=1500:844:200:118")}          # her written statement, in Persian, on the opening card: cropped to the text block (x 240-1680, y 420-660) so it reads, letterboxed
SEQ = [("h1", .10), ("h2", .15), ("h3", .25), ("n1", .25), ("n2", .25), ("n3", .25), ("n4", .25), ("n5", .25), ("n6", .25),
       ("n7", .30), ("b1a", .30), ("b1b", .35), ("n8", .30), ("b2", .20)]
WHO = {"b1a": "PARASTOO AHMADI &middot; KARVANSARA CONCERT, 2024"}
TEXT = {
    "h1": "This woman in Iran | was just *lashed 74 times,",
    "h2": "for singing | without a *hijab.",
    "h3": "Her name is | *Parastoo Ahmadi. | !This is her story.",
    "n1": "In December 2024, | she sang a concert | for *YouTube. | No audience. | Just her band, | a black dress, | and no hijab.",
    "n2": "She posted it | online. | It was watched | more than | 3.5 million times.",
    "n3": "Three days later, | she was *arrested.",
    "n4": "This year, | a court | convicted her | of outraging | public *decency. | Her sentence: | 74 *lashes, | and two years | banned from performing, | and from | leaving Iran.",
    "n5": "On November 23rd, | in the city | of *Qom, | the sentence | was carried out. | Four members | of her team | were flogged | with her.",
    "n6": "In Iran, | a woman | may not sing | *alone | in front of men, | or show her *hair | in public.",
    "n7": "Before the first song, | she wrote: | &ldquo;I am Parastoo, | a girl | who wants to *sing | for the people | I *love.&rdquo;",
    "b1a": "Oh, I forgot! | I&rsquo;m *Parastoo Ahmadi, | a singer.",
    "b1b": "Wherever | in this *world | you are, | be well | and be *happy.",
    "n8": "All she did | was *sing.",
    "b2": "",
}
YT = "PARASTOO AHMADI, KARVANSARA CONCERT (YOUTUBE, 2024)"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"b1a": YT, "b1b": YT, "b2": YT}
AI = "ILLUSTRATION &middot; AI IMAGE"
PC = {f"{c}.mp4@{o}": YT for c, o in [("c343", 0), ("c300", 0), ("c980", 0), ("c24", 0), ("c800", 0), ("c1040", 0), ("c1400", 0), ("c12", 0)]}
PC.update({"g_phone.jpg": AI, "g_police.jpg": AI, "g_court.jpg": AI, "g_street.jpg": AI, "g_mic.jpg": AI,
           "v_whip.mp4@0": "ILLUSTRATION &middot; AI VIDEO", "v_mic.mp4@0": "ILLUSTRATION &middot; AI VIDEO", "v_qom.mp4@0": "QOM &middot; AI VIDEO"})
# Picture plan. Real footage of her wherever she is the subject; AI only for what no camera saw (the phone, the arrest, the court,
# the lash, Qom, the street). Tal 2026-11-26: the hook POINTS at her ("this woman") - the gold arrow on her real face.
PLAN = [
    ("h1", [(1, "V", "c980.mp4@0", 50, "arrow:450,560,1.5,80")]),          # Tal 2026-11-26: "this woman in Iran" + arrow just above the words, pointing ON her, in our font
    ("h2", [(1, "V", "c300.mp4@0", 50, "whip")]),
    ("h3", [(1, "V", "c343.mp4@0", 50, "")]),
    ("n1", [(.45, "V", "c24.mp4@0", 50, "flash"), (.27, "V", "c800.mp4@0", 50, ""), (.28, "V", "c1040.mp4@0", 50, "")]),
    ("n2", [(.45, "P", "g_phone.jpg", 50, "whip"), (.55, "P", "g_phone.jpg", 50, "z1.25 num:3.5M")]),
    ("n3", [(1, "P", "g_police.jpg", 50, "flash")]),
    ("n4", [(.32, "P", "g_court.jpg", 50, "whip"), (.24, "V", "v_whip.mp4@0", 50, ""), (.44, "V", "v_mic.mp4@0", 50, "")]),
    ("n5", [(.26, "P", "paper.jpg", 50, "geo:QOM"), (.34, "V", "v_qom.mp4@0", 50, ""), (.2, "V", "c1400.mp4@0", 50, ""), (.2, "V", "c1040.mp4@1.6", 50, "")]),
    ("n6", [(1, "P", "g_street.jpg", 50, "whip")]),
    ("n7", [(1, "V", "c12.mp4@0", "wide", "")]),
    ("b1a", [(1, "V", "b_b1a_0.mp4@0", "tall50", "")]),
    ("b1b", [(1, "V", "b_b1b_0.mp4@0", "tall50", "")]),
    ("n8", [(1, "P", "g_mic.jpg", 50, "z1.2")]),
    ("b2", [(1, "V", "b_b2_0.mp4@0", "tall50", "")]),
    ("end", [(1, "V", "b_b2_0.mp4@7.2", "tall50", "")]),
]
GEO = {"IRAN": {"box": (25, 80, 12, 48), "view0": (53, 32, 40), "view1": (53.5, 32.5, 22), "lines": [],
                "hl": [("countries.geojson", "NAME", "Iran")], "labels": [("IRAN", 54.5, 32.2, 70), ("TEHRAN", 51.39, 35.69, 44)]},
       "QOM": {"box": (25, 80, 12, 48), "view0": (53.5, 32.5, 22), "view1": (50.9, 34.6, 8), "lines": [],
               "hl": [("countries.geojson", "NAME", "Iran")], "labels": [("QOM", 50.88, 34.64, 70), ("TEHRAN", 51.39, 35.69, 44)]}}
