# Ahava, 78 - Shabbat food on her scooter. Writes edit.json + phrases.json.
#   python projects/ahava-shabbat-food/make-edit.py
# One phone camera, lapel sound. Real interaction, nothing scripted (Tal 2026-11-14: no NAS-style).
# LEFT OUT ON PURPOSE: IMG_0307 18-92 s, where she cries about her parents and her brother taken
# from the family on arrival. Tal tells her on camera "It's okay, I'm not filming" - so it is not used.
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ASK = "8bac5cee-c056-40fb-bef5-6d37ef21d771"   # IMG_0304 the walk-up
MOTO = "8d71892c-7bfe-4cb6-95cd-939ee85b0cd6"  # IMG_0305 78 / name
WHY = "d30ed644-831b-43a9-aa6c-9258b501200a"   # IMG_0307 Yemen, why she does it
HAPPY = "27858c46-c99e-4c82-96fa-ce018a850fe3" # IMG_0308 happy / message / can I come
FER = "b2092ddb-bfde-41ea-9ae8-93798feb1610"   # IMG_0311 ferrari
GID = "e03e008c-bcba-4cfa-95ef-76e7729d8fbb"   # IMG_0317 Gideon
ANG = "14d2040b-c8ff-447e-84cd-ddc3b0368fb9"   # IMG_0320 "she is like an angel"
FLW = "07addd5a-e5fd-472f-afa8-05bc842b883f"   # IMG_0323 flowers for Ahava
LIFE = "38f7de60-6277-41ca-9dda-241d77d66fed"  # IMG_0324 "that's the life"
R12 = "3c909219-415e-4c26-aa42-e00197030fa6"; R13 = "e7350a86-8283-4ebb-8eea-a756039620bf"
R14 = "c1062dee-23bf-40ed-9fb3-6e119dc651c6"; R15 = "7f57d719-0b3d-4d74-a088-e10cacb75de6"
N = {"nocap": True}
def b(cid, t0, t1, why, **k):
    return [cid, t0, t1, 0.5, why, None, {**N, **k}]
beats = [
 # V2 (2026-11-14 review): same cut, every in/out point re-set by tidy_beats (three clipped words: 'all', 'Yeah.',
 # 'has,'; 12 tails under 0.2 s) and the five spoken lines that had no caption now have one.
 b(ASK, 1.31, 12.30, "HOOK: Random question, where are you going? - food for families for Shabbat, they wait for us"),
 b(MOTO, 6.72, 11.58, "You take this motorbike? Of course. How old are you? 78. I think you're 50."),
 b(MOTO, 16.58, 18.85, "What's your name? Ahava."),
 b(WHY, 0.90, 3.98, "Where are you from? Yemen, but born in Israel"),
 b(WHY, 11.06, 17.25, "Why do you do this? My parents taught me to help people, because they suffered in Yemen"),
 b(WHY, 93.13, 107.85, "I grew up and saw what it is to be poor. That gives me the strength. 40 years."),
 b(WHY, 108.87, 114.30, "40 years? Yes, yes, yes. God will give me more years to do it."),
 b(HAPPY, 0.51, 11.25, "What makes you happy? Giving people food, they smile and say thank you"),
 b(HAPPY, 23.04, 27.80, "Be together, help each other, be nice to each other"),
 b(HAPPY, 46.52, 58.40, "Can I come with you and deliver food to someone in need? Yes, come and see."),
 b(FER, 3.17, 14.70, "So this is your Ferrari? How fast do you drive? Slow, slow."),
 b(R13, 0.20, 3.40, "riding", nocue=True),
 b(R15, 0.80, 4.20, "riding to Gideon", nocue=True),
 b(GID, 3.79, 16.50, "Gideon: This is for you. What's your name? Gideon."),
 b(GID, 22.64, 29.00, "What makes you happy? People good to each other. Helping each other."),
 b(GID, 45.64, 52.40, "Hate doesn't help. If you have a problem, solve the problem."),
 b(ANG, 9.22, 11.40, "Gideon about Ahava: she is like an angel", z=[1.12, 1.12]),
 b(FLW, 1.45, 8.05, "Tal gives Ahava flowers: thank you for letting me join you. - With all my heart."),
 b(FLW, 18.70, 21.95, "When you're poor, you feel what it is to be hungry."),
 b(LIFE, 11.00, 17.70, "we try to go on, be happy, think positive. That's the life."),
 b(R14, 0.10, 5.80, "END: she rides off", nocue=True),
]
cfg = {"_brief": "Tal 2026-11-14: make good edits from NEEDS TO BE EDITED; no NAS-style/scripted. AHAVA = a real street moment: Tal stops a 78-year-old on a scooter delivering Shabbat food, rides along, meets Gideon, gives her flowers. One phone camera. Captions in his look (captionStyle tal, phrase-captions.py). No title, no music. Preview from proxies.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10, "captionStyle": "classic", "capY": 0.66, "capSize": 108,   # 2026-11-16 Tal: "do the captions similar to this one" (INST classic look)
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "AHAVA_V2_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows):
    return [{"start": a, "end": z, "text": t} for a, z, t in rows]
phrases = {
 ASK: P((1.43, 2.48, "Hi, excuse me, sorry."), (2.66, 4.36, "Random question, where are you going?"),
        (4.58, 6.90, "I'm going to take food to families for Shabbat."), (7.20, 7.67, "What do you mean?"),
        (8.34, 10.56, "Every Shabbat we give families food."), (11.16, 11.97, "They wait for us.")),
 MOTO: P((6.82, 8.04, "Wait, you ride this motorbike?"), (8.12, 8.64, "Of course."), (8.72, 9.36, "How old are you?"),
         (9.62, 10.01, "I'm 78."), (10.86, 11.39, "I think you're 50."),
         (16.66, 17.50, "Wait, so what's your name?"), (17.78, 18.52, "My name is Ahava.")),
 WHY: P((1.00, 1.74, "And where are you from?"), (1.76, 3.93, "I'm from Yemen, but I was born in Israel."),
        (11.16, 11.84, "Why do you do this?"), (12.04, 15.03, "Because my parents taught me to help people,"),
        (15.71, 17.11, "because they suffered in Yemen."),
        (93.23, 94.02, "Why do you help people?"), (94.76, 97.96, "Because I grew up in a family"),
        (98.16, 100.10, "and I saw what it is to be poor."), (101.22, 103.80, "And that gives me the strength"),
        (104.31, 105.38, "to help people in Israel."), (106.22, 107.52, "I've been doing this for 40 years."),
        (108.97, 109.84, "40 years you're doing this?"), (109.92, 111.30, "Yes, yes, yes."),
        (111.44, 112.62, "And God will give me"), (112.64, 113.94, "more years to do it.")),
 HAPPY: P((0.61, 1.82, "And what makes you happy?"), (2.16, 4.71, "I'm happy when I'm giving people food"),
          (4.89, 7.80, "and they're happy, and they smile and say thank you."), (7.92, 10.92, "That gives me happiness in my life."),
          (23.14, 24.63, "We need to be together,"), (24.95, 25.95, "help each other,"), (26.15, 27.44, "be nice to each other."),
          (46.62, 48.22, "Okay, listen. I have a random question."), (48.73, 50.60, "By any chance, can I come with you"),
          (51.13, 53.04, "and deliver food to someone in need?"), (53.06, 55.40, "Yes, you can come and see it for yourself."),
          (56.00, 56.40, "I can come?"), (56.52, 57.52, "Yes. Are you sure? Yes."), (58.08, 58.22, "Okay.")),
 FER: P((3.27, 4.85, "So this is your Ferrari?"), (5.13, 5.33, "Yes."), (6.57, 7.82, "How fast do you drive?"),
        (7.89, 9.52, "No, no, no, I take it easy."), (9.58, 11.02, "We need to take care in the street."),
        (11.90, 13.03, "Slow, slow."), (13.83, 14.67, "You drive so slow.")),
 GID: P((3.89, 4.32, "Are you ready?"), (4.76, 5.24, "Let me help you."), (5.94, 6.70, "Thank you very much."), (8.55, 9.12, "It will help me."), (9.20, 9.74, "Appreciate it."), (10.00, 10.44, "How are you?"),
        (10.50, 11.10, "This is for you."), (11.36, 12.16, "Thanks very much."), (12.87, 13.34, "What's your name?"), (13.58, 13.98, "Shabbat shalom."),
        (15.08, 15.40, "Gideon."), (15.62, 16.40, "Gideon, nice to meet you."),
        (22.74, 23.64, "And what makes you happy?"), (24.84, 25.44, "What makes me happy?"), (25.96, 26.94, "When people are good to each other."),
        (28.28, 28.90, "Helping each other."),
        (45.74, 46.32, "Hate doesn't help."), (47.60, 48.67, "If you have a problem,"), (49.09, 49.76, "solve the problem."),
        (50.80, 52.20, "Hating doesn't solve the problem.")),
 ANG: P((9.32, 11.12, "She is like an angel.")),
 FLW: P((1.55, 3.25, "Listen, I wanted to give you this"), (3.74, 4.26, "for Shabbat,"),
        (4.76, 6.70, "and say thank you so much for letting me join you."), (6.96, 7.90, "With all my heart."),
        (18.82, 19.71, "When you're poor,"), (20.11, 21.66, "you feel what it is to be hungry.")),
 LIFE: P((11.02, 12.31, "But we try to go on,"), (12.47, 14.81, "to keep it inside and to be happy,"),
         (15.20, 16.92, "and to think positive."), (17.00, 17.47, "That's life.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(x[2] - x[1] for x in beats), 1), "s")
