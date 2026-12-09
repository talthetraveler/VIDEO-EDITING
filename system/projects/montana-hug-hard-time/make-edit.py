# "HUG ME IF YOU ARE GOING THROUGH A HARD TIME" - Montana, blindfolded, Hollywood Walk of Fame.
#   python projects/montana-hug-hard-time/make-edit.py
# Frame.io: SOCIAL ACCORDS / SHOT IN AMERICA. MONTANA / NEEDS TO BE EDITED / HUG VIDEO.
# Two phones: IMG_65xx = locked wide, IMG_73xx = handheld close. Synced by sound (FFT envelope
# cross-correlation) and confirmed on words: IMG_7334 = IMG_6559 - 15.72 s ("I'm proud of you" 12.50 / 28.20,
# "Have a great day" 29.39 / 45.13). Sound always from the wide phone, so it never jumps between mics.
import glob, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PROX = "../_frameio/cache/proxies/"
def full(p): return os.path.basename(glob.glob(PROX + p + "*.mp4")[0])[:-4]
JW = full("02bc517c"); JC = full("f4361cc6")     # Juan wide / close
CH = full("d81aa761")                            # Chrissy (wide)
NG = full("64d3a398")                            # "he's not going through a hard time"
CR = full("d716a96e")                            # Christina
KID = full("4ccd7503")                           # "go get a hug" (close angle)
OFF = 15.72
N = {"nocap": True}
def b(cid, t0, t1, why, **k): return [cid, t0, t1, 0.5, why, None, {**N, **k}]
W = {"z": [1.6, 1.6], "x": 0.47, "y": 0.69}     # wide phone: tight enough that her sign sits ABOVE the caption line
C = {"z": [1.3, 1.3], "x": 0.47, "y": 0.615}   # close phone: same reason
def close(t0, t1, why, **k):  # Juan on the close phone, sound from the wide one
    return [JC, round(t0 - OFF, 3), round(t1 - OFF, 3), 0.5, "CLOSE: " + why, None, {**N, **C, "audio": {"id": JW, "at": t0}, **k}]
beats = [
 # V2 (2026-11-14 review): the first 4.7 s of the old hook was silence under a caption nobody says ("Can I get a
 # hug?" was a transcript guess; the source audio is flat at the floor until 4.8 s) - it now opens 1.5 s before
 # the hug. Captions used to sit ON her sign: every Juan shot is reframed so the sign is above them. Juan's voice
 # was 9 dB under Montana's - his lines are lifted. Christina is one continuous beat through "Thank you for the
 # hug"; the last line no longer clips "thank you". In/out points: tidy_beats.
 b(JW, 3.30, 6.05, "HOOK: blindfolded with the sign, a stranger walks up - Can I get a hug? - Yes, please. - the hug", keepIn=True, boost=[[3.55, 4.55, 9]], **W),
 b(JW, 7.05, 13.05, "How are you? What's going on? What's your name? Juan. How was your day?", **W),
 b(JW, 14.60, 23.80, "It was good so far, but I just went through a heartbreak a couple of days ago... we didn't understand each other anymore", boost=[[14.55, 19.6, 10], [21.4, 24.0, 10]], **W),
 close(26.62, 30.12, "I'm so sorry. I'm proud of you for being out and about"),
 b(JW, 30.12, 42.10, "and trying to have a good day... heartbreak isn't easy... you're going to find someone even more aligned with you", boost=[[35.1, 36.15, 10]], **W),
 close(42.68, 46.75, "I can't see you, but give me a high five. Thank you for the hug."),
 b(NG, 59.90, 66.75, "He wanted to hug you, but he's not going through a hard time. - I would love a hug.", z=[1.6, 1.6], x=0.45, y=0.66),
 b(NG, 79.40, 84.98, "the hug - Thank you so much. You're welcome.", z=[1.6, 1.6], x=0.45, y=0.66),
 b(CR, 110.25, 126.70, "Christina: What's going on in your world? A lot. Want to share? Not today. - I wish it all goes up from here. - Thank you for the hug.", z=[1.6, 1.6], x=0.5, y=0.66, boost=[[111.25, 112.45, 7], [114.15, 115.05, 8], [117.5, 118.85, 7], [124.2, 124.95, 6]]),
 # Chrissy: the cached word times for 174-194 s of this 3.6-minute clip run ~3 s EARLY (window re-reads + the level
 # trace agree): the old "What's going on?" beat was really "Yes, please", and her whole answer was captioned 3 s
 # ahead of her mouth. Times below are measured; one continuous beat; her voice (-40 dB against Montana's -30) lifted.
 b(CH, 181.42, 204.98, "Chrissy: What's going on? - A lot of change in my life... don't know where it will lead me... hope it will come through", z=[1.6, 1.6], x=0.47, y=0.66, keepIn=True, boost=[[182.9, 194.1, 8]]),
 b(CH, 210.12, 215.86, "END: I can't see you, but thank you so much for hugging me. I hope you have a much better day today. Thank you.", z=[1.6, 1.6], x=0.47, y=0.66, keepIn=True),
]
cfg = {"_brief": "Tal 2026-11-14: 'There are many videos in the social [accords] that you can do. Also shot in America...' AMERICA / HUG VIDEO: Montana blindfolded on the Walk of Fame with HUG ME IF YOU ARE GOING THROUGH A HARD TIME. Real strangers, unscripted. Two phones (wide locked + close handheld), cut on the speaker/reaction; sound from the wide phone throughout. Order: Juan (heartbreak) as the hook, the light middle (a kid, a man who is fine but wants a hug), Christina who won't share, Chrissy's big change as the ending. Captions in his look; no title, no music.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10, "captionStyle": "classic", "capY": 0.75, "capSize": 108,   # 2026-11-16 Tal: "do the captions similar to this one" (INST classic look)
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "MONTANA_HUGS_V2_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows): return [r if isinstance(r, dict) else {"start": r[0], "end": r[1], "text": r[2]} for r in rows]
def X(*rows): return [{"start": a, "end": z, "text": t, "exact": True} for a, z, t in rows]   # hand-measured: no snapping
phrases = {
 JW: X((3.72, 4.45, "Can I get a hug?")) + P((4.86, 5.94, "Yes, please."), (7.13, 7.72, "How are you?"), (8.58, 9.34, "What's going on?"),
       (9.46, 9.98, "What's your name?"), (10.39, 10.52, "Juan."), (10.97, 11.55, "Juan? Yeah."), (12.16, 12.94, "How was your day today?"),
       (14.70, 15.51, "It was good so far,"), (15.61, 18.23, "but I just went through a heartbreak"), (18.34, 19.44, "a couple of days ago."),
       (19.70, 20.66, "No, what happened?"), (21.64, 23.62, "We just didn't understand each other anymore."),
       (26.72, 27.42, "I'm so sorry."), (28.20, 29.66, "I'm proud of you for being out and about"), (30.18, 31.24, "and trying to have a good day."),
       (31.86, 33.06, "It's not easy, I know that."), (33.88, 34.74, "Heartbreak isn't easy."), (35.18, 36.06, "Yeah, it is what it is."),
       (36.32, 37.20, "But you're going to get through it,"), (37.24, 39.76, "and you're going to find someone even more aligned with you,"),
       (40.08, 40.98, "and more meant for you."), (41.12, 42.00, "Thank you. I know it."),
       (42.78, 44.32, "I can't see you, but give me a high five."), (45.13, 45.70, "Have a great day."), (45.78, 46.58, "Thank you for the hug.")),
 KID: P((1.15, 2.26, "Do you need a hug?"), (3.55, 3.65, "Yeah."), (11.80, 13.30, "Go get a hug. Go get a hug."), (15.42, 15.89, "Spread joy."),
        (16.60, 17.64, "I can hug my mom.")),
 NG: P((60.00, 62.16, "He wanted to hug you, but he's not going through a hard time."), (62.94, 63.50, "Oh, what happened?"), (64.00, 65.20, "He wanted to hug you, but..."),
       (65.44, 65.98, "I would love to."), (66.12, 66.63, "I would love a hug."),
       (79.48, 80.95, "I'll give you a hug."), (82.53, 83.56, "Thank you so much."), (83.58, 84.40, "You're welcome.")),
 CR: P((110.35, 111.07, "How are you today?"), (111.33, 112.37, "I'm okay. I'm doing good."), (112.67, 113.95, "What's going on in your world?"),
       {"start": 114.25, "end": 115.0, "text": "A lot.", "exact": True}, (115.77, 117.33, "Thank you for that. Do you want to share anything?"), (117.71, 118.81, "No, not today. Thank you, though."), (118.83, 119.34, "No? Okay."),
       (119.47, 121.25, "Well, I wish you a great day today,"), (121.43, 124.13, "and whatever's going on, I wish it all goes up from here."),
       (124.25, 124.89, "Okay. Thank you."), (124.99, 125.61, "Thank you."), (125.85, 126.61, "Thank you for the hug.")),
 CH: X((181.60, 182.25, "What's going on?"), (183.10, 184.40, "A lot of change in my life,"), (184.60, 187.05, "and I don't know where it will lead me."),
       (187.20, 188.80, "There's a lot of questions going on."), (189.10, 191.70, "So I'm just trying to let it pass and continue,"),
       (192.30, 193.95, "and hope that it will come through.")) + P(
       (194.51, 196.14, "Change is one of the scariest things in our life,"), (196.84, 197.87, "whether it's good or bad,"),
       (197.89, 200.56, "but once you get through it, you're going to realize"), (201.11, 202.47, "why you had to go through that change,"),
       (202.51, 204.02, "and it's all going to make sense in the end."), (204.18, 204.92, "I promise you."),
       (210.44, 210.95, "I can't see you,"), (210.97, 212.37, "but thank you so much for hugging me."), (212.69, 213.58, "I hope you have"), (213.60, 214.76, "a much better day today."), (214.80, 215.82, "Thank you. Thank you.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(x[2] - x[1] for x in beats), 1), "s")
