"""mk.py: writes edit.json for vo-top-3-weirdest-sleeps (spec source; edit here, re-run, then queue)."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TEXT = ("These are the three weirdest places I slept while skateboarding across the world. "
        "Number three, a train station floor in China. We missed our train in Beijing, we had no plan, so we just lay down right there. "
        "The police woke us up a couple times, and in the morning we booked a twenty hour train to Xi'an. "
        "Number two, an abandoned house in Oman. I'm hitchhiking at night, this guy picks me up, says he knows where I can sleep, and he brings me here. "
        "And number one, a bench in the Philippines. I hitchhiked ten hours to the very bottom of the country, trying to get to the islands of Balabac, "
        "Wi-Fi from a coin box, and a stranger in a pickup takes me to a village wedding, then says, sleep there, it's safe. "
        "This was the bench. The next morning, a tour guide had one spot left on his boat, and he let me on for a video. "
        "Which one would you sleep in?")
C = 'A:/COPY 12/china/gopro vlog/'
O = 'A:/COPY 12/oman/'
PH = 'A:/COPY 12/PHILLIPINES/phone clips/'
BENCH = PH + '83E03178-1B35-4D9B-A428-37AEC61B2422.MP4'
MAP = 'A:/CLAUDE WORK/reels/shorts/gfx-kit/map-route/out/weird-sleeps-balabac-map.mp4'


def s(at, clip, i, why, **k):
    d = {'clip': clip, 'in': i, 'why': why}
    if at:
        d['at'] = at
    d.update(k)
    return d


def cap(t0, t1, text):
    return {'t0': t0, 't1': t1, 'text': text}


ins = [
    {'after': "lay down right there.", 'clip': C + 'DJI_20250728014227_0075_D.MP4', 'in': 0.3, 'dur': 5.7, 'pre': 0.12, 'post': 0.12,
     'why': "China, his own words on the station floor (Groq 0.45-5.6): 'So we found our bed for tonight. Looks like we're gonna be sleeping on this floor.'",
     'caps': [cap(0.12, 1.6, "So we found"), cap(1.6, 3.6, "our bed for tonight"), cap(3.64, 4.36, "Looks like we're gonna be"), cap(4.36, 5.6, "sleeping on this floor")]},
    {'after': "he brings me here.", 'clip': O + 'iCloud Photos/IMG_5481.MP4', 'in': 10.45, 'dur': 5.5, 'pre': 0.12, 'post': 0.12,
     'why': "Oman, the morning after, his words (Groq 10.56-15.88): 'I slept here, and I'm eating some breakfast that he brought me from a five-star hotel that he works at.'",
     'caps': [cap(0.08, 0.87, "I slept here"), cap(0.87, 1.71, "and I'm eating"), cap(1.71, 2.39, "some breakfast"), cap(2.39, 3.21, "that he brought me"),
              cap(3.21, 4.23, "from a five-star hotel"), cap(4.23, 5.45, "that he works at")]},
    {'after': "sleep there, it's safe.", 'clip': BENCH, 'in': 29.85, 'dur': 6.77, 'pre': 0.12, 'post': 0.12,
     'why': "Philippines, that night, his words (Groq 29.98-36.62): 'So I'm sleeping on a bench tonight in the police, uh, office because that's the only safe place to sleep around here.'",
     'caps': [cap(0.12, 0.59, "So I'm sleeping"), cap(0.59, 1.41, "on a bench tonight"), cap(1.41, 3.71, "in the police office"), cap(3.71, 4.85, "because that's"),
              cap(4.85, 5.53, "the only safe place"), cap(5.53, 6.75, "to sleep around here")]},
]
shots = [
    s(None, C + 'DJI_20250728014227_0075_D.MP4', 18.3, "hook, face: Tal lying on his bags on the Beijing station floor, after 'good night' (not talking)", nosplit=True),
    s("while skateboarding", 'A:/COPY 12/a pakistan/sony videos/C0037.MP4', 9.0, "skating under the Passu cones, Pakistan (C0037 used today at 5.0; this is 9.0)"),
    s("Number three", C + 'DJI_20250728000336_0072_D.MP4', 14.3, "#3: the huge empty station hall at night, Beijing (kung-fu reel used this clip at 8 and 11)"),
    s("We missed our train", C + 'DJI_20250727223655_0067_D.MP4', 5.5, "his phone translation at the ticket office, asking for any train"),
    s("we had no plan", C + 'DJI_20250728001304_0074_D.MP4', 0.4, "Tal from behind, bags and people along the station wall"),
    s("so we just lay", C + 'DJI_20250727230122_0069_D.MP4', 41.0, "his friends sitting on the station floor", x=0.4, nosplit=True),
    {'insert': 0, 'clip': ins[0]['clip'], 'in': ins[0]['in']},
    s("The police woke us", C + 'DJI_20250728001304_0074_D.MP4', 13.6, "the hall at night, people sleeping on the floor at the side", nosplit=True),
    s("a couple times", C + 'DJI_20250727230122_0069_D.MP4', 38.6, "Tal lying on the station floor (mouth closed), friends beside him", x=0.45, nosplit=True),
    s("booked a twenty hour", C + 'DJI_20250728151324_0098_D.MP4', 5.0, "inside the slow train the next afternoon", nosplit=True),
    s("Number two", O + 'iCloud Photos/IMG_5484.MP4', 0.6, "#2: the abandoned house from outside, next morning", nosplit=True),
    s("an abandoned house in", O + 'iCloud Photos/IMG_5480.MP4', 2.3, "inside: the room with the mattress on the floor"),
    s("I'm hitchhiking at night", O + 'gopro vlog/DJI_20250816013607_0481_D.MP4', 2.0, "the stranger driving him at night", x=0.45),
    s("this guy picks me up", O + 'gopro vlog/DJI_20250816013700_0482_D.MP4', 4.0, "the car pulling up to the houses at night"),
    s("says he knows where", O + 'gopro vlog/DJI_20250816013700_0482_D.MP4', 90.0, "the man unlocking the carved door for him"),
    s("and he brings me here", O + 'iCloud Photos/IMG_5480.MP4', 0.3, "the empty abandoned rooms, rubble on the floor"),
    {'insert': 1, 'clip': ins[1]['clip'], 'in': ins[1]['in']},
    s("And number one", PH + 'IMG_1090.JPEG', 0, "#1 face: Tal grinning in the back of a truck, hitchhiking that day (photo)"),
    s("I hitchhiked ten hours", PH + 'IMG_1092.MP4', 2.5, "a hitchhiked tricycle ride that day, Palawan"),
    s("to the very bottom", MAP, 0.0, "GRAPHIC: map-route Puerto Princesa -> Balabac, the bottom of the Philippines; spans to the end of 'islands of Balabac'", gfx=True, nosplit=True, nocaps=True),
    s("Wi-Fi from a coin", BENCH, 19.4, "the lit coin Wi-Fi box he films that night"),
    s("and a stranger in a pickup", PH + 'IMG_1091.JPEG', 0, "Tal in the back of a pickup (photo, same hitchhike day, daytime)"),
    s("to a village wedding", PH + 'IMG_1115.JPEG', 0, "the village wedding that night (photo)"),
    s("then says", PH + 'IMG_1116.JPEG', 0, "face: Tal grinning at the wedding at night (photo)"),
    {'insert': 2, 'clip': ins[2]['clip'], 'in': ins[2]['in']},
    s("This was the bench", PH + 'IMG_1124.JPEG', 0, "PAYOFF: the real bench, his bags in front of it (his photo that night; its live-photo video is black)"),
    s("The next morning", PH + 'IMG_1131.JPEG', 0, "face: Tal grinning outside the same building in the morning sun (photo)"),
    s("one spot left", PH + 'IMG_1136.JPEG', 0, "the pier, boats being loaded (photo)"),
    s("and he let me on", PH + 'IMG_1138.MOV', 0.0, "on the boat over turquoise water (live photo)", nosplit=True),
    s("Which one would you", 'A:/COPY 12/PHILLIPINES/drone/DJI_0176.MP4', 6.5, "end: drone over the clear reef, Balabac (not used in vo-balabac-bluest-water)"),
]
spec = {
    "name": "vo-top-3-weirdest-sleeps", "text": TEXT,
    "voice_settings": {"stability": 0.22, "similarity_boost": 0.8, "style": 0.6, "use_speaker_boost": True, "speed": 1.16},
    "gap_max": 0.6, "gap_in": 0.6, "split_vid": 1.45, "split_over": 2.4,
    "cap_words": 3, "cap_size": 46, "cap_y": 1190, "cap_stroke": 0,
    "hook": "3 WEIRDEST PLACES I SLEPT", "hook_key": "WEIRDEST", "hook_color": "yellow", "tail": 0.6, "breaths": {},
    "pops": [{"at": "Number three", "text": "#3 CHINA", "color": "yellow", "dur": 1.1, "y": 430},
             {"at": "Number two", "text": "#2 OMAN", "color": "yellow", "dur": 1.1, "y": 430},
             {"at": "number one", "text": "#1 PHILIPPINES", "color": "yellow", "dur": 1.2, "y": 430}],
    "sfx": [{"at": "to the very bottom", "file": MAP.replace('.mp4', '.sfx.wav'), "off": -0.06, "db": -4, "len": 3.4}],
    "inserts": ins, "shots": shots, "allow_short": True,
}
json.dump(spec, open('edit.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print(len(TEXT.split()), 'words')
