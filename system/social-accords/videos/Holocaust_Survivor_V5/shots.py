# Holocaust_Survivor_V5: the recipe of the cut. CUT = (clip, in, out) in seconds; SAY = the captions; see RECIPE.md
F = "A:/CLAUDE WORK/The_Social_Accords/Holocaust_Survivor_V1/Footage/"
OFF = {"0364a": 9.0, "0364b": 102.0, "0364c": 202.0, "0364d": 300.968, "0364f": 79.0, "0397a": 36.0, "0397b": 285.0, "0361": 0.0, "0365": 0.0, "0366": 0.0, "0388": 0.0, "0391": 0.0, "0407": 0.0, "0409": 0.0, "0410b": 39.0, "0413": 0.0, "0414": 0.0}
src = lambda k: (F + k + ".mov", OFF.get(k, -0.043))
def s(i, k, a, z, m, note, **o):
    """pic=(clip, second): another picture over the same running sound"""
    d = round(z - a, 3); mv = [list(q) for q in m] if len(m[0]) == 4 else [[0, *m[0]], [d, *m[-1]]]; p = o.pop("pic", None) or (k, a); return (i, p[0], p[1], d, None if o.pop("mute", 0) else k, a, mv, o, note)
X = [
 # the hook: what they did to him, always on his face
 s("N1", "0364f", 82.04, 84.97, [(1.45, .56, .345), (1.58, .57, .335)], "The only Jew"),
 s("N2", "0364f", 84.97, 88.05, [(1.95, .575, .295), (2.08, .575, .285)], "Among 1,500 children", join="N1"),
 s("N3", "0364f", 89.15, 92.30, [(1.50, .56, .34), (1.72, .57, .32)], "Beaten and cursed"),
 s("N4", "0364f", 92.30, 93.72, [(2.25, .58, .275), (2.34, .58, .27)], "Because I'm Jewish", join="N3"),
 s("H1", "0364a", 11.50, 13.80, [(1.35, .55, .35), (1.55, .565, .32)], "When I was five or six"),
 s("H2", "0364a", 13.80, 15.60, [(2.15, .585, .28), (2.35, .585, .275)], "Kidnapped from my family"),
 s("H3", "0364a", 16.15, 19.38, [(1.40, .56, .35), (1.46, .56, .35)], "Tunisia to Algeria", fx="flags"),
 s("H4", "0364a", 20.20, 22.60, [(1.95, .575, .29), (2.10, .575, .285)], "A Christian monastery"),
 s("B2", "0364b", 121.95, 125.10, [(1.80, .57, .32), (1.95, .57, .31)], "My wife passed away"),
 s("B2b", "0364b", 125.80, 128.65, [(2.30, .575, .275), (2.42, .575, .275)], "Now I'm alone"),
 s("B3", "0364c", 204.65, 206.45, [(1.55, .57, .345), (1.62, .57, .34)], "I live alone"),
 s("B4", "0364c", 206.45, 210.65, [(2.00, .575, .295), (2.20, .575, .28)], "No one comes", join="B3"),
 s("C1", "0364d", 303.45, 306.85, [(1.30, .58, .37), (1.36, .58, .37)], "Anything to eat?"),
 s("C1b", "0364d", 307.90, 311.77, [(1.75, .57, .33), (1.85, .57, .325)], "Hamburger. Coke."),
 s("C2", "0364d", 318.62, 322.10, [(1.28, .57, .38), (1.36, .57, .37)], "Someone asked me"),
 s("C2b", "0364d", 322.10, 324.22, [(1.70, .57, .335), (1.76, .57, .33)], "I told him a hamburger", join="C2"),
 s("C2c", "0364d", 324.22, 325.60, [(2.25, .575, .285), (2.32, .575, .28)], "He never came back", join="C2"),
 s("G1", "0368", 9.72, 12.82, [(2.00, .48, .388), (2.08, .48, .392)], "So then this happened"),
 s("G2", "0368", 27.95, 31.30, [(2.02, .50, .390), (2.12, .50, .395)], "Hamburger and flowers"),
 s("G4", "0368", 41.95, 45.74, [(2.00, .46, .388), (2.12, .44, .396)], "Thank you all"),
 s("E1", "0379", .05, 2.75, [(1.85, .40, .325), (2.05, .39, .31)], "He takes a bite", mute=1),
 s("U1", "0389", .50, 2.90, [(1.10, .5, .5), (1.18, .5, .5)], "And then he did this", mute=1),
 s("U2", "0390", 1.00, 3.20, [(1.45, .52, .5), (1.55, .52, .5)], "Wait for it", mute=1),
 s("O1", "0391", 4.20, 7.15, [(1.55, .34, .505), (1.70, .32, .535)], "He offers them"),
 s("O2", "0391", 7.15, 10.25, [(2.10, .25, .55), (2.30, .25, .55)], "She waves no", join="O1"),
 s("F0", "0395", 2.95, 5.30, [(1.25, .42, .42), (1.32, .43, .42)], "Do you want flowers for free?"),
 s("F1", "0395", 8.35, 10.95, [(1.10, .5, .45), (1.22, .52, .44)], "Oh, really?", gain=1.8),
 s("F1b", "0395", 11.45, 13.38, [(1.75, .66, .43), (1.85, .66, .43)], "Thank you so much", gain=2.5),
 # her father: how the Holocaust comes up
 s("FA", "0395", 25.80, 29.05, [(1.26, .46, .415), (1.33, .47, .41)], "My father passed away", gain=1.4),
 s("FB", "0395", 29.32, 31.45, [(1.95, .60, .37), (2.02, .60, .368)], "Here for his shiva", gain=1.4),
 s("FC", "0395", 34.35, 37.95, [(1.22, .45, .42), (1.30, .45, .415)], "Was he a survivor? No.", gain=1.4),
 s("F2", "0395", 39.45, 42.45, [(1.62, .44, .40), (1.70, .44, .395)], "Did you go through the Holocaust? Yes."),
 s("F2b", "0395", 42.62, 45.10, [(1.30, .50, .41), (1.36, .50, .41)], "He's a Holocaust survivor"),
 s("F3", "0395", 46.90, 52.95, [(1.10, .45, .43), (1.22, .44, .41)], "What's your name?"),
 s("F3b", "0395", 53.95, 57.35, [(1.45, .42, .39), (1.60, .41, .38)], "My granddaughter's name is Emily"),
 s("T1b", "0397a", 59.40, 63.75, [(1.60, .45, .345), (1.85, .45, .328)], "Losing my mom, my dad", gain=1.7),
 s("T2", "0397a", 42.25, 49.05, [(1.55, .45, .34), (1.70, .45, .33)], "Something told him to stop me"),
 s("T3", "0397a", 50.90, 55.10, [(1.90, .46, .325), (2.00, .46, .325)], "Maybe it was my dad"),
 s("P1", "0400", .68, 5.39, [(1.10, .5, .45), (1.18, .5, .45)], "Pass it on"),
 s("Q1", "0407", .66, 6.22, [(1.05, .5, .46), (1.10, .5, .45)], "No one wants to take them"),
 # the stranger who says yes, and why it mattered
 s("S1", "0410", 1.93, 7.60, [(1.60, .48, .43), (1.80, .50, .43)], "Why? Yes!"),
 s("R1", "0410b", 39.98, 43.42, [(1.70, .33, .42), (1.42, .43, .40)], "They found a survivor"),
 s("R2", "0410b", 43.42, 47.25, [(1.30, .47, .39), (1.38, .47, .39)], "Choose somebody", join="R1"),
 s("R3", "0410b", 47.80, 51.25, [(1.55, .44, .36), (1.48, .37, .36)], "He asked me"),
 s("R4", "0410b", 58.42, 63.15, [(1.75, .55, .50), (1.95, .55, .50)], "Seven people said no"),
 s("D1", "0413", 0.02, 2.55, [(1.55, .46, .46), (1.62, .47, .46)], "My dad passed away"),
 s("D2", "0414", 5.55, 9.45, [[0, 1.62, .33, .43], [1.6, 1.62, .32, .43], [2.6, 1.62, .31, .43], [3.9, 1.66, .38, .43]], "My uncle"),
 s("D3", "0414", 11.40, 14.95, [(1.55, .50, .46), (1.75, .50, .455)], "Yesterday"),
 s("D4", "0414", 21.10, 25.70, [(1.45, .54, .47), (1.62, .55, .465)], "Celebrate life"),
 s("S2", "0415", 7.95, 14.45, [(1.45, .47, .45), (1.80, .46, .42)], "The hug: some angels"),
 s("Z1", "0397b", 287.75, 291.74, [(2.34, .42, .275), (2.42, .42, .272)], "The world needs more kindness"),
]
R = lambda *r: [list(q) for q in r]
CAPS = {
 "H1": R((11.60, 13.78, "When I was five or six,")), "H2": R((13.90, 15.60, "I was kidnapped"), ),
 "H3": R((16.42, 17.70, "I was taken"), (17.70, 19.33, "from Tunisia to Algeria,")), "H4": R((20.30, 22.40, "to a Christian monastery.")),
 "N1": R((82.14, 84.90, "I was the only Jew")), "N2": R((85.10, 87.95, "among some 1,500 children,")),
 "N3": R((89.30, 92.20, "and I got beaten and cursed")), "N4": R((92.40, 93.66, "because I’m Jewish.")),
 "W1": [],
 "B1": R((117.30, 119.35, "And what’s the saddest"), (119.35, 121.42, "thing in your life?")),
 "B2": R((122.33, 123.70, "My wife passed away"), (123.70, 125.00, "a year ago.")), "B2b": R((125.95, 128.45, "And now I’m alone.")),
 "B3": R((204.75, 206.35, "I live alone,")), "B4": R((206.58, 208.40, "and there’s no one"), (208.40, 210.50, "to come and see how I am.")),
 "C1": R((303.60, 305.05, "Is there anything you feel"), (305.05, 306.70, "like eating or drinking?")),
 "C1b": R((308.00, 309.10, "A hamburger."), (309.60, 310.75, "And what to drink?"), (311.12, 311.77, "Coke.")),
 "C2": R((318.75, 320.30, "Someone asked me,"), (320.30, 322.05, "“Want something to eat?”")), "C2b": R((322.20, 324.15, "I told him, a hamburger.")), "C2c": R((324.40, 325.58, "He never came back.")),
 "G1": R((11.70, 12.80, "Thank you so much.")),
 "G2": R((28.05, 29.25, "You wanted a hamburger."), (29.60, 31.15, "And these are flowers.")),
 "G4": R((42.05, 43.50, "Oh, wonderful!"), (44.60, 45.72, "Thank you all so much.")),
 "E1": [], "U1": [], "U2": [],
 "O1": R((4.40, 6.40, "Excuse me… excuse me…"), (6.45, 7.13, "Please.")), "O2": [], "O3": [],
 "F0": R((3.10, 5.00, "Do you want free flowers?")), "F1": R((8.72, 9.50, "Oh, really?")), "F1b": R((11.75, 13.20, "Thank you so much.")),
 "F2": R((39.55, 41.40, "Did you go through"), (41.40, 42.40, "Yes.")), "F2b": R((43.10, 44.95, "He’s a Holocaust survivor.")),
 "F3": R((47.05, 48.75, "What’s your name?"), (49.10, 49.80, "Emily."), (50.50, 51.90, "My name is Emily."), (52.20, 52.85, "Emily!")),
 "F3b": R((54.10, 55.00, "My granddaughter’s"), (55.00, 56.05, "name is Emily."), (56.10, 57.20, "Oh my God!")),
 "T1": R((55.88, 57.05, "What’s the hardest thing"), (57.05, 57.78, "you’ve been through,"), (57.80, 58.95, "and how did you get over it?")),
 "T1b": R((59.55, 60.45, "Losing my mom"), (60.45, 61.55, "a year and a half ago,"), (61.60, 63.60, "then losing my dad last week.")),
 "T2": R((42.35, 44.10, "I felt like something"), (44.10, 46.80, "told him to stop me"), (46.85, 47.80, "because he knew"), (47.80, 48.90, "that I needed it.")),
 "T3": R((51.00, 53.00, "Maybe it was my dad"), (53.00, 55.00, "intervening, and my mom.")),
 "P1": R((.78, 2.00, "I’m gonna give you"), (2.00, 3.30, "another flower,"), (3.35, 4.50, "and you’re gonna give it"), (4.50, 5.38, "to make someone happy.")),
 "Q1": R((.72, 2.00, "Do you just want flowers?"), (2.02, 3.40, "Please take them."), (3.60, 6.15, "No one wants to take them.")),
 "Q2": R((1.06, 2.30, "For free!"), (2.75, 4.46, "No one wants flowers.")),
 "S1": R((.05, 1.95, "Flowers for free!"), (2.50, 3.70, "Yes!"), (4.80, 5.70, "You don’t know how many"), (5.70, 7.50, "people said no.")),
 "S2": R((8.25, 9.75, "Some angels,"), (9.78, 12.40, "they send you to me."), (12.70, 14.30, "Thank you for the flowers.")),
 "Z1": R((287.85, 290.15, "The world needs"), (290.22, 291.65, "Yeah. Yeah.")),
}
CAPS["H2"] = R((13.90, 14.75, "I was kidnapped"), (14.75, 15.58, "from my family."))
CAPS["F2"] = R((39.55, 40.30, "Did you go through"), (40.30, 41.40, "the Holocaust?"), (41.42, 42.40, "Yes."))
CAPS["Z1"] = R((287.85, 290.15, "The world needs more kindness."), (290.22, 291.65, "Yeah. Yeah."))
for k in ("W1", "B1", "O3", "Q2", "T1"): CAPS.pop(k)
CAPS.update({
 "FA": R((26.00, 27.60, "My father passed away"), (27.60, 28.95, "a few days ago.")), "FB": R((29.40, 31.35, "I’m here for his shiva.")),
 "FC": R((34.45, 36.15, "Was he a survivor?"), (36.75, 37.90, "No, no.")),
 "T1b": R((59.50, 60.50, "Losing my mom"), (60.50, 61.55, "a year and a half ago,"), (61.60, 63.60, "then losing my dad last week.")),
 "S1": R((1.95, 2.52, "Why?"), (2.52, 3.80, "Yes!"), (4.65, 5.70, "You don’t know how many"), (5.70, 7.50, "people said no.")),
 "R1": R((40.05, 43.40, "They found a survivor.")), "R2": R((43.45, 44.62, "They gave him flowers,"), (44.62, 45.75, "and they told him,"), (45.75, 47.20, "“Choose someone to give to.”")),
 "R3": R((47.85, 49.75, "He asked if I wanted them,"), (49.90, 51.20, "and I was like, “Oh my gosh, yes.”")), "R4": R((58.55, 59.75, "I’m telling you,"), (59.75, 61.70, "like seven people rejected me."), (62.10, 63.10, "You’re the only one.")),
 "D1": R((.02, .95, "I’m here because"), (.95, 2.40, "my dad passed away.")), "D2": R((5.70, 7.05, "Who passed away?"), (7.08, 7.85, "My uncle."), (7.95, 9.40, "Oh, I’m so sorry.")),
 "D3": R((11.60, 13.25, "When did he pass away?"), (13.32, 14.05, "Yesterday."), (14.10, 14.90, "I’m so sorry.")),
 "D4": R((21.15, 24.45, "We should continue to be happy."), (24.50, 25.65, "Celebrate life.")),
})
CAPS["R1"] = R((40.05, 41.95, "They found a Holocaust"), (41.95, 43.40, "survivor."))
CAPS["FC"] = R((34.45, 36.15, "Was he a Holocaust survivor?"), (36.75, 37.90, "No, no."))
CAPS["R3"] = R((47.85, 49.85, "He asked if I wanted flowers,"), (49.90, 51.20, "and I said, “Oh my gosh, yes.”"))
NOTE = {"G1": [(0, 1.85, "So then this happened…")], "U1": [(0, 2.38, "And then he did this…")], "U2": [(0, 2.18, "Wait for it…")], "O2": [(1.75, 3.08, "No.")]}
CAPY = {k: .62 for k in CAPS}      # one spot for the whole film
SNAP, HIDE = {}, {}
SFX = [("H3", .55, "pop", .16), ("H3", 1.22, "arrow", .10), ("H3", 2.05, "pop", .16)]
