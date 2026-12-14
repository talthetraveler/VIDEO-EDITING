# phrases.py - hand-written caption phrases (film time, <= 3-4 words, his exact words in spoken order), converted to SOURCE
# seconds through the beats -> phrases.json, which phrase-captions reads before any auto phrasing. Why by hand: the auto
# phrases sorted Groq words by start, and Groq's collapsed/overlapping word times scrambled the order ("is we're the world
# currently", "and kids", "to remind that you") and left a 0.24 s caption before UNACCEPTABLE. Every start below is a Groq
# word start on the A-roll (_review/rawwords.json), corrected where a word time collapsed; windows under the red boxes
# and the hook text are left empty (v1.json nocap).
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = [  # film start, film end, text
    (0.00, 0.70, "Assalamu alaikum"), (0.70, 1.84, "and shalom."),      # V3, Tal: captions from frame 1, under the title
    (1.86, 2.30, "This video"), (2.30, 2.84, "is to my"), (2.84, 3.54, "Muslim brothers"), (3.54, 4.10, "and sisters"),
    (7.14, 8.10, "Recently, a mosque"), (8.10, 8.66, "was attacked"), (8.66, 9.18, "by a"),
    (14.45, 15.08, "while trying"), (15.08, 15.82, "to protect"), (15.82, 16.88, "his own community."),
    (17.00, 17.74, "I don't understand"), (17.74, 18.48, "that this is"), (18.48, 19.10, "the world we're"), (19.10, 20.08, "currently living in,"),
    (20.10, 20.58, "where people"), (20.58, 21.34, "are being attacked"), (21.34, 21.96, "because of"), (21.96, 23.04, "their religion."),
    (23.18, 23.68, "We are living"), (23.68, 24.26, "in a world where"),
    (27.26, 27.76, "and it's not"), (27.76, 28.46, "only happening"), (28.46, 29.10, "in America."),
    (29.12, 30.74, "In Nigeria,"), (30.74, 31.66, "Christians are being"), (31.66, 32.32, "murdered."),
    (32.34, 33.00, "And around"), (33.00, 33.90, "the world,"),
    (33.90, 34.78, "Jews are constantly"), (34.78, 35.64, "being attacked"), (35.64, 36.28, "because of"), (36.28, 37.10, "their religion."),
    (37.36, 37.84, "And seeing this"), (37.84, 38.18, "happening"), (38.18, 38.76, "to the Muslim"), (38.76, 39.18, "community"),
    (39.18, 40.06, "breaks my heart"), (40.06, 41.22, "because no one"), (41.22, 42.20, "should be attacked"), (42.20, 43.06, "or hated"),
    (43.06, 43.66, "because of"), (43.66, 44.60, "their religion."),
    (44.70, 45.36, "So I'm using"), (45.36, 46.00, "my social media"), (46.00, 46.96, "platform to speak"), (46.96, 47.56, "against all"),
    (47.56, 48.60, "forms of hatred."),
    (48.76, 49.26, "And I want"), (49.26, 49.74, "to remind my"), (49.74, 50.52, "Muslim brothers"), (50.52, 51.04, "and sisters"),
    (51.04, 51.90, "that I stand"), (51.90, 52.72, "with you."), (52.74, 54.16, "And this hatred is"),
    (55.64, 56.26, "We should have"),
    (58.50, 58.92, "and we should"), (58.92, 59.54, "be fighting for"), (59.54, 60.10, "a better future"), (60.10, 61.00, "for our kids"),
    (61.30, 62.02, "and fighting"), (62.02, 62.72, "for humanity"), (62.72, 63.60, "together."),
    (63.86, 64.34, "I'm sorry"), (64.34, 65.32, "with what's currently"), (65.32, 66.40, "happening and I"), (66.42, 66.86, "needed to make"),
    (66.86, 67.26, "this video"), (67.26, 68.36, "to remind you that"),
    (69.64, 70.60, "Assalamu alaikum."),
]
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
beats = cfg["beats"]; ID = beats[0][0]
starts, t = [], 0.0
for b in beats:
    starts.append(t); t += round((b[2] - b[1]) * 30) / 30
out = []
# a cue ends 2 frames before the next starts: the overlay is inclusive at both ends, and a shared boundary on an exact frame
# showed BOTH captions for one frame (seen in the V1 strips at 20.10, 33.90, 35.60)
F = [(a, min(z, F[i + 1][0] - 0.067) if i + 1 < len(F) else z, t) for i, (a, z, t) in enumerate(F)]
for a, z, txt in F:
    n = max(i for i in range(len(beats)) if starts[i] <= a + 0.001)
    off = beats[n][1] - starts[n]
    out.append({"start": round(a + off, 3), "end": round(min(z, starts[n] + beats[n][2] - beats[n][1] - 0.01) + off, 3), "text": txt, "exact": True})
json.dump({ID: out}, open(os.path.join(P, "phrases.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(out), "phrases")
