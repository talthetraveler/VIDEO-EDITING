# v2make.py - writes v2.json (JSWM V2). Every segment, title, sticker, clipping and SFX carries its "why".
# Film = JSWM_V2_RAW.mp4 (V1's cut, re-framed: zoomed beats at y 0.55 so his chin stays above y ~1300). Same word times as V1.
# Beat joins (film s): 6.967 16.9 23.067 37.233 44.633 48.633 55.533 63.733 69.5 ; film 71.2 s (no SA logo, no outro: Tal).
# Text layout from _review/faces_facefilm.json (CenterFace on every 0.2 s): captions at y 1402 (0.73), red boxes on his face
# shots at y >= 1460, the hook title above his hair (y <= 310), the two symbols beside his head (x 150 / 930), never on it.
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad"
M = SC + "/iman/v5media"
J = SC + "/jswm"
V = J + "/media/v2"
PR = "C:/Users/taldo/Downloads/videos to edit/system/projects"
REF = "C:/Users/taldo/Downloads/videos to edit/assets/references"
MW = PR + "/ai-story-milwaukee-mosque/v2/src"
MM = PR + "/muslim-message/MUSLIM_MESSAGE_V2_RAW.mp4"
JP = REF + "/Df0i--RRLjG/Df0i--RRLjG.mp4"
SRC2 = P + "/src_v2"
FOX6 = "MILWAUKEE \u00b7 FOX6 NEWS"
TAL = "@TALTHETRAVELER"
segs, fx, sfx = [], [], []


def seg(id_, t, t1, kind, why, **k):
    segs.append(dict(id=id_, t=t, t1=t1, kind=kind, why=why, **k))


def box(id_, t, t1, y, lines, why, tilt=0.0):
    fx.append(dict(id=id_, kind="redbox2", t=t, t1=t1, x=540, y=y, tilt=tilt, lines=[dict(text=a, at=b, size=c) for a, b, c in lines], why=why))


def pill(id_, t, t1, text):
    fx.append(dict(id=id_, kind="pill", t=t, t1=t1, left=40, y=150, text=text, why="credit: one position / size / style for every credit"))


def sticker(id_, src, t, t1, x, y, w, why, glow=None, border=False):
    fx.append(dict(id=id_, kind="sticker", src=src, t=t, t1=t1, x=x, y=y, w=w, glow=glow, border=border, why=why))


def clip(id_, src, t, t1, y, hl, hlAt, hlDur, why, w=880, tilt=-1.5):
    fx.append(dict(id=id_, kind="clip", src=src, t=t, t1=t1, x=540, y=y, w=w, hl=hl, hlAt=hlAt, hlDur=hlDur, tilt=tilt, why=why))


def s(t, i, db=0, why="", file=None):
    sfx.append(dict(t=t, id=i, db=db, why=why, **({"file": file} if file else {})))


SUB = V + "/sub_drop.wav"
WH = "sfx-rami-whoosh-short"
# ================================================================ HOOK (his face)
box("f-hook", 0.04, 2.84, 205, [("A JEW'S MESSAGE", 0.06, 78), ("TO MUSLIMS", 0.30, 96)],
    "hook title at the TOP for the first ~3 s, his own framing ('from a Jew ... to my Muslim brothers'); above his hair (crown ~y 330)", tilt=-1.5)
s(0.06, "sfx-rami-click", -2, "title box lands"); s(0.30, "sfx-mg-mg_pop", -2, "second line")
seg("p08-muslim", 2.84, 4.55, "snap", "'to my MUSLIM brothers and sisters' - Erez flow: a 4-frame snap zoom on 'Muslim', then a drift",
    ss=2.84, keys=[[0.0, 1.16, 0.133]], y=0.55, drift=0.02)
s(2.82, "sfx-rami-whoosh-short", -8, "snap zoom")
sticker("f-crescent", V + "/crescent.png", 2.84, 3.54, 150, 1250, 170, "Tal: 'to Muslims ... add Muslim' - his green star-and-crescent, beside his head on the word, held until the caption changes",
        glow=[255, 255, 255])
s(2.86, "sfx-mg-mg_pop", -3, "crescent pops")
seg("p01-jew", 4.55, 6.967, "snap", "'from a JEW to remind you that I stand with you' - snap zoom on 'Jew', a hit on 'I stand with you'",
    ss=4.55, keys=[[0.10, 1.22, 0.133]], y=0.55, drift=0.03, shake=[1.15])
s(4.63, "sfx-rami-whoosh-short", -8, "snap zoom on Jew")
sticker("f-star", V + "/star_david.png", 4.68, 6.967, 930, 1250, 150, "Tal: 'from a Jew, add Jewish star' - his blue Star of David, mirrored to the crescent, beside his head",
        glow=[255, 255, 255])
s(4.70, "sfx-mg-mg_pop", -3, "star pops")
box("f-jew", 4.66, 6.967, 1505, [("FROM A JEW", 4.68, 74), ("I STAND WITH YOU", 5.70, 84)], "the hook line lands hard; below his chin (chin <= y 1300 here)", tilt=1.0)
s(4.68, "sfx-rami-click", -2, "box"); s(5.70, "sfx-rami-impact", -4, "I STAND WITH YOU (hit + shake)")
# ================================================================ MILWAUKEE
seg("s01-mosque", 6.967, 8.70, "photocard", "'Recently, a mosque was attacked' - FOX6's daylight drone frame of the MILWAUKEE ISLAMIC DAWAH CENTER, the whole sign readable, police in the lot (Tal's AP photo could not be found - see NOTES)",
    src=V + "/mosque.png", w=1000, cy=1060, tilt=-1.5, push=0.06, dim=0.4)
pill("c01", 6.967, 8.70, FOX6)
clip("k-npr", V + "/clip_npr.png", 7.00, 8.70, 420, ["mosque was targeted"], 0.62, 0.3,
     "proof: NPR's real headline, gold highlighter on 'mosque was targeted' as he says 'mosque ... attacked'")
s(6.95, WH, -5, "whoosh into Milwaukee"); s(7.02, "sfx-rami-paper", -5, "clipping slides in"); s(7.62, "sfx-rami-click", -8, "highlighter")
seg("s02-gunman", 8.70, 12.40, "photocard", "'by a 19-year-old wearing a swastika' - Tal overrides 'never the attacker's face': the Telegraph selfie, headline cropped off, masthead removed, NO name; white flash, pop, push; on 'swastika' the camera moves onto the patch and a red circle draws round it",
    src=V + "/gunman.png", w=860, cy=820, tilt=2.0, push=0.05, dim=0.32,
    zoomTo={"at": 2.45, "dur": 0.35, "z": 1.75, "xy": [514, 560], "target": [540, 860]}, circle={"at": 2.58, "dur": 0.3, "xy": [514, 560], "r": 70},
    shake=[0.0], bloom=[0.3, 0.2, 0.12, 0.06, 0.02])
pill("c02", 8.70, 12.40, "THE TELEGRAPH")
box("f-19", 9.20, 12.40, 1590, [("19-YEAR-OLD", 9.22, 104), ("WEARING A SWASTIKA", 10.60, 70)], "the facts big ON the words; below the card's face", tilt=-1.0)
sticker("f-swas", V + "/swastika.png", 11.45, 12.40, 850, 860, 210, "Tal: 'he was wearing a swastika, put a pic' - the emblem as a small sticker beside the circled patch, ~1 s, never full screen", border=True)
s(8.70, "x", 0, "sub-drop under the gunman reveal", file=SUB); s(8.70, "sfx-mg-mg_snap", -2, "snap on the pop (+ white flash, shake)")
s(9.22, "sfx-rami-click", -2, "19-YEAR-OLD"); s(10.60, "sfx-rami-click", -3, "WEARING A SWASTIKA")
s(11.15, WH, -7, "camera moves onto the patch"); s(11.28, "sfx-mg-mg_pop", -4, "circle draws"); s(11.45, "sfx-mg-mg_pop", -3, "emblem sticker")
seg("s03-david", 12.40, 14.45, "photocard", "'and a 21-year-old was murdered' - Tal's wider family photo of David Alston by the MILWAUKEE ISLAMIC sign (ties him to the center), white print, shutter, push",
    src=V + "/david.png", w=940, cy=900, tilt=-2.0, push=0.06, dim=0.35, shake=[1.54])
pill("c03", 12.40, 14.45, "DAVID ALSTON \u00b7 FAMILY PHOTO")
box("f-21", 12.42, 14.45, 1590, [("21-YEAR-OLD", 12.44, 96), ("MURDERED", 13.94, 124)], "the number and the KEY word bigger; below his chin on the print", tilt=1.5)
s(12.40, "sfx-rami-flashpop", -3, "camera shutter on the family photo"); s(12.44, "sfx-rami-click", -2, "21-YEAR-OLD")
s(13.94, "x", 0, "sub-drop under MURDERED", file=SUB); s(13.94, "sfx-rami-impact", -5, "MURDERED (hit + shake)")
seg("s04-hug", 14.45, 16.90, "video", "'while trying to protect his own community' - women of the community embracing at the tape (FOX6), grain",
    src=MW + "/fx_hug.mp4", ss=2.6, x=0.5, y=0.42, z=[1.12, 1.18], grain=True)
pill("c04", 14.45, 16.90, FOX6)
s(14.43, WH, -7, "whoosh")
seg("s05-cars", 16.90, 18.48, "video", "'I don't understand that this is' - police cars on Teutonia Ave outside the center (FOX6)",
    src=MW + "/f7_cars.mp4", ss=2.0, x=0.5, y=0.5, z=[1.10, 1.16], grain=True)
seg("s06-line", 18.48, 20.10, "video", "'the world we're currently living in' - officers at the police line (FOX6)",
    src=MW + "/f7_line.mp4", ss=1.0, x=0.55, y=0.5, z=[1.08, 1.14], grain=True)
pill("c05", 16.90, 20.10, FOX6)
s(16.88, WH, -7, "whoosh")
seg("s07-pray", 20.10, 23.067, "video", "'where people are being attacked because of their religion' - men at prayer in a Wisconsin mosque (NBC 26, Oshkosh, labelled)",
    src=MW + "/nb_pray.mp4", ss=0.5, x=0.5, y=0.5, z=[1.0, 1.08], grain=True)
pill("c06", 20.10, 23.067, "OSHKOSH, WIS. \u00b7 NBC 26")
# ================================================================ the thesis, his face
seg("p02-dehum", 24.40, 27.26, "snap", "'disagreement has become DEHUMANIZATION' - slow push, then a snap on the key word",
    ss=24.40, keys=[[0.0, 1.06, 0.4], [1.52, 1.20, 0.133]], y=0.55, drift=0.02, shake=[1.54])
box("f-dehum", 24.30, 27.26, 1530, [("DISAGREEMENT", 24.36, 82), ("HAS BECOME", 25.52, 52), ("DEHUMANIZATION", 25.94, 88)],
    "his sentence word by word, key word biggest; measured to fit under his chin", tilt=-1.0)
s(24.36, "sfx-rami-click", -2, "DISAGREEMENT"); s(25.52, "sfx-mg-mg_pop", -5, "HAS BECOME"); s(25.92, "sfx-rami-whoosh-short", -8, "snap zoom")
s(25.94, "sfx-rami-impact", -5, "DEHUMANIZATION (hit + shake)")
# ================================================================ America / Nigeria / the world
seg("s08-usa", 27.26, 29.10, "pins2", "'and it's not only happening in America' - the camera flies from the Americas into the US, which glows red; a pin drops on MILWAUKEE, the flag pops",
    bbox0=[-150.0, -40.0, 5.0, 62.0], bbox1=[-127.0, -64.0, 22.0, 54.6], box=[0, 560, 1080, 560], lit="United States of America", litAt=0.15,
    pins=[dict(ll=[-87.91, 43.04], at=0.55, label="MILWAUKEE", off=[0, -62])], flags={"us": dict(src=J + "/media/prep/flag_usa.png", w=230, xy=[540, 440], at=0.25)},
    move=1.2)
s(27.24, "sfx-rami-whoosh", -5, "into the map"); s(27.51, "sfx-mg-mg_pop", -4, "flag"); s(27.81, "sfx-mg-mg_pop", -4, "pin drops")
seg("s09-nigeria", 29.10, 32.34, "stack", "'In Nigeria, Christians are being murdered' - two AP headlines as torn clippings that slide in over the church gunmen emptied (Reuters), gold highlighter on the spoken idea",
    base={"src": M + "/yt/reu.mp4", "ss": 10.06, "z": [1.0, 1.06], "dim": 0.75},
    layers=[dict(type="shot", src=M + "/web/ap1.png", crop=[0, 0, 1080, 290], w=900, hl=["gunmen killed dozens"], card=True, pad=16, torn=True,
                 seed=4, cx=540, cy=760, tilt=-2, at=0.55, until=1.85, hlAt=0.25, hlDur=0.3, enter="rise"),
            dict(type="shot", src=M + "/web/ap2.png", crop=[0, 0, 1080, 420], w=900, hl=["Gunmen abduct over 150", "worshippers"], card=True, pad=16,
                 torn=True, seed=9, cx=540, cy=780, tilt=2, at=1.85, hlAt=0.2, hlDur=0.3, enter="rise")])
pill("c07", 29.10, 32.34, "REUTERS / AP")
sticker("f-ng", M + "/commons/flag_nigeria.png", 29.68, 30.65, 540, 470, 250, "'Nigeria' - the flag sticker on the word", border=True)
s(29.08, WH, -6, "whoosh"); s(29.68, "sfx-mg-mg_pop", -3, "flag"); s(29.65, "sfx-rami-paper", -5, "clipping"); s(30.95, "sfx-rami-paper", -5, "clipping")
s(29.92, "sfx-rami-click", -8, "highlighter"); s(31.17, "sfx-rami-click", -8, "highlighter")
seg("s10-world", 32.34, 33.90, "pins2", "'And around the world,' - the camera pulls back to the whole world; pins drop where Jews were attacked (Boulder, Manchester, Sydney), labels typed on",
    bbox0=[-100.0, 40.0, -10.0, 60.0], bbox1=[-170.0, 180.0, -58.0, 82.0], box=[0, 620, 1080, 480],
    pins=[dict(ll=[-105.27, 40.01], at=0.25, label="BOULDER", off=[-10, -56]), dict(ll=[-2.24, 53.48], at=0.50, label="MANCHESTER", off=[0, -56]),
          dict(ll=[151.27, -33.89], at=0.75, label="SYDNEY", off=[-50, 54])], labelSize=32, move=0.9)
s(32.34, "sfx-rami-flashpop", -5, "chapter flash"); s(32.59, "sfx-mg-mg_pop", -5, "pin"); s(32.84, "sfx-mg-mg_pop", -5, "pin"); s(33.09, "sfx-mg-mg_pop", -5, "pin")
seg("s11-bondi", 33.90, 35.60, "video", "'Jews are constantly being attacked' - the Bondi vigil, Sydney: rabbis and families (7NEWS, lower third cropped out)",
    src=J + "/dl/bondi.mp4", ss=8.2, x=0.5, y=0.36, z=[1.25, 1.30], grain=True)
pill("c08", 33.90, 35.60, "BONDI VIGIL, SYDNEY \u00b7 7NEWS")
clip("k-pbs", V + "/clip_pbs.png", 34.00, 37.20, 330, ["attacked Jews because they are Jews"], 0.80, 0.7,
     "proof: PBS NewsHour/AP's real headline on the Manchester synagogue attack, gold highlighter as he says 'attacked because of their religion'", w=840)
s(33.88, WH, -6, "whoosh"); s(34.02, "sfx-rami-paper", -5, "clipping"); s(34.80, "sfx-rami-click", -8, "highlighter")
seg("s12-boulder", 35.60, 37.233, "video", "'because of their religion' - a woman at the flowers left after the Boulder attack (CBS Colorado)",
    src=J + "/dl/boulder_fl.mp4", ss=8.20, x=0.5, y=0.5, z=[1.0, 1.06], grain=True)
pill("c09", 35.60, 37.233, "BOULDER, COLO. \u00b7 CBS COLORADO")
seg("s13-people", 37.233, 39.10, "video", "'And seeing this happening to the Muslim community' - Milwaukee's Muslim community gathered near the center (FOX6)",
    src=MW + "/fx_people.mp4", ss=0.6, x=0.45, y=0.42, z=[1.12, 1.16], grain=True)
pill("c10", 37.233, 39.10, FOX6)
s(37.21, WH, -7, "whoosh")
# ================================================================ the heart line, his face
seg("p03-heart", 39.10, 40.45, "snap", "'breaks my HEART' - snap zoom on 'heart'; the music drops out", ss=39.10, keys=[[0.70, 1.22, 0.133]], y=0.55, drift=0.02)
s(39.78, "sfx-rami-whoosh-short", -9, "snap zoom")
seg("s14-mm", 40.45, 42.20, "video", "'because no one should be attacked' - Christians in white robes at the Jordan (Tal's own film 'Christians at the Jordan'); the Muslim man is kept for the phone, the flurry and the hug, not shown four times",
    src=PR + "/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4", ss=13.4, z=[1.0, 1.05])
pill("c11", 40.45, 42.20, TAL)
seg("s15-vigil", 42.20, 44.633, "video", "'or hated because of their religion' - young people singing at the Bondi vigil (7NEWS)",
    src=J + "/dl/bondi.mp4", ss=19.6, x=0.45, y=0.36, z=[1.22, 1.28], grain=True)
pill("c12", 42.20, 44.633, "BONDI VIGIL, SYDNEY \u00b7 7NEWS")
s(40.43, WH, -7, "whoosh"); s(42.18, WH, -8, "whoosh")
# ================================================================ the turn: his platform
seg("s16-ig", 44.633, 48.633, "phone", "'So I'm using my social media platform to speak against all forms of hatred' - his @talthetraveler profile in a phone, the grid scrolls, his reel 'What makes you happy?' (the Muslim man of 'A Muslim man's message to the haters') flies out of the grid as his real footage; the Japanese-Christian reel was dropped here because its burned captions doubled ours",
    header=V + "/ig_header.png", grids=[SRC2 + "/ig_grid_1.png", SRC2 + "/ig_grid_2.png"], scroll=[0.35, 1.7, 215],
    fly={"at": 1.80, "rect": [384, 978, 128, 170], "clip": {"src": MM, "ss": 44.0, "x": 0.5, "y": 0.5, "z": [1.0, 1.05]}})
pill("c13", 44.633, 48.633, TAL)
s(44.61, "sfx-rami-whoosh", -5, "into the phone"); s(46.40, "sfx-rami-whoosh-short", -6, "the reel flies out"); s(44.95, "sfx-mg-mg_tick", -8, "scroll")
# ================================================================ the Muslim flurry
FL = [dict(src=SRC2 + "/muslim_man_keffiyeh.png"), dict(src=SRC2 + "/muslim_woman_hijab.webp", w=700), dict(src=SRC2 + "/muslim_women_group.webp", w=900),
      dict(src=MM, ss=57.0, crop=[0, 300, 1080, 1500]), dict(src=J + "/commons/Eid_Al_Fitr.jpg", crop=[0, 0, 1400, 933], w=900),
      dict(src=MM, ss=84.0, crop=[0, 300, 1080, 1500]), dict(src=J + "/commons/Eid_al-Fitr_1445_04.jpg", w=900)]
seg("s17-flurry", 48.633, 51.00, "flurry", "'And I want to remind my Muslim brothers and sisters' - Tal: 'a bunch of pictures so they go by fast': his three photos, the Muslim man from his own film, Eid on Commons - each POPS in and SWIPES out (deliberate flurry, 0.34 s each)",
    items=FL, cy=900)
pill("c14", 48.633, 51.00, "@TALTHETRAVELER \u00b7 WIKIMEDIA COMMONS")
per = (51.00 - 48.633) / len(FL)
for i in range(len(FL)):
    s(48.633 + i * per, "sfx-mg-mg_pop", -6, f"flurry pop {i + 1}")
    if i:
        s(48.633 + i * per - 0.06, "sfx-rami-whoosh-short", -11, f"swipe {i}")
# ================================================================ his face: the promise, unacceptable, the enemy
seg("p04-stand", 51.00, 52.74, "snap", "'that I stand with you' - a slow push on the promise", ss=51.00, keys=[[0.0, 1.10, 1.6]], y=0.55, drift=0.0)
seg("p05-unacc", 54.06, 55.533, "snap", "'UNACCEPTABLE' - snap zoom + boom + shake", ss=54.06, keys=[[0.18, 1.24, 0.133]], y=0.55, drift=0.02, shake=[0.20])
box("f-unacc", 54.16, 55.533, 1470, [("UNACCEPTABLE.", 54.26, 100)], "the emphatic word, red box below his chin", tilt=-1.5)
s(54.22, "sfx-rami-whoosh-short", -8, "snap"); s(54.26, "sfx-rami-boom", -2, "UNACCEPTABLE (hit + shake)")
s(54.95, "sfx-rami-riser", -12, "soft riser into 'We should have the same enemy'")
box("f-enemy", 56.30, 58.48, 1510, [("SAME ENEMY:", 56.36, 66), ("EXTREMISM", 57.60, 120)], "the thesis; EXTREMISM bigger; below his chin", tilt=1.0)
seg("p06-extrem", 57.40, 58.72, "snap", "'which is EXTREMISM' - snap zoom + hit + shake", ss=57.40, keys=[[0.16, 1.22, 0.133]], y=0.55, drift=0.02, shake=[0.20])
s(56.36, "sfx-rami-click", -2, "SAME ENEMY"); s(57.56, "sfx-rami-whoosh-short", -8, "snap"); s(57.60, "sfx-rami-impact", -3, "EXTREMISM (hit + shake)")
# ================================================================ hope: his own POV films
seg("s18-kids", 58.72, 60.05, "video", "'a better future for our kids' - kids together on the Tel Aviv beach (Tal's own film)", src=PR + "/pov-grateful/POV_GRATEFUL_RAW.mp4", ss=11.0, z=[1.0, 1.05])
POV = [dict(src=JP, ss=95.5, crop=[0, 120, 720, 790]), dict(src=PR + "/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4", ss=19.8, crop=[0, 300, 1080, 1600]),
       dict(src=JP, ss=88.0, crop=[0, 120, 720, 790])]   # crops keep the reel's own SA watermark (top) out: no SA branding on this video
seg("s19-pov", 60.05, 61.60, "flurry", "'and fighting for humanity' - three of his POV meetings across faiths pop and swipe (Meeting a Japanese Christian; Christians at the Jordan) - deliberate burst",
    items=POV, cy=900)
seg("s20-hug", 61.60, 63.733, "video", "'together' - Tal (a Jew) hugging the Muslim man on the Tel Aviv promenade (his own film)", src=MM, ss=8.4, z=[1.0, 1.05])
pill("c15", 58.72, 63.733, TAL)
s(58.70, WH, -7, "whoosh into hope"); s(60.05, "sfx-mg-mg_pop", -7, "pop"); s(60.57, "sfx-mg-mg_pop", -7, "pop"); s(61.08, "sfx-mg-mg_pop", -7, "pop")
# ================================================================ the close: voice only, no SFX from 63.733
seg("s21-tape", 63.733, 66.40, "video", "'I'm sorry with what's currently happening' - the police tape at the Dawah Center (FOX6); the music has stopped",
    src=MW + "/fx_tape2.mp4", ss=1.0, x=0.5, y=0.45, z=[1.0, 1.06], grain=True)
pill("c16", 63.733, 66.40, FOX6)
seg("p07-alone", 66.40, 69.50, "snap", "'and I needed to make this video to remind you that you're NOT ALONE' - a slow push, a gentle snap on 'not alone'",
    ss=66.40, keys=[[0.0, 1.08, 2.0], [2.04, 1.20, 0.2]], y=0.55, drift=0.0)
box("f-alone", 68.40, 69.50, 1500, [("YOU'RE", 68.44, 60), ("NOT ALONE", 68.62, 116)], "the last line; NOT ALONE bigger; below his chin (no SFX: the close is his voice only)", tilt=-1.0)

nocap = [[0.0, 2.84], [4.66, 6.967], [9.18, 12.40], [12.40, 14.45], [24.28, 27.26], [54.16, 55.533], [56.28, 58.48], [68.38, 69.50]]
MU = PR + "/ai-story-damascus-torah/v1/sfx/music.wav"
NAME = "Theme from Eternal Sunshine of the Spotless Mind (score) - levelled bed copied from ai-story-damascus-torah (Tal's Drive library)"
spec = {
    "film": "JSWM_V2_RAW.mp4", "out": "JSWM_V2_BROLL_RAW.mp4", "segDir": J + "/segs2",
    "segs": segs, "fx": fx, "sfx": sorted(sfx, key=lambda c: c["t"]), "nocap": nocap,
    "flashes": [32.34],   # the gunman reveal flash is a bloom inside s02 (V2 first build: a white frame failed flash_cuts) "leaks": [6.967, 27.26, 44.633, 58.72],
    "whips": [{"t": 6.967}, {"t": 14.45}, {"t": 29.10}, {"t": 33.90}, {"t": 37.233}, {"t": 40.45}, {"t": 44.633}, {"t": 58.72}, {"t": 61.60}],
    "musicUnder": 18,
    "music": [
        {"file": MU, "from": 0.2, "at": 0.0, "to": 39.30, "fadeIn": 0.4, "fadeOut": 0.25, "name": NAME + " - part 1, drops out on 'breaks my heart'"},
        {"file": MU, "from": 39.5, "at": 44.55, "to": 63.80, "fadeIn": 0.5, "fadeOut": 0.12, "name": NAME + " - part 2, back on 'So I'm using my platform', stops dead at 'I'm sorry...'"}],
    "faceWindows": [[0.0, 2.84, "film"], [2.84, 4.55, "p08-muslim"], [4.55, 6.967, "p01-jew"], [23.067, 24.40, "film"], [24.40, 27.26, "p02-dehum"],
                    [39.10, 40.45, "p03-heart"], [51.00, 52.74, "p04-stand"], [52.74, 54.06, "film"], [54.06, 55.533, "p05-unacc"],
                    [55.533, 57.40, "film"], [57.40, 58.72, "p06-extrem"], [66.40, 69.50, "p07-alone"], [69.50, 71.20, "film"]],
}
json.dump(spec, open(os.path.join(P, "v2.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
br = sum(sg["t1"] - sg["t"] for sg in segs if sg["kind"] not in ("snap",))
print(len(segs), "segs", len(fx), "fx", len(sfx), "sfx;", f"B-roll {br:.1f} s = {100 * br / 71.2:.0f} %")
sh = sorted((sg["t"], sg["t1"], sg["id"]) for sg in segs)
for a, b in zip(sh, sh[1:]):
    if b[0] - a[1] > 0.001 and b[0] - a[1] < 1.3: print("  !! A window under 1.3 s", a[2], b[2], round(b[0] - a[1], 3))
    if b[0] < a[1] - 0.001: print("  !! overlap", a[2], b[2])
for a in sh:
    if a[1] - a[0] < 1.3: print("  !! short seg", a)
