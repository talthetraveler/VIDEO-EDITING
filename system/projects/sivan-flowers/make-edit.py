# Sivan - the flower stand. Writes edit.json + phrases.json.   python projects/sivan-flowers/make-edit.py
# Two cameras: IMG_* = phone on lapel mics (the SOUND, and the observer angle), VID_* = Tal's glasses (POV picture).
# Measured sync (audio envelope cross-correlation): IMG_0206 = VID_091 + 0.210 s ; VID_092 = IMG_0217 + 8.702 s.
import glob, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PROX = "../_frameio/cache/proxies/"
def full(prefix):
    return os.path.basename(glob.glob(PROX + prefix + "*.mp4")[0])[:-4]
I = full("8fa2b20c"); V = full("cc8c0100")
G1 = full("69d7ae65"); G2 = full("4389e27c"); V2 = full("56935483")
Q = full("14e60a8f"); H = full("04da4675"); O = full("69dfb6ca"); RV = full("515a19e2")
N = {"nocap": True}
def obs(cid, t0, t1, why, **k):
    return [cid, t0, t1, 0.5, why, None, {**N, **k}]
def pov(t0, t1, why, **k):      # glasses picture over the phone's sound
    return [V, round(t0 - 0.21, 3), round(t1 - 0.21, 3), 0.5, "POV: " + why, None, {**N, "audio": {"id": I, "at": t0}, **k}]
def pov2(t0, t1, why, **k):
    return [V2, round(t0 + 8.702, 3), round(t1 + 8.702, 3), 0.5, "POV: " + why, None, {**N, "audio": {"id": G2, "at": t0}, **k}]
FACE = {"x": 0.47, "y": 0.40}
beats = [
 # V2 - Tal's notes 2026-11-14: open on the glasses walking in; switch angles; faster hand-outs + the older
 # woman; less "overwhelmed"; "give them out to people with me" on the glasses; reveal after the hug; < 3:00.
 # V3 (2026-11-14 review): walk-in cut from 2.6 s to 1.3 s before "Hi"; Sivan's "Wow, thank you so much" was clipped
 # mid-"wow" and now plays out; the older woman was never on screen (the beat showed Sivan's back) - her picture is
 # now under her own words; the two-camera pair at "Just because / Oh my God" overlapped 0.16 s (a doubled "Oh");
 # Sivan's quiet lines are lifted; the ending runs to "I truly appreciate it". In/out points: tidy_beats.
 pov(2.46, 8.95, "HOOK on the glasses: walking in - Hi, how are you? Are you selling flowers for Shabbat? 100% donation", keepIn=True),
 obs(I, 10.46, 20.15, "phone: What is this money donated for? For my family. You set up this stand...? Can I ask what happened?"),
 pov(21.27, 30.55, "My family was murdered by terrorists. I lost three generations.", z=[1.2, 1.38], boost=[[20.8, 30.6, 5]], keepIn=True, **FACE),
 obs(I, 41.52, 48.52, "my husband got sick with cancer, we were forced to close our business", boost=[[41.4, 48.5, 5]]),
 pov(48.50, 55.40, "I'm so sorry. What's your name? Sivan. I'm Tal.", z=[1.3, 1.3], **FACE),
 obs(I, 66.75, 68.74, "I want to buy five flowers", z=[1.15, 1.15]),
 pov(93.46, 95.22, "So it's 225 shekels, please", z=[1.2, 1.2], boost=[[93.1, 95.4, 8]], **FACE),
 pov(101.43, 114.55, "THE GIFT: I have a thousand shekels for you - a donation from me to your family - Wow"),
 obs(I, 114.81, 125.60, "phone: touched by your story; five flowers for random people in the market - Wow, thank you so much"),
 pov(145.36, 148.00, "glasses: You want to give them out to people with me? Sure."),
 obs(G1, 1.38, 5.30, "who are we going to give a flower to today? This lady."),
 obs(G1, 6.28, 12.20, "Hey - Shabbat shalom, it's for you - For me? - Yeah"),
 # her words are said while the phone is still swinging round to her (0-7 s is blur and Sivan's back); the
 # picture is the 6 s that follow, where she takes the flowers
 # CORRECTED AGAIN the same day: the WORDS in the cached transcript were right and its TIMES were 10 s early.
 # Window re-reads with the language left on auto (English) and the level trace put "It's for free? - It's for you.
 # - Yeah, it's for Shabbat. - You're welcome." at 12.2-16.4 s, exactly while she is on screen. (A re-read FORCED
 # to Hebrew invented "you're special" out of the same sounds - never force a language on a window.)
 obs(O, 10.35, 16.50, "the older woman, flowers in her arms: Shabbat shalom - It's for free? - It's for you. Yeah, it's for Shabbat. - You're welcome.", keep=True),
 obs(G2, 5.12, 8.10, "Shabbat shalom. This is for you."),
 pov2(10.37, 16.35, "her face: How did I earn that? - Just because"),
 obs(G2, 16.19, 20.06, "Oh my God. Thank you so much."),
 obs(G1, 22.08, 29.00, "Have you ever done that before? First time. - make people happy together"),
 obs(Q, 6.26, 7.87, "How does it feel giving out flowers to people?", keepIn=True),
 obs(Q, 10.16, 18.22, "my purpose on earth is to spread love and light"),
 obs(H, 5.04, 7.06, "How do you keep smiling with all this?"),
 obs(H, 12.28, 19.00, "holding on to the small moments, the light my children bring me"),
 obs(H, 40.10, 49.62, "a fall down is temporary, a success is also temporary"),
 obs(Q, 57.93, 59.50, "What is your message to the world?", keepIn=True),
 obs(Q, 63.94, 67.10, "Enjoy the small moments with your loved ones"),
 obs(H, 50.31, 52.62, "Can I hug you? Of course."),
 obs(H, 52.62, 55.86, "THE HUG: Wow, I'm serious. I really mean this."),
 obs(RV, 13.20, 25.40, "THE REVEAL: I just gave you a thousand shekels... but I've been recording this whole interaction. Seriously. I have a social media page and I'm gonna post it"),
 obs(RV, 28.70, 32.05, "I can raise you a lot of money to support your family"),
 obs(RV, 40.95, 45.78, "END: So you don't need to be selling flowers. - Thank you so much. I truly appreciate it.", keepOut=True),
]
cfg = {"_brief": "Tal 2026-11-14: go through NEEDS TO BE EDITED and make a bunch of good edits. SIVAN = the strongest emotional story there: she sells Shabbat flowers to support her family (lost on Oct 7, husband with cancer); Tal gives 1,000 shekels, buys five flowers, they hand them out together. Format two-camera-kindness: glasses POV for her face and the money, phone for Tal at the stall; ONE sound (the phone's lapel mics) under both pictures. Captions in his own look (captionStyle tal, phrase-captions.py). No title card, no music (he supplies music). Preview from proxies.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10, "captionStyle": "classic", "capY": 0.66, "capSize": 108,   # 2026-11-16 Tal: "do the captions similar to this one" (INST classic look)
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "SIVAN_FLOWERS_V3_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows):
    return [{"start": a, "end": b, "text": t} for a, b, t in rows]
def X(*rows): return [{"start": a, "end": z, "text": t, "exact": True} for a, z, t in rows]   # hand-measured: no snapping
phrases = {
 I: P((3.77, 4.57, "Hi, how are you?"), (4.73, 6.13, "Are you selling flowers for Shabbat?"), (7.39, 8.60, "I saw that it's written 100% donation."),
      (10.58, 12.35, "What is this money being donated for?"), (13.25, 13.85, "For my family."),
      (15.32, 17.24, "You set up this stand to raise money for your family?"), (17.44, 17.68, "Yeah."), (18.55, 19.87, "Can I ask what happened?"),
      (21.31, 23.38, "My family was murdered by terrorists."), (25.17, 27.12, "Unfortunately, I lost three generations."),
      (27.50, 28.63, "My brother was murdered,"), (28.69, 30.12, "my sister-in-law and two nieces."),
      (41.64, 44.48, "Unfortunately, my husband got sick with cancer."), (45.32, 48.30, "And we were forced to close our business."),
      (48.60, 50.12, "You had to shut down your business?"), (51.13, 51.72, "I'm so sorry."), (51.88, 52.34, "What's your name?"),
      (52.65, 53.32, "My name is Sivan."), (53.74, 55.10, "I'm Tal. Nice to meet you."),
      (55.58, 57.60, "Wait, so how much are you selling a flower for?"), (58.44, 60.34, "We sell the flower for 45 shekels."),
      (66.89, 68.32, "I want to buy five flowers."), (93.58, 94.90, "So it's 225 shekels, please."),
      (101.55, 102.79, "I have a thousand shekels for you."), (103.79, 105.45, "Okay, thank you so much."),
      (105.75, 107.60, "This is a donation from me"), (109.30, 109.98, "to your family."), (110.90, 111.74, "I'm serious."), (112.60, 114.19, "Wow. Wow."),
      (114.93, 116.35, "I was really touched by your story."), (116.97, 117.65, "This is for you."),
      (118.31, 120.00, "And I'm going to buy these five flowers,"), (121.63, 123.43, "and I want to give them to random people in the market."), (123.45, 124.47, "Wow."), (124.57, 125.58, "Thank you so much."),
      (130.61, 130.95, "Wow."), (131.45, 134.00, "I'm overwhelmed, seriously."),
      (145.48, 146.77, "You want to give them out to people with me?"), (146.79, 147.57, "Sure.")),
 G1: P((1.50, 2.84, "All right, who are we going to give a flower to today?"), (3.20, 3.64, "This lady."), (3.78, 4.96, "This lady? All right, let's do it."),
       (7.19, 8.14, "Hi. Shabbat shalom."), (8.18, 8.76, "Shabbat shalom."), (10.18, 10.72, "It's for you."), (11.40, 11.72, "For me?"), (11.96, 13.10, "Yeah. Shabbat shalom."),
       (13.76, 15.00, "We just want to give you flowers."), (15.76, 16.58, "We want to make you happy."),
       (22.20, 23.04, "Have you ever done that before?"), (23.44, 24.84, "No, it's the first time."),
       (25.48, 27.29, "Because you're going through such a hard moment,"), (27.31, 28.90, "I wanted to go make people happy together."), (30.51, 31.24, "It's really nice.")),
 G2: P((5.24, 6.20, "Shabbat shalom."), (7.13, 7.79, "This is for you."), (10.49, 12.85, "We want to give you flowers for Shabbat."),
       (13.29, 14.69, "How did I earn that?"), (15.05, 16.00, "Just because."), (16.31, 17.37, "Oh my God."), (18.39, 20.04, "Thank you so much."), (20.08, 20.54, "You're welcome."), (20.58, 22.58, "Thank you. It's a pleasure."), (22.62, 22.95, "Shabbat shalom.")),
 Q: P((6.28, 7.84, "How does it feel giving out flowers to people?"), (10.28, 13.64, "I have to say that I feel like my purpose on earth"),
      (14.24, 16.75, "is to spread love and light,"), (17.27, 17.88, "seriously."),
      (29.06, 31.89, "Those people are going to have the flowers on their table,"), (31.95, 33.20, "and it's going to make them happy."),
      (58.00, 59.22, "What is your message to the world?"), (64.06, 66.80, "To enjoy the small moments with your loved ones.")),
 O: X((10.50, 11.15, "Shabbat shalom."), (12.25, 12.95, "It's for free?"), (13.35, 13.92, "It's for you."), (14.05, 14.90, "Yeah, it's for Shabbat."), (15.40, 16.40, "You're welcome.")),
 RV: P((13.30, 14.78, "I know I just gave you a thousand shekels,"), (14.90, 15.79, "and it's not a lot,"),
       (16.45, 18.55, "but I did this just to show my support to you."), (19.00, 21.50, "But I've actually been recording this whole interaction."),
       (22.10, 22.64, "Seriously."), (22.84, 23.77, "I have a social media page,"), (24.33, 25.30, "and I'm going to post it."),
       (28.78, 30.97, "I can raise you a lot of money"), (31.03, 31.89, "to support your family."),
       (41.04, 42.44, "So you don't need to be selling flowers."), (42.46, 43.83, "Thank you so much."), (44.56, 45.40, "I truly appreciate it.")),
 H: P((5.16, 6.80, "How do you keep smiling with all this?"), (12.40, 14.94, "I'm just holding on to the small moments,"),
      (15.30, 18.74, "to the light that my children bring me."),
      (35.94, 38.78, "Even though life hit me hard,"), (40.24, 43.64, "I know that a fall down is temporary,"), (44.23, 45.76, "and a success is also temporary."),
      (46.14, 49.34, "So things could change every moment."), (50.43, 50.86, "Can I hug you?"), (51.81, 52.36, "Of course."), (53.14, 53.62, "Wow, I'm serious."), (55.20, 55.83, "I really mean this.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(x[2] - x[1] for x in beats), 1), "s")
