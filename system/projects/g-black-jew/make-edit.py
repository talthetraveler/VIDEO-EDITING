# G - a Black Jew from Connecticut, Tel Aviv promenade, 2026-10-26. Three phone takes from Tal's TO EDIT zip.
#   python projects/g-black-jew/make-edit.py
# Full story. LEFT OUT ON PURPOSE: two swear words (0971 14.7 "fucking cold", 0967 64.9 "media and shit"), the "baby
# killer" line (0974 129) - the hate is told by "we don't mess with that" instead, nothing graphic - the racism-in-
# Israel question (0967 100-120, "a couple times"), the hardest-thing answer (friends who died; length).
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = "local-9a1fe3691f94c196"   # IMG_0967 walk-up, message, name
B = "local-30f02aaea3054b91"   # IMG_0971 why Israel, Shabbat, community
C = "local-ca6b1f84fb711717"   # IMG_0974 hate online, antisemitism, "from one Jew to another"
N = {"nocap": True}
def b(cid, t0, t1, why, **k):
    return [cid, t0, t1, 0.5, why, None, {**N, **k}]
beats = [
 b(A, 1.40, 17.05, "HOOK: I love your style. Connecticut. Are you Jewish? Hell yeah. A Black Jew? People think Jews only come from Europe - Jews come from all over the world", keep=True),
 b(B, 0.22, 10.30, "You want to live here? Why? Israel is beautiful, closer friends than my hometown"),
 b(B, 20.48, 33.85, "I'm Jewish, I practice the holidays, Shabbat is amazing. Favourite part about being Jewish? The community", keep=True),
 b(C, 80.68, 85.48, "Have you ever been hated because you're Jewish? Yes, absolutely", keep=True),
 b(C, 101.00, 112.50, "Magen David, Hebrew tattoo, very open - 'oh you're a Jew, we don't mess with that'"),
 b(C, 131.64, 134.30, "Tal: from one Jew to another, I love you man. G: I love you too", keep=True),
 b(A, 50.20, 60.17, "Message to people who hate: live your life, talk to people, learn, get educated", keep=True),
 b(A, 73.46, 80.20, "If people met each other and didn't judge from online, we're more similar than different. Exactly."),
 b(A, 214.27, 217.94, "If people spread more love the world would be a better place. Absolutely.", keep=True),
 b(A, 218.77, 222.70, "END: what's your name? G. Yes sir.", keep=True),
]
cfg = {"_brief": "Tal 2026-11-20: 'work on a couple, whatever you want'. Full story from the 2026-10-28 TO EDIT zip (720p Apple export). House look 2026-11-16: classic captions, no title, no music, end text.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10,
 "captionStyle": "karaoke", "capY": 0.67, "capSize": 74, "capColor": [255, 222, 0],   # 2026-11-20 Tal: "Make captions like this!!!" (his reel Df8FR3ro9e5) - one caps line, spoken word yellow
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 # Tal 2026-11-20, with his "POV: MEETING A CHRISTIAN FROM JAPAN IN ISRAEL" reel as the reference: "need a title card like this"
 "title": "POV: MEETING A BLACK JEW ✡️\nIN ISRAEL \U0001F1EE\U0001F1F1", "titleStyle": "pill", "titleY": 260, "titleSize": 64, "titleHold": 8,
 "out": "G_BLACK_JEW_V3_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows):
    return [{"start": a, "end": z, "text": t} for a, z, t in rows]
phrases = {
 A: P((1.52, 2.47, "Hey, excuse me, sorry bro."), (2.69, 3.43, "I love your style."), (3.47, 4.52, "Are you from Israel? No."),
      (4.54, 5.28, "Where are you from?"), (5.56, 6.18, "Connecticut."), (6.22, 7.13, "Wow, nice to meet you bro."),
      (7.19, 7.69, "Are you Jewish?"), (7.99, 8.47, "Hell yeah."), (8.93, 9.92, "Wait, you're a Black Jew?"),
      (10.14, 10.60, "Absolutely."), (10.98, 12.43, "No way, dude, that's amazing."),
      (12.45, 14.11, "A lot of people think Jews just come from Europe."), (14.62, 15.98, "Bro, Jews come from all over the world."),
      (16.38, 16.97, "All over the planet."),
      (50.32, 53.43, "My message to anybody who has hate for anybody"), (53.65, 55.47, "would be like, just,"),
      (56.62, 57.80, "bro, live your life."), (58.02, 58.70, "Talk to people."), (59.10, 60.15, "Learn, get educated."),
      (73.58, 75.18, "I feel like if people started to meet each other"), (75.36, 77.40, "and not just judge because of what they see online,"),
      (77.42, 79.27, "they would realize that we're more similar than different."), (79.29, 79.85, "Exactly."),
      (214.39, 216.01, "If people started spreading more love,"), (216.03, 217.48, "maybe the world would be a better place, man."),
      (217.52, 217.92, "Absolutely."),
      (218.89, 219.73, "Nice to meet you, man."), (219.83, 220.45, "What's your name?"), (220.49, 221.26, "G."),
      (221.46, 222.18, "Yeah? That's your name?"), (222.32, 222.64, "Yes, sir.")),
 B: P((0.34, 2.96, "Wait, so you're a Black Jew who's visiting Israel"), (3.12, 3.82, "and you want to live here?"), (4.12, 4.20, "Why?"),
      (5.28, 6.80, "Bro, Israel is beautiful. I love it."), (6.88, 7.92, "I have a lot of friends here."),
      (8.08, 9.98, "Honestly, closer friends than my hometown."),
      (20.60, 23.08, "I'm Jewish, obviously, so I practice the holidays."), (23.26, 24.36, "Shabbat is just amazing."),
      (24.50, 24.96, "It's a different vibe."),
      (25.20, 26.56, "What's your favorite part about being Jewish?"), (27.82, 30.27, "My favorite part about being Jewish is the community, for sure."),
      (30.43, 33.79, "Dude, Jews are such a tight community of people.")),
 C: P((80.80, 83.63, "Have you ever gotten hated because you're Jewish?"), (83.92, 85.33, "Yes. Yeah, absolutely."),
      (101.09, 102.85, "I wear the Magen David,"), (102.89, 104.04, "I have Hebrew tatted on me,"),
      (104.32, 106.93, "so people... I'm very open with my Judaism."), (106.97, 108.53, "But people will come up to me and be like,"),
      (109.22, 110.34, "\"Oh, you're a Jew?\""), (110.44, 112.04, "\"Oh, we don't mess with that.\""),
      (131.76, 133.31, "Well, from one Jew to another, I love you, man."), (133.45, 134.27, "Oh, I love you too, dude.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
