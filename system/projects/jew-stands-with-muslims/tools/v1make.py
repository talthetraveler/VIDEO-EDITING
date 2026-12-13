# v1make.py - writes v1.json (the JSWM V1 plan) from the word times of the A-roll (Groq on JSWM_V1_RAW.mp4 = _review/rawwords.json).
# Iman V5 recipe: his REAL face on every emotional line, red-box titles on the word, flags/maps on country words, news B-roll
# (credited) on what he describes, punch-ins on emphatic words, B-roll edges ON beat joins or >= 1.3 s from them.
# Beat joins (film s): 6.967 16.9 23.067 37.233 44.633 48.633 55.533 63.733 69.5 ; film 71.2 s.
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC = "C:/Users/taldo/AppData/Local/Temp/claude/1b32f1a5c62b844e/d805ccf2-05d2-4875-8beb-cf55318cf9c8/scratchpad"
M = SC + "/iman/v5media"                     # Iman V5 media (Commons flags, AP captures, Reuters, CBC)
J = SC + "/jswm"                             # this job: news sections (dl/) + drawn assets (media/prep)
PR = "C:/Users/taldo/Downloads/videos to edit/system/projects"
MW = PR + "/ai-story-milwaukee-mosque/v2/src"
FOX6 = "MILWAUKEE  \u00b7  FOX6 NEWS"
segs, fx, sfx = [], [], []


def seg(id_, t, t1, kind, why, **k):
    segs.append(dict(id=id_, t=t, t1=t1, kind=kind, why=why, **k))


def box(id_, t, t1, y, lines, why):
    fx.append(dict(id=id_, kind="redbox", t=t, t1=t1, x=540, y=y, lines=[dict(text=a, at=b, size=c) for a, b, c in lines], why=why))


def s(t, i, db=0, why=""):
    sfx.append(dict(t=t, id=i, db=db, why=why))


# ---- 0 HOOK (his face): the greeting big, then "from a Jew ... I stand with you" lands in red
fx.append(dict(id="f-salaam", kind="bigtext", text="ASSALAMU ALAIKUM", size=84, t=0.04, t1=1.86, x=540, y=1230, pop=0.22,
               why="hook in the first frame: his greeting, big (brief: 'ASSALAMU ALAIKUM / SHALOM' big)"))
fx.append(dict(id="f-shalom", kind="bigtext", text="& SHALOM", size=96, t=1.10, t1=1.86, x=540, y=1380, pop=0.22,
               why="'and shalom' - the second half lands on its word"))
s(0.04, "sfx-rami-pop", -4, "ASSALAMU ALAIKUM"); s(1.10, "sfx-mg-mg_pop", -2, "SHALOM")
box("f-jew", 4.14, 6.967, 1330, [("FROM A JEW", 4.16, 78), ("I STAND WITH YOU", 5.70, 92)], "the hook line lands hard: 'from a Jew' ... 'I stand with you'")
s(4.16, "sfx-rami-impact", -5, "FROM A JEW"); s(5.70, "sfx-rami-boomshort", 0, "I STAND WITH YOU")
seg("p01-stand", 5.60, 6.967, "punch", "'I stand with you' - punch-in on the promise (ends on the beat join)", ss=5.60, z=[1.16, 1.20], y=0.34)
s(5.58, "sfx-rami-whoosh-short", -6, "punch")
# ---- Milwaukee (FOX6 / WISN / ABC7 - real news footage, credited; the attacker is never shown or named)
seg("s01-sign", 6.967, 8.70, "video", "'Recently, a mosque was attacked' - the Milwaukee Islamic Dawah Center's sign at night, police lights (WISN 12)",
    src=f"{MW}/ws_sign.mp4", ss=1.0, x=0.42, y=0.45, z=[1.0, 1.06], credit="MILWAUKEE  \u00b7  WISN 12 NEWS")
s(6.95, "sfx-rami-whoosh-short", -5, "cut to the mosque")
seg("s02-drone", 8.70, 12.15, "video", "'by a 19-year-old wearing a swastika' - FOX6's drone onto the Dawah Center, police at the scene. Text only for the attacker: no face, no name, no symbol",
    src=f"{MW}/fx_drone.mp4", ss=4.0, x=0.5, y=0.5, z=[1.0, 1.08], credit=FOX6)
box("f-19", 9.20, 12.15, 860, [("19-YEAR-OLD", 9.22, 104), ("WEARING A SWASTIKA", 10.60, 74)], "the facts big ON the words, Iman's red box (text only, never the symbol)")
s(9.22, "sfx-rami-impact", -4, "19-YEAR-OLD"); s(10.60, "sfx-rami-boomshort", -1, "SWASTIKA")
seg("s03-david", 12.15, 14.45, "video", "'and a 21-year-old was murdered' - David Alston, the volunteer guard (family photo via ABC7). On screen: exactly what he says",
    src=f"{MW}/abc_david.mp4", ss=0.2, x=0.5, y=0.42, z=[1.0, 1.06], credit="DAVID ALSTON  \u00b7  FAMILY PHOTO VIA ABC7")
box("f-21", 12.42, 14.45, 1580, [("21-YEAR-OLD", 12.44, 104), ("MURDERED", 13.94, 92)], "the number and the word big; never 'stopped the gunman'")
s(12.44, "sfx-rami-impact", -4, "21-YEAR-OLD"); s(13.94, "sfx-rami-boomshort", 0, "MURDERED")
seg("s04-hug", 14.45, 16.90, "video", "'while trying to protect his own community' - women of the community embracing at the police tape (FOX6; zoomed 1.12 so the FOX6 lower third at the bottom edge stays out)",
    src=f"{MW}/fx_hug.mp4", ss=2.6, x=0.5, y=0.42, z=[1.12, 1.16], credit=FOX6)
# ---- his face: "I don't understand..."
seg("s05-pray", 20.10, 23.067, "video", "'where people are being attacked because of their religion' - men at prayer in a Wisconsin mosque (NBC 26, Oshkosh - labelled, not the Dawah Center)",
    src=f"{MW}/nb_pray.mp4", ss=0.5, x=0.5, y=0.5, z=[1.0, 1.06], credit="OSHKOSH, WIS.  \u00b7  NBC 26")
# ---- the thesis line, on his face with a punch-in
seg("p02-dehum", 24.40, 27.26, "punch", "'disagreement has become dehumanization' - punch-in, the three words in red", ss=24.40, z=[1.22, 1.30], y=0.34)
box("f-dehum", 24.30, 27.26, 1300, [("DISAGREEMENT", 24.36, 92), ("HAS BECOME", 25.52, 62), ("DEHUMANIZATION", 25.94, 92)],
    "his sentence as the title, word by word (brief: DISAGREEMENT -> DEHUMANIZATION; on screen exactly what he says)")
s(24.30, "sfx-rami-whoosh-short", -6, "punch"); s(24.36, "sfx-rami-impact", -5, "DISAGREEMENT"); s(25.94, "sfx-rami-boomshort", 0, "DEHUMANIZATION")
# ---- America / Nigeria / the world
seg("s06-usa", 27.26, 29.10, "pins", "'and it's not only happening in America' - the US lights up, a pin on Milwaukee, the US flag",
    bbox=[-127.0, -64.0, 22.0, 52.0], box=[0, 560, 1080, 560], light={"United States of America": 0.10},
    pins=[dict(ll=[-87.91, 43.04], at=0.35, label="MILWAUKEE", off=[0, -52])], flags={"us": dict(src=f"{J}/media/prep/flag_usa.png", w=230, xy=[540, 470], at=0.20)},
    push=0.05)
s(27.26, "sfx-rami-whoosh", -5, "the map"); s(27.46, "sfx-mg-mg_pop", -3, "US flag"); s(27.61, "sfx-mg-mg_pop", -4, "Milwaukee pin")
seg("s07-nigeria", 29.10, 32.34, "stack", "'In Nigeria, Christians are being murdered' - Iman V5's two AP cards (real headlines) over the church gunmen emptied (Reuters)",
    base={"src": f"{M}/yt/reu.mp4", "ss": 10.06, "z": [1.0, 1.05], "dim": 0.8}, credit="REUTERS / AP",
    layers=[dict(type="shot", src=f"{M}/web/ap1.png", crop=[0, 0, 1080, 290], w=900, hl=["gunmen killed dozens"], underline=True, card=True, pad=14,
                 torn=True, tape=True, seed=4, cx=540, cy=760, tilt=-2, at=0.55, until=1.85, hlAt=0.15, hlDur=0.25),
            dict(type="shot", src=f"{M}/web/ap2.png", crop=[0, 0, 1080, 420], w=900, hl=["Gunmen abduct over 150", "worshippers"], underline=True, card=True,
                 pad=14, torn=True, tape=True, seed=9, cx=540, cy=780, tilt=2, at=1.85, hlAt=0.12, hlDur=0.22)])
fx.append(dict(id="f-ng", kind="flag", src=f"{M}/commons/flag_nigeria.png", t=29.68, t1=30.65, x=540, y=560, w=250, why="'Nigeria' - the flag on the word"))
s(29.68, "sfx-mg-mg_pop", -2, "Nigeria flag"); s(29.65, "sfx-rami-paper", -4, "AP card"); s(30.95, "sfx-rami-paper", -4, "AP card")
seg("s08-world", 32.34, 33.90, "pins", "'And around the world,' - the world map; pins pop where Jews were attacked in 2025 (Boulder, Manchester, Sydney)",
    bbox=[-170.0, 180.0, -58.0, 80.0], box=[0, 600, 1080, 470], light={},
    pins=[dict(ll=[-105.27, 40.01], at=0.20, label="BOULDER", off=[-20, -46]), dict(ll=[-2.24, 53.48], at=0.45, label="MANCHESTER", off=[0, -46]),
          dict(ll=[151.27, -33.89], at=0.70, label="SYDNEY", off=[-40, 44])], labelSize=30, push=0.05)
s(32.34, "sfx-rami-flashpop", -4, "turn to the world"); s(32.54, "sfx-mg-mg_pop", -5, "pin"); s(32.79, "sfx-mg-mg_pop", -5, "pin"); s(33.04, "sfx-mg-mg_pop", -5, "pin")
seg("s09-bondi", 33.90, 35.60, "video", "'Jews are constantly being attacked' - the Bondi Beach vigil, Sydney: rabbis and families (7NEWS); cropped clear of the lower third",
    src=f"{J}/dl/bondi.mp4", ss=8.2, x=0.5, y=0.36, z=[1.25, 1.30], credit="BONDI VIGIL, SYDNEY  \u00b7  7NEWS")
seg("s10-boulder", 35.60, 37.233, "video", "'because of their religion' - flowers on the fence after the Boulder attack (CBS Colorado)",
    src=f"{J}/dl/boulder_fl.mp4", ss=8.20, x=0.5, y=0.5, z=[1.0, 1.06], credit="BOULDER, COLO.  \u00b7  CBS COLORADO")
# ---- back to Milwaukee, then his face for the heart line
seg("s11-people", 37.233, 39.10, "video", "'And seeing this happening to the Muslim community' - Milwaukee's Muslim community gathered near the center (FOX6; zoomed 1.12 so the FOX6 lower-third edge at the bottom stays out)",
    src=f"{MW}/fx_people.mp4", ss=0.6, x=0.45, y=0.42, z=[1.12, 1.16], credit=FOX6)
seg("p03-heart", 39.10, 40.45, "punch", "'breaks my heart' - punch-in, the music drops out on it", ss=39.10, z=[1.25, 1.30], y=0.34)
s(39.08, "sfx-rami-whoosh-short", -7, "punch")
# ---- the turn: what he is doing about it
seg("s12-type", 44.633, 46.40, "video", "'So I'm using my social media platform' - hands typing (CBC)", src=f"{M}/yt/cbc.mp4", ss=2.0, z=[1.0, 1.08], credit="CBC NEWS")
seg("s13-quran", 48.633, 51.00, "video", "'And I want to remind my Muslim brothers and sisters' - a Quran on its stand (NBC 26, Oshkosh, Wis.)",
    src=f"{MW}/nb_quran.mp4", ss=0.3, x=0.42, y=0.5, z=[1.0, 1.08], credit="OSHKOSH, WIS.  \u00b7  NBC 26")
seg("p04-stand", 51.00, 52.74, "punch", "'that I stand with you' - punch-in on the promise again", ss=51.00, z=[1.18, 1.24], y=0.34)
s(50.98, "sfx-rami-whoosh-short", -7, "punch")
seg("p05-unacc", 54.06, 55.533, "punch", "'unacceptable' - hard punch-in + boom + the word in red", ss=54.06, z=[1.30, 1.34], y=0.34)
box("f-unacc", 54.20, 55.533, 1330, [("UNACCEPTABLE.", 54.26, 104)], "the emphatic word, red box")
s(54.04, "sfx-rami-whoosh-short", -6, "punch"); s(54.26, "sfx-rami-boom", 0, "UNACCEPTABLE")
box("f-enemy", 56.30, 58.48, 1330, [("SAME ENEMY:", 56.36, 84), ("EXTREMISM", 57.60, 110)], "the thesis in red, on his face")
s(56.36, "sfx-rami-impact", -5, "SAME ENEMY"); s(57.60, "sfx-rami-boomshort", 0, "EXTREMISM")
seg("p06-extrem", 57.40, 58.72, "punch", "'which is extremism' - punch-in", ss=57.40, z=[1.22, 1.26], y=0.34)
s(57.38, "sfx-rami-whoosh-short", -7, "punch")
# ---- hope: Tal's own films (Social Accords / @talthetraveler footage)
seg("s14-kids", 58.72, 61.60, "video", "'a better future for our kids' - kids laughing together on the Tel Aviv beach (Tal's own film, POV_GRATEFUL)",
    src=f"{PR}/pov-grateful/POV_GRATEFUL_RAW.mp4", ss=11.0, z=[1.0, 1.04])
seg("s15-hug", 61.60, 63.733, "video", "'and fighting for humanity together' - Tal (a Jew) hugging a Muslim man on the Tel Aviv promenade (Tal's own film, MUSLIM_MESSAGE)",
    src=f"{PR}/muslim-message/MUSLIM_MESSAGE_V2_RAW.mp4", ss=8.4, z=[1.0, 1.04])
s(61.58, "sfx-rami-whoosh-short", -7, "to the hug")
# ---- the close, on his face
seg("p07-alone", 67.40, 69.50, "punch", "'to remind you that you're not alone' - slow push in (music already out)", ss=67.40, z=[1.10, 1.24], y=0.34)
box("f-alone", 68.40, 69.50, 1330, [("YOU'RE NOT ALONE", 68.44, 84)], "the last line, red box")
s(68.44, "sfx-rami-boomshort", -3, "YOU'RE NOT ALONE")

for L in [l for sg in segs for l in sg.get("layers", [])]:
    if "in_" in L:
        L["in"] = L.pop("in_")
nocap = [[0.0, 1.86], [4.10, 6.967], [9.18, 12.15], [12.40, 14.45], [24.28, 27.26], [54.16, 55.533], [56.28, 58.48], [68.38, 69.50]]
MU = PR + "/ai-story-damascus-torah/v1/sfx/music.wav"
NAME = "Theme from Eternal Sunshine of the Spotless Mind (score) - levelled bed copied from ai-story-damascus-torah (Tal's Drive library)"
spec = {
    "film": "JSWM_V1_RAW.mp4", "out": "JSWM_V1_BROLL_RAW.mp4", "segDir": f"{J}/segs",
    "segs": segs, "fx": fx, "sfx": sorted(sfx, key=lambda c: c["t"]), "nocap": nocap,
    "flashes": [32.34], "leaks": [58.72], "whips": [],
    "musicUnder": 18,
    "music": [
        {"file": MU, "from": 0.2, "at": 0.0, "to": 39.30, "fadeIn": 0.4, "fadeOut": 0.25, "name": NAME + " - part 1, drops out on 'breaks my heart'"},
        {"file": MU, "from": 39.5, "at": 44.55, "to": 63.80, "fadeIn": 0.5, "fadeOut": 0.12,
         "name": NAME + " - part 2, back on 'So I'm using my platform', stops dead at the cut into 'I'm sorry...'"}],
}
json.dump(spec, open(os.path.join(P, "v1.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(segs), "segs", len(fx), "fx", len(sfx), "sfx")
br = sum(sg["t1"] - sg["t"] for sg in segs if sg["kind"] != "punch"); pu = sum(sg["t1"] - sg["t"] for sg in segs if sg["kind"] == "punch")
print(f"B-roll {br:.1f} s ({100*br/71.2:.0f} %), punch-ins {pu:.1f} s")
sh = sorted((sg["t"], sg["t1"], sg["id"]) for sg in segs)
for a, b in zip(sh, sh[1:]):
    if b[0] - a[1] > 0.001 and b[0] - a[1] < 1.3: print("  !! A window under 1.3 s", a[2], b[2], round(b[0] - a[1], 3))
for a in sh:
    if a[1] - a[0] < 1.3: print("  !! short seg", a)
