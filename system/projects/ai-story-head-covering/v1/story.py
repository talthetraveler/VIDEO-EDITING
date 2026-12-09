# Head covering: a Jewish woman and a Muslim woman - AI explainer V1, 2026-12-06. Tal: "Religious Jewish women don't actually wear a
# hijab ... married Orthodox Jewish women often cover their hair for similar reasons of modesty and faith ... tzniut ... halacha ...
# make an AI explainer video ... maybe how similar it is to Muslim women." He was looking at Miriam Ezagui's TikTok with her friend
# Fatima ("we both cover our hair for religious reasons") - that video is the spine here.
# ALL footage: Miriam Ezagui's own public TikToks (@miriamezagui, Orthodox Jewish nurse, Brooklyn; 2.3M TikTok followers per
# Wikipedia, Nov 2025), short excerpts, credited on every shot. Fatima appears in Miriam's video (posted by Miriam, 3 Feb 2023), not on
# her own account. NOT cleared with either woman. Facts + sources: script.md. Brief: ai-story-kit/BUILD-BRIEF-2026-12-05.md incl.
# UPDATE + UPDATE 2 (FOUNDED: rolefont line, SA yellow cards, 4 portraits on the name, GRADE/IMPACTS/SNAPCUTS/PACE, music shape).
# Honest difference kept in: Miriam says she covers "for religious reasons but NOT modesty" (her TikTok caption, 8 Jul 2026), so the
# narration never puts "modesty" in HER mouth - modesty is Fatima's word and Jewish law's (tzniut).
# Sources are on C: (A: was offline on 2026-12-06): C:/Users/taldo/claude-work/head-covering/ - move to A:/CLAUDE WORK/head-covering
# when A: is back and change W below.
# GLITCH FIX 2026-12-06: every phrase that started on a no-caplow picture and ran into a face shot sat on the face at y 960 then
# jumped to 1480 (8 places) -> caplow on every non-card shot; the yellow cards now start ON their phrase (no small dark text low on
# a card, no dark "A hat." carried onto the black hat); hc_a@1.8 ran 0.19 s past its file (frozen face) -> @1.55; f3 cut the
# final s of "reasons" (sibilance to 33.92) -> sound ends in the 33.95 dip. n7 gap .05 -> .06: the snood card's cuts fell exactly
# on a frame (49.50 / 50.40) and showed the neighbouring caption dark for 1 frame; 10 ms later they fall between frames.
# words.json is hand-fixed (f3 "covered" -> "cover it"): after ANY engine re-run that re-transcribes, run fix_words.py, touch voice.wav,
# run engine.py again. Bite cuts sit on onsets with media start = cut offset (SNAPCUTS moves a cut but not its media start).
W = "C:/Users/taldo/claude-work/head-covering/dl/"
F = W + "tt_7195971640298163499.mp4"          # Miriam + Fatima, 720x1280 30p, 56.1 s (03 Feb 2023, 567K views). TikTok captions y 976-1110, logo
HC = W + "tt_7683675744089820447.mp4"          # Miriam, green tichel -> puts a wig on (09 Sep 2026), 1080x1920; word caption at y ~1320-1375
CH = W + "tt_7663566155658972447.mp4"          # Miriam, pink wrapped tichel in a scarf shop (17 Jul 2026), 1080x1920 29.97; word caption y ~1430+
WG = W + "tt_7574890170315541791.mp4"          # Miriam, her four wigs (20 Nov 2025), 1080x1920; caption y ~1485+


def FT(x0):          # Fatima video: the burned TikTok caption + logo band (y 950-1130, on their sweaters) interpolated away, then a 9:16 crop
    return f"delogo=x=4:y=950:w=712:h=180,crop=579:1030:{x0}:250"          # starting at y 250 so the faces sit high (caption goes low: caplow)


HCC = "crop=730:1300:175:0"          # above the burned word caption
CHC = "crop=788:1400:160:0"
WGC = "crop=810:1440:135:0"
PREP_VF = "scale=-2:1080:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
CAPLOOK = "rolefont"          # UPDATE 2: FOUNDED's line - one size, y 0.50, function words + numbers in serif italic, each word hard on its onset
CAPBLUR = False
GRADE = True
IMPACTS = True
# GOLD left unset = the engine default #FACC27 (Social Accords yellow), as UPDATE 2 asks
SNAPCUTS = True
PACE = (45, 60)
CUTTICK = -12
END_HOLD = 1.0          # ends on Miriam's own voice; the SA outro follows
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Is this woman Muslim, or Jewish?"),
     ("n1", "Fatima is Muslim. Miriam is an Orthodox Jew, and a nurse in New York."),
     ("n2", "And that hair? It's a wig. She owns four."),
     ("n3", "So why do they both cover?"),
     ("n4", "It's in the Quran. And there's one more reason."),
     ("n5", "For Miriam, the rule starts at her wedding."),
     ("n6", "It goes back to the Mishnah, about 1,800 years ago. In Jewish law, it's part of tzniyoot: modesty."),
     ("n7", "In both faiths, it's mostly for men outside the close family."),
     ("n8", "The styles differ. A scarf, called a tikhel. A snood. A hat. Or a wig, a shaytel. For many, a wig counts."),
     ("n9", "For Fatima, it says: I'm Muslim. For Miriam, it says: I'm married.")]
# Bites: Groq whisper-large-v3 word times + a 50 ms RMS read of every edge (C:/Users/taldo/claude-work/head-covering/words, tools/rms.py).
ON = {"b1": (F, [(11.76, 15.55)], (11.76, 15.80), FT(141)),          # Miriam (two-shot): "I'm here with Fatima and we both cover our hair for religious reasons." (source cut 11.733; next "Fatima," 15.85)
      "f1": (F, [(19.18, 24.12)], (19.18, 24.35), FT(80)),          # Fatima: "So at the age of puberty, Muslim women, they cover their hair." (speech 19.30-23.82; next 24.25)
      "f2": (F, [(24.16, 28.56)], (24.16, 28.76), FT(80)),          # Fatima: "The main reason is because it's obligated by God." (next "It" 28.60 - cut on the 28.55 dip, LISTEN)
      "f3": (F, [(31.20, 33.95)], (31.20, 34.05), FT(80)),          # Fatima: "We also cover it for modesty reasons" ("reasons" ends ~33.70, dip 33.75-33.95, "so" ~34.0; a re-transcription of 31.2-34.4 puts reasons at 32.90-33.86)
      "m1": (F, [(52.62, 56.05)], (52.62, 56.05), FT(141)),          # Miriam (wig): "If I never got married, I would never be required to cover my hair." (ends 55.85; file 56.10)
      "m2": (CH, [(67.73, 71.98)], (67.73, 71.98), CHC)}          # Miriam (pink tichel): "And I choose to. So how's it different than my wedding ring?" ("married" ends 67.40, silence to 67.80; her own burned caption reads HOW'S; file 72.005)
BITELANG = {}
CLIPS = {
    "ch_a": (CH, 7.3, 9.6, 1.0, CHC),          # pink wrapped tichel, scarf shop behind her (after the 0-3 s inset photo)
    "ch_b": (CH, 31.0, 34.2, 1.0, CHC),
    "ch_ring": (CH, 48.6, 51.6, 1.0, CHC),          # her hand with her wedding ring, at her neck
    "ch_c": (CH, 12.0, 15.0, 1.0, CHC),
    "hc_a": (HC, 4.2, 6.8, 1.0, HCC),          # green tichel (the "I just cut my hair" sticker ends ~2.5 s)
    "hc_b": (HC, 44.0, 47.0, 1.0, HCC),
    "hc_c": (HC, 9.0, 11.0, 1.0, HCC),
    "wigon": (HC, 71.0, 73.2, 1.0, HCC),          # the scarf comes off and the wig goes on
    "wigdone": (HC, 74.0, 78.0, 1.0, HCC),
    "w4": (WG, 0.3, 4.0, 1.0, WGC),          # her four wigs on stands, Miriam in a scarf behind them
    "wg1": (WG, 20.4, 22.4, 1.0, WGC),          # four wig portraits for the name (FOUNDED: 4 portraits on the name)
    "wg2": (WG, 28.6, 30.6, 1.0, WGC),
    "wg3": (WG, 54.0, 56.0, 1.0, WGC),
    "wg4": (WG, 85.0, 87.0, 1.0, WGC),
    "fwig": (F, 50.9, 52.9, 1.0, FT(141)),          # Miriam in her wig with her own label "(I am wearing a wig)" (gone at 53.3)
    "fat_a": (F, 37.4, 40.6, 1.0, FT(80)),          # Fatima ("... a Muslim woman") - picture only
    "fat_b": (F, 41.6, 46.4, 1.0, FT(80)),
    "two": (F, 13.9, 15.6, 1.0, FT(141)),          # the two of them, smiling (hook picture again at the end)
}
SEQ = [("h1", .05), ("b1", .10), ("n1", .05), ("n2", .10), ("n3", .05), ("f1", .05), ("f2", .10), ("n4", .05), ("f3", .10),
       ("n5", .05), ("m1", .10), ("n6", .05), ("n7", .06), ("n8", .05), ("n9", .10), ("m2", .05)]          # picture ranges run ~0.2 s past each bite's sound so the slot gap fits
WHO = {"f1": "FATIMA, MIRIAM&rsquo;S FRIEND"}
TEXT = {
    "h1": "Is this woman | *Muslim, | or *Jewish?",
    "b1": "I&rsquo;m here | with Fatima | and we both | cover our hair | for religious *reasons.",
    "n1": "Fatima | is *Muslim. | Miriam is | an Orthodox *Jew, | and a nurse | in New York.",
    "n2": "And that *hair? | It&rsquo;s a *wig. | She owns *four.",
    "n3": "So why | do they both *cover?",
    "f1": "So at the age | of *puberty, | Muslim women, | they cover | their *hair.",
    "f2": "The main reason | is because | it&rsquo;s obligated | by *God.",
    "n4": "It&rsquo;s in | the *Quran. | And there&rsquo;s | one more *reason.",
    "f3": "We also cover it | for *modesty | reasons.",
    "n5": "For Miriam, | the rule starts | at her *wedding.",
    "m1": "If I never | got *married, | I would never | be required | to cover | my *hair.",
    "n6": "It goes back | to the *Mishnah, | about 1,800 | years ago. | In Jewish law, | it&rsquo;s part of | *tzniut: | *modesty.",
    "n7": "In both faiths, | it&rsquo;s mostly | for men | outside the | close *family.",
    "n8": "The styles *differ. | A scarf, | called a *tichel. | A *snood. | A *hat. | Or a wig, | a *sheitel. | For many, | a wig *counts.",
    "n9": "For Fatima, | it says: | I&rsquo;m *Muslim. | For Miriam, | it says: | I&rsquo;m *married.",
    "m2": "And I choose to. | So how&rsquo;s it | different | than my | wedding *ring?",
}
MZ = "@MIRIAMEZAGUI &middot; TIKTOK"
CREDIT = {"X": "", "V": ""}
BITECREDIT = {k: MZ for k in ON}
PC = {"paper.jpg": "",
      "talmud_set.jpg": "TALMUD SET &middot; REUVENK, CC BY 3.0",
      "talmud_pages.jpg": "TALMUD PAGES &middot; BARUCH-PICJEW, CC BY-SA 4.0",
      "talmud_title.jpg": "TALMUD, LVIV 1864 &middot; CC BY-SA 4.0",
      "quran_ms.jpg": "QURAN MANUSCRIPT &middot; WALTERS ART MUSEUM, CC0",
      "wedding_vienna.jpg": "JEWISH WEDDING, VIENNA &middot; GRYFFINDOR, CC BY 2.5",
      "mishnah_ms.jpg": "MAIMONIDES ON THE MISHNAH &middot; JHISTORY, CC BY-SA 4.0"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = MZ
GENSTYLE = "Cinematic documentary photograph, 35mm film still, warm natural light, shallow depth of field, realistic, vertical frame, no text, no letters, no people's faces. "
GEN = {"snood": "A dark navy knitted snood head covering lying folded on a wooden dresser beside a hairbrush and a small mirror, soft morning window light, close-up.",
       "hat": "An elegant black felt woman's hat with a short brim hanging on a wooden hat stand in a sunny apartment hallway.",
       "rings": "Two plain gold wedding bands resting on a folded white linen cloth, warm candle light, macro close-up.",
       "table": "A warm family dinner table seen from above, bread, salads, candles and plates, several hands passing dishes, no faces visible.",
       "nyc": "A tree-lined Brooklyn street of brownstone houses with stoops, early autumn morning, golden light.",
       "scarf": "Two hands folding a long dusty-pink headscarf on a bed, close-up of the fabric, soft daylight."}
Y = "wcard:#FACC27"          # SA yellow card, no text: the running caption is its text (black, 2x)
PLAN = [          # negative shares = fixed seconds, put on the words (words.json); SNAPCUTS moves the rest onto onsets
    ("h1", [(-0.55, "V", "ch_a.mp4@0", 50, "hit caplow"), (-0.55, "V", "hc_a.mp4@0", 50, "caplow"),          # "Is this woman Muslim, or Jewish?" - four headscarf
            (-0.60, "V", "ch_b.mp4@0.3", 50, "caplow"), (1, "V", "hc_b.mp4@0", 50, "caplow")]),          # pictures of the same woman (Miriam, tichels)
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "caplow")]),          # the two friends: one camera shot (cold open)
    ("n1", [(-1.55, "V", "fat_a.mp4@0", 50, "hit caplow"), (-0.22, "V", "wg1.mp4@0", 50, "hit caplow"), (-0.22, "V", "wg2.mp4@0", 50, "caplow"),          # FOUNDED: 4 portraits
            (-0.22, "V", "wg3.mp4@0", 50, "caplow"), (-0.22, "V", "wg4.mp4@0", 50, "caplow"), (-0.85, "V", "ch_c.mp4@0", 50, "caplow"), (1, "P", "g_nyc.jpg", 50, "caplow")]),          # on her name
    ("n2", [(-0.60, "V", "fwig.mp4@0.3", 50, "caplow"), (-0.85, "V", "wigon.mp4@0", 50, "caplow"), (-0.75, "V", "wigdone.mp4@0", 50, "caplow"),
            (1, "V", "w4.mp4@0", 50, "caplow")]),          # "She owns four": the four wigs on stands
    ("n3", [(1, "P", "paper.jpg", 50, Y)]),          # "So why do they both cover?"
    ("f1", [(-1.78, "V", "b_f1_0.mp4@0", 50, "caplow"), (-1.18, "P", "g_scarf.jpg", 50, "caplow"), (1, "V", "b_f1_0.mp4@2.96", 50, "caplow")]),          # bite cuts sit ON an onset (-0.04) and the media start equals the cut offset: SNAPCUTS moves a cut but not its media start (lip-sync)
    ("f2", [(-1.98, "V", "b_f2_0.mp4@0", 50, "caplow"), (-1.04, "P", "quran_ms.jpg", 50, "caplow"), (1, "V", "b_f2_0.mp4@3.02", 50, "caplow")]),
    ("n4", [(-0.95, "P", "quran_ms.jpg", 50, "z1.5"), (1, "P", "paper.jpg", 50, Y)]),          # "and there's one more reason" on yellow
    ("f3", [(1, "V", "b_f3_0.mp4@0", 50, "caplow")]),
    ("n5", [(-0.75, "V", "ch_c.mp4@1.5", 50, "caplow"), (-0.80, "V", "hc_b.mp4@1.0", 50, "caplow"), (1, "P", "wedding_vienna.jpg", 50, "")]),
    ("m1", [(-0.58, "P", "g_rings.jpg", 50, "caplow"), (-1.96, "V", "b_m1_0.mp4@0.58", 50, "caplow"), (1, "V", "hc_a.mp4@1.55", 50, "caplow")]),          # her label "(I am wearing a wig)" is gone by 0.58 (53.2)
    ("n6", [(-0.68, "P", "talmud_set.jpg", 50, ""), (-0.40, "P", "mishnah_ms.jpg", 50, ""), (-1.52, "P", "paper.jpg", 50, Y),          # "about 1,800 years ago" on yellow
            (-0.70, "P", "talmud_pages.jpg", 50, "caplow"), (-1.10, "V", "hc_b.mp4@0", 50, "caplow"), (1, "P", "paper.jpg", 50, Y)]),          # "tzniut: modesty" on yellow, NOT on Miriam (her own words: not modesty)
    ("n7", [(-1.00, "V", "two.mp4@0", 50, "caplow"), (-0.50, "V", "fat_b.mp4@0", 50, "caplow"), (-0.50, "V", "ch_b.mp4@1.5", 50, "caplow"),
            (1, "P", "g_table.jpg", 50, "caplow")]),          # "close family"
    ("n8", [(-0.72, "P", "paper.jpg", 50, Y), (-0.58, "V", "ch_b.mp4@2.0", 50, "caplow"), (-1.50, "V", "hc_a.mp4@0.4", 50, "caplow"),          # "a scarf, called a tichel"
            (-0.90, "P", "paper.jpg", 50, Y), (-1.15, "P", "g_hat.jpg", 50, "caplow"), (-0.70, "V", "w4.mp4@1.0", 50, "caplow"),          # "a snood" on yellow (no real picture), a hat (AI)
            (-1.00, "V", "wigon.mp4@0.6", 50, "caplow"), (-0.55, "V", "wg2.mp4@0.8", 50, "caplow"), (1, "V", "wigdone.mp4@1.0", 50, "caplow")]),          # "a wig, a sheitel ... a wig counts"
    ("n9", [(-1.90, "V", "fat_a.mp4@1.2", 50, "caplow"), (-0.90, "V", "ch_c.mp4@0.5", 50, "caplow"), (1, "V", "ch_ring.mp4@0.6", 50, "caplow")]),          # "I'm married" on her ring hand
    ("m2", [(-0.94, "V", "b_m2_0.mp4@0", 50, "caplow"), (-0.86, "P", "g_rings.jpg", 50, "z1.3 caplow"), (-2.30, "V", "b_m2_0.mp4@1.8", 50, "caplow"),
            (1, "V", "two.mp4@0", 50, "nocap")]),
    ("end", [(1, "V", "two.mp4@0.2", 50, "")]),          # the hook's two friends again
]
MUSIC_CUES = [("boom", "n1@Miriam"), ("level", "n1", -5), ("thin", "f1", "n6.end"), ("gap", "n7", 0.4), ("return", "n7", 0), ("level", "n8", -2),
              ("level", "m2", -3), ("cut", "m2.end")]          # FOUNDED shape: full under the hook, a boom on her name, thin under the reasons and the law,
# a 0.4 s gap before the turn to what they share ("In both faiths"), back full, dead stop on her last word
MUSIC_AUTO = False
GEO = {}
