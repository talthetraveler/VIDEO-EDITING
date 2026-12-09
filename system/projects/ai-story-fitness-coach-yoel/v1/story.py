# Yoel Levy, @thejewishfitnesscoach (Manchester) - AI creator explainer V1, 2026-12-05. Built to render-ready, NOT rendered.
# FIX 2026-12-06 (review): sis in-point, Jerusalem line no longer over Boston (+ flag:il), h2 TEXT = words, no counter under "one video",
# lon.mp4 (4.8x blow-up) dropped, harms re-timed so his head is in frame, caplow on his portraits, point.mp4 from 1.3 (face in frame).
# A personal trainer who grew up with dyslexia and a speech disorder, whose best friend is his sister Hannah (Down syndrome), runs races
# in a Batman suit in memory of Ariel and Kfir Bibas (race 24 of a planned 100). Research + every source: A:/CLAUDE WORK/fitnesscoach/
# RESEARCH.md + clips.md; fact ledger: script.md. Tone (brief): hope and kindness; the Bibas boys are REMEMBRANCE only - one gentle
# narrated line (n6), no war / hostage / political line, no Bibas family photo (Fox's 130 s insert and the photo he holds in the London
# clip at 7-8.7 s are NOT used). His Hannah edits carry Sia / ABBA: every clip here is muted (prep -an), our own bed only.
# His speech makes transcripts unreliable: the bite captions are written from the bite list (exact words, checked on cut-outs with
# Groq whisper-large-v3 2026-12-05), timed to the speech by the engine.
# Brief: system/projects/ai-story-kit/BUILD-BRIEF-2026-12-05.md incl. UPDATE + UPDATE 2 (FOUNDED: rolefont line, SA yellow cards,
# 4 portraits on the name, GRADE / IMPACTS / SNAPCUTS / PACE, music full hook - thin backstory - drop under the obstacle - return on
# the turn - dead stop on the last word, a cold open of ~5 s).
F = "A:/CLAUDE WORK/fitnesscoach/"
CL, LG = F + "clips/", F + "long/"
QUIT = LG + "81xPK0lMFhw.mp4"          # "Why I Nearly Quit Running 100 Races for the Bibas Boys", his channel, 2026-11-24, 854x480, one couch shot
COUCH = "crop=270:480:241:0"          # his face at ~0.44 of the width
PREP_VF = "scale=-2:1080:flags=lanczos,setsar=1"          # 9:16 crops of 480p sources come up to 608x1080 (soft, see caveats)
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2: FOUNDED's one-line two-font caption at y 0.50
CAPBLUR = False          # FOUNDED: each word hard on its onset
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
# GOLD left at the engine default #FACC27 on purpose: the engine maps #FACC27 to GOLD, and the cards must stay Social Accords yellow
END_HOLD = 1.0          # dead stop on the last word, a 1 s hold on Hannah, then the SA outro
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "This is Yoel Levy, a personal trainer from Manchester."),
     ("h2", "He's run twenty-four races dressed as Batman. And he's planning a hundred."),
     ("n1", "Growing up, he had dyslexia and a speech disorder."),
     ("n2", "At sixteen, he told his speech therapist he wanted to speak in public."),
     ("n3", "Today, three hundred thousand people follow him."),
     ("n4", "Hannah has Down syndrome, and mostly uses a wheelchair."),
     ("n5", "In April 2025, he ran his first race as Batman, in Jerusalem."),
     ("n6", "The boys were Ariel and Kfeer Bibas. Their family loved Batman."),          # "Kfeer" = how the TTS says Kfir (k-FEER); spelled "Kfir" it said "Kaffir" (Groq heard exactly that) - the caption stays "Kfir"
     ("n7", "Then came London, New York, Boston."),
     ("n8", "But after one race, he called his mum."),
     ("n9", "On the flight home, he found comments in Hebrew on his Facebook."),
     ("n10", "So he kept going."),
     ("n11", "And before every race, he watches one video."),
     ("n12", "His sister, walking the last hundred metres on her own.")]
# His own voice. Edges measured on the 16 kHz wav (40 ms RMS) and every cut re-transcribed on its own with Groq whisper-large-v3:
ON = {"cold": (QUIT, [(0.00, 5.60)], (0.00, 5.62), COUCH),          # "I started running to honour two boys. I had no clue how much the impact would be." (next "and" 6.00, silence 5.56-5.96)
      "sis": (LG + "QxgSq8PWRHc.mp4", [(4.76, 6.28)], (4.76, 6.30), "crop=270:480:310:0"),          # FIX 2026-12-06: in-point 4.56 -> 4.76 (a 0.15 s sliver of the word before, Groq "See,"); A: offline, so vo/sis.wav + src/b_sis_0.mp4 were trimmed locally (originals in vo/_orig, src/_orig)
     #          # "My sister Hannah is my best friend." (next "I'm" 6.34, dip 6.22-6.30; whisper drops the "is" on his speech)
      "quit": (QUIT, [(642.88, 648.66)], (642.88, 648.70), COUCH),          # "Mum, I'm done. I can't do this, my mental health, like I'm struggling." (silence 648.64-649.40)
      "gpa": (QUIT, [(701.48, 710.40)], (701.48, 710.45), COUCH)}          # "All of them were like, keep going, don't stop. The messages was from Yarden's father, Ariel and Kfir's grandpa." (silence 710.40-712.6, then "And")
BITELANG = {}
CLIPS = {
    # Batman (his own posts)
    "bos": (CL + "NmG3jyaW9_U.mp4", 6.0, 8.8, 1.0, "crop=300:533:150:330"),          # Boston 2026: Batman crosses the FINISH (below his burned title, above the bib graphic)
    "bosw": (CL + "NmG3jyaW9_U.mp4", 2.8, 5.9, 1.0, "crop=280:497:164:335"),          # Boston, the high view of the finish straight
    "lon": (CL + "qzCLsReiSgY.mp4", 0.0, 3.2, 1.0, "crop=224:398:147:92"),          # London 2025: Batman in the crowd (under the source's black top bar, above its burned caption at y 0.52)
    "lonf": (CL + "qzCLsReiSgY.mp4", 3.55, 4.3, 1.0, "crop=288:512:220:0"),          # London: Batman from behind, Union Jacks
    "fox": (LG + "h1QTXulQTK4.mp4", 74.3, 78.8, 1.0, "crop=640:360:180:0"),          # Fox & Friends First, New York, in the suit; top 75 % (no lower third), right of the LIVE bug; ends before the Bibas-family photo inset (~79.4) - strip
    "chai": (LG + "dDXZhw9PAk8.mp4", 117.0, 121.0, 1.0),          # Chai FM studio, Johannesburg, headphones on (16:9) - strip
    "bbyo": (LG + "wW_f0E10p1E.mp4", 46.0, 50.0, 1.0),          # BBYO International Convention 2026 interview set (16:9) - strip
    # his face (portraits on the name)
    "p_vlog": (CL + "-k5X3s5uB9Q.mp4", 34.0, 38.0, 1.0, "crop=608:1080:539:0"),          # 1080p vlog, World Marathon Majors cap
    "p_cap": (LG + "QxgSq8PWRHc.mp4", 18.0, 22.0, 1.0, "crop=270:480:316:0"),          # white cap, map wall
    "p_map": (LG + "0HZ78I9RJEI.mp4", 44.0, 48.0, 1.0, "crop=270:480:265:0"),          # beige hoodie, map wall
    "p_adb": (LG + "adb4rd7Pfx0.mp4", 36.0, 40.0, 1.0, "crop=270:480:267:0"),          # grey hoodie
    "mapw": (LG + "0HZ78I9RJEI.mp4", 46.0, 50.0, 1.0, "crop=270:480:20:0"),          # his world map of race pins (no face)
    "point": (LG + "0HZ78I9RJEI.mp4", 20.4, 22.6, 1.0, "crop=270:480:200:0"),          # pointing at the map
    # Hannah (his own posts; Sia / ABBA muted)
    "hwc": (CL + "n-yk0uFsoQ8.mp4", 0.0, 5.5, 1.0, "crop=413:734:100:346"),          # Hannah in her wheelchair, ringing the finish bell (below the burned text)
    "hwalk": (CL + "5VJI-dcmkAw.mp4", 11.0, 17.5, 1.0),          # Hannah walks, pushing her own chair, Yoel beside her (clean)
    "harch": (CL + "5VJI-dcmkAw.mp4", 18.0, 26.0, 1.0),          # under the finish arch
    "harms": (CL + "5VJI-dcmkAw.mp4", 29.5, 35.8, 1.0),          # her arm up, laughing
    "harch2": (CL + "n-yk0uFsoQ8.mp4", 11.0, 17.4, 1.0),          # the arch, wide; her arms up at 16-17
    "h5k": (CL + "5Kbnr4VCaCI.mp4", 2.0, 12.0, 1.0, "crop=443:788:82:292"),          # the 1.33M-view video, below its burned title
    "alt": (CL + "320HgD69zCE.mp4", 6.5, 9.5, 1.0, "crop=286:508:300:0"),          # Altrincham (Greater Manchester) high street, top half above the burned line
}
# GLITCH 2026-12-06 (glitch hunt): source cuts inside shots -> in-points moved past them: harms 0.3->0.42 (cut 0.40), lonf 0.05->0.1 (cut 0.067),
# alt 1.9->1.75 (cut 2.90 + file end 3.00), h5k 0.3->0.65 and 0.5->1.3 (cut 0.60), hwc 2.8->2.6 (cut 3.733). Bite files shorter than their slot
# (last frames froze): pauses cold .10->.03, sis .10->.04, gpa .15->.11; voice.wav rebuilt by hand with the same mix, words.json kept.
SEQ = [("cold", .03), ("h1", .05), ("h2", .15), ("n1", .05), ("n2", .05), ("n3", .15), ("sis", .04), ("n4", .15), ("n5", .05),
       ("n6", .10), ("n7", .15), ("n8", .10), ("quit", .25), ("n9", .10), ("gpa", .11), ("n10", .05), ("n11", .05), ("n12", .05)]
WHO = {"cold": "@THEJEWISHFITNESSCOACH"}
TEXT = {
    "cold": "I started running | to honour | two boys. | I had no clue | how much | the impact | would be.",
    "h1": "This is | Yoel Levy, | a personal trainer | from Manchester.",
    "h2": "He&rsquo;s run | 24 races | dressed as Batman. | And he&rsquo;s planning | ~100.",
    "n1": "Growing up, | he had dyslexia | and a speech disorder.",
    "n2": "At sixteen, | he told his | speech therapist | he wanted to | speak in public.",
    "n3": "Today, | 300,000 people | follow him.",
    "sis": "My sister Hannah | is my best friend.",
    "n4": "Hannah has | Down syndrome, | and mostly uses | a wheelchair.",
    "n5": "In April 2025, | he ran his | first race | as Batman, | in Jerusalem.",
    "n6": "The boys were | Ariel and Kfir Bibas. | Their family | loved Batman.",
    "n7": "Then came | London, | New York, | Boston.",
    "n8": "But | after one race, | he called | his mum.",
    "quit": "Mum, I&rsquo;m done. | I can&rsquo;t do this, | my mental health, | like I&rsquo;m struggling.",
    "n9": "On the flight home, | he found comments | in Hebrew | on his Facebook.",
    "gpa": "All of them | were like, | keep going, | don&rsquo;t stop. | The messages | was from | Yarden&rsquo;s father, | Ariel and Kfir&rsquo;s | grandpa.",
    "n10": "So he | kept going.",
    "n11": "And before | every race, | he watches | one video.",
    "n12": "His sister, | walking the last | hundred metres | on her own.",
}
YT = "YOEL LEVY &middot; YOUTUBE"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"cold": YT, "sis": YT, "quit": YT, "gpa": YT}
TJ = "@THEJEWISHFITNESSCOACH"
PC = {"paper.jpg": "", "fox.mp4@0": "FOX &amp; FRIENDS FIRST"}
for c_ in CLIPS:
    PC.setdefault(f"{c_}.mp4@0", TJ)
V, P_, C = "V", "P", "paper.jpg"
Y = "wcard:#FACC27"          # Social Accords yellow card (black text); the engine keeps #FACC27 because GOLD is not set
FB = "b_cold_0.mp4@"          # his face in the cold-open shot
PLAN = [          # negative share = seconds; cuts sit 0.04 s before a word onset (words.json) so SNAPCUTS leaves them and bite cutaways stay lip-synced
    ("cold", [(-2.68, V, FB + "0", 50, ""), (-0.88, V, "bos.mp4@0.6", 50, ""), (-0.88, V, "harms.mp4@0.42", 50, ""), (1, V, FB + "4.44", 50, "")]),
    ("h1", [(-0.42, V, "p_vlog.mp4@0.5", 50, "hit caplow"), (-0.22, V, "p_cap.mp4@2.0", 50, "caplow"), (-0.22, V, "p_map.mp4@0.5", 50, "caplow"), (-0.22, V, "p_adb.mp4@3.0", 50, "caplow"),          # UPDATE 2: 4 portraits on the name
            (-1.08, V, "p_vlog.mp4@2.0", 50, "caplow"), (1, V, "alt.mp4@0.2", 50, "flag:gb@Manchester")]),
    ("h2", [(-0.46, V, "bosw.mp4@0.3", 50, ""), (-0.88, V, "bos.mp4@0.2", 50, "count:cap||0..24|_races|0.85"), (-0.60, V, "lonf.mp4@0.1", 50, ""),
            (-0.54, V, "bosw.mp4@2.4", 50, ""), (-0.84, V, "point.mp4@1.3", 50, ""), (1, P_, C, 50, Y + ":100")]),
    ("n1", [(-0.70, P_, C, 50, Y + ":Growing_up,"), (-0.92, V, "p_adb.mp4@0.3", 50, "caplow"), (1, V, "p_cap.mp4@1.6", 50, "caplow")]),
    ("n2", [(-0.78, P_, C, 50, Y + ":At_16,"), (-1.12, V, "p_map.mp4@2.4", 50, "caplow"), (-0.74, V, "chai.mp4@0.5", "strip", ""), (-0.66, V, "bbyo.mp4@0.3", "strip", ""),
            (1, V, "fox.mp4@0.4", "strip", "")]),
    ("n3", [(-0.48, P_, C, 50, Y + ":Today,"), (-1.10, V, "alt.mp4@1.75", 50, "count:cap||0..300,000|_followers|2.1"), (1, V, "bos.mp4@1.4", 50, "")]),
    ("sis", [(1, V, "b_sis_0.mp4@0", 50, "")]),
    ("n4", [(-1.04, V, "hwalk.mp4@2.8", 50, "hit"), (-0.54, V, "h5k.mp4@0.65", 50, ""), (-1.02, V, "hwc.mp4@0.2", 50, ""), (1, V, "hwc.mp4@2.6", 50, "")]),
    ("n5", [(-0.86, P_, C, 50, Y + ":In_April_2025,"), (-0.72, V, "mapw.mp4@2.9", 50, ""), (-1.30, V, "fox.mp4@1.6", "strip", ""), (1, P_, C, 50, Y + ":in_Jerusalem. flag:il@Jerusalem")]),
    ("n6", [(-0.54, V, "mapw.mp4@1.0", 50, ""), (-1.26, P_, C, 50, Y + ":Ariel_and_Kfir_Bibas."), (-1.02, V, "fox.mp4@2.9", "strip", ""), (1, V, "bos.mp4@0.9", 50, "")]),          # the ONE remembrance line: names on a card, never their photo
    ("n7", [(-0.36, P_, C, 50, Y + ":Then_came"), (-0.58, V, "lonf.mp4@0.1", 50, "flag:gb@London"), (-0.66, V, "fox.mp4@0.2", "strip", "flag:us@York"), (1, V, "bos.mp4@0", 50, "")]),
    ("n8", [(-0.16, P_, C, 50, Y + ":But"), (-0.96, V, "bosw.mp4@2.0", 50, ""), (1, V, "p_adb.mp4@0.4", 50, "caplow")]),
    ("quit", [(-3.08, V, "b_quit_0.mp4@0", 50, ""), (-1.72, V, "mapw.mp4@0.4", 50, ""), (1, V, "b_quit_0.mp4@4.80", 50, ""), (-0.20, V, "mapw.mp4@2.2", 50, "caplow")]),          # main: the 0.20 s blank card sat EMPTY before the n9 text card          # GLITCH 2026-12-06: the bite file ends 0.16 s before the slot (frozen face) -> the n9 card starts in the pause
    ("n9", [(-0.88, P_, C, 50, Y + ":On_the_flight_home,"), (-1.14, V, "mapw.mp4@2.2", 50, ""), (1, V, "point.mp4@0.6", 50, "")]),
    ("gpa", [(-0.88, V, "b_gpa_0.mp4@0", 50, ""), (-1.52, P_, C, 50, Y + ":keep_going,|don&rsquo;t_stop."), (-0.80, V, "mapw.mp4@3.0", 50, ""),
             (-2.28, V, "b_gpa_0.mp4@3.20", 50, ""), (-1.38, V, "bos.mp4@1.2", 50, ""), (1, V, "b_gpa_0.mp4@6.86", 50, "")]),
    ("n10", [(-0.60, V, "bosw.mp4@1.2", 50, ""), (1, V, "bos.mp4@1.9", 50, "")]),
    ("n11", [(-1.12, P_, C, 50, Y + ":before_every_race,"), (1, V, "h5k.mp4@1.3", 50, "")]),          # 5Kbnr4VCaCI IS the 1.33M-view video
    ("n12", [(-0.44, V, "hwalk.mp4@4.6", 50, ""), (-0.76, V, "harch.mp4@1.0", 50, ""), (-0.54, V, "harch2.mp4@4.5", 50, ""), (1, V, "harms.mp4@3.4", 50, "")]),
    ("end", [(1, V, "harms.mp4@4.5", 50, "")]),          # her arm up, laughing (the hook's picture again)
]
CREDMAP = {"fox": "FOX &amp; FRIENDS FIRST", "chai": "CHAI FM", "bbyo": "BBYO"}
for _s, _parts in PLAN:
    for _p in _parts:
        if _p[1] == "V" and not _p[2].startswith("b_"):
            PC[_p[2]] = CREDMAP.get(_p[2].split(".")[0], TJ)
MUSIC_CUES = [("level", "h1", -2),          # bed 12+ dB under the voice (musicshape margin check: h2 was 8.6 dB at 0)
              ("boom", "h1@Yoel"),          # the beat kicks in on the name (the track's intro sits under the cold open; music.txt start 9.2 s puts its first hit here)
              ("thin", "n1", "n4.end"),          # backstory thinned
              ("riser", "n8", 1.2), ("drop", "n8", "gpa@keep"),          # the obstacle: riser, then near silence under "called his mum", the quit bite and the comments
              ("return", "gpa@keep", -2),          # THE TURN: back full on "keep going" (at the -2 dB hook level)
              ("cut", "n12.end")]          # dead stop on the last word
MUSIC_AUTO = False          # FOUNDED: hits only on intros, dates and the end (IMPACTS)
GEO = {}
