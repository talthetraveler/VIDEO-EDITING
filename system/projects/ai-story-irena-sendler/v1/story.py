# Irena Sendler: "They tortured her for the children's names. She never gave them one." V1, 2026-11-24. NOT RENDERED.
# REAL-IMAGE STORY (format B): George narrator + HER OWN VOICE (Polish, 3 bites, English captions from the USHMM translation).
# LOOK = "deploy". Theme HUMANITY WITHOUT BORDERS. Script + fact ledger + sources: script.md. AI-shot placeholders: AI-SHOTS.md.
# E = USHMM oral history clip "Irena Sendler describes how she was arrested and tortured by the Gestapo" (encyclopedia.ushmm.org,
#     asset ef1179e9...mp4, 720x480, SAR 109:120). Catalogue irn74205 / RG-50.596.04.0002: outtakes of Sy Rotter's documentary
#     "Zegota: A Time to Remember" (1992). Credit line "USHMM Collection, Gift of Sy Rotter"; Conditions on Use: "No restrictions on use".
# Crops: scale to square pixels (654x480) first, then a 270x480 9:16 window. Face centre measured on stills at x 376-392 (close-up,
#     38-97 s) and x 353 (mid shot, 13-17 s); hands at 103-115 s spread across the frame, window centred.
# Bites b2/b3 have pauses cut OUT of the sound; prep cuts the picture as one continuous range, so lips only match until the first
#     join. Each bite therefore holds her face only up to that join (b2 4.0 s, b3 1.6 s) and cuts away after it. b1 is her hands.
# g_*.jpg are PLACEHOLDERS (cream cards): replace with the OpenArt result (same filename) before rendering.
LOOK = "deploy"
E = "A:/CLAUDE WORK/irena-sendler/ushmm_arrest.mp4"
SQ = "scale=654:480,setsar=1,"
CF = SQ + "crop=270:480:250:0"          # close-up, face centred
CH = SQ + "crop=270:480:200:0"          # hands
CM = SQ + "crop=270:480:218:0"          # mid shot, face centred
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "The Gestapo tortured her for the names of hidden Jewish children."),
     ("h2", "Irena Sendler never gave them one. And this is her story."),
     ("n1", "Her father, a doctor, taught her: if someone is drowning, you jump in."),
     ("n2", "In Warsaw, with a pass to check for typhus, she walked into the ghetto, and got children out."),
     ("n3", "Polish families and Catholic convents hid them, under new names. She wrote down the real ones."),
     ("n4", "The lists went into jars, buried under an apple tree."),
     ("n5", "October 1943. The Gestapo came for her."),
     ("n6", "Her friends bribed a guard, and she was freed on the way to her execution."),
     ("n7", "In 1965, Yad Vashem named her Righteous Among the Nations."),
     ("n8", "She said: every child saved with my help is the justification of my existence on this Earth, and not a title to glory.")]
# Sound ranges checked by re-transcribing each join (Groq whisper-large-v3, pl): every word whole, nothing clipped.
ON = {"b1": (E, [(103.28, 104.70), (105.52, 106.22), (106.62, 109.76), (110.35, 113.08), (113.62, 114.72)], (103.28, 114.72), CH),
      # "waskie paseczki papieru, gdzie bylo napisane, ze powiedzmy Marysia Kowalska to sie rowna Racheli Rosenberg" (9.09 s)
      "b2": (E, [(38.45, 42.52), (44.05, 47.95)], (38.45, 47.95), CF),
      # "Bili, torturowali, stad moje chore nogi i bardzo krotko dostalam wyrok smierci." (7.97 s)
      "b3": (E, [(88.28, 89.90), (90.66, 91.42), (92.00, 97.72)], (88.28, 97.72), CF)}
      # "ze jezeli ja zostane zabita, to 2,5 tysiaca dzieci zydowskich nigdy nie trafi do spolecznosci zydowskiej." (8.1 s)
CLIPS = {"v_face": (E, 13.0, 16.6, 1.0, CM)}          # mid shot, she listens between lines (no speech 12.2-19.8 s except a breath)
BITELANG = {"b1": "pl", "b2": "pl", "b3": "pl"}
SEQ = [("h1", .12), ("h2", .30), ("n1", .25), ("n2", .25), ("n3", .25), ("b1", .30), ("n4", .30), ("n5", .25), ("b2", .30),
       ("b3", .30), ("n6", .30), ("n7", .30), ("n8", .40)]
WHO = {}
TEXT = {
    "h1": "The Gestapo | *tortured her | for the names | of hidden | Jewish *children.",
    "h2": "!Irena Sendler | never gave them | *one. | !And this is her story.",
    "n1": "Her father, | a doctor, | taught her: | if someone | is *drowning, | you jump in.",
    "n2": "In *Warsaw, | with a pass | to check | for typhus, | she walked into | the *ghetto, | and got | children out.",
    "n3": "Polish families | and Catholic | *convents | hid them, | under new names. | She wrote down | the *real ones.",
    "b1": "Narrow strips | of *paper, | where it said, | let&rsquo;s say: | Marysia Kowalska | *equals | Rachela Rosenberg.",
    "n4": "The lists | went into *jars, | buried under | an apple *tree.",
    "n5": "October 1943. | The *Gestapo | came for her.",
    "b2": "They *beat me. | Tortured me. | Hence | my bad legs. | And very quickly | I got a | death *sentence.",
    "b3": "If I were | *killed, | 2,500 | Jewish children | would never | return to | the Jewish | *community.",
    "n6": "Her friends | *bribed | a guard, | and she was freed | on the way | to her *execution.",
    "n7": "In 1965, | Yad Vashem | named her | *Righteous | Among | the Nations.",
    "n8": "She said: | every child | saved | with my help | is the *justification | of my existence | on this Earth, | and not | a title | to *glory.",
}
USHMM = "USHMM, GIFT OF SY ROTTER"
CREDIT = {"X": "", "V": USHMM}
BITECREDIT = {"b1": USHMM, "b2": USHMM, "b3": USHMM}
WC = "WIKIMEDIA COMMONS"
PC = {"portrait-1942.jpg": "IRENA SENDLER, 1942 &middot; PUBLIC DOMAIN, " + WC,
      "portrait-1944.jpg": "IRENA SENDLER, DECEMBER 1944 &middot; PUBLIC DOMAIN, " + WC,
      "ghetto-wall.jpg": "BUILDING THE WARSAW GHETTO WALL, 1940 &middot; PUBLIC DOMAIN, " + WC,
      "krochmalna.jpg": "KROCHMALNA STREET, WARSAW GHETTO &middot; PUBLIC DOMAIN, " + WC,
      "ghetto-children.jpg": "CHILDREN IN THE WARSAW GHETTO &middot; PUBLIC DOMAIN, " + WC,
      "pawiak.jpg": "PAWIAK PRISON, WARSAW, BEFORE 1939 &middot; PUBLIC DOMAIN, " + WC,
      "serbia.jpg": "&ldquo;SERBIA&rdquo;, PAWIAK&rsquo;S WOMEN&rsquo;S PRISON &middot; PUBLIC DOMAIN, " + WC,
      "yad-vashem-tree.jpg": "HER TREE AT YAD VASHEM, JERUSALEM &middot; FALLANER, CC BY-SA 4.0",
      "2005-home.jpg": "IRENA SENDLER AT HOME, 2005 &middot; MARIUSZ KUBIK, CC BY 3.0",
      "2005-ceremony.jpg": "WITH THE CHILDREN OF THE HOLOCAUST ASSOCIATION, 2005 &middot; MARIUSZ KUBIK, CC BY 3.0",
      "ghetto-children-n.jpg": "2,500 IS HER OWN COUNT &middot; USHMM: &ldquo;SEVERAL HUNDRED&rdquo; &middot; PHOTO: PUBLIC DOMAIN, " + WC,
      # 2026-11-24c no-repeat pass (LESSONS 261): every later repeat replaced by a new picture of that beat's noun
      "ghetto-girl-care.jpg": "CARING FOR A CHILD, WARSAW GHETTO &middot; PUBLIC DOMAIN, " + WC,
      "ghetto-kids-1941.jpg": "2,500 IS HER OWN COUNT &middot; USHMM: &ldquo;SEVERAL HUNDRED&rdquo; &middot; PHOTO: A. CUSIAN, BUNDESARCHIV, CC BY-SA 3.0 DE",
      "pawiak-cell.jpg": "A CELL IN PAWIAK PRISON &middot; PUBLIC DOMAIN, " + WC,
      "zegota-1946.jpg": "&#379;EGOTA MEMBERS, WARSAW, 1946 &middot; PUBLIC DOMAIN (PAP), " + WC,
      "pawiak-gate-1945.jpg": "PAWIAK&rsquo;S GATE, 1945 &middot; PUBLIC DOMAIN, " + WC,
      "v_face.mp4@0": "IRENA SENDLER &middot; " + USHMM}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
# The V crops are already 9:16, so x = 50.
PLAN = [
    ("h1", [(1, "P", "portrait-1942.jpg", 50, "")]),
    ("h2", [(.62, "V", "v_face.mp4@0", 50, ""), (1, "P", "ghetto-wall.jpg", 50, "")]),
    ("n1", [(.45, "P", "portrait-1944.jpg", 50, "z1.2"), (.55, "P", "portrait-1944.jpg", 50, "title:Her_father&rsquo;s_rule|JUMP_IN.")]),
    ("n2", [(.30, "P", "ghetto-wall.jpg", 50, "geo:WARSAW flash"), (.35, "P", "krochmalna.jpg", 40, ""), (.35, "P", "ghetto-children.jpg", 45, "")]),
    ("n3", [(.55, "P", "ghetto-children.jpg", 30, "z1.35"), (.45, "P", "g_slips.jpg", 50, "")]),
    ("b1", [(-2.2, "V", "b_b1_0.mp4@0", 50, "tag:IRENA SENDLER"), (1, "P", "ghetto-girl-care.jpg", 85, "z1.1 title:Marysia_Kowalska|=_Rachela_Rosenberg")]),          # her real hands, then the names on a real ghetto girl (was a repeat of ghetto-children, 2026-11-24c)
    ("n4", [(1, "V", "g_jars.mp4@0", 50, "")]),          # Veo 3.1 motion of the AI still (2026-11-24)
    ("n5", [(1, "P", "pawiak.jpg", 40, "num:1943 flash")]),
    ("b2", [(-4.0, "V", "b_b2_0.mp4@0", 50, ""), (1, "P", "serbia.jpg", 45, "")]),
    # b3: "killed" = a Pawiak cell; "2,500 Jewish children" = other ghetto children; "the Jewish community" = her with the rescued, grown up
    ("b3", [(-1.6, "V", "b_b3_0.mp4@0", 50, ""), (-1.1, "P", "pawiak-cell.jpg", 28, ""), (-2.9, "P", "ghetto-kids-1941.jpg", 30, "num:2,500"), (1, "P", "2005-ceremony.jpg", 22, "z1.1")]),
    # n6: "her friends" = Zegota, who paid the bribe; "freed on the way to her execution" = the Pawiak gate she was taken out through (portrait-1944 stays in n1 only)
    ("n6", [(.45, "P", "zegota-1946.jpg", 40, ""), (.55, "P", "pawiak-gate-1945.jpg", 90, "")]),
    ("n7", [(1, "P", "yad-vashem-tree.jpg", 50, "flash")]),
    ("n8", [(.48, "P", "2005-home.jpg", 45, ""), (.52, "P", "portrait-1942.jpg", 38, "z1.6")]),          # callback to h1: tight zoom, different x (LESSONS 261)
    ("end", [(1, "P", "portrait-1942.jpg", 38, "z1.6")]),
]
GEO = {"WARSAW": {"box": (5, 40, 44, 60), "view0": (19, 52, 26), "view1": (21.0, 52.2, 6.0), "lines": [],
                  "hl": [("countries.geojson", "NAME", "Poland")], "labels": [("WARSAW", 21.01, 52.0, 76), ("POLAND", 19.3, 51.3, 56)]}}
