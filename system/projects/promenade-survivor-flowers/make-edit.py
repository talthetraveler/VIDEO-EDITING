# The promenade chain - a 91-year-old man alone on the Tel Aviv promenade, his hamburger, his flowers,
# Emily, and the stranger who finally takes her flowers. Writes edit.json + phrases.json.
#   python projects/promenade-survivor-flowers/make-edit.py
# Frame.io: SOCIAL ACCORDS / SHOT IN ISRAEL / NEEDS TO BE EDITED / Holocaust. One phone camera.
# HEBREW: his interview (IMG_0364) and the hand-over (IMG_0368, re-transcribed with --language he)
# are captioned in English - MY translation, not checked by a Hebrew speaker.
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MAN = "0078b85d-2b8c-4ab6-a2f5-bc5c5f3a2e3f"  # placeholder, resolved below
import glob
PROX = "../_frameio/cache/proxies/"
def full(p): return os.path.basename(glob.glob(PROX + p + "*.mp4")[0])[:-4]
MAN = full("0078b85d")   # IMG_0364 interview (Hebrew)
GIVE = full("c4f0fd94")  # IMG_0368 hamburger + flowers (Hebrew)
EAT1 = full("52f3456f"); EAT2 = full("6146fa59"); EAT3 = full("5ba331b5")
UP = full("d03eb34d"); WALK = full("bc5288e8"); OFFER = full("d71f4f23")
EMI = full("7462d76a")   # IMG_0395 he gives Emily flowers
TALK = full("f599edd0")  # IMG_0397 Emily's interview
PASS = full("3c23b4d2")  # IMG_0400 another flower, pass it on
NO1 = full("22c2de7c"); NO2 = full("f19d0bf1"); NO3 = full("a5afca77")
YES = full("eff27d1b")   # IMG_0410 the stranger says yes
N = {"nocap": True}
def b(cid, t0, t1, why, **k): return [cid, t0, t1, 0.5, why, None, {**N, **k}]
beats = [
 # V3 (2026-11-17, Tal: "the last one, lets fix it up, so like the first question, whats the hardest thing u been
 # through and how u get over it"): COLD OPEN on Emily's question and answer; her section now answers the second
 # half ("how did you get over it": her friends, the positive things). Cut for length: "Three hours went by" (said
 # twice already) and the first of the two refusals.
 # V4 (2026-11-17, Tal: "nah it wasnt the question to emily, it was the question to the old guy"): the OPENING is
 # his question to the 91-year-old, "What's the hardest thing you've been through and how did you get over it?",
 # his answer (taken from his family at five, Tunisia to Algeria, a Christian monastery) and the follow-up later in
 # the same interview, "and how did you get over it?" - "I didn't do anything special. It all passed on its own."
 # Emily's own question goes back into her section, in order; "How are you holding up?" is cut for length.
 b(MAN, 6.40, 15.40, "OPEN: What's the hardest thing you've been through and how did you get over it? - At five or six I was taken from my family"),
 b(MAN, 16.80, 22.60, "to Algeria, from Tunisia, to a Christian monastery", z=[1.3, 1.3], x=0.46, y=0.33),
 b(MAN, 104.15, 116.40, "So you went through this young - and how did you get over it? - I didn't do anything special. It all passed on its own."),
 # V2 (2026-11-14 review): the hook runs through Tal's "A Coke and a hamburger? - Yes."; the hand-over ends on
 # "Thank you all so much" instead of running into "Okay, there are also chips"; Emily's first thank-you no longer
 # clips into "Can you speak French?"; her quiet lines are lifted; four spoken lines get their caption. In/out: tidy_beats.
 b(MAN, 303.40, 313.30, "HOOK: Anything you feel like eating or drinking right now? - A hamburger. - And to drink? - Coke."),
 b(MAN, 315.90, 325.70, "Two and a half hours ago someone asked me... he never came back", z=[1.3, 1.3], x=0.46, y=0.33),
 b(MAN, 117.20, 128.70, "Saddest thing? - My wife passed a year ago, and now I'm alone."),
 b(MAN, 197.30, 203.70, "What makes you sad? - Being alone. Being alone.", z=[1.3, 1.3], x=0.46, y=0.33),
 b(MAN, 204.75, 210.35, "I live alone, and no one comes to see how I am"),
 b(GIVE, 27.95, 45.74, "THE HAND-OVER: you said you wanted a hamburger - and these are flowers - give them to someone"),
 # the three silent shots: the lapel mics hear almost nothing here (-39 dB against -14 for speech), so the film fell
 # to near-silence for 8 s. No denoise on them, so the promenade is heard under them (-45 dB became about -30; +12 dB on top was too much, -16).
 b(EAT1, 3.00, 6.00, "eating", nocue=True, denoise=0),
 b(UP, 2.00, 5.20, "he gets up on his cane", nocue=True, denoise=0),
 b(WALK, 3.00, 5.40, "walking the promenade with the flowers", nocue=True, denoise=0),
 b(OFFER, 3.80, 7.20, "Excuse me, excuse me, please"),
 b(EMI, 11.90, 13.24, "Emily: Thank you so much", boost=[[11.9, 13.3, 6]]),
 # CORRECTED 2026-11-14: the caption here read "Wow, he's a Holocaust survivor." Nobody says that. It came from an
 # English-forced transcript of a HEBREW line; two Hebrew re-reads give "aba sheli niftar lifnei kama yamim" -
 # "my dad passed away a few days ago", which is what her interview then says in English.
 b(EMI, 21.60, 29.05, "Emily, in Hebrew: Thank you, you did a mitzvah. My dad passed away a few days ago.", boost=[[21.6, 29.1, 4]], keepOut=True),
 b(EMI, 47.00, 52.95, "What's your name? - Emily."),
 b(EMI, 67.75, 76.60, "You look good. - Yes, I'm 91. - I'm 26."),
 b(TALK, 39.00, 49.00, "How did you feel when he gave you the flowers? - something told him to stop me, he knew I needed it"),
 b(TALK, 50.95, 55.05, "Maybe it was my dad intervening, and my mom."),
 b(TALK, 55.75, 63.95, "What's the hardest thing you've been through and how did you get over it? - Losing my mom... my dad last week."),
 b(TALK, 174.85, 177.25, "HOW SHE GETS OVER IT: Try to focus on the positive things,"),
 b(TALK, 180.25, 184.62, "I feel so lucky that I have such a good friend that flew in from Chicago to be with me.", z=[1.2, 1.2], x=0.5, y=0.4),
 b(PASS, 1.70, 9.30, "another flower: give it to make someone else happy. Spread the kindness."),
 b(NO3, 0.00, 4.60, "Do you want flowers? For free. - No one wants flowers."),
 b(YES, 0.00, 8.10, "Want flowers for free? - Yes! - You don't know how many people said no", z=[1.4, 1.4], x=0.42, y=0.45),
 b(YES, 24.10, 34.10, "Oh, thank you. I love you. God bless you. - Can I give you a hug? Yes.", z=[1.4, 1.4], x=0.38, y=0.45, keepOut=True),
 b(TALK, 287.85, 292.20, "END: And the world needs more kindness. - Yeah. (held so the end card can be read)", keepOut=True),
]
cfg = {"_brief": "Tal 2026-11-14: make good edits from NEEDS TO BE EDITED, nothing scripted (no NAS-style). PROMENADE / 'Holocaust' folder: a real chain of kindness. A 91-year-old man alone on the promenade wants a hamburger and a Coke (someone promised 3 hours ago and never came); it is brought with flowers to give away; he walks the promenade and gives them to Emily, who buried her dad last week; she gets turned down until a stranger says yes. Hebrew captions are my translation (unverified). Under 3 minutes, faster hand-outs (his Sivan notes). Captions in his look; no title, no music.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "denoise": 10, "captionStyle": "classic", "capY": 0.66, "capSize": 108,   # 2026-11-16 Tal: "do the captions similar to this one" (INST classic look)
 "endText": ["Follow our journey as we spread", "kindness and positivity"],
 "out": "PROMENADE_V4_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows): return [r if isinstance(r, dict) else {"start": r[0], "end": r[1], "text": r[2]} for r in rows]
def X(*rows): return [{"start": a, "end": z, "text": t, "exact": True} for a, z, t in rows]   # hand-measured: no snapping
phrases = {
 MAN: P((303.57, 306.81, "Is there anything you feel like eating or drinking right now?"),
        (308.09, 308.89, "Right now? A hamburger."), (309.65, 310.67, "And what do you want to drink?"), (311.21, 311.71, "Coke."), (311.85, 312.56, "A Coke and a hamburger?"), (312.95, 313.24, "Yes."),
        (316.05, 318.23, "About two and a half hours ago,"), (318.85, 320.73, "someone asked me if I wanted something."),
        (321.62, 324.05, "I told him: a Coke and a hamburger."), (324.65, 325.49, "He never came back."),
        (331.46, 332.42, "Three hours went by."), (332.91, 333.55, "He brought nothing."),
        (6.48, 8.67, "What's the hardest thing you've been through"), (8.83, 10.18, "and how did you get over it?"),
        (11.70, 13.03, "When I was five or six,"), (14.17, 15.22, "I was taken from my family"),
        (16.91, 19.32, "and sent from Tunisia to Algeria,"), (21.25, 22.38, "to a Christian monastery."),
        (104.30, 106.21, "So you went through this from a young age,"), (106.75, 107.90, "and how did you get over it?"),
        (109.54, 110.65, "I got over it."), (111.51, 114.17, "I didn't do anything special."), (114.74, 116.06, "It all passed on its own."),
        (117.34, 121.42, "And what's the saddest thing that happened in your life?"),
        (122.42, 124.85, "My wife passed away a year ago,"), (125.99, 128.48, "and now I'm alone."),
        (197.41, 198.44, "And what makes you sad?"), (199.49, 202.30, "Being alone."), (203.12, 203.49, "Being alone."),
        (204.85, 206.01, "I live alone,"), (206.70, 210.13, "and no one comes to see how I am.")),
 GIVE: P((28.13, 28.98, "You said you wanted a hamburger."), (29.18, 29.83, "And these are flowers."),
         (32.66, 33.29, "What will I do with them?"), (33.88, 37.88, "You said it's sad being alone."),
         (38.60, 41.52, "So now take these flowers and give them to someone."),
         (42.12, 43.46, "Oh, wonderful!"), (43.74, 43.91, "Yes."), (44.68, 45.64, "Thank you all so much.")),
 OFFER: P((4.43, 6.88, "Excuse me, excuse me, please.")),
 EMI: P((12.22, 13.22, "Thank you so much."), (21.74, 23.97, "Thank you, you did a mitzvah."), {"start": 25.70, "end": 27.55, "text": "My dad passed away", "exact": True}, {"start": 28.05, "end": 28.95, "text": "a few days ago.", "exact": True},
        (47.10, 48.23, "What's your name?"), (49.16, 49.57, "Emily."), (50.59, 51.92, "My name is Emily."), (52.37, 52.84, "Emily!"),
        (67.83, 69.76, "Wow. You look good."), (70.20, 70.71, "Yes, I'm 91."), (72.08, 73.33, "Oh my God. 91."), (74.67, 75.70, "I'm 26."), (76.06, 76.46, "He's 91.")),
 TALK: P((39.08, 41.54, "How did you feel when he gave you the flowers?"),
         (42.42, 46.81, "I felt like something told him to stop me"), (46.93, 48.88, "because he knew that I needed it."),
         (51.04, 54.26, "Maybe it was my dad intervening,"), (54.30, 54.92, "and my mom."),
         (55.88, 57.79, "What's the hardest thing you've been through"), (57.81, 58.54, "and how did you get over it?"),
         (59.65, 61.52, "Losing my mom a year and a half ago,"), (61.68, 63.68, "and then losing my dad last week."),
         (65.88, 66.43, "How are you holding up?"), (67.78, 68.48, "It's not easy."), (68.76, 70.14, "I think I'm getting through it."),
         (70.22, 71.88, "Somehow they're giving me power."),
         (174.92, 177.13, "Try to focus on the positive things."),
         (180.32, 181.81, "I feel so lucky that I have"), (181.93, 182.77, "such a good friend"), (182.81, 184.56, "that flew in from Chicago to be with me."),
         (287.92, 289.76, "And the world needs more kindness."), (290.30, 291.40, "Yeah.")),
 PASS: P((1.83, 3.24, "I'm going to give you another flower,"), (3.60, 5.34, "and you're going to give it to make someone else happy."),
         (5.50, 6.60, "Okay, beautiful."), (6.72, 7.58, "Like a random stranger."), (8.48, 9.07, "Spread the kindness.")),
 NO1: P((5.80, 6.75, "Do you want? Just to give it."), (6.77, 7.80, "I'm not selling it to you."), (8.00, 9.36, "Do you want flowers?")),
 NO2: P((0.04, 2.12, "I'm not selling, do you just want flowers?"), (2.50, 3.54, "Please take them."), (3.92, 6.18, "No one wants to take them.")),
 NO3: P((0.00, 0.72, "Do you want flowers?"), (1.01, 2.30, "For free, for free."), (2.86, 4.46, "No, no one wants flowers.")),
 YES: P((0.02, 1.78, "Want flowers? For free, for free."), (3.25, 3.65, "Yes!"), (4.87, 7.43, "You don't know how many people said no."),
        (24.20, 25.32, "Oh, thank you."), (25.47, 26.29, "I love you."), {"start": 28.25, "end": 29.60, "text": "God bless you.", "exact": True}, # from here the cached times run ~0.7 s early (level trace + window re-read): measured
        {"start": 29.80, "end": 31.30, "text": "But what's the catch?", "exact": True}, {"start": 31.60, "end": 32.45, "text": "Give me a hug.", "exact": True},
        {"start": 32.60, "end": 33.50, "text": "Can I give you a hug?", "exact": True}, {"start": 33.55, "end": 34.05, "text": "Yes.", "exact": True}),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum(x[2] - x[1] for x in beats), 1), "s")
