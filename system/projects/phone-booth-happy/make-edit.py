# "What makes you happy?" - the red phone booth at the Carmel market, Tel Aviv. Writes edit.json + phrases.json.
#   python projects/phone-booth-happy/make-edit.py
# Frame.io: SOCIAL ACCORDS / SHOT IN ISRAEL / NEEDS TO BE EDITED / PHONE CALL VIDEO / TEL AVIV.
# Tal 2026-11-14: "...you can do a little nicer too. Just make sure to cut out." The earlier version is
# LESSONS 87 (crop sat on the wrong person). Here: one answer per person, warm only - the political answers
# (IMG_5743's last line, IMG_5754) are left out; nothing negative. HEBREW captions are MY translation.
import glob, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PROX = "../_frameio/cache/proxies/"
def full(p): return os.path.basename(glob.glob(PROX + p + "*.mp4")[0])[:-4]
MOM = full("7bd46818"); FF = full("e8f8e363"); KIDS = full("26ae7d74"); SMILE = full("993313ed")
GRAN = full("e16385db"); HELP = full("2b4e138d"); MUSIC = full("e4d3ebf7"); NAT = full("43856887")
SHAB = full("eda96a97"); COL = full("f3b7840b"); SHALOM = full("c11e783c")
N = {"nocap": True}
Z = {"z": [1.3, 1.3], "x": 0.55, "y": 0.42}
def b(cid, t0, t1, why, **k): return [cid, t0, t1, 0.5, why, None, {**N, **Z, **k}]
beats = [
 # V2 (2026-11-14 review): "I'm happy / my friends and family" is out - her voice sits at the market's noise floor
 # (-33 dB against -36) and half the shot is her back; the Shabbat answer was framed on sky with him in a corner
 # and is re-cropped on him; "So ... (0.8 s) ... if you're having a hard day" now starts on "if". Re-ordered so
 # Hebrew and English alternate from the first cut. In/out points: tidy_beats.
 b(MOM, 3.30, 10.55, "HOOK: My mom is the strongest woman I know, she's my whole world. Mom, I love you."),
 b(SMILE, 6.90, 12.55, "To smile at people in the street or just be kind to them"),
 b(KIDS, 0.75, 5.55, "Being with my kids and traveling with them"),
 b(SHAB, 2.85, 9.60, "Shabbat with my family, with my friends, and here in Israel", z=[1.6, 1.6], x=0.47, y=0.66),
 b(GRAN, 6.35, 15.60, "My grandson coming home safe from the army; the grandkids and kids healthy"),
 b(NAT, 5.75, 9.70, "Being around nature and positive people"),
 b(NAT, 21.05, 25.30, "If you're having a hard day, just look up, look at the sky, look at the trees", keepIn=True),
 b(HELP, 10.70, 21.70, "Seeing people happy, doing well, helping each other - that's how life looks beautiful"),
 b(MUSIC, 0.70, 14.75, "Every morning we wake up and breathe... be good, smile, listen to music, scream! Love you"),
 b(SHALOM, 0.60, 9.10, "Israel makes me happy. Shalom Israel, shalom the whole world."),
 b(COL, 0.15, 5.85, "END: By the way, I'm from Colombia and my husband is Swedish. Shalom Israel."),
]
cfg = {"_brief": "Tal 2026-11-14: redo the phone call video nicer, cut out the dead parts. Carmel market booth: a red phone and a sign 'What makes you happy?' in Hebrew/English/Arabic. One warm answer per person, alternating language, age and kind; open on the strongest (mom), end on 'shalom the whole world'. Locked wide camera -> 1.3x crop on the stand. Captions in his look; Hebrew is my translation (unverified). No title, no music.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10, "captionStyle": "classic", "capY": 0.66, "capSize": 108,   # 2026-11-16 Tal: "do the captions similar to this one" (INST classic look)
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "PHONE_BOOTH_HAPPY_V2_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows): return [{"start": a, "end": z, "text": t} for a, z, t in rows]
phrases = {
 MOM: P((3.45, 4.65, "My mom, my mom"), (4.93, 6.50, "is the strongest woman I know,"), (6.58, 7.80, "and she's my whole world."),
        (8.10, 8.64, "I love her."), (9.07, 10.31, "Mom, I love you.")),
 FF: P((0.06, 0.37, "I'm happy."), (2.32, 4.01, "My friends and family.")),
 KIDS: P((0.88, 2.15, "What makes me happy"), (2.65, 4.33, "is being with my kids"), (4.60, 5.34, "and traveling with them.")),
 SMILE: P((7.03, 8.15, "What makes me happy"), (8.35, 10.38, "is to smile at people in the street"), (10.54, 12.28, "or just be kind to them.")),
 GRAN: P((6.50, 6.92, "Happiness"), (7.45, 9.80, "is my grandson coming home safe from the army,"),
         (10.90, 13.17, "and happiness with the grandkids"), (13.81, 15.38, "and the kids, that they're healthy.")),
 SHAB: P((2.96, 4.31, "For me, what makes me happy:"), (4.37, 5.71, "Shabbat with my family,"), (7.39, 8.03, "with my friends,"), (8.11, 9.36, "and here in Israel.")),
 HELP: P((10.84, 12.08, "What makes me happy"), (13.03, 15.54, "is seeing people happy and doing well,"), (16.77, 17.74, "helping each other."),
         (19.69, 21.48, "That's how life looks beautiful.")),
 MUSIC: P((0.81, 2.14, "What makes me happy?"), (2.26, 3.31, "So much!"), (3.50, 4.57, "Every morning we wake up"),
          (4.91, 6.38, "and breathe, that makes us happy."), (7.01, 7.80, "So be good,"), (8.02, 9.66, "smile, listen to music,"),
          (9.74, 11.56, "scream at the top of your lungs,"), (12.16, 14.10, "and it'll make you happy."), (14.12, 14.51, "Love you!")),
 NAT: P((5.85, 6.95, "What makes me happy"), (7.33, 8.14, "is being around nature"), (8.18, 9.54, "and being around positive people."),
        (21.18, 22.65, "If you're having a hard day or a bad day,"), (22.67, 23.96, "just look up, look at the sky,"), (24.36, 25.09, "look at the trees.")),
 COL: P((0.24, 2.11, "By the way, I am from Colombia,"), (3.15, 4.38, "and my husband is Swedish."), (4.88, 5.68, "Shalom Israel.")),
 SHALOM: P((0.72, 1.04, "Hi,"), (1.58, 3.71, "I just want to let the whole world know"), (4.09, 5.64, "that Israel makes me happy."),
           (6.12, 7.91, "Shalom, shalom Israel,"), (7.95, 8.88, "shalom the whole world.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(x[2] - x[1] for x in beats), 1), "s")
