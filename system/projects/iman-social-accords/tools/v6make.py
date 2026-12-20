# v6make.py - writes v6.json: V5 + Tal's notes of 2026-12-20 (every changed beat says which note). Base: the V5 plan from the word times of the A-roll. Every beat carries its "why".
# Film = IMAN_V4_RAW.mp4 (V4's one-pass A-roll, unchanged: the glitch fixes stay). Word times = Groq on that file.
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/iman/v5media"
AF = "C:/Users/taldo/Downloads/videos to edit/system/projects/ai-story-women-afghanistan-iran/v1/src"
PR = "C:/Users/taldo/Downloads/videos to edit/system/projects"
PAR = "PARASTOO AHMADI / YOUTUBE, DEC 2024"
N6 = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad/iman6/v6media"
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
                              hl=["performing without headscarf"], cx=540, cy=900, shadow=False, hlAt=0.1, hlDur=0.22, hsize=86, w=900)], z=[1.0, 1.05])
s(3.50, "sfx-rami-paper", -3, "page")
seg("s03-sing", 4.70, 6.94, "video", "'Singing without covering her hair' - her own concert, hair down, medium close",
    src=f"{M}/yt/p810.mp4", ss=6.5, x=0.56, y=0.42, z=[1.02, 1.08], credit=PAR)
# ---- Afghanistan
flag("f-flagafg", "flag_afg.png", 7.04, 8.16, 540, 1160, 210, "'In Afghanistan' - the flag on the country word (the 2013-2021 republic flag, not the Taliban's)")
s(7.04, "sfx-mg-mg_pop", -2, "flag")
seg("s05-school", 8.16, 9.44, "video", "'girls are banned from school' - Afghan schoolgirls in a schoolyard (FRANCE 24)",
    src=f"{AF}/schoolyard.mp4", ss=0.4, z=[1.0, 1.06], credit="FRANCE 24, 2022")
seg("s06-unicef", 9.44, 10.66, "stack", "'at age 12' - UNICEF's own headline (2.6 million girls denied secondary school), real page, highlighted",
    base=WHITE, layers=[dict(type="shot", src=f"{M}/web/unicef.png", crop=[60, 90, 1060, 420], w=960, hl=["2.6 million", "secondary education"],
                              cx=540, cy=880, shadow=False, hlAt=0.15, hlDur=0.28)], z=[1.0, 1.05])
s(9.44, "sfx-rami-paper", -3, "page")
seg("s07-andnow", 10.66, 11.90, "punch", "'And now' - Tal: 'SFX on And now?' - a punch-in on him with a hit",
    ss=10.66, z=[1.24, 1.28], y=0.4)
s(10.62, "sfx-rami-whoosh-short", -2, "punch"); s(10.80, "sfx-rami-boomshort", 1, "And now")
seg("s08-names", 11.90, 13.15, "video", "'women's names are being stripped away' - women in full cover on a Kabul street (FRANCE 24)",
    src=f"{AF}/k_street.mp4", ss=0.6, z=[1.02, 1.1], credit="FRANCE 24, 2024")
seg("s09-rfe", 13.15, 14.37, "stack", "'from them' - RFE/RL's real headline: Afghan women asserting the right to their own names",
    base=WHITE, layers=[dict(type="shot", src=f"{M}/web/rfe.png", crop=[0, 150, 1080, 440], w=980, hl=["Assert Right To Their Own Names"],
                              cx=540, cy=880, shadow=False, hlAt=0.12, hlDur=0.25)], z=[1.0, 1.05])
s(13.15, "sfx-rami-paper", -4, "page")
seg("s10-presc", 15.67, 17.73, "stack", "'even on prescriptions' - the report's two lines (hospitals told to use 'bibi'; prescriptions), Tal: 'B-roll when he is reading'",
    base=WHITE, layers=[dict(type="shot", src=f"{M}/web/rfe.png", crop=[0, 2585, 1080, 2752], w=980, hl=["instructed hospitals and clinics"],
                              cx=540, cy=690, shadow=False, hlAt=0.12, hlDur=0.25),
                         dict(type="shot", src=f"{M}/web/rfe.png", crop=[0, 6560, 1080, 6780], w=980, hl=["on medical prescriptions for some time"],
                              cx=540, cy=1080, shadow=False, at=0.85, hlAt=0.12, hlDur=0.25)], z=[1.0, 1.04])
s(15.67, "sfx-rami-paper", -4, "page")
# ---- the emphasis (Tal to Juan: "No one is talking about this!!!! Need to emphasize")
seg("s11-noone", 17.73, 20.63, "punch", "'no one is talking about this' - hard punch-in, the music drops out, a boom, the words in red",
    ss=17.73, z=[1.30, 1.40], y=0.38)
box("f-noone", 18.30, 20.63, 400, [("NO ONE IS TALKING", 18.32, 76), ("ABOUT THIS.", 19.80, 76)], "the emphasis Tal asked for, in red")
s(18.32, "sfx-rami-boom", 2, "the music stops on 'no one'")
# ---- Iman
fx.append(dict(id="f-cross", kind="png", src=f"{M}/prep/cross.png", w=150, t=20.98, t1=22.30, x=850, y=560,
               why="Tal on V3: 'I'm a Christian from Iran - just put a cross, yellow, no background' - on his real footage"))
flag("f-flagir2", "flag_iran_lion.png", 21.70, 22.30, 225, 560, 190, "'from Iran' - the lion-and-sun on the word")
s(20.98, "sfx-mg-mg_pop", -3, "cross"); s(21.70, "sfx-mg-mg_pop", -3, "flag")
seg("s12-uncle", 22.27, 25.95, "image", "'my own uncle was lashed 50 times' - the AI stand-in (Tal-approved): a man from behind in a cell, labelled",
    src=f"{P}/ai/ai02-uncle-cell.jpg", z=[1.0, 1.08], credit="AI ILLUSTRATION")
box("f-lash", 23.42, 25.32, 860, [("LASHED", 23.46, 66), ("50 TIMES", 23.84, 106)], "Juan's red box, on the words")
s(23.46, "sfx-rami-impact", -4, "LASHES"); s(23.84, "sfx-rami-boomshort", 0, "50 TIMES")
seg("s13-protest", 25.95, 28.00, "video", "'for peacefully protesting' - a real street protest in Tehran, 2022", src=f"{M}/commons/protest1.webm", ss=4.0,
    z=[1.0, 1.06], credit="FARS NEWS / CC BY 4.0")
seg("s14-danger", 29.48, 30.80, "video", "'that his life was in danger' - Tal: more B-roll where he lingers - tear gas over a Tehran street",
    src=f"{M}/commons/protest2.webm", ss=0.5, x=0.45, z=[1.0, 1.06], credit="FARS NEWS / CC BY 4.0")
seg("s15-escape", 30.80, 32.80, "escape", "'so he had to escape Iran with his family' - kept from V4 (Tal: 'animation on the escape'): Iran in red, a route drawing out",
    bbox=[37.0, 65.0, 18.0, 46.0], box=[0, 260, 1080, 1090], route=[[51.4, 35.7], [48.3, 38.2], [45.0, 39.4], [41.5, 40.6]],
    flag=f"{M}/commons/flag_iran_lion.png", flagPos=[55.5, 30.5], flagAt=0.76, at=0.15, draw=1.4)
s(30.80, "sfx-rami-whoosh", -4, "the map"); s(31.56, "sfx-mg-mg_pop", -3, "flag on 'Iran'")
seg("s16-noface", 32.80, 35.40, "card", "'I can't even show his face' - V6: 'AI illustration, take that off' -> a drawn black figure, no AI, no label",
    src=f"{N6}/noface.png", w=640, tilt=-3, cy=800, z=[1.0, 1.05], bg="paper", torn=True, tape=True)
s(32.80, "sfx-rami-paper", -3, "print")
seg("s17-arrest", 36.66, 38.06, "video", "'after anyone who speaks out' - V6 'different B-rolls': riot police round up women, Shiraz, 25 Sept 2022",
    src=f"{N6}/f24arrest.webm", ss=65.0, x=0.30, y=0.0, z=[1.45, 1.50], credit="FRANCE 24 - SHIRAZ, SEPT 2022")
seg("s18-crowd", 38.06, 39.67, "video", "'against them and their families' - V6: the night crowd 40 days after Mahsa Amini's death", src=f"{N6}/tele.mp4", ss=40.2,
    x=0.45, z=[1.0, 1.06], credit="THE TELEGRAPH, OCT 2022")
seg("s19-banner", 41.32, 42.72, "video", "'at protesters and women' - V6: women carry a banner through the street at night", src=f"{N6}/tele.mp4", ss=20.3,
    x=0.505, y=0.5, z=[1.06, 1.12], credit="THE TELEGRAPH, OCT 2022")
# ---- numbers (Tal to Juan: "shorter and faster, then a big graph of the numbers")
seg("s20-faces", 42.72, 45.22, "stack", "'250 Christians in Iran' - a row of faces with no faces (drawn, anonymous: nobody misidentified)",
    base=WHITE, layers=[dict(type="faces", n=4, fw=240, fh=330, cx=540, cy=1080, shadow=True, enter="rise", in_=0.2)])
box("f-250", 43.46, 45.22, 600, [("250 CHRISTIANS", 43.50, 84), ("IN IRAN", 44.90, 84)], "Juan's red box (his read 'AND IRAN'; Iman says 'in Iran')")
s(43.50, "sfx-rami-impact", -5, "250"); s(44.90, "sfx-mg-mg_pop", -4, "IN IRAN")
seg("s21-graph", 45.22, 46.72, "graph", "'were sentenced to a collective' - the big graph Tal asked for: arrests and prison years, Article18",
    kicker="CHRISTIANS IN IRAN", title="RISING FAST", sub="Article18 annual reports, 2022-2025", years=[2022, 2023, 2024, 2025], ymax=300,
    series=[dict(name="Arrested", color=[227, 30, 36], pts=[[2022, 134], [2023, 166], [2024, 139], [2025, 254]], dy=270),
            dict(name="Years of prison", color=[30, 30, 30], pts=[[2023, 43], [2024, 263], [2025, 280]], dy=-6)],
    source="Source: Article18 / Open Doors / CSW / MEC, annual reports 2024-2026", at=0.05, draw=0.7)
s(45.22, "sfx-rami-whoosh-short", -4, "graph")
seg("s22-black", 46.72, 47.95, "video", "'280' - V6: 'make it a black screen' - the number counts up on black", src=f"{N6}/black280.mp4", ss=0, z=[1.0, 1.04])
seg("s22b-prison", 47.95, 49.34, "video", "'years of prison' - V6: 'drone show a prison' - a drone over a prison yard, drained and dark; credited as what it is",
    src=f"{N6}/prison.webm", ss=34.0, x=0.50, y=0.5, z=[1.0, 1.08], eq="eq=saturation=0.25:contrast=1.15:brightness=-0.12", credit="STOCK AERIAL: BRUSHY MOUNTAIN PRISON, USA / CC BY 3.0")
box("f-280", 47.95, 49.34, 820, [("280 YEARS", 47.95, 112), ("OF PRISON", 48.30, 72)], "Juan's red box, the number on the word")
s(46.72, "sfx-rami-riserfast", -4, "the count"); s(47.27, "sfx-rami-boom", 2, "280"); s(48.30, "sfx-ghost-cc0-metal-clang", 0, "cell door on PRISON"); s(48.30, "sfx-rami-impact", -5, "OF PRISON")
seg("s23-bible", 50.57, 52.27, "image", "'giving someone a Bible' - V6: 'just put a picture of a Bible' - HOLY BIBLE, readable at once",
    src=f"{N6}/bt2.jpg", x=0.66, y=0.45, z=[1.0, 1.08], credit="AUCKLAND MUSEUM / CC BY 2.0")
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
box("f-silent", 61.24, 62.20, 1345, [("SILENT.", 61.26, 132)], "Juan's 'SILENT.' - and the music stops with it")
s(60.89, "sfx-ghost-cc0-whoosh-reverse", -2, "sucks the sound out"); s(61.26, "sfx-rami-boom", 4, "SILENT. - V6: add a sound effect"); s(61.72, "sfx-rami-heart", 2, "one heartbeat in the silence")
# ---- the thesis
seg("s28-sing", 62.20, 63.84, "stack", "'Singing shouldn't be a crime' - back to her, and Reuters' line: her flogging was a warning (Juan's Reuters card)",
    base={"src": f"{M}/yt/p810.mp4", "ss": 10.0, "x": 0.6, "z": [1.1, 1.16], "dim": 0.72}, credit=PAR,
    layers=[dict(type="article", outlet="Reuters  |  28 Nov 2026", head="Iran's flogging of singer was warning from anxious hardliners, insiders say",
                 hl=["warning from anxious hardliners"], card=True, w=800, hsize=58, cx=540, cy=640, enter="pop", hlAt=0.25, hlDur=0.28)])
s(62.30, "sfx-rami-paper", -4, "card")
seg("s29-faith", 63.84, 65.52, "video", "'Your faith shouldn't be a crime' - Nigerians at a church vigil", src=f"{M}/commons/vigil.webm", ss=30.0,
    z=[1.0, 1.06], credit="CHURCH VIGIL, NIGERIA / CC BY-SA 4.0")
seg("s30-name", 65.52, 66.96, "video", "'Your own name' - V6: 'move the camera to the left so you can see the girl with the hair covered' - the wide source, aimed at her",
    src=f"{N6}/burqa.mp4", ss=1.56, x=0.365, y=0.0, z=[1.32, 1.36], credit="AFP, 2025")
seg("s30b-name", 66.96, 68.93, "video", "'should not be a crime' - women in burqas crossing a Kabul street (FRANCE 24)", src=f"{AF}/k_bus.mp4", ss=0.4,
    z=[1.0, 1.06], credit="FRANCE 24, 2024")
seg("s31-scroll", 70.14, 71.40, "video", "'the hate spreading in our world' - V6: 'scrolling through social media'", src=f"{N6}/likes.mp4", ss=5.2, x=0.58, z=[1.0, 1.06], eq="eq=brightness=0.04:contrast=1.1")
seg("s32-challenge", 71.40, 73.62, "punch", "'And if you are too, I have a challenge for you' - one push in that tightens onto the challenge", ss=71.40, z=[1.04, 1.30], y=0.4)
s(70.20, "sfx-rami-click", -6, "the scroll")
s(72.50, "sfx-rami-whoosh-short", -6, "the challenge")
seg("s33-laugh", 73.62, 75.56, "video", "'make a video that reminds us' - V6: that shot is out; Tal laughing with the Muslim man from Malawi", src=f"{PR}/pov-muslim-2112/POV_MALAWI_RAW.mp4",
    ss=68.6, z=[1.0, 1.04])
seg("s34-jordan", 75.56, 77.54, "video", "'of our humanity' - Tal's video at the Jordan, Christians in white robes", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4",
    ss=13.4, z=[1.0, 1.04])
seg("s35-jordan2", 77.54, 79.18, "video", "'Go stand up for someone' - Tal (Jewish) with a Christian at the Jordan", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4",
    ss=19.62, z=[1.0, 1.04])
seg("s36-jordan3", 79.18, 80.54, "video", "'with a different faith than your own' - Tal's hand out to a man in the water", src=f"{PR}/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4",
    ss=23.2, z=[1.0, 1.04])
seg("s37-profile", 80.54, 82.56, "video", "'I joined the Social Accords' - V6: 'do a new screen share, that's 50,000' - the live page, 49.9K highlighted, then the scroll",
    src=f"{N6}/profile.mp4", ss=0, z=[1.0, 1.0])
s(80.82, "sfx-rami-click", -2, "the follower count")
s(80.54, "sfx-rami-flashpop", -3, "turn")
seg("s38-trio", 82.56, 84.72, "video", "'they're holding a competition for this' - V6 'different B-roll': three of Tal's own videos playing side by side",
    src=f"{N6}/trio.mp4", ss=0, z=[1.0, 1.0])
s(82.56, "sfx-rami-whoosh", -4, "grid")
seg("s39-voices", 86.16, 87.64, "video", "'because right now there are' - a figure at a laptop in the dark (CBC)", src=f"{M}/yt/cbc.mp4", ss=5.1, z=[1.0, 1.06], eq="eq=gamma=1.7:contrast=1.05", credit="CBC NEWS")
seg("s40-glitch", 89.14, 90.42, "glitch", "'evil voices' - his own face breaks up (kept, short)", src="IMAN_V4_RAW.mp4", ss=89.14)
s(89.14, "sfx-rami-glitch", -3, "glitch")
seg("s41-site", 90.42, 92.87, "stack", "'Social media shapes what we believe' - V6: highlight that line - the live site's own headline, marked as he says it",
    base={"color": [0, 0, 0]}, layers=[dict(type="shot", src=f"{N6}/sa.png", crop=[0, 0, 1080, 1920], w=1080, hl=["Social media", "shapes what we", "believe"], hlStyle="box",
                                             cx=540, cy=1200, shadow=False, hlAt=0.62, hlDur=0.5, at=-0.5)], z=[1.0, 1.05])
s(90.42, "sfx-rami-click", -3, "site")
fx.append(dict(id="f-url", kind="png", src=f"{M}/prep/url_pill.png", w=620, t=92.95, t1=94.333, x=540, y=1090,
               why="the CTA on his last line: the address, highlighted"))
s(92.95, "sfx-mg-mg_pop", -4, "url")

for L in [l for sg in segs for l in sg.get("layers", [])]:
    if "in_" in L:
        L["in"] = L.pop("in_")
# ---- V6: no stray frames. A shot that began 1-4 frames after his own jump cut (or ended just before one) showed a blink of
# him between two pictures: nine of them in V5. Every edge now sits on a frame, on his cut if one is that near.
_c, CUT = 0, []
for _b in json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))["beats"]:
    _c += round((_b[2] - _b[1]) * 30); CUT.append(_c)
segs.sort(key=lambda x: x["t"])
SLIVER = {205: 207, 532: 533}      # his own take has a jump cut 1-2 frames after these cuts: the B-roll stays until it has passed
for _s in segs:
    for _k in ("t", "t1"):
        _f = round(_s[_k] * 30); _n = min(CUT, key=lambda q: abs(q - _f)); _f = _n if abs(_n - _f) <= 4 else _f; _f = SLIVER.get(_f, _f)
        if _k == "t" and _s["kind"] in ("punch", "glitch"): _s["ss"] = round(_f / 30, 4)
        _s[_k] = round(_f / 30, 4)
for _a, _b in zip(segs, segs[1:]):
    if 0 < _b["t"] - _a["t1"] < 0.2 or _a["t1"] > _b["t"]: _a["t1"] = _b["t"]
nocap = [[0, 1.20], [1.40, 3.50], [3.50, 4.70], [9.44, 10.66], [13.15, 14.37], [15.67, 17.73], [18.30, 20.63], [23.42, 25.32],
         [43.44, 49.34], [61.24, 62.20], [90.42, 92.87]]
MU = "C:/Users/taldo/Downloads/videos to edit/system/projects"
spec = {
    "film": "IMAN_V4_RAW.mp4", "out": "IMAN_V6_BROLL_RAW.mp4", "segDir": f"{N6}/segs",
    "grade": "curves=all='0/0 0.25/0.21 0.5/0.5 0.75/0.81 1/1',eq=saturation=1.2,colorbalance=rm=0.035:bm=-0.035:rh=0.02:bh=-0.02",
    "segs": segs, "fx": fx, "sfx": sorted(sfx, key=lambda c: c["t"]), "nocap": nocap,
    "flashes": [20.63, 52.27, 80.54], "leaks": [42.72, 73.62], "whips": [{"t": 10.66}],
    "musicUnder": 17,
    "scrims": [[50.57, 52.18], [70.13, 71.40], [79.18, 80.54], [80.54, 82.56], [82.56, 84.72]],      # captions over busy pictures
    "music": [
        {"file": f"{MU}/ai-story-milwaukee-mosque/v2/sfx/music.wav", "from": 20.0, "at": 0.0, "to": 18.10, "fadeIn": 0.05, "fadeOut": 0.35,
         "name": "Trent Reznor & Atticus Ross - Hand Covers Bruise (The Social Network OST) - levelled bed copied from ai-story-milwaukee-mosque (A: offline)"},
        {"file": f"{MU}/ai-story-milwaukee-mosque/v2/sfx/music.wav", "from": 38.0, "at": 20.60, "to": 61.30, "fadeIn": 0.05, "fadeOut": 0.12,
         "name": "Hand Covers Bruise, second part (back on 'I'm a Christian from Iran')"},
        {"file": f"{MU}/ai-story-damascus-torah/v1/sfx/music.wav", "from": 0.0, "at": 62.25, "to": 94.333, "fadeIn": 0.6, "fadeOut": 1.4,
         "name": "Theme from Eternal Sunshine of the Spotless Mind (score) - levelled bed copied from ai-story-damascus-torah (A: offline)"}],
}
json.dump(spec, open(os.path.join(P, "v6.json"), "w", encoding="utf-8"), indent=1)
print(len(segs), "segs", len(fx), "fx", len(sfx), "sfx")
