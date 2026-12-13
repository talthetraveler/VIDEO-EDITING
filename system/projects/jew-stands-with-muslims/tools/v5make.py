# v5make.py - writes v5.json (the V5 plan) from the word times of the A-roll. Every beat carries its "why".
# Film = IMAN_V4_RAW.mp4 (V4's one-pass A-roll, unchanged: the glitch fixes stay). Word times = Groq on that file.
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/iman/v5media"
AF = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-women-afghanistan-iran/v1/src"
PR = "C:/Users/taldo/Downloads/videos to edit/system/projects"
PAR = "PARASTOO AHMADI / YOUTUBE, DEC 2024"
WHITE = {"color": [250, 250, 248]}
segs, fx, sfx = [], [], []


def seg(id_, t, t1, kind, why, **k):
    segs.append(dict(id=id_, t=t, t1=t1, kind=kind, why=why, **k))


def box(id_, t, t1, y, lines, why):
    fx.append(dict(id=id_, kind="redbox", t=t, t1=t1, x=540, y=y, lines=[dict(text=a, at=b, size=c) for a, b, c in lines], why=why))


def flag(id_, src, t, t1, x, y, w, why):
    fx.append(dict(id=id_, kind="flag", src=f"{M}/commons/{src}", t=t, t1=t1, x=x, y=y, w=w, why=why))


def s(t, i, db=0, why=""):
    sfx.append(dict(t=t, id=i, db=db, why=why))


# ---- 0  HOOK
fx.append(dict(id="f-iniran", kind="bigtext", text="IN IRAN", size=124, t=0.04, t1=1.20, x=540, y=1150, pop=0.22,
               why="Juan's open + Tal to Juan: 'IRAN in big'"))
flag("f-flag0", "flag_iran_lion.png", 0.22, 1.20, 540, 1335, 250, "Tal to Juan: 'Iran flag with lion' - the lion-and-sun, never the Islamic Republic flag")
s(0.04, "sfx-rami-pop", -4, "IN IRAN lands"); s(0.22, "sfx-mg-mg_pop", -2, "flag pops")
seg("s01-parastoo", 1.20, 3.50, "video", "'a woman was just whipped 74 times' - Tal: 'better shot of her' -> the close-up of Parastoo singing, face lit",
    src=f"{M}/yt/p1230.mp4", ss=9.3, x=0.66, y=0.45, z=[1.0, 1.07], credit=PAR)
box("f-whip", 1.40, 3.50, 860, [("WHIPPED", 1.44, 66), ("74 TIMES", 1.76, 106)], "Tal: '74 not showing' - the number big ON the word, Juan's red box")
s(1.18, "sfx-rami-whoosh-short", -3, "cut to her"); s(1.44, "sfx-rami-impact", -4, "WHIPPED"); s(1.76, "sfx-rami-boomshort", 0, "74 TIMES")
seg("s02-aj", 3.50, 4.70, "stack", "'Her crime?' - the receipt: Al Jazeera's headline on a white page, highlighter on it (Juan's article look)",
    base=WHITE, layers=[dict(type="article", outlet="Al Jazeera  |  23 Nov 2026", head="Iran flogs singer Parastoo Ahmadi for performing without headscarf",
                              hl=["iran flogs singer parastoo ahmadi"], cx=540, cy=900, shadow=False, hlAt=0.1, hlDur=0.22, hsize=92, w=980)], z=[1.0, 1.05])
s(3.50, "sfx-rami-paper", -3, "page")
seg("s03-sing", 4.70, 6.94, "video", "'Singing without covering her hair' - her own concert, hair down, medium close",
    src=f"{M}/yt/p810.mp4", ss=6.5, x=0.56, y=0.42, z=[1.02, 1.08], credit=PAR)
# ---- Afghanistan
flag("f-flagafg", "flag_afg.png", 7.04, 8.16, 540, 1160, 210, "'In Afghanistan' - the flag on the country word (the 2013-2021 republic flag, not the Taliban's)")
s(7.04, "sfx-mg-mg_pop", -2, "flag")
seg("s05-school", 8.16, 9.44, "video", "'girls are banned from school' - Afghan schoolgirls in a schoolyard (FRANCE 24)",
    src=f"{AF}/schoolyard.mp4", ss=0.4, z=[1.0, 1.06], credit="FRANCE 24, 2022")
seg("s06-unicef", 9.44, 10.66, "stack", "'at age 12' - UNICEF's own headline (2.6 million girls denied secondary school), real page, highlighted",
    base=WHITE, layers=[dict(type="shot", src=f"{M}/web/unicef.png", crop=[60, 90, 1060, 420], w=1040, hl=["2.6 million", "secondary education"],
                              cx=540, cy=880, shadow=False, hlAt=0.15, hlDur=0.28)], z=[1.0, 1.05])
s(9.44, "sfx-rami-paper", -3, "page")
seg("s07-andnow", 10.66, 11.90, "punch", "'And now' - Tal: 'SFX on And now?' - a punch-in on him with a hit",
    ss=10.66, z=[1.24, 1.28], y=0.4)
s(10.62, "sfx-rami-whoosh-short", -2, "punch"); s(10.80, "sfx-rami-boomshort", 1, "And now")
seg("s08-names", 11.90, 13.15, "video", "'women's names are being stripped away' - women in full cover on a Kabul street (FRANCE 24)",
    src=f"{AF}/k_street.mp4", ss=0.6, z=[1.02, 1.1], credit="FRANCE 24, 2024")
seg("s09-rfe", 13.15, 14.37, "stack", "'from them' - RFE/RL's real headline: Afghan women asserting the right to their own names",
    base=WHITE, layers=[dict(type="shot", src=f"{M}/web/rfe.png", crop=[0, 150, 1080, 440], w=1060, hl=["Assert Right To Their Own Names"],
                              cx=540, cy=880, shadow=False, hlAt=0.12, hlDur=0.25)], z=[1.0, 1.05])
s(13.15, "sfx-rami-paper", -4, "page")
seg("s10-presc", 15.67, 17.73, "stack", "'even on prescriptions' - the report's two lines (hospitals told to use 'bibi'; prescriptions), Tal: 'B-roll when he is reading'",
    base=WHITE, layers=[dict(type="shot", src=f"{M}/web/rfe.png", crop=[0, 2585, 1080, 2752], w=1060, hl=["instructed hospitals and clinics"],
                              cx=540, cy=690, shadow=False, hlAt=0.12, hlDur=0.25),
                         dict(type="shot", src=f"{M}/web/rfe.png", crop=[0, 6560, 1080, 6780], w=1060, hl=["on medical prescriptions for some time"],
                              cx=540, cy=1080, shadow=False, at=0.85, hlAt=0.12, hlDur=0.25)], z=[1.0, 1.04])
s(15.67, "sfx-rami-paper", -4, "page")
# ---- the emphasis (Tal to Juan: "No one is talking about this!!!! Need to emphasize")
seg("s11-noone", 17.73, 20.63, "punch", "'no one is talking about this' - hard punch-in, the music drops out, a boom, the words in red",
    ss=17.73, z=[1.30, 1.40], y=0.38)
box("f-noone", 18.30, 20.63, 1190, [("NO ONE IS TALKING", 18.32, 76), ("ABOUT THIS.", 19.80, 76)], "the emphasis Tal asked for, in red")
s(18.32, "sfx-rami-boom", 2, "the music stops on 'no one'")
# ---- Iman
fx.append(dict(id="f-cross", kind="png", src=f"{M}/prep/cross.png", w=150, t=20.98, t1=22.30, x=850, y=560,
               why="Tal on V3: 'I'm a Christian from Iran - just put a cross, yellow, no background' - on his real footage"))
flag("f-flagir2", "flag_iran_lion.png", 21.70, 22.30, 225, 560, 190, "'from Iran' - the lion-and-sun on the word")
s(20.98, "sfx-mg-mg_pop", -3, "cross"); s(21.70, "sfx-mg-mg_pop", -3, "flag")
seg("s12-uncle", 22.27, 25.95, "image", "'my own uncle was lashed 50 times' - the AI stand-in (Tal-approved): a man from behind in a cell, labelled",
    src=f"{P}/ai/ai02-uncle-cell.jpg", z=[1.0, 1.08], credit="AI ILLUSTRATION")
box("f-lash", 23.42, 25.95, 860, [("LASHES", 23.46, 66), ("50 TIMES", 23.84, 106)], "Juan's red box, on the words")
s(23.46, "sfx-rami-impact", -4, "LASHES"); s(23.84, "sfx-rami-boomshort", 0, "50 TIMES")
seg("s13-protest", 25.95, 28.00, "video", "'for peacefully protesting' - a real street protest in Tehran, 2022", src=f"{M}/commons/protest1.webm", ss=4.0,
    z=[1.0, 1.06], credit="FARS NEWS / CC BY 4.0")
seg("s14-danger", 29.48, 30.80, "video", "'that his life was in danger' - Tal: more B-roll where he lingers - tear gas over a Tehran street",
    src=f"{M}/commons/protest2.webm", ss=0.5, x=0.45, z=[1.0, 1.06], credit="FARS NEWS / CC BY 4.0")
seg("s15-escape", 30.80, 32.80, "escape", "'so he had to escape Iran with his family' - kept from V4 (Tal: 'animation on the escape'): Iran in red, a route drawing out",
    bbox=[37.0, 65.0, 18.0, 46.0], box=[0, 260, 1080, 1090], route=[[51.4, 35.7], [48.3, 38.2], [45.0, 39.4], [41.5, 40.6]],
    flag=f"{M}/commons/flag_iran_lion.png", flagPos=[55.5, 30.5], flagAt=0.76, at=0.15, draw=1.4)
s(30.80, "sfx-rami-whoosh", -4, "the map"); s(31.56, "sfx-mg-mg_pop", -3, "flag on 'Iran'")
seg("s16-noface", 32.80, 35.40, "card", "'I can't even show his face or say his name' - the blurred AI stand-in print, labelled (kept; NAME WITHHELD stays out)",
    src=f"{P}/ai/ai05-no-face.jpg", w=620, tilt=-3, cy=1010, pixelate=[0.18, 0.2, 0.68, 0.58], z=[1.0, 1.04],
    credit="AI ILLUSTRATION - NOT A REAL PHOTO", bg="paper", torn=True, tape=True)
s(32.80, "sfx-rami-paper", -3, "print")
seg("s17-protest2", 36.66, 38.06, "video", "'after anyone who speaks out' - the 2022 Tehran protest", src=f"{M}/commons/protest2.webm", ss=22.0,
    z=[1.0, 1.06], credit="FARS NEWS / CC BY 4.0")
seg("s18-protest1", 38.06, 39.67, "video", "'against them and their families' - the same protest, a later part", src=f"{M}/commons/protest1.webm", ss=14.0,
    x=0.5, z=[1.0, 1.06], credit="FARS NEWS / CC BY 4.0")
seg("s19-protest3", 41.32, 42.72, "video", "'at protesters and women' - the September 2022 protests (FRANCE 24)", src=f"{AF}/protest.mp4", ss=0.75,
    z=[1.0, 1.06], credit="FRANCE 24, SEPT 2022")
# ---- numbers (Tal to Juan: "shorter and faster, then a big graph of the numbers")
seg("s20-faces", 42.72, 45.22, "stack", "'250 Christians in Iran' - a row of faces with no faces (drawn, anonymous: nobody misidentified)",
    base=WHITE, layers=[dict(type="faces", n=4, fw=240, fh=330, cx=540, cy=1080, shadow=True, enter="rise", in_=0.2)])
box("f-250", 43.46, 45.22, 600, [("250 CHRISTIANS", 43.50, 84), ("IN IRAN", 44.90, 84)], "Juan's red box (his read 'AND IRAN'; Iman says 'in Iran')")
s(43.50, "sfx-rami-impact", -5, "250"); s(44.90, "sfx-mg-mg_pop", -4, "IN IRAN")
seg("s21-graph", 45.22, 46.72, "graph", "'were sentenced to a collective' - the big graph Tal asked for: arrests and prison years, Article18",
    kicker="CHRISTIANS IN IRAN", title="RISING FAST", sub="Article18 annual reports, 2022-2025", years=[2022, 2023, 2024, 2025], ymax=300,
    series=[dict(name="Arrested", color=[227, 30, 36], pts=[[2022, 134], [2023, 166], [2024, 139], [2025, 254]], dy=150),
            dict(name="Years of prison", color=[30, 30, 30], pts=[[2023, 43], [2024, 263], [2025, 280]], dy=-6)],
    source="Source: Article18 / Open Doors / CSW / MEC, annual reports 2024-2026", at=0.05, draw=0.7)
s(45.22, "sfx-rami-whoosh-short", -4, "graph")
seg("s22-evin", 46.72, 49.34, "image", "'280 years of prison' - Evin prison's gate, a slow push; the number big on the word",
    src=f"{M}/commons/evin.jpg", x=0.3, y=0.55, z=[1.6, 1.78], credit="EVIN PRISON, TEHRAN / CC BY-SA 2.0")
box("f-280", 46.70, 49.34, 820, [("280 YEARS", 46.72, 112), ("OF PRISON", 48.30, 72)], "Juan's red box, the number on the word")
s(46.72, "sfx-rami-boom", 1, "280"); s(48.30, "sfx-rami-impact", -5, "OF PRISON")
seg("s23-bible", 50.57, 52.27, "video", "'giving someone a Bible' - Tal: 'a Bible' - hands turning a Bible's pages (CBN)",
    src=f"{M}/yt/cbn.mp4", ss=8.3, z=[1.0, 1.06], credit="CBN NEWS")
# ---- not just Iran
seg("s24-world", 52.27, 54.40, "worldmap", "'And it's not just Iran. In Nigeria,' - kept from V4: the countries light up, flags on the words, Iman rises in front (no circle)",
    bbox=[-20.0, 112.0, -8.0, 52.0], box=[0, 330, 1080, 560], matte=f"{M}/matte", matteOffset=0.17, scale=0.62, facey=1400,
    countries={"Iran": dict(at=0.61, pin=[53.0, 32.0], flag=f"{M}/commons/flag_iran_lion.png"),
               "Nigeria": dict(at=1.37, pin=[8.0, 9.0], flag=f"{M}/commons/flag_nigeria.png")})
s(52.27, "sfx-rami-flashpop", -3, "turn"); s(52.88, "sfx-mg-mg_pop", -3, "Iran"); s(53.64, "sfx-mg-mg_pop", -3, "Nigeria")
seg("s25-nigeria", 54.40, 56.07, "stack", "'Christians are being slaughtered for their faith' - V4's two AP cards (real headlines) over the church the gunmen emptied (Reuters)",
    base={"src": f"{M}/yt/reu.mp4", "ss": 10.1, "z": [1.0, 1.05], "dim": 0.8}, credit="REUTERS / AP",
    layers=[dict(type="shot", src=f"{M}/web/ap1.png", crop=[0, 0, 1080, 290], w=900, hl=["gunmen killed dozens"], underline=True, card=True, pad=14,
                 torn=True, tape=True, seed=4, cx=540, cy=700, tilt=-2, at=0.0, until=0.95, hlAt=0.15, hlDur=0.25),
            dict(type="shot", src=f"{M}/web/ap2.png", crop=[0, 0, 1080, 420], w=900, hl=["Gunmen abduct over 150", "worshippers"], underline=True, card=True, pad=14, torn=True, tape=True, seed=9,
                 cx=540, cy=720, tilt=2, at=0.95, hlAt=0.12, hlDur=0.22)])
s(54.40, "sfx-rami-paper", -3, "AP card"); s(55.35, "sfx-rami-paper", -3, "AP card")
seg("s26-myanmar", 56.07, 57.40, "image", "'In Myanmar' - a church destroyed by the military in Chin State (Christianity Today); the CSW burning-church still was too soft at 9:16",
    src=f"{M}/web/mm_ct.jpg", x=0.42, y=0.5, z=[1.0, 1.08], credit="CHRISTIANITY TODAY, FEB 2024")
flag("f-flagmm", "flag_myanmar.png", 56.72, 57.40, 540, 640, 230, "'Myanmar' - the flag on the word")
seg("s27-sudan", 57.40, 60.03, "video", "'and Sudan, they're being driven out of their villages' - Sudanese walking out with what they carry (VOA)",
    src=f"{M}/commons/sudan.webm", ss=30.0, z=[1.0, 1.05], credit="VOA / PUBLIC DOMAIN")
flag("f-flagsd", "flag_sudan.png", 57.40, 58.70, 540, 640, 230, "'Sudan' - the flag on the word")
s(56.72, "sfx-mg-mg_pop", -3, "Myanmar"); s(57.40, "sfx-mg-mg_pop", -3, "Sudan")
box("f-silent", 61.24, 62.20, 1240, [("SILENT.", 61.26, 132)], "Juan's 'SILENT.' - and the music stops with it")
s(61.26, "sfx-rami-boomshort", 0, "SILENT.")
# ---- the thesis
seg("s28-sing", 62.20, 63.84, "stack", "'Singing shouldn't be a crime' - back to her, and Reuters' line: her flogging was a warning (Juan's Reuters card)",
    base={"src": f"{M}/yt/p810.mp4", "ss": 10.0, "x": 0.6, "z": [1.04, 1.1], "dim": 0.72}, credit=PAR,
    layers=[dict(type="article", outlet="Reuters  |  28 Nov 2026", head="Iran's flogging of singer was warning from anxious hardliners, insiders say",
                 hl=["warning from anxious hardliners"], card=True, w=800, hsize=58, cx=540, cy=640, enter="pop", hlAt=0.25, hlDur=0.28)])
s(62.30, "sfx-rami-paper", -4, "card")
seg("s29-faith", 63.84, 65.52, "video", "'Your faith shouldn't be a crime' - Nigerians at a church vigil", src=f"{M}/commons/vigil.webm", ss=30.0,
    z=[1.0, 1.06], credit="CHURCH VIGIL, NIGERIA / CC BY-SA 4.0")
seg("s30-name", 65.52, 66.96, "video", "'Your own name' - Tal: 'Afghan women B-roll' - a woman in a burqa (AFP)", src=f"{AF}/burqa_stand.mp4", ss=0.3,
    z=[1.0, 1.06], credit="AFP, 2025")
seg("s30b-name", 66.96, 68.93, "video", "'should not be a crime' - women in burqas crossing a Kabul street (FRANCE 24)", src=f"{AF}/k_bus.mp4", ss=0.4,
    z=[1.0, 1.06], credit="FRANCE 24, 2024")
seg("s31-hate", 70.14, 71.40, "video", "'the hate spreading in our world' - hands typing (CBC)", src=f"{M}/yt/cbc.mp4", ss=2.0, z=[1.0, 1.08], credit="CBC NEWS")
seg("s32-challenge", 71.40, 73.62, "punch", "'And if you are too, I have a challenge for you' - one push in that tightens onto the challenge", ss=71.40, z=[1.04, 1.30], y=0.4)
s(72.50, "sfx-rami-whoosh-short", -6, "the challenge")
seg("s33-grateful", 73.62, 75.56, "video", "'make a video that reminds us' - Tal's own street video: strangers laughing with him", src=f"{PR}/pov-grateful/POV_GRATEFUL_RAW.mp4",
    ss=44.0, z=[1.0, 1.04])
seg("s34-jordan", 75.56, 77.54, "video", "'of our humanity' - Tal's video at the Jordan, Christians in white robes", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4",
    ss=13.4, z=[1.0, 1.04])
seg("s35-jordan2", 77.54, 79.18, "video", "'Go stand up for someone' - Tal (Jewish) with a Christian at the Jordan", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4",
    ss=19.62, z=[1.0, 1.04])
seg("s36-jordan3", 79.18, 80.54, "video", "'with a different faith than your own' - Tal's hand out to a man in the water", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4",
    ss=23.2, z=[1.0, 1.04])
seg("s37-ig", 80.54, 82.56, "stack", "'I joined the Social Accords' - Juan's ending: the real @thesocialaccords profile over him",
    base={"film": "IMAN_V4_RAW.mp4", "ss": 80.54, "dim": 0.55},
    layers=[dict(type="png", src=f"{M}/prep/ig_card.png", w=960, cx=540, cy=720, enter="pop", card=True, pad=10, radius=26)])
s(80.54, "sfx-rami-flashpop", -3, "turn")
tiles = [f"{M}/prep/tile{i}.png" for i in (0, 1, 2, 3, 4, 5, 6)] + [None, f"{M}/prep/tile8.png"]
lay = []
for i, tp in enumerate(tiles):
    cx, cy = 190 + (i % 3) * 350, 470 + (i // 3) * 470
    if tp is None:      # the 8th real post was a death notice - Tal's own Jordan video instead
        lay.append(dict(type="tile", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4", ss=14.0, crop=[0, 300, 1080, 1740], w=330,
                        cx=cx, cy=cy, at=0.07 * i, enter="fly", tilt=[-3, 2, -1, 3, -2, 1, 2, -3, 1][i], in_=0.3))
    else:
        lay.append(dict(type="tile", src=tp, w=330, cx=cx, cy=cy, at=0.07 * i, enter="fly", tilt=[-3, 2, -1, 3, -2, 1, 2, -3, 1][i]))
seg("s38-grid", 82.56, 84.72, "stack", "'a competition for this' - a grid of real Social Accords videos flying in (Juan's collage, from the live profile)",
    base={"color": [16, 16, 20]}, layers=lay)
s(82.56, "sfx-rami-whoosh", -4, "grid")
seg("s39-voices", 86.16, 87.64, "video", "'because right now there are' - a figure at a laptop in the dark (CBC)", src=f"{M}/yt/cbc.mp4", ss=5.1, z=[1.0, 1.06], credit="CBC NEWS")
seg("s40-glitch", 89.14, 90.42, "glitch", "'evil voices' - his own face breaks up (kept, short)", src="IMAN_V4_RAW.mp4", ss=89.14)
s(89.14, "sfx-rami-glitch", -3, "glitch")
seg("s41-site", 90.42, 92.87, "stack", "'Social media shapes what we believe' - Tal: use our website for the CTA and highlight it: the real site, its address marked",
    base={"color": [236, 236, 236]}, layers=[dict(type="shot", src=f"{M}/prep/browser.png", crop=[0, 0, 1080, 1300], w=1000,
                                                  hl=["thesocialaccords.org"], cx=540, cy=900, shadow=True, hlAt=0.25, hlDur=0.4)])
s(90.42, "sfx-rami-click", -3, "site")
fx.append(dict(id="f-url", kind="png", src=f"{M}/prep/url_pill.png", w=620, t=92.95, t1=94.333, x=540, y=1090,
               why="the CTA on his last line: the address, highlighted"))
s(92.95, "sfx-mg-mg_pop", -4, "url")

for L in [l for sg in segs for l in sg.get("layers", [])]:
    if "in_" in L:
        L["in"] = L.pop("in_")
nocap = [[0, 1.20], [1.40, 3.50], [3.50, 4.70], [9.44, 10.66], [13.15, 14.37], [15.67, 17.73], [18.30, 20.63], [23.42, 25.95],
         [42.72, 46.72], [46.70, 49.34], [61.24, 62.20], [90.42, 92.87]]
MU = "C:/Users/taldo/Downloads/videos to edit/system/projects"
spec = {
    "film": "IMAN_V4_RAW.mp4", "out": "IMAN_V5_BROLL_RAW.mp4", "segDir": f"{M}/segs",
    "grade": "curves=all='0/0 0.25/0.21 0.5/0.5 0.75/0.81 1/1',eq=saturation=1.2,colorbalance=rm=0.035:bm=-0.035:rh=0.02:bh=-0.02",
    "segs": segs, "fx": fx, "sfx": sorted(sfx, key=lambda c: c["t"]), "nocap": nocap,
    "flashes": [20.63, 52.27, 80.54], "leaks": [42.72, 73.62], "whips": [{"t": 10.66}],
    "musicUnder": 17,
    "music": [
        {"file": f"{MU}/ai-story-milwaukee-mosque/v2/sfx/music.wav", "from": 20.0, "at": 0.0, "to": 18.10, "fadeIn": 0.05, "fadeOut": 0.35,
         "name": "Trent Reznor & Atticus Ross - Hand Covers Bruise (The Social Network OST) - levelled bed copied from ai-story-milwaukee-mosque (A: offline)"},
        {"file": f"{MU}/ai-story-milwaukee-mosque/v2/sfx/music.wav", "from": 38.0, "at": 20.60, "to": 61.40, "fadeIn": 0.05, "fadeOut": 0.2,
         "name": "Hand Covers Bruise, second part (back on 'I'm a Christian from Iran')"},
        {"file": f"{MU}/ai-story-damascus-torah/v1/sfx/music.wav", "from": 0.0, "at": 62.25, "to": 94.333, "fadeIn": 0.6, "fadeOut": 1.4,
         "name": "Theme from Eternal Sunshine of the Spotless Mind (score) - levelled bed copied from ai-story-damascus-torah (A: offline)"}],
}
json.dump(spec, open(os.path.join(P, "v5.json"), "w", encoding="utf-8"), indent=1)
print(len(segs), "segs", len(fx), "fx", len(sfx), "sfx")
