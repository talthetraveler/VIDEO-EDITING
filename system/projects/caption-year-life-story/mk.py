import json
# caption-year-life-story: T109 life recap, captions + music only (refs DPPK-APD1vX and DYcuwNTMSEf, measured 2026-11-20 from
# assets/references/instagram-harvest/tal-2026-10-30; same grammar as formats/years-in-seconds-recap.md / DPHe1svk772).
# One fact per shot, chronological, white text in the top third, no talking, a music bed.
# YEARS: the refs stamp "(2018)" on every shot; the series rule (years-in-seconds-recap.md, PRIVATE-RULES) is no dates and no
# country count on screen, so the lines carry places instead. Adding years is one field per overlay if Tal wants them.
# Facts: Tal's own scripts and book (vo-17-not-going-to-college text; You Never Know: India family, 35 rides in Siargao;
# interaction-* specs for Japan mom, Cuba medicine, Mongolia airag, Pakistan car, Albania Porsche "got by creating content").
# Left out: graduation pool shot (swimwear, school-age), the Thailand desk (a young girl close), Dubai (Hebrew talk), Israel.
C = "A:/COPY 12/"
src = {
    "ecu": C + "Ecuador/iphone clips/IMG_5934.MP4",
    "mia1": C + "miami/all content/DJI_0192.MP4",
    "mia2": C + "miami/all content/DJI_0193.MP4",
    "ferry": C + "Greece/360 vids/temp_video_1697333166261.mp4",
    "tur": C + "Turkey/iphone clips/IMG_7290.MP4",
    "ind": C + "India/phone clips/filtered-AA109ED4-EEEC-49A7-B021-75C65CC31761.mp4",
    "vie": C + "Vietnam/iphone clips/IMG_8120.MOV",
    "phi": C + "PHILLIPINES/phone clips/IMG_1016.MP4",
    "jap": C + "japan/iphone clips/IMG_5901.MOV",
    "cub": C + "cuba/iphone clips/IMG_7829.MP4",   # render 1: C0338 cropped to a hand and a cigarette, no face
    "egy": C + "Egypt/sony vidoes vlog/C0738.MP4",
    "mon": C + "a mongolia/gopro vlogf/GX012510.MP4",
    "pak": C + "a pakistan/gopro 1 vlog/DJI_20250802192807_0082_D.MP4",
    "chi": C + "china/iphone clips/IMG_3656.MP4",
    "alb": C + "albania/gopro vlog/DJI_20250926002245_0109_D.MP4",
}
# (clip, in, dur, x, text)
P = [
    ("ecu", 0.0, 2.8, .5, "2 years traveling the world\nwith no money"),
    ("mia1", 0.3, 2.4, .5, "Not going to college at 17"),
    ("mia2", 13.6, 2.3, .5, "My parents said no"),
    ("ferry", 0.2, 2.3, .5, "Left with two backpacks\nand a skateboard"),
    ("tur", 13.9, 2.1, .5, "Every hotel said no"),
    ("ind", 0.3, 2.1, .5, "Lived with a local family\nin India"),
    ("vie", 0.2, 1.9, .15, "Above the clouds in Vietnam"),
    ("phi", 0.3, 2.0, .5, "35 rides around one island"),
    ("jap", 12.0, 2.3, .5, "My mom flew 20 hours\nto see me in Japan"),   # interaction-japan-mom-surprise: she flew 20 h, HE surprised her
    ("cub", 18.8, 2.0, .5, "Brought supplies to Cuba"),
    ("egy", 2.5, 1.8, .5, "Bedouins took me in"),
    ("mon", 19.6, 1.8, .55, "Horse milk with nomads"),
    ("pak", 0.6, 1.8, .5, "8 strangers made room for me"),
    ("chi", 0.9, 1.8, .5, "Strangers became friends"),
    ("alb", 0.4, 1.9, .5, "A Porsche for one video"),
    ("alb", 12.0, 2.8, .5, "And I'm just getting started"),
]
beats, ov, t = [], [], 0.0
for c, a, d, x, text in P:
    bt = dict(clip=c, **{"in": a, "out": round(a + d, 2)}, x=x, nocap=True, why=text.replace("\n", " "))
    if c in ("mia1", "mia2"):   # drone files have no audio track and build.py extracts audio per beat; the recap drops live sound anyway
        bt.update(clip="ecu", **{"in": 3.0, "out": round(3.0 + d, 2)}, picture=dict(clip=c, **{"in": a, "out": round(a + d, 2)}, x=x))
    beats.append(bt)
    ov.append(dict(t0=round(t, 3), t1=round(t + d, 3), text=text, style="recap"))
    t += d
S = dict(name="caption-year-life-story", format="T109 year-stamped life recap, captions + music only (refs DPPK-APD1vX, DYcuwNTMSEf)",
         references_used=["DPPK-APD1vX", "DYcuwNTMSEf", "DPHe1svk772"],
         title_lines=[" "], flag="none", title_hold=0.001, cap_size=46,
         music="A:/CLAUDE WORK/reels/shorts/music/viral/Young Folks Instrumentals.mp3",
         src=src, beats=beats, overlays=ov)
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("beats", len(beats), "total", round(t, 1), "s")
