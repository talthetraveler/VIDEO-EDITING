# Writes edit.json for vo-vietnam-hung-hmong-host (vo_build4 spec) and checks every anchor.
# Run: python mk.py   (pure text; no media is touched)
import json, re

V = "A:/COPY 12/Vietnam/iphone clips/"
D = "A:/COPY 12/Vietnam/drone clips/"

text = ("The guy you see here plays an instrument for funerals, and another one for falling in love. "
        "He's a farmer, with cows and chickens, way up in the mountains of northern Vietnam, and two years before I showed up, "
        "he turned his house into a homestay. "
        "He's Hmong, and he's really proud of it. "
        "Like this one, he told me it carries the dead up to heaven, and this tiny one? "
        "It's how two people who are far apart get closer. "
        "At first, it wasn't easy. "
        "But he kept going, and today? "
        "And when I asked him about his purpose in life, he said this. "
        "So, my friend, I think you just reached a few more countries.")

inserts = [
    {"after": "falling in love.", "clip": V + "IMG_8002.MP4", "in": 4.9, "dur": 1.2, "pre": 0.08, "post": 0.1, "db": -3, "caps": [],
     "why": "NATURAL SOUND: the khen itself, loudest stretch of the dance take (RMS -19 to -15 dB at 4.9-6.1). The reference's hook "
            "ends on a hit; ours ends on the real instrument. No speech in the take (Groq returns only a hallucination on it)"},
    {"after": "proud of it.", "clip": V + "IMG_8046.MOV", "in": 31.15, "dur": 4.3, "pre": 0.12, "post": 0.12,
     "caps": [{"t0": 0.1, "t1": 1.95, "text": "The Hmong have their own writing"},
              {"t0": 1.95, "t1": 3.3, "text": "their own language"},
              {"t0": 3.3, "t1": 4.25, "text": "their own music"}],
     "why": "SYNC, Vietnamese, his own words (Rule 0): 'Hmong co chu viet rieng, co ngon ngu rieng, co am nhac rieng' "
            "(Groq vi 31.26-35.02). My translation and Groq's translate endpoint agree on the meaning; native check still owed"},
    {"after": "this tiny one?", "clip": V + "IMG_8007.MOV", "in": 2.4, "dur": 1.0, "pre": 0.05, "post": 0.0, "db": -6, "caps": [],
     "why": "NATURAL SOUND: the mouth-harp twang (RMS rises to -20..-25 dB at 2.4-3.3). Quiet source, so the per-insert loudnorm "
            "will lift room tone with it: CHECK BY EAR"},
    {"chain": True, "clip": V + "IMG_8047.MOV", "in": 38.1, "dur": 2.95, "post": 0.12,
     "caps": [{"t0": 0.05, "t1": 1.2, "text": "The mouth harp"},
              {"t0": 1.2, "t1": 2.9, "text": "known as the messenger of love"}],
     "why": "SYNC, Vietnamese: 'chinh la cai dan moi, la menh danh su gia tinh yeu' (Groq vi 38.16-40.86, heard as "
            "'dam moi ... su gia ty yeu'). Groq's translation says 'drum'; the picture (IMG_8007-8009) is a mouth harp"},
    {"after": "wasn't easy.", "clip": V + "IMG_8045.MOV", "in": 14.3, "dur": 5.55, "pre": 0.12, "post": 0.12,
     "caps": [{"t0": 0.05, "t1": 1.95, "text": "My family didn't understand"},
              {"t0": 1.95, "t1": 3.3, "text": "what tourism was"},
              {"t0": 3.3, "t1": 5.45, "text": "and the village didn't know either"}],
     "why": "SYNC, Vietnamese: 'vi gia dinh khong hieu cai gi goi la du lich va ban lang khong biet cai gi goi la du lich' "
            "(Groq vi on the 6-30.5 s window, 14.38-19.64). The obstacle belongs to him (Rule 0)"},
    {"after": "and today?", "clip": V + "IMG_8045.MOV", "in": 32.9, "dur": 4.05, "pre": 0.12, "post": 0.12,
     "caps": [{"t0": 0.05, "t1": 2.6, "text": "People from almost 34 countries"},
              {"t0": 2.6, "t1": 4.0, "text": "have come here"}],
     "why": "SYNC, Vietnamese: 'moi nguoi tren hau nhu 34 nuoc tren the gioi da toi day' (index transcript; Groq vi 32.98-36.82). "
            "The number stays in HIS mouth because the tense is disputed: Groq's translation made it a future hope ('will come'), "
            "'da toi' reads as past. NATIVE CHECK before posting"},
    {"after": "he said this.", "clip": V + "IMG_8046.MOV", "in": 24.45, "dur": 5.9, "pre": 0.12, "post": 0.12,
     "caps": [{"t0": 0.1, "t1": 1.2, "text": "My goal"},
              {"t0": 1.2, "t1": 4.35, "text": "is to carry Hmong culture"},
              {"t0": 4.35, "t1": 5.8, "text": "all over the world"}],
     "why": "SYNC, Vietnamese: 'toi co muc dich rang toi se song va mang cai nen van hoa cua nguoi Mong ... de di khap the gioi' "
            "(Groq vi 24.56-30.18). His answer to Tal's question 'what do you think a human's purpose is in life'"},
    {"after": "few more countries.", "clip": V + "IMG_8047.MOV", "in": 62.1, "dur": 0.95, "pre": 0.15, "post": 0.1,
     "caps": [{"t0": 0.1, "t1": 0.9, "text": "I'm very happy"}],
     "why": "END, his English, laughing (Groq 62.46-62.90). Tal's 'Why are you happy?' starts 63.22, so out at 63.05. Not the "
            "75.5-81.55 'No money because I very happy' beat already used in interaction-happy-around-the-world"},
]

shots = [
    {"clip": V + "IMG_8004.MOV", "in": 0.5, "x": 0.35,
     "why": "HOOK, frame 0 = his face (the reference opens on the subject's face). Warm night close-up, luma 92"},
    {"at": "plays an instrument for", "clip": V + "IMG_8003.MOV", "in": 4.2, "x": 0.42, "alt": [{"clip": V + "IMG_8002.MP4", "in": 1.0}],
     "why": "'an instrument for funerals': him playing the khen, luma 52"},
    {"at": "and another one for", "clip": V + "IMG_8009.MOV", "in": 4.8, "x": 0.45,
     "why": "'another one for falling in love': mouth-harp close-up, luma 53"},
    {"insert": 0, "clip": V + "IMG_8002.MP4", "in": 4.9, "why": "the khen dance, natural sound"},
    {"at": "He's a farmer", "clip": V + "IMG_8041.MOV", "in": 30.6, "x": 0.0, "y": 0.25, "zoom": 1.5,
     "why": "'He's a farmer, with cows and chickens': him at his table, silent 30.6-33.3 between 'farmer' and 'homestead' (no "
            "lip-flap). No livestock shot: the only 'cows' clip (IMG_8408) is water buffalo somewhere else"},
    {"at": "way up in the", "clip": D + "DJI_0024.MP4", "in": 1.0,
     "why": "'the mountains of northern Vietnam': drone over a stone-house village, luma 91. NOT confirmed as his village"},
    {"at": "and two years before", "clip": V + "IMG_8052.MP4", "in": 0.3,
     "why": "karst valley shot the same day as the interview (IMG_8052 follows 8047), luma 145"},
    {"at": "he turned his house", "clip": V + "IMG_8006.MOV", "in": 3.4, "x": 0.62,
     "why": "'turned his house into a homestay': travelers at his table that night while he dances with the khen. "
            "Motion-blurred; adults only"},
    {"at": "He's Hmong", "clip": V + "IMG_8045.MOV", "in": 1.0, "x": 0.0, "y": 0.55, "zoom": 1.6,
     "why": "identity reveal (reference 15.84 'This is a Buddhist monk' + boom): his face while Tal asks the question (he is silent; "
            "Tal is cropped out)"},
    {"insert": 1, "clip": V + "IMG_8046.MOV", "in": 31.15, "x": 0.0, "y": 0.68, "zoom": 1.6, "why": "SYNC own writing / language / music"},
    {"at": "Like this one", "clip": V + "IMG_8003.MOV", "in": 6.4, "x": 0.42, "alt": [{"clip": V + "IMG_8003.MOV", "in": 1.4}],
     "why": "'Like this one': the khen, luma 44 (alt 55)"},
    {"at": "it carries the dead", "clip": V + "IMG_8119.MOV", "in": 1.0,
     "why": "'up to heaven': cloud pouring over the road, luma 154. Generic northern Vietnam"},
    {"at": "and this tiny one", "clip": V + "IMG_8008.MOV", "in": 7.0, "x": 0.45, "alt": [{"clip": V + "IMG_8007.MOV", "in": 2.5}],
     "why": "'this tiny one': the mouth harp at his lips, luma 62. Only 1.7 s of clip from 7.0: if the shot runs longer, SLIDE "
            "moves 'in' earlier into 33-luma frames, so check"},
    {"insert": 2, "clip": V + "IMG_8007.MOV", "in": 2.4, "x": 0.35, "why": "the twang, natural sound"},
    {"insert": 3, "clip": V + "IMG_8047.MOV", "in": 38.1, "x": 0.5, "y": 0.3, "zoom": 1.15, "why": "SYNC messenger of love"},
    {"at": "It's how two people", "clip": V + "IMG_8009.MOV", "in": 1.0, "x": 0.45, "alt": [{"clip": V + "IMG_8007.MOV", "in": 2.5}],
     "why": "'two people far apart get closer': still the mouth harp (no courtship footage exists), luma 45"},
    {"at": "At first, it", "clip": V + "IMG_8045.MOV", "in": "RUNIN:4", "x": 0.0, "y": 0.55, "zoom": 1.6,
     "why": "his own take runs straight into his sync line (no jump inside the take)"},
    {"insert": 4, "clip": V + "IMG_8045.MOV", "in": 14.3, "x": 0.0, "y": 0.55, "zoom": 1.6, "why": "SYNC family didn't understand tourism"},
    {"at": "But he kept going", "clip": V + "IMG_8002.MP4", "in": 9.0,
     "why": "'he kept going': the khen dance, luma 57 (SDR 720p source, soft)"},
    {"insert": 5, "clip": V + "IMG_8045.MOV", "in": 32.9, "x": 0.0, "y": 0.55, "zoom": 1.6, "why": "SYNC 34 countries"},
    {"at": "And when I asked", "clip": D + "DJI_0983.MP4", "in": 1.0, "why": "mountain road under cloud, luma 76. Generic"},
    {"at": "he said this", "clip": V + "IMG_8046.MOV", "in": "RUNIN:6", "x": 0.0, "y": 0.68, "zoom": 1.6,
     "why": "his take runs into the goal line"},
    {"insert": 6, "clip": V + "IMG_8046.MOV", "in": 24.45, "x": 0.0, "y": 0.68, "zoom": 1.6, "why": "SYNC his goal"},
    {"at": "So, my friend", "clip": V + "IMG_8047.MOV", "in": "RUNIN:7", "x": 0.5, "y": 0.3, "zoom": 1.15,
     "why": "Tal speaks to him; the take (he laughs, gestures) runs into his last line"},
    {"insert": 7, "clip": V + "IMG_8047.MOV", "in": 62.1, "x": 0.5, "y": 0.3, "zoom": 1.15, "why": "END 'I'm very happy'"},
]

spec = {
    "name": "vo-vietnam-hung-hmong-host",
    "format": "narrated-stranger-story (skills/tal-video-editor/formats/narrated-stranger-story.md), from reference yt-XNfhCDX_aQE "
              "(Nas Daily, 'He never eats after 12 pm')",
    "reference": "yt-XNfhCDX_aQE: hook on the subject's face with one surprising fact -> who he is -> HIS own line -> the why -> "
                 "lesson -> sign-off; low hits on reveal cuts, whooshes on section cuts, big-word slams on the key nouns",
    "country_folder": "Vietnam",
    "text": text,
    "look": "",
    "look_note": "Deliberately no builder look: 18 of 25 shots are iPhone HLG (vo_build4 skips 'look' on HDR) and LOOKS A/B/C all "
                 "raise contrast/saturation, the opposite of the reference. Wanted, needs a builder change: the reference's tone "
                 "curve applied after the HDR tone-map on every shot: curves=m='0/0.06 0.25/0.25 0.5/0.5 0.85/0.83 1/0.93' "
                 "(tested on 8047/8004 stills: p1 3->15, p99 251->233). The reference's saturated hero colour is wardrobe, "
                 "not grade: not transferable to this footage",
    "voice_settings": {"stability": 0.22, "similarity_boost": 0.8, "style": 0.6, "use_speaker_boost": True, "speed": 1.2},
    "gap_max": 0.1,
    "gap_in": 0.04,
    "breaths": {},
    "split_vid": 999,
    "split_over": 999,
    "tail": 1.6,
    "cap_y": 1230,
    "cap_size": 56,
    "cap_stroke": 3,
    "cap_words": 3,
    "cap_keys": ["funerals", "love", "farmer", "homestay", "proud", "heaven", "tiny", "closer", "easy", "today", "purpose",
                 "countries", "writing", "language", "music", "messenger", "tourism", "34", "culture", "world", "happy"],
    "cap_key_color": [255, 214, 10],
    "pops": [
        {"at": "funerals", "text": "FUNERALS", "color": "white", "dur": 0.8},
        {"at": "love", "text": "LOVE", "color": "yellow", "dur": 0.8},
        {"at": "Hmong", "text": "HMONG", "color": "white", "dur": 0.9},
        {"at": "heaven", "text": "HEAVEN", "color": "yellow", "dur": 0.8},
    ],
    "pop_hide_caps": True,
    "pop_y": 1230,
    "sfx": [
        {"at": "He's a farmer", "kind": "thud", "db": -10, "off": -0.06, "why": "reference 8.52: low impact on the first cut after the hook"},
        {"at": "He's Hmong", "kind": "thud", "db": -8, "off": -0.06, "why": "reference 15.84: boom on the identity reveal"},
        {"cut": 9, "kind": "thud", "db": -4, "off": -0.02,
         "why": "reference 28.76: the loudest hit (+3.8 dB over the voice) opens the subject's own voice. Index 9 = insert 1 ONLY "
                "if the dark pass drops nothing: check DROPLOG"},
        {"at": "Like this one", "kind": "whoosh", "db": 0, "off": -0.1, "why": "reference 32.76 / 36.76: high whoosh into a new section"},
        {"at": "it carries the dead", "kind": "whoosh", "db": -4, "off": -0.1, "why": "reference 39.52: whoosh on the 'THE MIND!' punch"},
        {"at": "But he kept going", "kind": "whoosh", "db": -2, "off": -0.1, "why": "reference 48.76: whoosh on the turn to the lesson"},
        {"cut": 19, "kind": "thud", "db": -8, "off": -0.02,
         "why": "reference 21.68 (the ATM proof): low hit on the proof, here his '34 countries'. Index 19 = insert 5 if nothing is dropped"},
    ],
    "inserts": inserts,
    "shots": shots,
}


# ---- checks (mirror vo_build4's anchor_in: punctuation-free tokens, first hit wins, so demand exactly one)
def norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


tw = [norm(w) for w in text.split() if norm(w)]


def hits(ph):
    t = [norm(x) for x in ph.split() if norm(x)]
    return [i for i in range(len(tw) - len(t) + 1) if tw[i:i + len(t)] == t]


anchors = ([s["at"] for s in shots if "at" in s] + [e["after"] for e in inserts if "after" in e]
           + [p["at"] for p in spec["pops"]] + [x["at"] for x in spec["sfx"] if "at" in x])
for a in anchors:
    h = hits(a)
    assert len(h) == 1, (a, h)
order = [s["insert"] for s in shots if "insert" in s]
assert order == list(range(len(inserts))), order
pos = {s["insert"]: i for i, s in enumerate(shots) if "insert" in s}
assert pos[1] == 9 and pos[5] == 19, pos
print("VO words", len(tw), "| shots", len(shots), "| inserts", len(inserts), "| live seconds", round(sum(e["dur"] for e in inserts), 2))
json.dump(spec, open("edit.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("wrote edit.json")
