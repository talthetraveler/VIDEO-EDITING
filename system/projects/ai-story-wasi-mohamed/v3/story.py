# Wasi Mohamed: "Quite frankly, we did not have that money". V3, 2026-12-15 glitch-gate rebuild of V2 (REBUILD-BRIEF-2026-12-15.md; V1 2026-11-23). AI-VOICE STORY in the corrected DeployTLV look
# (LOOK = "deploy", formats/ai-story-reel.md 0c + RE-STUDIED box, AGENT-BRIEF-2026-11-23.md). His real voice carries the key lines;
# the narrator (George) only joins them up. Script + fact ledger + sources: script.md.
# His words, NOT cleared, credited on screen:
#   A8eJaUahvnE  "A Tree of Life: The Pittsburgh Synagogue Shooting - Wasi Mohamed on Fundraising [EXCLUSIVE CLIP]", ScreenRant Plus,
#                25 Oct 2022 (a clip of the HBO documentary "A Tree of Life", 2022)
#   9IXFgTusi34  "'We'll be there': Muslim community raises $70,000 for Pittsburgh synagogue attack victims", Guardian News, 30 Oct 2018
#                (NBC News pool feed of the 28 Oct 2018 interfaith vigil)
#   AzHbccRnlJw  "Jewish Seniors Pay Visit To Islamic Center Of Pittsburgh", CBS Pittsburgh (KDKA), 28 Mar 2019 (silent B-roll only)
# Every bite/clip is pre-cropped to 9:16 (full-bleed, x = 50): the crops were measured on stills with a 10% grid and keep the
# NBC / Guardian / KDKA logos out of frame.
HBO = "A:/CLAUDE WORK/pittsburgh/A8eJaUahvnE.mp4"
VIG = "A:/CLAUDE WORK/pittsburgh/9IXFgTusi34.mp4"
CBS = "A:/CLAUDE WORK/pittsburgh/AzHbccRnlJw.mp4"
HC = "crop=608:1080:598:0"          # HBO interview: face at 45-50% of the width in the medium (28.53-33.49) and close-up (33.49-38.91) shots
VC = "crop=608:1080:618:0"          # vigil: Wasi at 47-54% of the width at 54/59/62/98/107/109 s; NBC (top left) and Guardian (top right) logos outside
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "That's Wasi Mohamed, of Pittsburgh's Islamic Center. A gunman had just killed eleven worshippers at the Tree of Life synagogue."),
     ("n2", "He said it to the funeral home. Before the money existed."),
     ("n3", "Muslim groups put a fundraiser online. It reached two hundred and thirty-eight thousand dollars."),
     ("n5", "Five months later, a gunman attacked two mosques in Christchurch, New Zealand. Fifty-one people were killed."),
     ("n6", "Pittsburgh's Jewish community raised almost a million dollars for the families. Repaying the favour."),
     ("n7", "He didn't have the money. He had neighbours.")]
# Sound ranges: Groq whisper-large-v3 word timings, every edge checked on a 20 ms RMS read and by re-transcribing the cut (script.md).
ON = {"b0": (HBO, [(28.45, 35.30)], (28.53, 35.50), HC),                           # cold open: "We raised enough money to cover every single funeral, no matter what. Just don't send anybody a bill. Quite frankly, we did not have that money."
      "b1": (HBO, [(36.60, 39.16)], (36.60, 39.20), HC),                           # "I just was confident in our community." ("You know, like we," before it is cut)
      "b2": (VIG, [(53.72, 55.14), (58.72, 63.40)], (53.72, 55.16), VC),           # "We just want to know what you need." + "If it's people outside your next service, you know, protecting you, let us know. We'll be there." ("if it's more money, let us know" dropped)
      "b3": (VIG, [(97.24, 100.70), (105.86, 109.62)], (97.24, 100.72), VC)}       # "And I'd just like to note that that was the same offer made to me by this community." + "And then after 9-11, the same thing was made to our community. So we're just repaying the favor." (the clause about the 2016 election between them is dropped: politics)
CLIPS = {"b2_2": (VIG, 58.72, 64.00, 1.0, VC),        # second range of b2, played at the offset it is heard (lip sync kept after the jump); runs on 0.6 s into the applause, he is silent
         "b3_2": (VIG, 105.86, 109.64, 1.0, VC),      # second range of b3 (his "So thank you" follows at about 109.65)
         "clap": (VIG, 64.50, 67.40, 1.0, VC),        # the room applauding him (after "We'll be there"), used as the silent tail after "repaying the favor"
         "fh1": (HBO, 20.30, 24.80, 1.0, "crop=608:1080:900:0"),    # hearses outside Ralph Schugar funeral home (silent)
         "fh2": (HBO, 24.95, 28.45, 1.0, "crop=608:1080:500:0"),    # the Ralph Schugar Chapel awning (silent)
         "lg": (HBO, 45.45, 51.95, 1.0, "crop=608:1080:930:0"),     # the LaunchGood page counting up; it lands on $238,634 at source 48.2 = 2.7 s into the shot, as the narrator says the number
         "sen1": (CBS, 32.10, 35.60, 1.0, "crop=405:720:300:0"),    # Jewish seniors in the Islamic Center of Pittsburgh, March 2019 (KDKA bug at x>1090 is outside)
         "sen2": (CBS, 42.10, 46.40, 1.0, "crop=405:720:420:0")}
SEQ = [("b0", .08), ("n1", .20), ("n2", .20), ("b1", .30), ("n3", .25), ("b2", .30), ("b3", .45), ("n5", .25), ("n6", .30), ("n7", .40)]
WHO = {"b3": "WASI MOHAMED &middot; ISLAMIC CENTER OF PITTSBURGH"}          # V3 face gate: on b0 the label sat on his chin (no room under it); now on his vigil bite
TEXT = {
    "b0": "We raised | enough money | to cover | every single *funeral, | no matter what. | Just don&rsquo;t | send anybody | a *bill. | Quite frankly, | we did *not | have that *money.",
    "n1": "That&rsquo;s | *Wasi Mohamed, | of Pittsburgh&rsquo;s | Islamic Center. | A gunman | had just killed | eleven worshippers | at the Tree of Life | synagogue.",
    "n2": "He said it | to the *funeral home. | Before the money | *existed.",
    "b1": "I just was | confident | in our | community.",          # V3 face gate: no big key word here - his extreme close-up leaves room only for the small line under the window (a big word sat on his chin)
    "n3": "Muslim groups | put a fundraiser | *online. | It reached | *$238,000.",
    "b2": "We just want | to know | what you *need. | If it&rsquo;s people | outside your | next service, | you know, | *protecting you, | let us know. We&rsquo;ll be *there.",
    "b3": "And I&rsquo;d just | like to note | that that was | the *same offer | made to me | by this community. | And then | after *9/11, | the same thing | was made | to our community. | So we&rsquo;re just | *repaying | the favor.",
    "n5": "Five months later, | a gunman attacked | two mosques | in Christchurch, | New Zealand. | *Fifty-one people | were killed.",
    "n6": "Pittsburgh&rsquo;s | *Jewish community | raised almost | a *million dollars | for the families. | Repaying | the *favour.",
    "n7": "He didn&rsquo;t have | the money. | He had *neighbours.",
}
HBOCR = "A TREE OF LIFE (HBO, 2022) VIA SCREENRANT"
VIGCR = "NBC NEWS VIA THE GUARDIAN &middot; 28 OCT 2018"
CREDIT = {"X": ""}
BITECREDIT = {"b0": HBOCR, "b1": HBOCR, "b2": VIGCR, "b3": VIGCR}
PC = {"icp.jpg": "ISLAMIC CENTER OF PITTSBURGH &middot; VARUN PUNNAM, CC BY-SA 4.0",
      "tol_facade.jpg": "TREE OF LIFE SYNAGOGUE, PITTSBURGH &middot; DAVEYNIN, CC BY 2.0",
      "tol_mem5.jpg": "11 KILLED, 27 OCT 2018: STUFF (NZ) &middot; PHOTO DMITRY BRANT, CC BY-SA 4.0",
      "alnoor.jpg": "AL NOOR MOSQUE, CHRISTCHURCH &middot; JAMES DANN, CC BY-SA 4.0",
      "cc_wall.jpg": "51 KILLED, 15 MAR 2019: NZ HERALD &middot; PHOTO ALAN TENNYSON, CC BY-SA 4.0",
      "cc_rolleston.jpg": "FLOWERS FOR THE VICTIMS, ROLLESTON AVENUE, CHRISTCHURCH &middot; KEBABETTE, CC BY-SA 4.0",
      "cc_cards.jpg": "$966,000 FROM THE JEWISH FEDERATION OF GREATER PITTSBURGH: STUFF (NZ), 1 JUL 2019 &middot; PHOTO NATECULL, CC BY-SA 4.0"}
CREDIT.update({"V": ""})
# Clip credits are carried by BITECREDIT for bites; silent clips get theirs through PC keyed on the clip ref (engine looks PC up by ref).
PC.update({"fh1.mp4@0": "RALPH SCHUGAR FUNERAL HOME &middot; " + HBOCR,
           "fh2.mp4@0": "RALPH SCHUGAR CHAPEL &middot; " + HBOCR,
           "lg.mp4@0": "$238,634: THE LAUNCHGOOD PAGE &middot; " + HBOCR, "lg.mp4@0.30": "$238,634: THE LAUNCHGOOD PAGE &middot; " + HBOCR, "lg.mp4@0.64": "$238,634: THE LAUNCHGOOD PAGE &middot; " + HBOCR,
           "clap.mp4@0": VIGCR,
           "b2_2.mp4@0": VIGCR, "b3_2.mp4@0": VIGCR,
           "sen1.mp4@0": "JEWISH SENIORS VISIT THE ISLAMIC CENTER OF PITTSBURGH, MAR 2019 &middot; KDKA CBS PITTSBURGH",
           "sen2.mp4@0": "JEWISH SENIORS VISIT THE ISLAMIC CENTER OF PITTSBURGH, MAR 2019 &middot; KDKA CBS PITTSBURGH"})
# Picture plan. Hard cuts only (no whip). Every V is full-bleed (numeric x on a 9:16 pre-crop). Real photos and footage only.
PLAN = [
    # V3 face gate (12-15b): his HBO interview fills the 9:16 frame forehead to chin, so the big key words and the name label had no
    # room under his chin. "every single FUNERAL" goes over the funeral home (fh1, the hearses), and "Quite frankly, we did NOT have
    # that money" over the Islamic Center photo that n1 then continues (an L-cut into "That's Wasi Mohamed, of Pittsburgh's Islamic
    # Center"). The bite picture now ends at file 4.90, before HBO's own punch-in at 4.97, so cutok is no longer needed.
    ("b0", [(-1.58, "V", "b_b0_0.mp4@0", "tall50", "z0.6"), (-1.12, "V", "fh1.mp4@2.3", 50, ""), (-2.20, "V", "b_b0_0.mp4@2.70", "tall50", "z0.68"),          # 12-16 face gate: b0@0 full frame = his face top to y 1707, no slot for "We raised / enough money / to cover" -> picture-in-blur window like his @2.70 shot, z0.6 (z0.68 still left his chin at 1566)
            (1, "P", "icp.jpg", 25, "")]),
    ("n1", [(.30, "P", "icp.jpg", 25, ""), (.30, "P", "tol_facade.jpg", 40, ""),
            (.40, "P", "tol_mem5.jpg", 50, "title:Tree_of_Life_synagogue,_2018|11_KILLED")]),
    ("n2", [(.5, "V", "fh1.mp4@0", 50, ""), (.5, "V", "fh2.mp4@0", 50, "")]),
    ("b1", [(-2.22, "V", "b_b1_0.mp4@0", "tall50", "z0.58 caplow"), (1, "V", "lg.mp4@0", 50, "still")]),          # V3: bite picture ends at file 2.22, before the source cut at 2.30 (V2 showed a 0.26 s stray medium shot at 20.83); "community." runs on under the LaunchGood page          # J-cut: the LaunchGood page comes in on the pause
    ("n3", [(1, "V", "lg.mp4@0.64", 50, "still")]),          # V3: carries on from the b1 J-cut in real time (lands on $238,634 at about 23.4 s, as "It reached" begins)
    ("b2", [(-1.42, "V", "b_b2_0.mp4@0", 50, ""), (-2.40, "V", "b2_2.mp4@0", 50, "z1.12"), (1, "V", "b2_2.mp4@2.40", 50, "")]),
    ("b3", [(-3.46, "V", "b_b3_0.mp4@0", 50, ""), (-3.74, "V", "b3_2.mp4@0", 50, "z1.12"), (1, "V", "clap.mp4@0", 50, "")]),
    ("n5", [(.36, "P", "alnoor.jpg", 50, "title:March_2019|CHRISTCHURCH"), (.28, "P", "cc_rolleston.jpg", 50, ""), (.36, "P", "cc_wall.jpg", 50, "")]),
    ("n6", [(.62, "P", "cc_cards.jpg", 50, ""), (.38, "V", "sen1.mp4@0", 50, "")]),
    ("n7", [(-1.16, "V", "b_b0_0.mp4@0", "tall50", "z0.6"), (1, "V", "sen2.mp4@1.0", 50, "")]),          # 12-16 face gate: the callback takes the opening's new window framing (z0.6) - full frame left no slot for "He didn't have / the money."          # callback over the FIRST picture; V3 face gate: "He had NEIGHBOURS" over the Jewish seniors in the Islamic Center (no room for the big word under his chin)
    ("end", [(1, "P", "tol_mem5.jpg", 50, "")]),
]
