# SIVAN V2 - MD Motivator kindness style (Tal 2026-12-20). Writes edit.json + phrases.json.   python projects/sivan-pov-v2/make-edit.py
# V1 (projects/sivan-pov) was rejected: "The Sivan one I didn't like ... copy exactly like how it starts. Like the video, not
# hi, how are you? I want to buy. I saw it's written here donations." References: C8wuIGZOgBX (fruit cups: opens mid-ask on
# the price), DIbgjrNObxf (captions + the intro camera move), DHFKJhWPu1W (the money moment held), DhHAahfCiNw (music),
# DGszM6zOJ1j (camera at the start, the storyline). Recipe: skills/tal-video-editor/formats/pov-kindness-md.md.
#   1 HOOK     the price question, mid-action, yellow caption from frame 0; buy five; 100% donation; "for my family"
#   2 STORY    what happened (music enters on "murdered"), the poster, the husband, the business; her name
#   3 MONEY    "I'm going to buy five flowers" -> ONE unbroken POV shot of the 1,000 shekels and her reaction (16 s)
#   4 PASS IT  give them to strangers -> real hand-outs -> her own words as a yellow voice-over over the montage
#   5 HEART    her dream; how she keeps smiling; the hug; the reveal; "I truly appreciate it"
# Camera moves (whip-in, punch-ins, the slow push on the money) are applied after the build by moves.py, before captions.
# Sync: V091 = IMG_0206 - 0.211 ; V092 = IMG_0220 + 109.759.  Politics stays out (LESSONS-CORE 17).
import glob, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
full = lambda p: os.path.basename(glob.glob("../_frameio/cache/proxies/" + p + "*.mp4")[0])[:-4]
I, V, G1, G2, V2 = map(full, ("8fa2b20c", "cc8c0100", "69d7ae65", "4389e27c", "56935483"))
Q, H, O, RV, M = map(full, ("14e60a8f", "04da4675", "69dfb6ca", "515a19e2", "f6182297"))
HATE, POSTER, COUPLE, G3 = map(full, ("5f7c4862", "6fb5dda7", "c96e780c", "458dd5db"))
def obs(c, a, b, why, **k): return [c, a, b, 0.5, why, None, {"nocap": True, **k}]
def snd(pic, at, a, b, sound, why, **k):              # picture `pic` from `at`, sound `sound` a..b
    return [pic, round(at, 3), round(at + b - a, 3), 0.5, why, None, {"nocap": True, "keep": True, "audio": {"id": sound, "at": a}, **k}]
# A POV beat plays the GLASSES' OWN SOUND (2026-12-21): the observer phone across the stall had Sivan ~15 dB quieter
# (mean -40 vs -25 dB on her "Wow. Wow."), and the speech cleanup then erased her soft "For my family" entirely.
# Times stay written in IMG_0206 (observer) time, as the transcript phrases below are; shifted by the sync here.
pov = lambda a, b, why, **k: [V, round(a - 0.211, 3), round(b - 0.211, 3), 0.5, "POV: " + why, None, {"nocap": True, "keep": True, **k}]
HER = {"x": 0.56, "y": 0.46, "manual": True}
TWO = {"z": [1.18, 1.18], "manual": True, "x": 0.66, "y": 0.44}
P17 = {"z": [1.17, 1.17], "manual": True, "y": 0.42}
beats = [
 # ---- 1. HOOK: mid-ask, like the fruit-cup reel
 pov(55.93, 57.78, "HOOK: How much are you selling a flower for?", z=[1.2, 1.2], **HER),
 pov(58.36, 60.48, "We sell the flower for 45 shekels.", z=[1.3, 1.3], **HER),
 pov(66.80, 68.48, "I want to buy five flowers.", z=[1.2, 1.2], **HER),
 pov(7.30, 8.78, "I saw that it's written 100% donation.", z=[1.3, 1.3], **HER),
 pov(10.48, 13.98, "What is this money being donated for? - For my family.", z=[1.35, 1.35], **HER),
 # ---- 2. STORY
 obs(I, 18.42, 20.02, "Can I ask what happened?", keep=True, **TWO),
 pov(21.18, 23.52, "My family was murdered by terrorists. (music enters)", z=[1.6, 1.68], **HER),
 pov(25.05, 27.28, "Unfortunately, I lost three generations", z=[1.68, 1.75], **HER),
 snd(POSTER, 4.9, 27.40, 32.95, I, "her family on the stall poster: brother, sister-in-law, two nieces, 18 and 20"),
 snd(COUPLE, 1.45, 41.52, 44.60, I, "her and her husband: my husband got sick with cancer"),
 pov(45.20, 48.42, "And we were forced to close our business", z=[1.5, 1.56], **HER),
 # observer picture, GLASSES sound: Sivan's replies are ~15 dB down on the observer phone (her "Wow. Thank you so much"
 # did not survive the cleanup there, 2026-12-21)
 snd(I, 51.02, 51.02 - 0.211, 53.45 - 0.211, V, "I'm so sorry. What's your name? - My name is Sivan.", **TWO),
 # ---- 3. MONEY: one unbroken shot, the cash at the bottom of frame (DHFKJhWPu1W)
 pov(96.95, 100.00, "Okay, Sivan, I'm going to buy five flowers from you."),
 pov(101.42, 117.75, "THE HOLD: I have a thousand shekels for you ... I'm serious. Wow. Wow. I was really touched by your story. This is for you."),
 snd(I, 118.22, 118.22 - 0.211, 125.70 - 0.211, V, "And I'm gonna buy these five flowers, and I want to give them to random people in the market. - Wow. Thank you so much."),
 pov(145.38, 148.25, "You want to give them out to people with me? - Sure."),   # her "Sure" is 147.61-147.81 (glasses energy + whisper medium); 147.68 cut it in half
 # ---- 4. PASS IT ON: real hand-outs, then her words over the montage in yellow
 obs(G1, 9.15, 12.30, "Shabbat shalom. It's for you. - For me? - Yeah.", keep=True),
 obs(O, 12.10, 14.95, "It's for free? - It's for you. Yeah, it's for Shabbat.", keep=True, boost=[[12.1, 15.0, 4]]),
 obs(G2, 13.18, 18.45, "How did I earn that? - Just because. - Oh my God. This is for you.", keep=True),
 snd(V2, 7.02 + 109.759, 7.02, 11.20, M, "POV the man: I wanted to give you flowers for Shabbat. For you, for free."),
 snd(G1, 12.32, 36.95, 41.56, HATE, "VO over the hand-out: People are people, people are not governments. Try to spread love and not hate,"),
 snd(G2, 18.60, 41.56, 45.05, HATE, "VO: because it's the only hope that we have for humankind."),
 snd(G3, 4.00, 11.52, 17.95, Q, "VO over her handing flowers: I feel like my purpose on earth is to spread love and light, seriously."),
 # ---- 5. HEART
 obs(Q, 36.55, 46.35, "What's your dream? - My dream is to see my husband healthy ... and to raise my brother's kid with her.", keep=True),
 obs(H, 5.06, 6.90, "How do you keep smiling with all this?", keep=True),
 obs(H, 12.30, 18.86, "I'm just holding on to the small moments, to the light that my children bring me.", keep=True),
 obs(H, 50.33, 55.87, "Can I hug you? - Of course. THE HUG", keep=True),
 obs(RV, 18.92, 25.38, "THE REVEAL: I've actually been recording this whole interaction ... I'm going to post it", keep=True, **{**P17, "y": 0.57}),
 obs(RV, 28.70, 32.00, "I can raise you a lot of money to support your family.", keep=True),
 obs(RV, 40.95, 45.75, "END: So you don't need to be selling flowers. - Thank you so much. I truly appreciate it.", keep=True),
]
cfg = {"_brief": "Tal 2026-12-20: Sivan again, in the MD Motivator / POV-kindness style: start like C8wuIGZOgBX (mid-ask, no hello), "
                 "their camera moves, music that enters and swells, the money moment held, their captions (DIbgjrNObxf).",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 12,
 "captionStyle": "md", "capSize": 70, "capY": 0.62,
 "captionFix": {"sivan": "Sivan", "tal": "Tal", "shabbat": "Shabbat", "god": "God"},
 # moves.py (after the build, before captions): the MD intro whip-in, punch-ins on the two turn lines, a slow creep on
 # the money hold. "at" = time in the beat's SOUND clip (8fa2b20c), from phrases.json.
 "moves": [{"kind": "whip", "beat": 0, "dur": 0.30},
           {"kind": "punch", "beat": 4, "at": 12.45, "z": 1.2, "cx": .42, "cy": .42},
           {"kind": "punch", "beat": 6, "at": 21.84, "z": 1.15, "cx": .48, "cy": .38},
           # her face on the BUILD film (stills 2026-12-21): x .62-.67 to 41 s, then she swings right handing it back
           {"kind": "push", "beat": 13, "z0": 1.0, "z1": 1.2,
            "path": [[34.1, .62, .44], [41.0, .67, .42], [43.5, .86, .32], [46.0, .95, .28], [50.5, .97, .27]]}],
 # capface-check 2026-12-21: the hand-out montage faces sit at 0.45-0.55 of the frame and the reveal opens on Tal's
 # face low in frame - their captions go below the chins
 "capYAt": [[76.0, 90.8, 0.80], [114.4, 121.6, 0.78]],
 "buildOut": "SIVAN_V2_BUILD_RAW.mp4",
 "out": "SIVAN_V2_BUILD_RAW.mp4", "beats": beats}
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
R = lambda *r: [{"start": a, "end": b, "text": t} for a, b, t in r]
Y = lambda *r: [{"start": a, "end": b, "text": t, "yellow": True} for a, b, t in r]
X = lambda *r: [{"start": a, "end": b, "text": t, "yellow": True, "exact": True} for a, b, t in r]
phrases = {
 I: Y((56.01, 57.60, "How much are you selling a flower for?")) +
    R((58.44, 60.34, "We sell the flower for 45 shekels."), (66.89, 68.32, "I want to buy five flowers..."), (7.39, 8.58, "I saw that it's written 100% donation."),
      (10.58, 12.20, "What is this money being donated for?"), (12.66, 13.30, "For my family..."), (18.55, 19.87, "Can I ask what happened?"),
      (21.31, 23.44, "My family was murdered by terrorists..."), (25.17, 27.12, "Unfortunately, I lost three generations."), (27.50, 28.63, "My brother was murdered,"),
      (28.69, 30.12, "my sister-in-law and two nieces."), (30.98, 32.84, "One was 18 and the other one was 20..."), (41.64, 44.48, "Unfortunately, my husband got sick with cancer."),
      (45.32, 48.30, "And we were forced to close our business..."), (51.13, 51.72, "I'm so sorry."), (51.88, 52.34, "What's your name?"), (52.65, 53.32, "My name is Sivan."),
      (97.07, 97.84, "Okay, Sivan,"), (98.18, 99.83, "I'm going to buy five flowers from you."), (101.55, 102.79, "I have a thousand shekels for you."),
      (103.79, 105.45, "Okay, thank you so much..."), (105.75, 107.29, "This is a donation from me"), (109.52, 109.98, "to your family."), (110.00, 111.74, "I'm serious."),
      (112.60, 112.84, "Wow..."), (113.94, 114.19, "Wow..."), (114.93, 116.35, "I was really touched by your story."), (116.97, 117.65, "This is for you."),
      (118.31, 120.00, "And I'm gonna buy these five flowers,"), (120.85, 123.43, "and I want to give them to random people in the market."), (123.45, 124.47, "Wow..."), (124.57, 125.58, "Thank you so much."),
      (145.48, 146.77, "You want to give them out to people with me?"), (147.60, 148.05, "Sure.")) +
    X((107.45, 109.40, "*Speechless*")),
 G1: R((9.28, 9.72, "Shabbat shalom."), (10.18, 10.72, "It's for you."), (11.40, 11.72, "For me?"), (11.96, 12.10, "Yeah.")),
 O: [{"start": a, "end": b, "text": t, "exact": True} for a, b, t in ((12.25, 12.95, "It's for free?"), (13.35, 13.92, "It's for you."), (14.05, 14.90, "Yeah, it's for Shabbat."))],
 G2: R((13.29, 14.69, "How did I earn that?"), (15.05, 16.00, "Just because."), (16.31, 17.37, "Oh my God."), (17.58, 18.20, "This is for you.")),
 M: [{"start": a, "end": b, "text": t, "exact": True} for a, b, t in ((7.10, 8.45, "I wanted to give you flowers"), (8.45, 9.07, "for Shabbat."), (9.55, 11.05, "For you, for free."))],
 HATE: Y((37.01, 37.90, "People are people,"), (38.00, 39.24, "people are not governments..."), (39.76, 41.52, "Try to spread love and not hate,"),
         (41.60, 43.49, "because it's the only hope"), (43.53, 44.96, "that we have for humankind...")),
 Q: Y((11.59, 13.64, "I feel like my purpose on earth"), (14.24, 16.75, "is to spread love and light,"), (17.27, 17.88, "seriously...")) +
    R((36.80, 37.34, "What's your dream?"), (38.76, 41.15, "My dream is to see my husband healthy,"), (41.53, 43.83, "and to live next to my sister,"), (43.95, 46.22, "and to raise my brother's kid with her...")),
 H: R((5.16, 6.80, "How do you keep smiling with all this?"), (12.40, 14.94, "I'm just holding on to the small moments,"), (15.28, 15.95, "I gotta say,"), (16.33, 18.74, "to the light that my children bring me..."),
      (50.43, 50.86, "Can I hug you?"), (51.81, 52.36, "Of course.")) + X((52.45, 54.40, "*Hugs*")) + R((55.20, 55.83, "I really mean this.")),
 RV: R((19.00, 21.50, "But I've actually been recording this whole interaction."), (22.10, 22.64, "Seriously."),
       (22.84, 23.77, "I have a social media page"), (24.33, 25.30, "and I'm gonna post it."), (28.78, 30.97, "I can raise you a lot of money"), (31.03, 31.89, "to support your family."),
       (41.04, 42.44, "So you don't need to be selling flowers."), (42.46, 43.83, "Thank you so much..."), (44.56, 45.40, "I truly appreciate it.")),
}
phrases[V] = [{**p, "start": round(p["start"] - 0.211, 3), "end": round(p["end"] - 0.211, 3)} for p in phrases[I]]
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(b[2] - b[1] for b in beats), 1), "s")
