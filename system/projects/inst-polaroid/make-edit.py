# INST - instant-camera portraits of strangers on the Tel Aviv promenade. Writes edit.json + phrases.json.
#   python projects/inst-polaroid/make-edit.py
# Frame.io: SOCIAL ACCORDS / SHOT IN ISRAEL / NEEDS TO BE EDITED / INST (38 Insta360 "singular display" exports,
# 3:4, 120 fps). Tal, 2026-11-15: "me going out to people and saying, can I get a picture of you? ... I have this
# Polaroid camera ... their reactions of them smiling" - 9:16, brightened (night), background noise reduced,
# English captions for Arabic and Spanish. Per person, HIS shape: the ask -> 3, 2, 1 -> shutter SFX + the photo
# pops up ~2 s -> "now I'm printing it for you" -> the hand-over -> their smile in slow motion.
#
# V2 (same day). Tal on V1: "there were some u missed ... 6012, 6019, 5927, 5833, 5945" and then, when I started a
# second video for them: "I don't think it's another video. It's just in one video. Just make things faster ...
# best moments." So: ALL NINE people in one film, each cut to the shape above plus ONE best line, slow-mo 1 s of
# picture (2 s on screen) instead of 1.5, the long side-conversations out (Adisalen's wallet + message, the
# family's Spanish answer, the Nigerian woman's "wait and take", the beach guy's "what makes you happy").
# ORDER: his five in his order (Arab man, Adisalen, the older couple, the Colombian family, the Nigerian woman),
# the four I missed placed so no two similar people sit together, and the beach guy LAST - his exchange with Tal
# ("if people started meeting each other, the world would be a better place" - TAL's line, measured ~6 dB louder
# than the guy's "You know it") is the ending.
# Left out, nothing negative: the Nigerian woman's "they are killing Christians" exchange; "Oh shit, Kodak!";
# "Free. Because you're Jewish" (f2cb528f) and "Because you guys are Jewish" (17bf1b8c 39 s) - they read as gifts
# only for Jews. Arabic, Spanish and Amharic ("Konjo") captions are MY translation, not checked by a native speaker.
import glob, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PROX = "../_frameio/cache/proxies/"
def full(p): return os.path.basename(glob.glob(PROX + p + "*.mp4")[0])[:-4]
A = full("ff99545c")   # Arab man: salaam alaikum, the count
AP = full("86cbfe76")  # printing
AH = full("0c4aefa1")  # the hand-over
AS = full("7492707d")  # close smile
D = full("a6bfc188")   # Adisalen
E = full("b18b2b8e")   # Adisalen beaming with the print
O = full("17bf1b8c")   # 6019 the older couple, 38 years together
F = full("e70e86cd")   # family: the ask, the count, welcome home
G = full("4b2142cf")   # family: thank you / welcome to Israel, the smile
N3 = full("81d2cd35")  # Nigerian woman: Nigeria, 1-2-3
N4 = full("f45dfc88")  # printing, beautiful, husband
H1 = full("baf4a538")  # 5945 headscarf: the ask, "Why?", 3-2-1, printing
H2 = full("9b99a5b3")  # 5927 headscarf: the hand-over, Wow nice
E1 = full("f366f501")  # 5900 Ethiopian man: the ask
E2 = full("631f2104")  # 5850 one, two, three
E3 = full("8302b6af")  # 5833 Ethiopia, Konjo, printing
E4 = full("4e0d4fe4")  # 5784 the hand-over, his smile
R1 = full("f2cb528f")  # 5961 man with the beard: the ask, 3-2-1, printing
R3 = full("4b1c8a71")  # 5793 the hand-over, Shabbat shalom
C = full("cfa171d8")   # 6012 beach guy: the snap
C2 = full("20093125")  # 5857 the hand-over
C3 = full("1943158b")  # 5810 the world would be a better place - END
N = {"nocap": True}
def b(cid, t0, t1, why, **k): return [cid, t0, t1, 0.5, why, None, {**N, **k}]
def snap(cid, t0, t1, photo, why, **k): return [cid, t0, t1, 0.5, "SNAP: " + why, None, {**N, "nocue": True, "keep": True, "pop": photo, **k}]
def slow(cid, t0, t1, why, xc=0.5): return [cid, t0, t1, xc, "SLOW-MO: " + why, None, {**N, "nocue": True, "keep": True, "speed": 0.5}]
# V4 (2026-11-15), Tal's notes on V3: "im from nigeria, it got caught off, the audio is wrong, we dont need the wear
# and tear part, lets start with salam alkium, the first guy, dont need the slomo".
#   -> NO SLOW-MO anywhere: a slowed picture plays real-time sound under it, which is the "audio is wrong". Every
#      smile now plays at normal speed with its own sound, usually by letting the hand-over beat run on.
#   -> "I'm from Nigeria" (81d2cd35 2.02-3.1, her voice only ~5 dB over the street) runs straight into Tal's "You're
#      from Nigeria? Nice to meet you" and is lifted 8 dB; the cut at 3.10 had clipped it.
#   -> "wait and take" (he heard "wear and tear") is out.
#   -> The Arab man opens ("salaam alaikum"). Then the couple, the Nigerian woman, the headscarf, Adisalen, the family,
#      the Ethiopian man, the beach guy, the Jewish man with the beard at the end - no two similar people side by side.
N1 = full("87861a6a")  # Nigerian woman: the ask
N2 = full("9638c226")  # "let me remove this"
beats = [
 # V7 (2026-11-20). Tal: "start with like the black women from nigeria, then the last guy, then the muslim guy,
 # then the jewish guy" -> Nigerian woman, the man with the beard (was last), the Arab man, Adisalen; the rest keep
 # their order and the beach guy closes on Tal's "the world would be a better place" line.
 # --- 3. the Nigerian woman, the beach at sunset - with her conversation
 # V5: Tal, "There's only a problem with the audio on the black girl from Nigeria." The denoise was GATING her: she
 # speaks ~5 dB over the beach, and a re-transcription of V4 lost "My birthday" entirely and heard "My husband" as
 # "Oh". Her beats run with NO denoise (denoise 0 on every one, so the ambience does not jump between them) and her
 # answers are lifted.
 b(N1, 5.30, 7.85, "I take pictures of strangers. Can I take a picture of you?", denoise=0),
 b(N2, 4.60, 9.10, "Okay. Wait a minute, let me remove this. Nah, you look beautiful. No, no, let me remove this.", denoise=0),
 b(N3, 0.35, 4.80, "Where are you from? I'm from Nigeria. - You're from Nigeria? Nice to meet you.", boost=[[1.95, 3.12, 10]], denoise=0),
 b(N3, 7.95, 10.60, "Are you ready? One, two, three.", keepOut=True, denoise=0),
 snap(N3, 10.60, 12.60, "photos/3.jpg", "her photo", denoise=0),
 b(N4, 22.10, 24.60, "Look, I'm printing you out a picture. Okay.", denoise=0),
 b(N4, 26.90, 31.10, "When's the last time someone told you you are beautiful? My husband.", boost=[[29.70, 30.55, 8]], denoise=0),
 b(N4, 31.75, 36.55, "When's the last time he told you that? My birthday. - Your birthday? (her answer sits ~5 dB over the beach; Tal's repeat carries it)", boost=[[34.15, 35.40, 10]], denoise=0, keepOut=True),
 b(N4, 43.10, 46.35, "So now I'm going to remind you again. Look how beautiful you are. - Thank you. (she smiles down at her photo)", keepOut=True, denoise=0),
 # --- 9. the man with the beard - "the Jewish guy at the end"
 b(R1, 11.60, 14.53, "Can I make your day a bit better by taking a picture of you?"),
 b(R1, 20.95, 23.50, "Three, two, one.", keepIn=True, keepOut=True),
 snap(R1, 23.50, 25.50, "photos/10.jpg", "him on the planter wall", popY=0.5, popZoom=1.9),
 b(R1, 26.31, 27.86, "I'm going to print it out now."),
 b(R3, 3.09, 12.70, "END: Hi, my brother. This is for you. Wow. Thank you. - grinning - Shabbat shalom. My brother, enjoy. Have a good day."),
 # --- 1. the Arab man, the boardwalk at sunset - HOOK: salaam alaikum
 b(A, 1.90, 5.75, "HOOK: Salaam alaikum, salaam alaikum. I take a photo for you."),
 b(A, 6.00, 7.55, "Wahid... itnein... (one, two)", keepOut=True),
 snap(A, 12.30, 14.30, "photos/2.jpg", "him posing by his cart"),
 b(AP, 1.70, 6.05, "I'm making you a picture, habibi - he laughs and waves - yes, like that", keepOut=True),
 # Tal's hair is over the top of frame from ~6.2 s and over the top third of 0c4aefa1. Tal: "if u need them u can use
 # them or zoom in a way or crop so u cant see the hair" -> zoom aimed LOW (z 1.5 at y 0.68 drops the top 35%).
 b(AP, 6.05, 7.00, "masha'Allah (cropped below the hair)", keepIn=True, keepOut=True, z=[1.35, 1.35], x=0.5, y=0.64),
 # "Thank you, habibi" 4.10-4.70, "goodbye" from 4.85 (level trace). "I don't even say goodbye, just give it to him."
 b(AH, 3.50, 4.80, "the hand-over: Thank you, habibi. (cropped below the hair)", keepIn=True, keepOut=True, z=[1.5, 1.5], x=0.5, y=0.68),
 # --- 5. Adisalen - starts at the peace sign (his ask is under Tal's hair)
 b(D, 12.75, 16.10, "We'll do a peace sign. Three, two, one.", keepOut=True),
 snap(D, 16.10, 18.00, "photos/8.jpg", "the peace sign"),
 b(D, 25.10, 30.10, "Your family's from Ethiopia? Are you Jewish? Yes. My brother, I'm also Jewish."),
 b(D, 40.13, 41.00, "I'm going to give you a gift.", keepIn=True),
 b(E, 9.15, 12.30, "beaming at the print in his hand: my brother. Enjoy. God bless you."),
 # --- 2. the older couple, 38 years together (6019)
 b(O, 3.07, 4.30, "I don't think you're allowed to do that here.", keepIn=True, keepOut=True),
 b(O, 6.67, 13.13, "Allowed what? - To look this beautiful and not let me take a picture of you guys. - We are the beautiful. You guys are amazing.", keepIn=True, keepOut=True),
 b(O, 13.13, 16.00, "Are you guys a couple? Yes. How long have you been together? 38.", keepIn=True),
 # level trace: "Alright, ready" 28.5-29.0, "3" 29.1-29.4, "2" 29.9-30.1, "1" 30.5-30.8
 b(O, 28.42, 30.90, "Alright, ready? 3, 2, 1.", keepIn=True, keepOut=True),
 snap(O, 30.90, 32.90, "photos/7.jpg", "the two of them, arm in arm", popY=0.55, popZoom=1.6),
 b(O, 34.70, 36.60, "Now I'm going to print the picture for you guys."),
 b(O, 116.20, 121.45, "This is for you guys. Wow, thank you very much. - her smile with the print - Thank you."),
 # --- 4. the woman in the blue headscarf
 b(H1, 0.93, 4.10, "Hi, excuse me, sorry. Can I take a picture of you? - Why?"),
 b(H1, 22.50, 24.85, "Three, two, one.", keepIn=True, keepOut=True),
 snap(H1, 24.85, 26.85, "photos/9.jpg", "her by her bags", popY=0.5, popZoom=1.9),
 b(H1, 27.68, 28.90, "I'm gonna print it out now."),
 b(H2, 7.26, 15.95, "This is a picture for you as a gift. Thank you. Look at it. - her face lights up - Wow, nice. You like it? Yes."),
 # --- 6. the Colombian family
 b(F, 3.65, 6.20, "Hi, excuse me, I'm sorry to bother. Can I take a picture of you guys?"),
 # the count is real and in Spanish (level trace + window re-read): uno 32.3, dos 33.4, tres 34.9-35.2
 b(F, 32.20, 35.25, "Uno, dos, tres. (one, two, three)", keepIn=True, keepOut=True),
 snap(F, 35.25, 37.25, "photos/5.jpg", "the three of them posing"),
 b(F, 39.80, 41.85, "Now I'm going to print it for you guys."),
 b(F, 48.80, 52.60, "Is it your first time in Israel? Yes. Welcome home. This is your home."),
 # measured: "Thank you very much" 63.6-64.0, "Welcome to Israel!" 64.3-65.3; 62.2-63.5 is the dad and son smiling
 b(G, 62.20, 65.40, "the dad and his son smiling - Thank you very much. - Welcome to Israel!", keepIn=True, keepOut=True),
 # --- 7. the Ethiopian man on the bench
 b(E1, 4.91, 7.25, "Hey, excuse me brother, can I take a picture of you?"),
 b(E2, 5.80, 8.30, "Okay, ready? One, two, three.", keepOut=True),
 snap(E2, 8.30, 10.30, "photos/4.jpg", "him on the bench", popX=0.47, popY=0.45),
 b(E3, 3.19, 8.30, "Where are you from? Ethiopia. Nice to meet you. Konjo (beautiful)."),
 b(E3, 14.73, 16.11, "I'm printing it out for you.", keepIn=True),
 [E4, 1.53, 4.55, 0.78, "Look at this picture, man. You look beautiful. (he sits at the right edge: crop right)", None, dict(N)],
 [E4, 8.19, 11.40, 0.65, "Have an amazing day. Keep smiling. - his big smile with the print", None, {**N, "keepOut": True}],
 # --- 8. the guy on the beach at dusk
 b(C, 34.20, 36.40, "Alright, I'm going to take a picture of you, man. Are you ready?", keepOut=True),
 snap(C, 36.40, 38.40, "photos/6.jpg", "his thumbs-up on the bench", popX=0.52, popY=0.45),
 b(C, 40.35, 41.70, "I'm going to print the picture for you, man."),
 b(C2, 3.05, 7.55, "People are going to take this and you as an inspiration. This is for you, my brother."),
 b(C3, 1.13, 8.70, "(Tal) I feel like the world is so divided... if people started meeting each other, the world would be a better place, man. - You know it, you know it."),

]
cfg = {"_brief": "Tal 2026-11-15: INST - instant-camera portraits of strangers on the Tel Aviv promenade, sunset to night. Ask -> 3,2,1 -> shutter + the photo pops up ~2 s -> printing -> hand-over -> slow-mo smile. V2: ALL nine people in ONE video, faster, best moments only. Order: the Arab man, Adisalen, the older couple, the Ethiopian man, the Colombian family, the woman in the headscarf, the Nigerian woman, the man with the beard, the guy on the beach. 9:16, brightened, denoised, English captions for Arabic/Spanish (my translation). Nothing negative.",
 "layout": "vertical", "snap": False, "autoFrame": False, "grade": False, "exposure": "lift", "denoise": 10,
 "captionStyle": "classic", "capY": 0.66, "capSize": 108,   # V5: Tal's reference frame, "look at these captions, do this"
 "endText": ["Follow my journey as I spread", "more kindness around the world"],
 "out": "INST_POLAROID_V7_RAW.mp4", "beats": beats}
sys.path.insert(0, "../../scripts"); from tidy_beats import tidy
cfg["beats"] = tidy(beats)
json.dump(cfg, open("edit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def P(*rows): return [r if isinstance(r, dict) else {"start": r[0], "end": r[1], "text": r[2]} for r in rows]
def X(a, z, t): return {"start": a, "end": z, "text": t, "exact": True}   # hand-measured: no snapping
phrases = {
 A: P(X(2.03, 3.25, "Salaam alaikum."), X(3.27, 4.29, "Salaam alaikum."), X(4.36, 5.66, "I take a photo for you."),
      X(6.10, 6.75, "One..."), X(7.00, 7.50, "two...")),
 AP: P(X(1.83, 3.34, "I'm making you a picture, habibi."), X(4.56, 5.74, "Yes, like that."), X(6.10, 6.95, "Masha'Allah!")),
 AH: P(X(4.10, 4.70, "Thank you, habibi.")),
 D: P((1.45, 2.47, "Excuse me, brother, sorry."), (2.98, 3.92, "Can I take a picture of you?"), (4.14, 4.65, "Yes, of course."),
      (4.67, 5.41, "You look amazing."),
      (12.89, 13.66, "We'll do a peace sign."), (14.48, 14.81, "Three,"), (15.17, 15.49, "two,"), (15.84, 15.94, "one!"),
      (25.16, 26.51, "Your family's from Ethiopia?"), (26.67, 26.81, "Yes."), (26.87, 27.36, "Are you Jewish?"), (27.72, 27.92, "Yes."),
      (28.10, 28.52, "My brother."), (29.33, 30.00, "I'm also Jewish."),
      (38.94, 40.10, "I'm printing out a picture for you."), (40.16, 40.88, "I'm going to give you a gift.")),
 O: P((3.19, 4.22, "I don't think you're allowed to do that here."), (6.79, 7.30, "Allowed what?"),
      (7.94, 8.75, "To look this beautiful"), (8.77, 10.16, "and not let me take a picture of you guys."),
      (10.72, 12.16, "We are the beautiful."), (12.26, 13.11, "You guys are amazing."), (13.15, 13.70, "Are you guys a couple?"),
      (14.13, 14.30, "Yes."), (14.46, 15.66, "How long have you been together?"), (15.84, 15.93, "38."),
      (28.54, 29.09, "Alright, ready?"), X(29.12, 29.45, "3,"), X(29.88, 30.15, "2,"), X(30.48, 30.85, "1!"),
      (34.82, 36.46, "Now I'm going to print the picture for you guys."),
      (116.32, 117.12, "This is for you guys."), (118.22, 119.52, "Wow, thank you very much."), (120.95, 121.36, "Thank you.")),
 E: P((9.23, 10.05, "My brother."), (11.11, 11.53, "Enjoy."), (11.55, 12.02, "God bless you.")),
 E1: P((5.03, 5.90, "Hey, excuse me, brother,"), (6.04, 7.00, "can I take a picture of you?")),
 E2: P((5.92, 6.57, "Okay, ready?"), (6.75, 6.93, "One,"), (7.21, 7.53, "two,"), (7.97, 8.24, "three!")),
 E3: P((3.31, 4.38, "Where are you from?"), (5.43, 5.96, "Ethiopia."), (6.02, 6.80, "You're from Ethiopia?"), (6.83, 7.65, "Nice to meet you."),
       (7.69, 8.09, "Konjo! (Beautiful!)"), (14.85, 15.69, "I'm printing it out for you.")),
 E4: P((1.65, 2.61, "Look at this picture, man."), (3.45, 4.29, "You look beautiful."), (4.47, 4.94, "Look at this."),
       (5.20, 5.98, "This is for you, man."), (8.31, 9.10, "Have an amazing day."), (9.12, 9.96, "Keep smiling.")),
 F: P((3.77, 5.04, "Hi, excuse me, I'm sorry to bother."), (5.06, 6.08, "Can I take a picture of you guys?"),
      X(32.30, 32.75, "Uno..."), X(33.40, 33.75, "dos..."), X(34.90, 35.22, "tres!"),
      (39.91, 41.70, "Now I'm going to print it for you guys."),
      (48.89, 50.10, "Is it your first time in Israel?"), (50.20, 50.40, "Yes."), (50.66, 51.24, "Welcome home."), (51.88, 52.52, "This is your home.")),
 G: P(X(63.60, 64.05, "Thank you very much."), X(64.30, 65.30, "Welcome to Israel!")),
 H1: P((1.05, 2.05, "Hi, excuse me, sorry."), (2.63, 3.50, "Can I take a picture of you?"), (3.56, 3.95, "Why?"),
       (22.63, 22.95, "Three,"), (23.61, 23.89, "two,"), X(24.55, 24.85, "one!"), (27.80, 28.64, "I'm gonna print it out now.")),
 H2: P((7.38, 9.32, "This is a picture for you as a gift."), (9.97, 10.32, "Thank you."), (10.85, 11.18, "Look at it."),
       (13.53, 14.12, "Wow, nice!"), (14.52, 14.96, "You like it?"), (15.52, 15.80, "Yes."), (16.69, 16.98, "Amazing.")),
 N3: P((0.47, 1.21, "Where are you from?"), (2.02, 3.05, "I'm from Nigeria."), (3.16, 3.97, "You're from Nigeria?"), (3.99, 4.66, "Nice to meet you."),
       (8.07, 8.49, "Are you ready?"), (9.36, 9.57, "One,"), (10.03, 10.27, "two,"), (10.31, 10.52, "three!")),
 N4: P((22.18, 23.61, "Look, I'm printing you out a picture."),
       (27.02, 29.10, "When's the last time someone told you you are beautiful?"), (29.63, 30.30, "My husband."), (30.32, 30.99, "Your husband?"),
       (31.88, 34.06, "When's the last time he told you that?"), (34.42, 35.05, "My birthday."), (35.63, 36.32, "Your birthday?"),
       (43.23, 44.32, "So now I'm going to remind you again."), (44.32, 45.08, "Look how beautiful you are."), (45.32, 45.63, "Thank you."),
       (46.68, 48.22, "This picture, this is what we call 'wait and take'."), (48.34, 49.71, "When we were small,"), (50.59, 51.30, "in those days.")),
 R1: P((11.72, 14.11, "Can I make your day a bit better by taking a picture of you?"),
       (21.11, 21.41, "Three,"), (22.01, 22.31, "two,"), X(23.22, 23.50, "one!"), (26.43, 27.43, "I'm going to print it out now.")),
 R3: P((3.21, 3.81, "Hi, my brother."), (4.72, 5.34, "This is for you."), (5.78, 6.30, "Wow."), (7.80, 8.32, "Thank you."),
       (9.61, 10.14, "Shabbat shalom."), (10.28, 10.90, "Shabbat shalom."), (11.20, 11.97, "My brother, enjoy."), (12.01, 12.50, "Have a good day.")),
 N1: P((5.42, 6.68, "I take pictures of strangers."), (7.00, 7.71, "Can I take a picture of you?")),
 N2: P((4.74, 5.00, "Okay."), (5.04, 6.98, "Wait a minute, let me remove this."), (7.00, 7.80, "Nah, you look beautiful."), (8.04, 8.98, "No, no, no, let me remove this.")),
 C: P((34.32, 35.52, "Alright, I'm going to take a picture of you, man."), (36.03, 36.36, "Are you ready?"),
      (40.46, 41.56, "I'm going to print the picture for you, man."), (41.76, 42.18, "Thank you."), (42.32, 42.90, "How's your day going?"),
      (43.34, 44.28, "Honestly, amazing.")),
 C2: P((3.18, 4.95, "This right here, people are going to take this"), (5.13, 6.00, "and you as an inspiration."),
       (6.40, 7.41, "This is for you, my brother.")),
 C3: P((1.25, 3.16, "I feel like the world is so divided with social media,"), (3.18, 4.00, "if people just see one side."),
       (4.04, 5.15, "If people started meeting each other,"), (5.51, 6.72, "the world would be a better place, man."),
       (7.28, 7.85, "You know it."), (8.07, 8.53, "You know it."),
       (11.04, 11.45, "My brother."), (11.63, 12.04, "God bless you."), (12.06, 12.22, "Enjoy.")),
}
json.dump(phrases, open("phrases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(beats), "beats", round(sum((x[2] - x[1]) / ((x[6] or {}).get("speed") or 1) for x in beats), 1), "s")
