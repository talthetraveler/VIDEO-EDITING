# JAN KOUM - "The Story You Never Knew": the WhatsApp founder who signed the $19 billion deal on the door of the office where he
# once collected food stamps. AI explainer, V1, 2026-12-06. Built to ai-story-kit/BUILD-BRIEF-2026-12-05.md + UPDATE 1-3.
# Fact ledger with every source: script.md (this folder). Research + footage: C:/Users/taldo/claude-work/jan-koum/ (A: is offline).
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"                # UPDATE 2: Social Accords yellow (cards stay SA yellow)
CAPLOOK = "rolefont"            # UPDATE 2: FOUNDED's caption line
CAPBLUR = True
GRADE = True
IMPACTS = True
SNAPCUTS = True
PACE = (45, 60)
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "This man signed a nineteen billion dollar deal outside the building where he once collected food stamps."),
     ("h2", "Meet Jan Koum."),
     ("n1", "He grew up in a Jewish family near Kyiv, in a house with no hot water."),
     ("n2", "His parents rarely talked on the phone, in case the state was listening."),
     ("n3", "At sixteen, he and his mother moved to Mountain View, California."),
     ("n4", "They lived on food stamps. He swept the floor of a grocery store."),
     ("n5", "He taught himself computer networking from used manuals, then returned them."),
     ("n6", "That got him a job at Yahoo. But by 2000, he had lost both his parents."),
     ("n7", "In 2007, he left Yahoo. Facebook turned him down for a job."),
     ("n8", "So in 2009, on his thirty-third birthday, he started his own app: WhatsApp."),
     ("n9", "Five years later, four hundred and fifty million people were using it."),
     ("n10", "In 2014, Facebook bought it. And he drove a few blocks, back to that door."),
     ("n11", "That same year, he gave five hundred and fifty-six million dollars to charity."),
     ("n12", "Today, more than three billion people use WhatsApp."),
     ("n13", "Built by an immigrant kid who, he says, found it too expensive to call home.")]
# AI stills (Agnes, gen.py): only where no real picture can exist - places and objects, no faces. The engine labels g_ photos "AI IMAGE".
GENSTYLE = "Cinematic documentary film still, 35mm film grain, natural light, realistic, warm, vertical frame, no text, no people, no faces. "
GEN = {"village": "A small old wooden village house near Kyiv in Soviet Ukraine in the 1980s, early winter dusk, a muddy lane, a wooden fence, bare birch trees, one warm lit window.",
       "phone": "An old black Soviet rotary telephone on a lace tablecloth in a modest 1980s Ukrainian village kitchen, a dim lamp, the receiver resting on the cradle.",
       "suitcase": "An open worn brown suitcase on a bed, packed with a stack of thin Soviet school exercise notebooks and ballpoint pens, 1992.",
       "broom": "A wooden push broom leaning on a shelf in an empty 1990s California grocery store aisle at night, fluorescent lights, clean linoleum floor.",
       "manuals": "A stack of worn second-hand 1990s computer networking manuals with creased spines on a desk beside a beige 1990s computer and a desk lamp.",
       "shabbat": "Two brass Shabbat candlesticks with lit white candles and a braided challah under a cloth on a white tablecloth in a modest 1980s Soviet village home, evening.",
       "kettle": "An old enamel kettle heating water on a small wood-burning stove in a bare 1980s Ukrainian village kitchen, steam rising, cold morning light.",
       "tape": "A 1980s Soviet reel-to-reel tape recorder with headphones on a grey metal desk in a dim room, one small red indicator light glowing.",
       "chair": "An empty wooden chair beside a window with a thin lace curtain in a small 1990s California apartment, soft grey morning light, quiet and still.",
       "box": "A cardboard box with a few personal desk items on an empty office desk in a 2007 tech office, late afternoon light, empty chairs.",
       "candle": "One lit birthday candle on a small plain cake on a kitchen counter at night, 2009, a laptop and a phone beside it, warm light."}
# ---- footage (A: offline: everything under C:/Users/taldo/claude-work/jan-koum) ----
TV = "C:/Users/taldo/claude-work/jan-koum/tv/"          # Internet Archive TV News Archive clips (Feb 2014), 640x360 59.94p, network chrome cropped off
CM = "C:/Users/taldo/claude-work/jan-koum/commons/"     # Wikimedia Commons videos (licences in script.md)
PREP_VF = "scale=-2:720:flags=lanczos,setsar=1"
ON = {}
BITELANG = {}
CLIPS = {"t_wsj": (TV + "msnbc_2030.mp4", 21.4, 24.8, 1.0, "crop=528:297:56:50"),          # MSNBC graphic: The Wall Street Journal, "Facebook to Pay $19 Billion for WhatsApp"
         "t_sign": (TV + "abc_718.mp4", 51.7, 56.9, 1.0, "crop=370:208:0:62"),             # ABC: the signing at the door (video credited to Sequoia Capital; its credit text cropped off)
         "t_calif": (TV + "abc_718.mp4", 13.6, 16.0, 1.0, "crop=480:270:0:0"),             # ABC graphic: JAN KOUM AGE 16 card -> California, Mountain View
         "t_net": (TV + "abc_718.mp4", 15.4, 22.8, 1.0, "crop=480:270:0:0"),               # ABC graphic: "Computer Networking" book + food coupons
         "t_fbwa": (TV + "bbg_4020.mp4", 30.2, 39.0, 1.0, "crop=480:270:60:40"),           # Bloomberg: Facebook + WhatsApp screen
         "t_fblogo": (TV + "bbg_4020.mp4", 57.7, 59.55, 1.0, "crop=480:270:84:0"),           # Bloomberg: the Facebook logo
         "t_fbo1": (TV + "abc.mp4", 21.34, 21.86, 1.0, "crop=480:270:160:0"),              # ABC: inside Facebook's office (one camera shot: ABC cuts at 21.30 and 21.88)
         "t_fbo2": (TV + "abc.mp4", 21.92, 22.42, 1.0, "crop=480:270:160:0"),              # ABC: Facebook's office, second shot (cut at 22.45)
         "t_texting": (TV + "abc.mp4", 42.2, 45.0, 1.0, "crop=480:270:160:0"),             # ABC: hands texting on WhatsApp
         "t_icon": (TV + "abc.mp4", 23.55, 24.55, 1.0, "crop=480:270:100:0"),                # ABC: the WhatsApp app icon
         "t_waui": (TV + "cbs_1330.mp4", 0.0, 2.9, 1.0, "crop=480:270:40:30"),             # CBS: WhatsApp's chat screen
         "t_web": (TV + "kgo_920.mp4", 15.4, 22.8, 1.0, "crop=416:234:60:40"),             # KGO ABC7: WhatsApp's website, 2014
         "t_dld": (TV + "abc_770.mp4", 9.3, 12.0, 1.0, "crop=202:360:228:0"),              # ABC: Koum on stage at DLD Munich, Jan 2014 (9:16 window, the ABC bug outside it)
         "c_aisle": (CM + "supermarket.webm", 84.2, 86.4, 1.0, "crop=607:1080:656:0"),     # a grocery aisle (Commons, 2018)
         "c_sfo": (CM + "sfo.webm", 46.0, 50.0, 1.0, "crop=360:640:60:0")}                 # landing over the Bay Area (Commons, 2022)
SEQ = [("h1", .10), ("h2", .10), ("n1", .05), ("n2", .10), ("n3", .05), ("n4", .10), ("n5", .05), ("n6", .10), ("n7", .40),
       ("n8", .10), ("n9", .10), ("n10", .10), ("n11", .10), ("n12", .05), ("n13", .10)]
WHO = {"h2": "JAN KOUM &middot; WHATSAPP"}
TEXT = {
    "h1": "This man signed | a $19 billion deal | outside the building | where he once | collected food stamps.",
    "h2": "Meet Jan Koum.",
    "n1": "He grew up | in a Jewish family | near Kyiv, | in a house | with no hot water.",
    "n2": "His parents | rarely talked | on the phone, | in case | the state was listening.",
    "n3": "At 16, | he and his mother | moved to | Mountain View, | California.",
    "n4": "They lived | on food stamps. | He swept the floor | of a grocery store.",
    "n5": "He taught himself | computer networking | from used manuals, | then returned them.",
    "n6": "That got him | a job at Yahoo! | But by 2000, | he had lost | both his parents.",
    "n7": "In 2007, | he left Yahoo. | Facebook | turned him down | for a job.",
    "n8": "So in 2009, | on his 33rd birthday, | he started | his own app, | WhatsApp.",
    "n9": "Five years later, | 450 million people | were using it.",
    "n10": "In 2014, | Facebook bought it, | and he drove | a few blocks | back to that door.",
    "n11": "That same year, | he gave $556 million | to charity.",
    "n12": "Today, | more than 3 billion people | use WhatsApp.",
    "n13": "Built by | an immigrant kid | who, he says, | found it too expensive | to call home.",
}
CREDIT = {"X": "", "V": ""}
PC = {"paper.jpg": "", "wa_logo_card.jpg": "",
      "signing.jpg": "PHOTO COURTESY OF JAN KOUM / FORBES, 2014",
      "koum_smile.jpg": "AFROMUSING / CC BY 2.0", "koum_2013.jpg": "AFROMUSING / CC BY 2.0",
      "k_tech1.jpg": "TECH.EU / CC BY 2.0", "k_tech2.jpg": "TECH.EU / CC BY 2.0",
      "fastiv_town.jpg": "FASTIV &middot; WIKIMEDIA COMMONS", "fastiv_pano.jpg": "FASTIV &middot; L. ANDRONOV / CC BY 3.0",
      "food_coupons.jpg": "FOOD COUPONS &middot; USDA", "food_grocery.jpg": "K. APRICOT / CC BY-SA 2.0",
      "sov_booth.jpg": "M. NEUBERT / CC BY 2.0", "yahoo_hq.jpg": "YAHOO HQ &middot; COOLCAESAR / CC BY-SA 3.0",
      "wa_chatting.jpg": "S. VIINAMAKI / CC BY-SA 4.0", "wa_texting.jpg": "H. LUKATS / CC BY-SA 4.0"}
for c_, cr_ in [("t_wsj", "MSNBC, 2014"), ("t_sign", "ABC NEWS / SEQUOIA CAPITAL, 2014"), ("t_calif", "ABC NEWS, 2014"), ("t_net", "ABC NEWS, 2014"),
                ("t_fbwa", "BLOOMBERG, 2014"), ("t_fblogo", "BLOOMBERG, 2014"), ("t_fbo1", "ABC NEWS, 2014"), ("t_fbo2", "ABC NEWS, 2014"), ("t_texting", "ABC NEWS, 2014"),
                ("t_icon", "ABC NEWS, 2014"), ("t_waui", "CBS NEWS, 2014"), ("t_web", "ABC7 KGO, 2014"),
                ("t_dld", "DLD 2014 &middot; ABC NEWS"), ("c_aisle", "RICCARDO AND CORAL / CC BY 3.0"),
                ("c_sfo", "JIDANNI / CC BY-SA 4.0")]:
    PC[f"{c_}.mp4@0"] = cr_
Y = "wcard:#FACC27"          # UPDATE 2: Social Accords YELLOW cards, never red
PLAN = [
    ("h1", [(-0.68, "P", "signing.jpg", 27, "caplow"), (-1.32, "V", "t_wsj.mp4@0.2", "strip", "nocap"), (-0.90, "P", "signing.jpg", 80, "caplow"),
            (-0.72, "P", "food_grocery.jpg", 62, "caplow"), (-0.68, "P", "food_coupons.jpg", 40, "nocap"), (1, "P", "food_coupons.jpg", 66, "z1.6 nocap")]),
    ("h2", [(-0.40, "P", "koum_smile.jpg", 50, "hit caplow"), (-0.22, "P", "k_tech2.jpg", 50, "caplow"), (-0.22, "V", "t_dld.mp4@0.3", 50, "caplow"),
            (-0.22, "P", "k_tech1.jpg", 40, "caplow"), (1, "P", "koum_2013.jpg", 50, "caplow")]),
    ("n1", [(-0.80, "P", "g_village.jpg", 50, ""), (-0.52, "P", "g_shabbat.jpg", 50, ""), (-0.60, "P", "fastiv_town.jpg", 50, "flag:ua@Kyiv"),
            (-0.78, "P", "fastiv_pano.jpg", "strip40", ""), (1, "P", "g_kettle.jpg", 50, "")]),
    ("n2", [(-1.12, "P", "g_phone.jpg", 50, ""), (-0.56, "P", "sov_booth.jpg", 50, ""), (-0.80, "P", "g_tape.jpg", 50, ""), (1, "P", "g_phone.jpg", 45, "z1.6")]),
    ("n3", [(-0.80, "P", "paper.jpg", 50, Y + ":At_16,"), (-0.60, "P", "g_suitcase.jpg", 50, ""), (-0.44, "V", "c_sfo.mp4@1.0", 50, ""),
            (1, "V", "t_calif.mp4@0", "strip", "caplow flag:us@California")]),
    ("n4", [(-1.25, "P", "paper.jpg", 50, Y), (-1.05, "P", "g_broom.jpg", 40, ""), (1, "V", "c_aisle.mp4@0.42", 50, "")]),
    ("n5", [(-1.62, "V", "t_net.mp4@1.0", "strip", "caplow"), (-1.40, "P", "g_manuals.jpg", 50, ""), (1, "P", "g_manuals.jpg", 30, "z1.6")]),
    ("n6", [(-1.14, "P", "yahoo_hq.jpg", "strip", ""), (-1.42, "P", "paper.jpg", 50, Y + ":But_by_2000,"), (1, "P", "g_chair.jpg", 50, "")]),
    ("n7", [(-1.25, "P", "paper.jpg", 50, Y + ":In_2007,"), (-1.25, "P", "g_box.jpg", 50, ""), (-0.46, "V", "t_fblogo.mp4@0", "strip", "caplow"),
            (-0.50, "V", "t_fbo2.mp4@0", "strip", ""), (-0.45, "V", "t_fbo1.mp4@0", "strip", ""), (1, "P", "g_box.jpg", 60, "z1.6")]),
    ("n8", [(-1.22, "P", "paper.jpg", 50, Y + ":So_in_2009,"), (-0.98, "P", "g_candle.jpg", 50, ""), (-0.82, "P", "g_candle.jpg", 50, "z1.6"),
            (-0.92, "V", "t_web.mp4@0.5", "strip", "caplow"), (-0.80, "V", "t_icon.mp4@0", "strip", "caplow"), (1, "P", "wa_logo_card.jpg", 50, "nocap hit")]),
    ("n9", [(-1.00, "P", "paper.jpg", 50, Y + ":Five_years_later,"), (-1.55, "V", "t_texting.mp4@0", "strip", "count:cap||0..450|_million_people"), (1, "P", "wa_texting.jpg", 50, "")]),
    ("n10", [(-1.30, "P", "paper.jpg", 50, Y + ":In_2014,"), (-1.00, "V", "t_fbwa.mp4@1.0", "strip", "caplow"), (-1.36, "V", "t_sign.mp4@0.5", "strip", ""),
             (1, "P", "signing.jpg", 39, "hit z1.3")]),
    ("n11", [(-0.92, "P", "paper.jpg", 50, Y + ":That_same_year,"), (-1.80, "P", "k_tech1.jpg", 45, "count:cap|he_gave|$0..$556|_million"), (1, "P", "koum_2013.jpg", 50, "caplow")]),
    ("n12", [(-0.62, "P", "paper.jpg", 50, Y + ":Today,"), (-1.02, "P", "wa_chatting.jpg", 50, "count:cap|more_than|0..3|_billion"), (1, "V", "t_waui.mp4@0", "strip", "caplow")]),
    ("n13", [(-0.86, "P", "g_suitcase.jpg", 30, "z1.4"), (-0.86, "P", "koum_smile.jpg", 50, "caplow"), (-0.86, "P", "g_phone.jpg", 50, ""),
             (-0.80, "P", "sov_booth.jpg", 50, "z1.4"), (1, "P", "signing.jpg", 27, "caplow")]),
    ("end", [(1, "P", "signing.jpg", 39, "z1.3")]),
]
# Sound shape (FOUNDED): full under the hook, boom on the name, thin under the backstory, out under the loss and the rejection,
# a gap and a full return on the turn (2009), boom back at the door, dead stop on the last word.
MUSIC_CUES = [("boom", "h2@Jan"), ("thin", "n1", "n5.end"), ("drop", "n6@lost", "n7.end"), ("return", "n8", 0), ("boom", "n10@door"), ("cut", "n13.end")]
MUSIC_AUTO = True
END_HOLD = 0.6
GEO = {}
