# SIVAN, POV walk-up cut (Tal 2026-12-20). Writes edit.json + phrases.json.   python projects/sivan-pov/make-edit.py
# His words: "in the POV style where I kind of walk up to her. And then we go give out flowers to people ... in the NAS Daily Style
# folder there are some answers she answers, which is good." Format: formats/pov-walk-up.md. New against sivan-flowers V3: the POV
# title + karaoke captions, her family's and husband's photos on the words, and the seated answers (her brother who wanted peace,
# "people are people, people are not governments").
# Two cameras, one sound (the phone's lapel mics). Sync by cross-correlation: V091 = IMG_0206 - 0.211 ; V092 = IMG_0217 + 8.702 ;
# V092 = IMG_0220 + 109.759.   No "two-state solution" line: politics stays out (LESSONS-CORE 17).
import glob, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
full = lambda p: os.path.basename(glob.glob("../_frameio/cache/proxies/" + p + "*.mp4")[0])[:-4]
I, V, G1, G2, V2 = map(full, ("8fa2b20c", "cc8c0100", "69d7ae65", "4389e27c", "56935483"))
Q, H, O, RV, M = map(full, ("14e60a8f", "04da4675", "69dfb6ca", "515a19e2", "f6182297"))
BRO, HATE, POSTER, COUPLE = map(full, ("048f810b", "5f7c4862", "6fb5dda7", "c96e780c"))
def obs(c, a, b, why, **k): return [c, a, b, 0.5, why, None, {"nocap": True, **k}]
def snd(pic, at, a, b, sound, why, **k):              # picture `pic` from `at`, sound `sound` a..b
    return [pic, round(at, 3), round(at + b - a, 3), 0.5, why, None, {"nocap": True, "keep": True, "audio": {"id": sound, "at": a}, **k}]
pov = lambda a, b, why, **k: snd(V, a - 0.211, a, b, I, "POV: " + why, **k)
HER = {"x": 0.56, "y": 0.46, "manual": True}
TWO = {"z": [1.18, 1.18], "manual": True, "x": 0.66, "y": 0.44}      # phone at the stall: Tal AND her whole face
P17 = {"z": [1.17, 1.17], "manual": True, "y": 0.42}
beats = [
 # ---- 1. the walk-up
 pov(3.62, 6.32, "Hi, how are you? Are you selling flowers for Shabbat? - Yeah"),
 obs(I, 7.28, 8.95, "I saw that it's written 100% donation", keep=True),
 pov(10.48, 13.98, "What is this money being donated for? - For my family", z=[1.35, 1.35], **HER),
 obs(I, 18.42, 20.02, "Can I ask what happened?", keep=True, **TWO),
 pov(21.18, 23.52, "My family was murdered by terrorists", z=[1.6, 1.68], **HER),
 pov(25.05, 27.28, "Unfortunately, I lost three generations", z=[1.68, 1.75], **HER),
 snd(POSTER, 4.9, 27.40, 32.95, I, "her family on the stall poster: My brother was murdered, my sister-in-law and two nieces. One was 18 and the other one was 20."),
 snd(COUPLE, 1.45, 41.52, 44.60, I, "her and her husband: Unfortunately, my husband got sick with cancer"),
 pov(45.20, 48.42, "And we were forced to close our business", z=[1.5, 1.56], **HER),
 obs(I, 51.02, 55.22, "I'm so sorry. What's your name? - Sivan. - I'm Tal. Nice to meet you.", keep=True, **TWO),
 # ---- 2. the gift
 obs(I, 66.78, 68.45, "I want to buy five flowers", keep=True),
 pov(101.42, 107.42, "THE GIFT: I have a thousand shekels for you. - Okay, thank you so much. - This is a donation from me to"),
 obs(I, 109.42, 113.02, "to your family. I'm serious. - Wow", keep=True, **TWO),
 obs(I, 118.22, 125.70, "And I'm going to buy these five flowers, and I want to give them to random people in the market. - Wow. Thank you so much.", keep=True),
 pov(145.38, 147.68, "You want to give them out to people with me? - Sure."),
 # ---- 3. flowers for strangers
 obs(G1, 9.15, 12.30, "Shabbat shalom. It's for you. - For me? - Yeah.", keep=True),
 obs(O, 12.10, 14.95, "the older woman: It's for free? - It's for you. Yeah, it's for Shabbat.", keep=True, boost=[[12.1, 15.0, 4]]),
 obs(G2, 13.18, 20.06, "How did I earn that? - Just because. - Oh my God. Thank you so much.", keep=True),
 snd(V2, 7.02 + 109.759, 7.02, 11.20, M, "POV the man: I wanted to give you flowers for Shabbat. For you, for free."),
 snd(V2, 28.62 + 109.759, 28.62, 32.18, M, "POV the man: So we want to make people happy. - Thank you very much."),
 obs(G1, 22.10, 24.95, "Have you ever done that before? - No, it's the first time.", keep=True),
 # ---- 4. her answers
 obs(Q, 6.25, 7.92, "How does it feel giving out flowers to people?", keep=True),
 obs(Q, 11.52, 17.98, "I feel like my purpose on earth is to spread love and light, seriously.", keep=True),
 obs(BRO, 14.66, 18.60, "My brother was a journalist", keep=True),
 obs(BRO, 21.98, 23.95, "And he wanted peace", keep=True),
 obs(BRO, 25.39, 26.75, "he was murdered", keep=True, z=[1.17, 1.22], manual=True, y=0.40),
 obs(BRO, 30.77, 32.72, "Tal: He wanted peace with Palestinians? - Yeah, of course.", keep=True),
 obs(BRO, 39.92, 44.14, "He truly believed that there is a solution, that people can live together in harmony.", keep=True, z=[1.17, 1.25], manual=True, y=0.40),
 obs(HATE, 20.48, 23.16, "What would you want to tell people that have a lot of hate inside of them?", keep=True),
 obs(HATE, 28.37, 35.08, "Stop for a moment, and think what would happen if you lose your family, what would happen if you lose your friends.", keep=True),
 obs(HATE, 36.97, 45.04, "People are people, people are not governments. Try to spread love and not hate, because it's the only hope that we have for humankind.", keep=True, z=[1.12, 1.22], manual=True, y=0.36),
 # ---- 5. the smile, the hug, the reveal
 obs(H, 5.06, 6.90, "How do you keep smiling with all this?", keep=True),
 obs(H, 12.30, 18.86, "I'm just holding on to the small moments, to the light that my children bring me.", keep=True),
 obs(H, 40.14, 45.88, "I know that a fall down is temporary, and a success is also temporary.", keep=True, **P17),
 obs(H, 50.33, 55.87, "Can I hug you? - Of course. THE HUG: Wow, I'm serious. I really mean this.", keep=True),
 obs(RV, 13.20, 15.88, "I know I just gave you a thousand shekels, and it's not a lot,", keep=True),
 obs(RV, 18.92, 25.38, "THE REVEAL: but I've actually been recording this whole interaction. Seriously. I have a social media page, and I'm going to post it", keep=True, **{**P17, "y": 0.57}),
 obs(RV, 28.70, 32.00, "I can raise you a lot of money to support your family.", keep=True),
 obs(RV, 40.95, 45.75, "END: So you don't need to be selling flowers. - Thank you so much. I truly appreciate it.", keep=True),
]
cfg = {"_brief": "Tal 2026-12-20: Sivan in the POV walk-up style, with the flowers for strangers and her good answers from the NAS STYLE folder. Highest-quality source.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 12,
 "captionStyle": "karaoke", "karaokeCase": "spoken", "karaokeItalic": True, "karaokeOutline": True, "karaokeWords": 3, "capSize": 74,
 "capColor": [252, 254, 0], "capY": 0.66, "captionFix": {"sivan": "Sivan", "tal": "Tal", "shabbat": "Shabbat", "palestinians": "Palestinians", "god": "God"},
 "title": "POV: SHE SELLS FLOWERS 💐\nTO SUPPORT HER FAMILY", "titleStyle": "pill", "titleSize": 50, "titleY": 260, "titleHold": 4.2,
 "out": "SIVAN_POV_V1_RAW.mp4", "beats": beats}
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
R = lambda *r: [{"start": a, "end": b, "text": t} for a, b, t in r]
phrases = {
 I: R((3.77, 4.57, "Hi, how are you?"), (4.73, 6.01, "Are you selling flowers for Shabbat?"), (6.05, 6.13, "Yeah."), (7.39, 8.58, "I saw that it's written 100 percent donation."),
      (10.58, 12.35, "What is this money being donated for?"), (13.25, 13.85, "For my family."), (18.55, 19.87, "Can I ask what happened?"),
      (21.31, 23.44, "My family was murdered by terrorists."), (25.17, 27.12, "Unfortunately, I lost three generations."), (27.50, 28.63, "My brother was murdered,"),
      (28.69, 30.12, "my sister-in-law and two nieces."), (30.98, 32.84, "One was 18 and the other one was 20."), (41.64, 44.48, "Unfortunately, my husband got sick with cancer."),
      (45.32, 48.30, "And we were forced to close our business."), (51.13, 51.72, "I'm so sorry."), (51.88, 52.34, "What's your name?"), (52.65, 53.32, "My name is Sivan."),
      (53.74, 55.10, "I'm Tal. Nice to meet you."), (66.89, 68.32, "I want to buy five flowers."), (101.55, 102.79, "I have a thousand shekels for you."),
      (103.79, 105.45, "Okay, thank you so much."), (105.75, 107.29, "This is a donation from me"), (109.50, 109.98, "to your family."), (110.90, 111.74, "I'm serious."), (112.60, 112.84, "Wow."),
      (118.31, 120.00, "And I'm gonna buy these five flowers,"), (120.88, 121.83, "and I want"), (121.85, 122.33, "to give them to"), (122.35, 123.43, "random people in the market."), (123.45, 124.47, "Wow."), (124.57, 125.58, "Thank you so much."),
      (145.48, 146.77, "You want to give them out to people with me?"), (146.79, 147.57, "Sure.")),
 G1: R((9.28, 9.72, "Shabbat shalom."), (10.18, 10.72, "It's for you."), (11.40, 11.72, "For me?"), (11.96, 12.10, "Yeah."), (22.20, 23.04, "Have you ever done that before?"), (23.44, 24.84, "No, it's the first time.")),
 O: [{"start": a, "end": b, "text": t, "exact": True} for a, b, t in ((12.25, 12.95, "It's for free?"), (13.35, 13.92, "It's for you."), (14.05, 14.90, "Yeah, it's for Shabbat."))],
 G2: R((13.29, 14.69, "How did I earn that?"), (15.05, 16.00, "Just because."), (16.31, 17.37, "Oh my God."), (17.58, 18.20, "This is for you."), (18.78, 20.04, "Thank you so much.")),
 M: [{"start": a, "end": b, "text": t, "exact": True} for a, b, t in ((7.10, 8.45, "I wanted to give you flowers"), (8.45, 9.07, "for Shabbat."), (10.33, 11.05, "For you, for free."), (28.70, 29.87, "So we want to make people happy."), (30.30, 31.55, "Thank you very much."), (31.62, 32.10, "You're welcome."))],
 Q: R((6.28, 7.84, "How does it feel giving out flowers to people?"), (11.59, 13.64, "I feel like my purpose on earth"), (14.24, 16.75, "is to spread love and light,"), (17.27, 17.88, "seriously.")),
 BRO: R((14.76, 18.47, "My brother was a journalist,"), (22.06, 23.65, "And he wanted peace."), (25.44, 26.10, "He was murdered."), (30.80, 31.86, "He wanted peace with Palestinians?"),
        (32.06, 32.64, "Yeah, of course."), (39.98, 42.15, "He truly believed that there is a solution,"), (42.17, 44.00, "that people can live together in harmony.")),
 HATE: R((20.57, 23.04, "What would you want to tell people that have a lot of hate inside of them?"), (28.45, 29.42, "Stop for a moment"), (30.14, 32.78, "and think what would happen if you lose your family,"),
         (33.28, 34.95, "what would happen if you lose your friends."), (37.01, 37.90, "People are people,"), (38.00, 39.24, "people are not governments."), (39.76, 41.52, "And try to spread love and not hate,"),
         (41.60, 44.96, "because it's the only hope that we have for humankind.")),
 H: R((5.16, 6.80, "How do you keep smiling with all this?"), (12.40, 14.94, "I'm just holding on to the small moments,"), (15.30, 16.31, "I gotta say,"), (16.33, 18.74, "to the light that my children bring me."), (40.24, 43.64, "I know that a fall down is temporary,"),
      (44.23, 45.76, "and a success is also temporary."), (50.43, 50.86, "Can I hug you?"), (51.81, 52.36, "Of course."), (53.14, 53.62, "Wow, I'm serious."), (55.20, 55.83, "I really mean this.")),
 RV: R((13.30, 14.78, "I know I just gave you a thousand shekels,"), (14.90, 15.79, "and it's not a lot,"), (19.00, 21.50, "but I've been actually recording this whole interaction."), (22.10, 22.64, "Seriously."),
       (22.84, 23.77, "I have a social media page"), (24.33, 25.30, "and I'm gonna post it."), (28.78, 30.97, "I can raise you a lot of money"), (31.03, 31.89, "to support your family."),
       (41.04, 42.44, "So you don't need to be selling flowers."), (42.46, 43.83, "Thank you so much."), (44.56, 45.40, "I truly appreciate it.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(b[2] - b[1] for b in beats), 1), "s")
