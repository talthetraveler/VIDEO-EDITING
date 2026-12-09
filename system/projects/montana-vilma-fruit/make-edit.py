# Montana buys Vilma's whole fruit cart (Hollywood) - writes edit.json + phrases.json.
#   python projects/montana-vilma-fruit/make-edit.py
# Frame.io: SOCIAL ACCORDS / SHOT IN AMERICA. MONTANA / NEEDS TO BE EDITED / HUG VIDEO, IMG_6568 + IMG_6569.
# One phone camera, real interaction. Vilma answers in Spanish off-mic in places; only what is clearly
# audible is captioned ("Cuantos por todos" etc. stay as said).
import glob, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PROX = "../_frameio/cache/proxies/"
def full(p): return os.path.basename(glob.glob(PROX + p + "*.mp4")[0])[:-4]
A = full("4511a7a0")   # IMG_6568 the ask, the money
B = full("aec16e25")   # IMG_6569 handing out the fruit
N = {"nocap": True}
def b(cid, t0, t1, why, **k): return [cid, t0, t1, 0.5, why, None, {**N, **k}]
beats = [
 # V2 (2026-11-14 review, "make sure they're all perfect"): opens straight on the question (the old in-point had
 # "And" + 0.9 s of nothing); the false start "pass them out to me?" is cut; the hand-out beat that was 20 dB
 # quiet over a passer-by is gone; the two stretches where a shirt / a straw hat fills the lens are cut or covered;
 # the ending now runs through "Muchas gracias", the hug and "Thank you so much". In/out points: tidy_beats.
 b(A, 20.35, 25.00, "HOOK: How much is it if I wanted to get all of these?"),
 b(A, 50.42, 52.62, "$298. - $298?"),
 b(A, 52.82, 55.46, "Okay, and if I buy them, I'll let you keep some."),
 b(A, 56.80, 61.75, "Will you pass them out with me to strangers? For free.", z=[1.22, 1.22], x=0.45, y=0.5),
 b(A, 65.22, 68.05, "You'll do it with me? - Okay."),
 b(A, 70.32, 73.00, "Where are you from? Guatemala."),
 b(A, 83.95, 86.70, "Do you have kids? How many?"),
 b(A, 102.88, 115.05, "Wow, and you work to take care of them all? You are an amazing mother. This is for you. - counting the money"),
 b(A, 121.92, 135.05, "I'm only going to take a few - keep the rest - take care of your family"),
 b(A, 139.22, 143.00, "I'll take one of each - and you'll pass it out with me? Yeah."),
 b(B, 9.40, 14.55, "All right, thank you. For you. - For me? - Yes. - I'll take it, thank you."),
 b(B, 20.52, 30.60, "Do you guys want any for free? Fresh fruit. She made it herself."),
 b(B, 47.88, 51.30, "Free fruit, free fruit."),
 # denoise 0: on this 2 s beat the denoiser took the voice down with the street (-46 dB in the beat file against
 # -32 in the source; every other beat comes out ABOVE its source)
 b(B, 54.02, 56.00, "Pomegranate, there you go.", denoise=0),
 b(B, 58.90, 68.05, "Yay, we did it! (the hug) You promised you're going to use that money and take care of your kids? Yes.", keepIn=True),
 b(B, 84.48, 89.85, "How many days a week are you here? Every day."),
 b(B, 97.72, 100.90, "Wow. You are amazing. Such a hard", keepOut=True),
 # 100.95-102.55: a hand with coupons, then a straw hat, fill the lens. Same two people, same framing, from 1.7 s
 # earlier (Montana has her back to the camera, so no lips to mismatch), under the real sound.
 [B, 98.50, 100.20, 0.5, "COVER for the blocked lens: worker. You deserve all the", None, {**N, "keep": True, "audio": {"id": B, "at": 100.90}}],
 # the cached word times run ~0.9 s LATE from 104 s on (window re-reads + level trace): measured times below
 b(B, 102.60, 108.12, "END: blessings in the world. - Muchas gracias. - the hug - Thank you so much. Have an amazing day. - Gracias.", keepIn=True, keepOut=True),
]
cfg = {"_brief": "Tal 2026-11-14: 'There are many videos in the social [accords] that you can do. Also shot in America...' AMERICA / HUG VIDEO contains this complete kindness story: Montana asks a Hollywood fruit vendor (Vilma, Guatemala, mother) the price of the whole cart, pays $298, lets her keep it, and they hand the fruit out free together. Real, unscripted. Same shape as Sivan: the ask, who she is, the gift, the giving, the payoff. Captions in his look; no title, no music.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10, "captionStyle": "classic", "capY": 0.66, "capSize": 108,   # 2026-11-16 Tal: "do the captions similar to this one" (INST classic look)
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "VILMA_FRUIT_V2_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows): return [r if isinstance(r, dict) else {"start": r[0], "end": r[1], "text": r[2]} for r in rows]
def X(a, z, t): return {"start": a, "end": z, "text": t, "exact": True}   # hand-measured: no snapping
phrases = {
 A: P((20.47, 23.22, "How much is it if I wanted to get all of these?"), (23.38, 23.58, "Yes."), (24.02, 24.96, "How much for all of these?"),
      (50.54, 50.82, "$298."), (51.82, 52.16, "$298?"),
      (52.92, 55.42, "Okay, and if I buy them, I'll let you keep some."),
      (56.92, 58.56, "Will you pass them out with me to strangers?"), (59.64, 60.58, "We'll give them to strangers?"), (61.30, 61.57, "For free."),
      (65.31, 65.92, "You'll do it with me?"), (66.83, 67.84, "Yeah? Okay."),
      (70.41, 71.16, "Where are you from?"), (71.84, 72.86, "Guatemala."),
      (84.05, 85.36, "Do you have any kids?"), (86.10, 86.40, "How many?"), (87.22, 89.21, "Wow, girls, boys?"),
      (103.00, 105.70, "Wow, and you work to take care of them all?"), (106.62, 109.75, "Wow, you are an amazing mother."),
      (109.77, 111.46, "Okay, this is for you."), (112.00, 113.17, "100, 20, 40,"), (113.55, 114.87, "60, 80."),
      (122.02, 122.92, "There's 280."), (123.89, 127.22, "Okay, but I'm only going to take a few,"),
      (127.30, 129.38, "and I want you to keep the rest for you."), (132.01, 134.90, "I want you to take the rest and take care of your family."),
      (139.32, 140.14, "I'll take one of each."), (140.73, 141.80, "And then you'll pass it out with me?"), (142.36, 142.91, "Yeah. Okay.")),
 B: P((9.49, 11.11, "All right, thank you. For you, for you."), (11.82, 12.50, "For me?"), (12.70, 12.89, "Yes."), (13.12, 14.46, "I'll take it. Thank you."),
      (20.62, 22.40, "Do you guys want any for free?"), (23.38, 24.42, "Thank you, thank you, thank you."),
      (24.72, 27.20, "It's fresh fruit. Fresh fruit is amazing."), (27.40, 30.50, "She made it herself."),
      (47.98, 51.13, "Free fruit, free fruit."),
      (54.14, 55.54, "Pomegranate, there you go."), (56.24, 58.84, "Have a great day."), (59.44, 60.66, "Yay, we did it!"), (60.82, 61.40, "Thank you, lady."),
      (62.22, 64.82, "But you promised you're going to use that money and take care of your kids?"), (65.13, 65.26, "Yes?"),
      (66.38, 66.76, "You promised?"), (67.12, 67.84, "Yes."),
      (84.58, 85.82, "How many days a week are you here?"), X(86.25, 87.60, "Every day."), (88.95, 89.74, "Every day you're here."),
      # from 99 s to the end the cached times run 0.4-0.9 s late: measured from the level trace + window re-reads
      X(98.00, 98.95, "Wow. You are amazing."), X(99.35, 100.35, "Such a hard worker."), X(101.35, 103.05, "You deserve all the blessings in the world."),
      X(103.40, 104.15, "Muchas gracias."), X(104.95, 105.90, "Thank you so much."), X(106.10, 107.00, "Have an amazing day."), X(107.40, 108.00, "Gracias.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(x[2] - x[1] for x in beats), 1), "s")
