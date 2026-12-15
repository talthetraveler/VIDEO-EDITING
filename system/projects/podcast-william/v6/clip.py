# V2 2026-11-23 night. Tal on v1: 'it should start with him actually speaking and zoom in on him, with SFX, VFX' (it opened
# on a photo over UPROXX's concert footage: the two concert pieces 118.52-122.90 are cut, it opens on his face at 123.12 with a
# punch-in + flash + hit), '16 s a B-roll that didn't make sense' (a street photo under 'I need a song': now the wedding),
# '20 s I hunted, way too short B-roll' (one dim DJ photo: now four record-shop shots cut on each 'hunted').
# will.i.am, how a Jewish toast shaped "I Gotta Feeling" (UPROXX "Visionaries Moments", YouTube RY3lh4AV4KE, 23 Jun 2026).
# PODCAST CLIP in the DiploAct look (formats/podcast-clip.md section 0). Tal's reference: @bjealliance DdEZKTRANsk (72.8K),
# analysed in assets/references/podcast-refs-2026-11-23/ANALYSIS-bjealliance.md. It runs source ~118 -> 209 whole, INCLUDING the
# payoff our old cut (ai-story-william-mazeltov/v1) dropped: the Psycho Killer syllable "math" (4 in English + 3 in French).
# One continuous passage, in its own order, pauses of 0.4 s or more trimmed; ends on his sign-off "I love breaking things down like that."
#
# RIGHTS: UPROXX's own B-roll (concert + music-video footage, the Kool/Sledge/Chic clips, its "FILL UP MY CUP" title, the Talking
# Heads card, the black syllable graphic, the crowd composited behind him at 169.9-173.4) is never shown: every such stretch is
# covered by a Commons photo or our own punch type, and the two song-only gaps (142.7-145.0 "I Gotta Feeling", 178.6-182.9
# "Psycho Killer") are cut out entirely. The source's MUSIC under his voice (Celebration ~9 dB under at 130-135, the song under
# "I hunted", a bass bed under 161-166, 170-174) was removed with Demucs htdemucs (vocals stem, 2026-11-23): SRC below is the
# original AV1 picture (stream copy) + that vocals stem. Measured: music-only stem -31/-40/-30/-36 dB in those stretches; the
# voice stem matches the original within 1 dB where there was no music (147-156: -22 vs -22).
# Faces: medium shot face x 648-711 of 1920, eyes ~y 270 of 1080 (stills 125, 150, 167, 171.5, 200); wide shot face x ~916, y ~259 (174.2).
LEVEL = True          # 2026-11-26: rebuilt in the new podcast level (Tal: "fix the other ones and re-upload them")
SRC = "A:/CLAUDE WORK/william/src_voc.mkv"
R = "raw/"
# V5 (2026-12-15, Montana on V4 at 0:16: "Let's maybe put the title in a different spot so it's not blocking his head"):
# the premise headline sat at y 250-390 on his hat/forehead the whole clip. The picture now sits 150 px LOWER (the studio is
# black above him, so the band at the top reads as the room) and the headline moves UP to y 96, left-aligned and smaller,
# ending ~40 px above his hat and clear of the logo.
# Bottom of the jacket is lost, nothing else. Captions (y 1230+) stay under his chin.
CROPS = {"m": "crop=608:996:360:0,scale=1080:1770:flags=lanczos,pad=1080:1920:0:150:black",          # medium single, face centred
         "w": "crop=540:885:646:30,scale=1080:1770:flags=lanczos,pad=1080:1920:0:150:black"}          # the wide white-chair shot (173.47-175.13)
# V6 (2026-12-16, Tal on V5: "I liked it how it was centered in the middle. Just put it down lower ... only for the first 3
# seconds ... it doesn't have to cover his face"): the headline is centred again at its V4 size, sits LOW (under the captions,
# clear of his chin) and is on screen for the first 3 s only.
HLTOP = 1480
HLDUR = 3.0
CAPTOP = 1230          # captions lower so they stay under his chin (face box bottom <= ~1155) even at a 1.08 punch-in
ZOOM = 0.08          # punch-ins 1.08 max (was 1.12) so the chin never reaches the captions
PIECES = [
    (123.12, 124.95, "m"),     # I noticed that between weddings,
    (125.18, 137.96, "m"),     # celebrative events, bar mitzvahs, bat mitzvahs ... They're playing Celebration ... I need a song that goes in there.
    (138.50, 142.79, "m"),     # And I hunted and hunted and hunted for one of those records and finally got it.   (music video: covered)
    (144.93, 150.28, "m"),     # Mazel Tov is what we wanted to do. My friend Benjamin, we made our first demo in his bedroom.
    (150.68, 153.18, "m"),     # And his dad, Ami, were really nice to us.
    (153.50, 155.55, "m"),     # And I always wanted to tell Ami,
    (155.95, 156.42, "m"),     # thank you.
    (157.12, 159.22, "m"),     # So I'm like, yo, check this out, I got this song, Ben.
    (159.78, 163.30, "m"),     # And the chorus, this is for your dad. Fill up my cup,     (UPROXX title from 162.04: covered)
    (163.88, 164.80, "m"),     # Mazel Tov.
    (165.33, 166.78, "m"),     # He's like, well,                (165.33-165.66 = UPROXX's smear out of its title: a freeze of 165.75 covers it)
    (167.14, 169.56, "m"),     # it's fill up my cup, L'chaim, bro. Not Mazel Tov.
    (169.98, 173.47, "m"),     # How about fill up my cup, Mazel Tov, L'chaim.   (crowd composite behind him: covered)
    (173.47, 174.40, "w"),     # He's like, yeah, that'll work.   ("I'm like, yeah." 174.45-175.16 is dropped)
    (175.22, 178.62, "m"),     # The math for that was Psycho Killer.      (the song 178.6-182.9 is cut out)
    (182.95, 186.60, "m"),     # Four syllables in English, and then three syllables in a different language.  (182.93-183.10 card glitch: freeze covers it)
    (186.90, 188.05, "m"),     # Psycho Killer,                  (186.73-192.82 = UPROXX's syllable graphic: our punch covers it)
    (188.55, 189.38, "m"),     # Qu'est-ce que c'est?
    (190.00, 191.08, "m"),     # Fill up my cup,
    (191.58, 192.40, "m"),     # mazel tov.
    (192.92, 195.05, "m"),     # You think you like it because it's like,
    (195.88, 197.40, "m"),     # you know, mazel tov l'chaim.
    (197.85, 201.45, "m"),     # But other people around the world, they don't know mazel tov l'chaim.
    (201.80, 209.75, "m"),     # But they heard that math before. That type of like songwriting, recipe, sprinkling. I love breaking things down like that.
]
NAME = (0.55, "WILL.I.AM", "UPROXX &middot; VISIONARIES MOMENTS")          # on his first face shot (out 3.92)
HEADLINE = "HOW A JEWISH TOAST|SHAPED &lsquo;I GOTTA FEELING&rsquo;"
KEYS = {"weddings", "mitzvahs", "playlist", "records", "benjamin", "ami", "chorus", "bro", "work", "math", "syllables", "language",
        "world", "recipe", "breaking"}


def sz(t, px, col=None):          # an inline size/colour for one punch line (measured with Montserrat Black to fit the 860 px column)
    return f'<span style="font-size:{px}px' + (f';color:{col}' if col else '') + f'">{t}</span>'


W_ = "#FACC27"          # house pass: punch lines are white Anton, so the OTHER language turns gold          # the other language is white, English stays gold: 4 gold syllables + 3 white ones, twice
OVER = [
    (129.78, 134.47, "kinetic", {"head": "THEY&rsquo;RE PLAYING", "items": [          # ends after "Good Times." so "I'm like, yo, I need a song" keeps its captions
        (131.22, "CELEBRATION", R + "kool.jpg", "KOOL &amp; THE GANG &middot; QUENTINCURRAN, CC BY-SA 4.0"),
        (132.62, sz("WE ARE FAMILY", 100), R + "sledge.jpg", "SISTER SLEDGE &middot; ANDREW D. HURLEY, CC BY-SA 4.0"),
        (133.76, "GOOD TIMES", R + "chic.jpg", "NILE RODGERS &amp; CHIC &middot; SKYSCRAPER2010, CC BY-SA 4.0")]}),
    (134.47, 135.80, "photo", {"img": R + "mendelevich.jpg", "pos": "50% 45%", "tag": "A WEDDING, JERUSALEM 1981 &middot; DRKUP (IMJ), CC BY-SA 4.0"}),          # "I need a song that goes in there": the wedding floor
    (138.50, 139.70, "photo", {"img": R + "amoeba.jpg", "pos": "50% 50%", "tag": "AMOEBA RECORDS, HOLLYWOOD &middot; THE CONMUNITY, CC BY 2.0"}),          # "And I hunted"
    (139.70, 140.16, "photo", {"img": R + "sonicboom.jpg", "pos": "40% 50%", "tag": "SONIC BOOM, TORONTO &middot; CHICKEN4WAR, CC BY-SA 4.0"}),          # "and hunted"
    (140.16, 141.05, "photo", {"img": R + "aisles.jpg", "pos": "100% 55%", "tag": "RECORD SHOP &middot; PATTAYAPATROL, CC BY-SA 4.0"}),          # "and hunted"
    (141.05, 142.79, "photo", {"img": R + "lp.jpg", "pos": "50% 50%", "tag": "EVAN-AMOS, PUBLIC DOMAIN"}),          # "for one of those records and finally got it"
    (162.04, 164.80, "punch", {"img": R + "toast.jpg", "pos": "35% 50%", "tag": "A TOAST &middot; FABRIZIO SCIAMI, CC BY-SA 2.0",
                               "words": [(162.30, "Fill up"), (162.74, "my cup,"), (164.04, sz("Mazel", 118, W_)), (164.48, sz("Tov.", 190, W_))]}),
    (165.33, 165.66, "still", {"img": R + "f165.75.jpg", "pos": "50% 50%"}),          # a freeze of his own face over UPROXX's smear; "He's like," keeps its caption
    (169.98, 173.47, "punch", {"img": R + "sher.jpg", "pos": "55% 50%", "tag": "SHER DANCE, KIBBUTZ EILON 1971 &middot; BERL SHIMONI, CC BY 3.0",
                               "words": [(170.05, sz("How about", 96, W_)), (170.66, sz("fill up my cup,", 80, W_)), (172.09, "Mazel Tov,"), (172.82, sz("L&rsquo;chaim.", 150))]}),
    (182.95, 183.10, "still", {"img": R + "f183.15.jpg", "pos": "50% 50%"}),          # a freeze over the Talking Heads card's glitch-out
    (186.90, 189.38, "punch", {"img": R + "will.jpg", "pos": "22% 30%", "tag": "WILL.I.AM, 2018 &middot; AUBREY GEMIGNANI, PUBLIC DOMAIN",
                               "words": [(186.99, "Psy &middot; cho"), (187.45, "Kill &middot; er"), (188.72, sz("Qu&rsquo;est-ce", 118, W_)), (188.94, sz("que c&rsquo;est?", 118, W_))]}),
    (190.00, 192.40, "punch", {"img": R + "mendelevich.jpg", "pos": "50% 45%", "tag": "A WEDDING, JERUSALEM 1981 &middot; DRKUP (IMJ), CC BY-SA 4.0",
                               "words": [(190.19, "Fill &middot; up"), (190.57, "my &middot; cup"), (191.70, sz("Ma&middot;zel&middot;tov", 118, W_))]}),
]
FIX = [       (7.83, "celebration.", "Celebration."), (9.23, "we", "We"), (9.33, "are", "Are"), (9.53, "family,", "Family,"),
       (10.33, "good", "Good"), (10.63, "times.", "Times."),
       (21.53, "Benjamin,", "Binyamin,"), (23.93, "bedroom", "bedroom."),          # Groq heard "Benyamin" once, "Benjamin" once; the reference reel's subtitle says Binyamin. Unverified
       (35.03, "mazel", "Mazel"), (35.43, "tov.", "Tov."), (38.03, "lahime,", "L'chaim,"), (39.13, "mazel", "Mazel"), (39.43, "tov.", "Tov."),
       (41.73, "mazel", "Mazel"), (42.13, "tov,", "Tov,"), (42.43, "lahime.", "L'chaim."),
       (45.83, "psycho", "Psycho"), (47.03, "killer.", "Killer."), (51.63, "killer,", "Killer,"),
       (52.43, "kis-kis-say.", "Qu'est-ce-que-c'est?")]          # under the punch block, so never captioned          # no bed: see the report. The reference has digital silence under the talk (-53 to -57 dB in its gaps),
                    # its only music is the two songs he names, which we cannot use, and a generic bed would compete with his own rhythm demo.
OPEN = (1.22, 1.833)          # punch into his face on frame 0 with a flash + hit, drop back on the first jump cut (out 1.833)
FACE = "52% 33%"          # V5: the face sits 150 px lower (eyes ~y 630)          # face centre in the medium crop (x 648-711 of 1920 -> 52% of the 608 crop; eyes ~25% height)

MUSIC = "house"          # house levels: ~12 dB under in the hook, ~19 under after, silent before each punch line and under the last line
