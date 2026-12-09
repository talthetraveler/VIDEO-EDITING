# V1 2026-11-24. PODCAST CLIP (format A) from Meryl Streep's UN remarks on Afghan women and girls.
# SOURCE: the United Nations' own YouTube upload "Meryl Streep on the Inclusion of Women in the Future of Afghanistan | United Nations"
# (id kKf-3JUtIfw, 307 s, uploaded 24 Sep 2024; screening of "The Sharp Edge of Peace"). Standard YouTube licence, official UN channel: credit
# "UN" on screen (role line + the NAME tag). webtv.un.org was not needed. Reference reel: Instagram Df7PttlhKyI.
# ONE static shot (1920x1080, AV1), so ONE crop. Measured on stills at 125 s and 150 s: her face centre x ~1000 of 1920, eyes y ~400 of 1080.
# The crop 576x1024 at x=712 puts her face on the centre line (50%) with eyes at 39% height; the name plate (y ~1010) sits in the bottom 7%.
# Passage: source 100.9 -> 163.9, in her own order, every pause of 0.4 s or more trimmed (pauses read from -38 dB energy, not from Groq).
# The vote-in-1919 / "30 years before France ... no, 20" lines are LEFT OUT on purpose: the figures are her own and she corrects herself.
# Ends on "A bird may sing in Kabul, but a girl may not, and a woman may not in public."  (the speech goes on to "This is extraordinary", dropped.)
LEVEL = True          # 2026-11-26: rebuilt in the new podcast level (Tal: "fix the other ones and re-upload them")
SRC = "A:/CLAUDE WORK/meryl/src.mkv"
R = "A:/CLAUDE WORK/meryl/raw/"
CROPS = {"m": "crop=531:944:735:0"}          # 2026-11-24: 1024 high showed the UN feed's own MERYL STREEP strip at the bottom
PIECES = [
    (100.88, 104.20, "m"),            # The way that this culture, this society has been upended
    (105.30, 108.05, "m", 0.15),      # is a cautionary tale for the rest of the world.
    (111.26, 114.00, "m"),            # In the 70s, most of the civil servants were
    (115.26, 118.65, "m", 0.2),       # women, over half the teachers, doctors.
    (119.33, 121.50, "m"),            # There were women jurists, lawyers
    (122.53, 123.95, "m", 0.25),      # in every profession.
    (124.52, 126.05, "m", 0.1),       # And then the world upended.
    (127.03, 127.95, "m"),            # And today in
    (128.15, 129.00, "m"),            # Kabul,
    (129.50, 130.65, "m"),            # a female cat has
    (131.12, 133.05, "m", 0.3),       # more freedoms than a woman.
    (134.50, 135.30, "m"),            # A cat may
    (135.55, 137.38, "m"),            # go sit on her front stoop
    (137.54, 139.85, "m", 0.2),       # and feel the sun on her face.
    (140.90, 143.42, "m", 0.2),       # She may chase a squirrel into the park.
    (144.78, 145.58, "m"),            # A squirrel
    (145.70, 147.36, "m"),            # has more rights than a girl in
    (147.70, 152.90, "m"),            # Afghanistan today because the public parks have been closed to women and girls
    (153.52, 154.50, "m", 0.3),       # by the Taliban.
    (155.22, 155.56, "m", 0.12),      # A
    (156.28, 158.05, "m"),            # bird may sing in
    (158.65, 159.55, "m", 0.4),       # Kabul,                         (her pause before the last line is kept at 0.4 s)
    (160.65, 161.85, "m"),            # but a girl may not,
    (161.92, 163.85, "m"),            # and a woman may not in public.
]
NAME = (0.55, "MERYL STREEP", "UN &middot; WOMEN IN AFGHANISTAN&rsquo;S FUTURE, 2024")
HEADLINE = "A CAT HAS MORE FREEDOM|THAN KABUL&rsquo;S WOMEN"
KEYS = {"cautionary", "teachers", "jurists", "freedoms", "sun", "squirrel", "rights", "parks", "bird", "girl", "public"}
FACE = "50% 39%"
OPEN = (1.15, 1.5)          # a quick push into her face over the first line, drops back on the first cut

G = dict(box=(40, 100, 14, 52), view0=(66, 34, 52), view1=(67.6, 34.3, 14),
         hl=[("countries.geojson", "NAME", "Afghanistan")], labels=[("KABUL, AFGHANISTAN", 66.0, 33.2, 62)])
OVER = [
    # "And today in Kabul,"
    (127.03, 129.00, "geo", G),
    # "a female cat" ... "feel the sun on her face"
    (129.50, 130.65, "photo", {"img": R + "cat.jpg", "pos": "25% 50%", "tag": "A CAT IN THE SUN &middot; INFOMASTERN, CC BY-SA 2.0"}),
    (137.54, 139.85, "photo", {"img": R + "ai_cat.jpg", "pos": "50% 60%", "tag": "ILLUSTRATION &middot; AI IMAGE"}),          # was cat.jpg again (LESSONS 261)
    # "chase a squirrel into the park" / "A squirrel has more rights"   (2026-11-25: each photo now runs to the next one: her face
    # flashed up for 0.23-0.5 s in the gaps - Tal: "there's glitches")
    (141.90, 144.78, "photo", {"img": R + "squirrel.jpg", "pos": "84% 50%", "tag": "SQUIRREL, CENTRAL PARK &middot; RHODODENDRITES, CC BY-SA 4.0"}),
    (144.78, 146.60, "photo", {"img": R + "ai_squirrel.jpg", "pos": "60% 55%", "tag": "ILLUSTRATION &middot; AI IMAGE"}),          # was squirrel.jpg again
    # "a girl in Afghanistan today because the public parks have been closed to women and girls"
    (146.60, 149.90, "photo", {"img": R + "natoclass.jpg", "pos": "75% 40%", "tag": "AN AFGHAN SCHOOLGIRL &middot; NATO TRAINING MISSION-AFGHANISTAN, CC BY-SA 2.0"}),
    (149.90, 152.90, "photo", {"img": R + "aliabad.jpg", "pos": "55% 50%", "tag": "GIRLS IN CLASS, ALIABAD SCHOOL, AFGHANISTAN 2012 &middot; U.S. ARMY, PUBLIC DOMAIN"}),
    # "A bird may sing in Kabul,"
    (156.28, 159.20, "photo", {"img": R + "bird.jpg", "pos": "50% 45%", "tag": "RED-WINGED BLACKBIRD &middot; USFWS MOUNTAIN PRAIRIE, CC BY 2.0"}),
]
FIX = []
MUSIC = "house"
