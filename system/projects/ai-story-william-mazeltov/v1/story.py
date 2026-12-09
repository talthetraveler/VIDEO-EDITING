# will.i.am: how "I Gotta Feeling" got its "mazel tov". V1, 2026-11-23. Podcast clip (formats/podcast-clip.md) on the ai-story-kit engine.
# Tal liked the clip and wants B-roll that matches the words. No narration: his own voice carries it.
# Source: "will.i.am Reveals The Real Reasons "I Gotta Feeling" Became A Smash Hit", UPROXX (Visionaries Moments), YouTube RY3lh4AV4KE,
# 23 Jun 2026. Third-party, credited on every bite. Its own B-roll (concert footage, music videos, its "FILL UP MY CUP" text) is never used:
# every V shot below is a stretch where his face is on screen (scdet + stills, 2026-11-23), and the rest is covered.
W = "A:/CLAUDE WORK/william/src.mp4"
CU = "crop=960:1080:170:0"          # medium shot, face at x~650 of 1920 -> centred; checked on stills at 39.3 123.6 146 160 166.5 171.5 176
TIGHT = "crop=840:945:230:0"        # the same shot 12% tighter: the punch-in alternate
WIDE = "crop=740:833:555:60"        # the wide chair shot (173.465-175.133), face at x~925 y~260; checked on a still at 174.0
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George (unused: L is empty)
L = []
# sound ranges cut at measured silences (50 ms RMS envelope), picture ranges cover the slot (sound + gap)
ON = {"b0": (W, [(144.90, 147.06)], (144.90, 147.40), TIGHT),     # cold open: "Mazel Tov is what we wanted to do."
      "b1a": (W, [(118.40, 123.09)], (118.40, 123.10), CU),      # "So before I Gotta Feeling, we would play like huge weddings." (picture = concert footage: covered)
      "b1b": (W, [(123.09, 137.95)], (123.09, 138.20), CU),      # "I noticed ... bar mitzvahs ... They're playing Celebration ... I need a song that goes in there."
      "g0": (W, [(37.60, 38.25)], (37.60, 38.25), CU),          # "So I just" (picture = a dramatised B-roll shot: covered). The 0.35 s pause after it is cut out
      "g": (W, [(38.42, 41.57)], (38.42, 40.32), CU),           # "laid down a mumble over a beat that David Guetta sent me." (face 38.455-40.33, then a Guetta music video: covered)
      "b2": (W, [(147.00, 156.70)], (147.00, 156.80), CU),       # "My friend Benjamin ... And I always wanted to tell Ami, thank you."
      "b3": (W, [(157.05, 169.85)], (157.05, 169.95), CU),       # "So I'm like, yo ... Fill up my cup, Mazel Tov. He's like ... Not Mazel Tov."
      "b4": (W, [(169.92, 175.27)], (169.92, 173.47), CU)}       # "How about fill up my cup, Mazel Tov, L'chaim. He's like, yeah, that'll work. I'm like, yeah."
# extra pictures of the same moments with another crop (punch-ins and the wide), each starts exactly where its shot sits in the sound
CLIPS = {"t1": (W, 128.00, 129.75, 1.0, TIGHT),
         "t2": (W, 150.45, 152.05, 1.0, TIGHT),
         "t3": (W, 153.50, 155.55, 1.0, TIGHT),
         "t4": (W, 159.50, 162.03, 1.0, TIGHT),
         "t5": (W, 167.00, 168.80, 1.0, TIGHT),
         "t6": (W, 171.52, 173.31, 1.0, TIGHT),
         "w1": (W, 173.30, 175.13, 1.0, WIDE)}          # w1 starts on the show's own 4-frame whip blur (173.32-173.40) into the wide
SEQ = [("b0", .25), ("b1a", 0.0), ("b1b", .12), ("g0", 0.0), ("g", .20), ("b2", .05), ("b3", .05), ("b4", .35)]
WHO = {"b1a": "WILL.I.AM &middot; THE BLACK EYED PEAS"}
END = ("PARTY SONG", "THANK YOU.")
# b1a: "~pad" is one hidden word, because Whisper hears "I Gotta Feeling" as four words ("I got a feeling") and phrase timing goes by word index
TEXT = {
    "b0": "*Mazel Tov | is what | we wanted | to do.",
    "b1a": "So before | I Gotta Feeling, | ~pad | we would play | like *huge | *weddings.",
    "b1b": "I noticed that | between weddings, | celebrative events, | *bar mitzvahs, | *bat mitzvahs, | there&rsquo;s like | a certain | *playlist | that plays. | They&rsquo;re playing | *Celebration. | They&rsquo;re playing | *We Are Family, | *Good Times. | I&rsquo;m like, | yo, | I need a song | that goes | in *there.",
    "g0": "So I just",
    "g": "laid down | a mumble | over a beat | that *David Guetta | sent me.",
    "b2": "My friend | *Benjamin, | we made | our first demo | in his *bedroom. | And his dad, | *Ami, | were really | nice to us. | And I always | wanted to, like, | tell Ami, | *thank you.",
    "b3": "So I&rsquo;m like, | yo, | check this out, | I got | this song, | ~Ben. | And the chorus, | this is | for your *dad. | ~Fill up my cup, | *Mazel Tov. | He&rsquo;s like, | well, | it&rsquo;s fill up | my cup, | *L&rsquo;chaim, | bro. | Not | *Mazel Tov.",
    "b4": "How about | fill up | my cup, | *Mazel Tov, | *L&rsquo;chaim. | He&rsquo;s like, | yeah, | that&rsquo;ll *work. | ~I&rsquo;m like, | *Yeah.",
}
UP = "UPROXX &middot; VISIONARIES MOMENTS"
CREDIT = {"X": UP}
BITECREDIT = {s: UP for s in ON}
PLAN = [
    ("b0", [(1, "V", "b_b0_0.mp4@0", "tall50", "")]),
    ("b1a", [(-1.45, "P", "will.jpg", 62, "whip title:the_story_behind|I_GOTTA|FEELING"), (-1.4, "P", "dj.jpg", 50, "whip"), (1, "P", "mendelevich.jpg", 50, "whip")]),
    ("b1b", [(-1.81, "V", "b_b1b_0.mp4@0", "tall50", "whip"), (-1.65, "P", "sher.jpg", 50, "whip"), (-1.45, "P", "barmitzvah.jpg", 50, "whip"),
             (-1.70, "V", "t1.mp4@0", "tall50", ""), (-2.2, "P", "kool.jpg", 50, "whip"), (-1.55, "P", "sledge.jpg", 50, "whip"),
             (-1.15, "P", "chic.jpg", 50, "whip"), (-1.20, "P", "g_party.jpg", 50, "whip"), (1, "V", "b_b1b_0.mp4@12.71", "tall50", "whip")]),
    ("g0", [(1, "P", "g_beat.jpg", 50, "whip")]),
    ("g", [(-1.58, "V", "b_g_0.mp4@0.05", "tall50", ""),          # @0.05: the face starts at 38.455, so the sound trails the picture by 50 ms (no 1-frame flash of the shot before)
           (1, "P", "guetta2.jpg", 50, "whip")]),
    ("b2", [(-1.55, "V", "b_b2_0.mp4@0", "tall50", ""), (-1.90, "P", "g_bedroom.jpg", 50, "whip"), (-1.55, "V", "t2.mp4@0", "tall50", "whip"),
            (-1.50, "V", "b_b2_0.mp4@5.0", "tall50", ""), (-2.0, "V", "t3.mp4@0", "tall50", ""), (1, "V", "b_b2_0.mp4@8.5", "tall50", "")]),
    ("b3", [(-2.45, "V", "b_b3_0.mp4@0", "tall50", ""), (-2.54, "V", "t4.mp4@0", "tall50", ""), (-1.4, "P", "g_cups.jpg", 50, "whip title:the_chorus|FILL_UP|MY_CUP"), (-2.22, "P", "g_glass.jpg", 50, "whip"),
            (-1.34, "V", "b_b3_0.mp4@8.61", "tall50", "whip"), (-1.75, "V", "t5.mp4@0", "tall50", ""), (1, "V", "b_b3_0.mp4@11.70", "tall50", "")]),
    ("b4", [(-1.60, "V", "b_b4_0.mp4@0", "tall50", ""), (-1.78, "V", "t6.mp4@0", "tall50", ""), (-1.81, "V", "w1.mp4@0", "tall50", ""), (1, "P", "toast.jpg", 12, "whip shim")]),
    ("end", [(1, "P", "toast.jpg", 12, "")]),
]
GEN = {"cups": "Many hands raising small glasses and cups together in a toast above a festive wedding table, wine being poured into one cup until it overflows, warm string lights, hands only, no faces",
       "glass": "A wine glass wrapped in a white cloth napkin being stepped on and shattered by a groom's polished black shoe on a stone floor under a white wedding canopy, petals and confetti flying, celebration, feet and shoe only, no faces",
       "party": "An empty wedding reception dance floor lit by coloured disco lights and a mirror ball, a DJ booth with turntables at the back, balloons and string lights, confetti on the floor, no people, no faces",
       "beat": "A laptop open on a desk late at night with a music production session on its screen, colourful audio waveform blocks, a small MIDI keyboard and headphones beside it, a dark room, no readable text, no people, no faces",
       "bedroom": "A small teenage bedroom turned into a home music studio around 2000: a keyboard synthesizer and a laptop on a desk, a microphone on a stand, headphones, a single bed, a bare wall with no posters and no pictures, warm lamp light at night, no people, no faces anywhere"}
GENSTYLE = "Mixed-media hand-cut paper collage, editorial zine style, vertical. Torn paper edges, scissor-cut borders, tape corners, halftone print dot patterns, paper drop shadows. Printed-texture cut-outs from vintage photography. NOT 3D, NOT CGI. Palette: pale grey paper, charcoal black, one warm gold accent, one soft red. No text, no letters, no faces. Subject: "
# Photo credits, from the Commons API (LicenseShortName + Artist), 2026-11-23. Hebrew author names transliterated.
PC = {"will.jpg": "WILL.I.AM, 2018 &middot; AUBREY GEMIGNANI, PUBLIC DOMAIN",
      "dj.jpg": "DJ BOOTH &middot; KANTOTERROR, CC BY-SA 4.0",
      "mendelevich.jpg": "WEDDING, JERUSALEM 1981 &middot; DRKUP (IMJ), CC BY-SA 4.0",
      "sher.jpg": "SHER DANCE, KIBBUTZ EILON 1971 &middot; BERL SHIMONI, CC BY 3.0",
      "barmitzvah.jpg": "BAR MITZVAH, SAFED &middot; SHLOMIT MESSICA, CC BY 2.5",
      "barmitzvah2.jpg": "BAR MITZVAH, SAFED &middot; SHLOMIT MESSICA, CC BY 2.5",
      "kool.jpg": "KOOL &amp; THE GANG &middot; QUENTINCURRAN, CC BY-SA 4.0",
      "sledge.jpg": "SISTER SLEDGE &middot; ANDREW D. HURLEY, CC BY-SA 4.0",
      "chic.jpg": "NILE RODGERS &amp; CHIC &middot; SKYSCRAPER2010, CC BY-SA 4.0",
      "guetta2.jpg": "DAVID GUETTA &middot; EVA RINALDI, CC BY-SA 2.0",
      "toast.jpg": "A TOAST &middot; FABRIZIO SCIAMI, CC BY-SA 2.0"}
