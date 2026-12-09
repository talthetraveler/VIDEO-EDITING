import json
G = "A:/COPY 12/Jordan q/goprp VLOG/"
M = "A:/COPY 12/Jordan q/Meta ray/"
I = "A:/CLAUDE WORK/frameio-only-dl/Jordan q/iCloud missing originals (Tab, Oct 23 2026)/"
text = ("So I heard that apparently, if you try to skate across Jordan with zero dollars, and a friend you've met three or four times, "
        "you'll message a hundred hotels, and exactly one says yes. It's a hundred and twenty miles away. "
        "So you stick out your thumb. A semi truck takes you ten kilometers, then the police pick you up. "
        "By sunset, nobody is stopping, and the free hotel is still very far away. "
        "Then a family squeezes you into their van, skateboards on your laps, their friends drive you on, and buy you shawarma, drinks and candy. "
        "It's now nine at night. So you flag down a truck to the Dead Sea, and the driver turns out to move race cars. "
        "So instead of the beach, you end up where the Middle East championship keeps its rally cars. "
        "You ask for a ride in one, and somehow, you get it. A driver called Mohammed goes full speed, brakes, then full speed again, just to show you what it can do. "
        "This seems like a great night, until you remember you still have nowhere to sleep. "
        "A stranger drives you down to the beach, pulls into a hotel, and you think this is it, until he decides you're smoking hookah with his friends instead. "
        "So Google Translate does the talking. You ask one of them to host you for the night. He can't. "
        "So at eleven at night, you climb down a dark hill toward the sea, and find your bed. "
        "In the middle of the night, you wake up freezing, and a man who checks the beach for people in trouble helps you start a fire. "
        "Unfortunately, a group nearby keeps shouting, so you barely sleep. "
        "In the morning, you make an important discovery. The beach is basically a hill, and you slept way up on it. "
        "But you're at the lowest point on earth, so you float in the Dead Sea anyway, and come out covered in mud. "
        "Two days in, you finally admit the skateboards have mostly been luggage. "
        "So you throw them in the back of a pickup, heading for Petra, and the driver pops his head out the window. "
        "Just like that, you have a new side quest. And somewhere on that road, you realise the best thing in Jordan was never Petra. "
        "Jordan, where if you act human, everybody's family.")


def cap(a, b, t):
    return dict(t0=a, t1=b, text=t)


ins = [
    {"after": "the police pick you up.", "clip": I + "IMG_4156.mov", "in": 1.80, "dur": 3.15,
     "why": "LIVE 1: Dale in the police car (Groq 1.84-4.94): 'We got picked up by a police, but it's a good police.' Cut before 'so it's going'",
     "caps": [cap(0.04, 2.46, "We got picked up by a police,"), cap(2.46, 3.12, "but it's a good police.")]},
    {"after": "drinks and candy.", "clip": G + "GX011846.MP4", "in": 19.84, "dur": 3.20,
     "why": "LIVE 2: Tal at the night roadside after the drop-off (Groq re-run 19.90-22.98). Starts after Dale's 'listen, listen' (ends 19.84)",
     "caps": [cap(0.04, 1.26, "I got 0% battery,"), cap(1.26, 2.18, "but we're down to sleep anywhere."), cap(2.18, 3.16, "At least we have food.")]},
    {"after": "keeps its rally cars.", "clip": I + "IMG_9886.MOV", "in": 0.0, "dur": 1.60,
     "why": "LIVE 3a: Tal off camera, POV at the lit rally tents (Groq 0.00-1.54)",
     "caps": [cap(0.0, 1.58, "I don't even know how I arrived here.")]},
    {"chain": True, "clip": I + "IMG_9886.MOV", "in": 3.34, "dur": 1.10, "post": 0.15,
     "why": "LIVE 3b: same clip, 'Crazy side quest.' (Groq 3.40-4.94; the 1.9 s of silence between is skipped)",
     "caps": [cap(0.04, 1.08, "Crazy side quest.")]},
    {"after": "what it can do.", "clip": G + "GX011862.MP4", "in": 11.32, "dur": 2.92,
     "why": "LIVE 4: Tal right after the rally-car ride (Groq 11.38-14.20); the earlier 'insane' lines swear",
     "caps": [cap(0.04, 0.76, "Shout out Jordan,"), cap(0.76, 1.92, "crazy adventures always lead"), cap(1.92, 2.90, "to the craziest things.")]},
    {"after": "his friends instead.", "clip": G + "GX011871.MP4", "in": 8.36, "dur": 3.66,
     "why": "LIVE 5 (sound only): Tal at the Dead Sea hookah (Groq 8.40-11.98). Picture = the host (IMG_4190): GX011871 measures luma 13-17. The clip's line at 57 s names a border: not used",
     "caps": [cap(0.04, 2.14, "We don't speak Arabic."), cap(2.14, 3.62, "They don't speak English.")]},
    {"after": "find your bed.", "clip": G + "GX011881.MP4", "in": 16.10, "dur": 1.90,
     "why": "LIVE 6 (sound only): Tal on the beach slope at 23:08 (Groq 16.12-17.94). Picture = the pillow on the dirt (IMG_9902); GX011881 measures luma 1-9",
     "caps": [cap(0.02, 1.07, "It ain't much, okay,"), cap(1.07, 1.88, "but it's honest work.")]},
    {"after": "out the window.", "clip": G + "GX011899.MP4", "in": 6.66, "dur": 2.26,
     "why": "LIVE 7: Tal in the truck bed (Groq 6.60-8.86)",
     "caps": [cap(0.04, 0.42, "and he's like,"), cap(0.42, 2.22, "\"Come to my family's house.\"")]},
]


def s(at, clip, i, why, **k):
    d = {"clip": clip, "in": i, "x": 0.5, "y": 0.5, "zoom": 1.0, "why": why}
    if at:
        d["at"] = at
    d.update(k)
    return d


def ins_shot(j, clip, i, why):
    return {"insert": j, "clip": clip, "in": i, "why": why}


shots = [
    s(None, G + "GX011905.MP4", 27.0, "HOOK: Tal walking down the desert road toward camera, skateboard in hand (luma 113, small in frame, no readable lips)"),
    s("and a friend you've", G + "GX011905.MP4", 22.0, "Dale skating away down the same road (luma 115)"),
    s("you'll message a hundred", G + "GX011828.MP4", 19.0, "the phone with the hotel messages, roadside (luma 110)"),
    s("It's a hundred and", I + "IMG_9925.MOV", 11.0, "Tal from behind, thumb out, a long empty road (luma 167)"),
    s("So you stick out", M + "IMG_9871.MOV", 3.0, "trucks passing, their long shadows on the road (luma 124)"),
    s("A semi truck takes", G + "GX011829.MP4", 38.0, "the road from the truck cab (luma 98)"),
    ins_shot(0, I + "IMG_4156.mov", 1.80, "LIVE 1 sync, Dale on camera (luma 116-134)"),
    s("By sunset", M + "IMG_9871.MOV", 13.0, "sunset roadside, a truck going past, nobody stops (luma 98)"),
    s("Then a family squeezes", M + "IMG_9872.MOV", 21.0, "Dale squeezed into the van, skateboard on his lap, then the door closing (luma 96-149; checked 21.0-24.3: no child; the driver's child is at 25 s, never reached)"),
    s("their friends drive you", M + "IMG_0473.MOV", 29.5, "night street, the friend walks them to the food place (luma 107)"),
    s("and buy you shawarma", M + "IMG_9954.MOV", 19.0, "the shawarma shop and the man serving (luma 106)"),
    ins_shot(1, G + "GX011846.MP4", 19.84, "LIVE 2 sync, Tal on camera (luma 53-57)"),
    s("It's now nine at", I + "IMG_9900.MOV", 2.5, "Dale walking under the night lights (luma 49)"),
    s("So you flag down", M + "IMG_9948.MOV", 4.0, "a truck pulling up at night, headlights (luma 97)"),
    s("and the driver turns", I + "IMG_4166.MOV", 4.5, "lights streaking past from inside the truck that carries a race car (luma 163)"),
    s("So instead of the", M + "IMG_9948.MOV", 24.0, "rally cars on trailers in the lot (luma 60)"),
    s("where the Middle East", I + "IMG_9888.MOV", 2.5, "a rally car in its tent, sponsor livery (luma 53)"),
    ins_shot(2, I + "IMG_9886.MOV", 0.0, "LIVE 3a, POV of the lit red rally tents (luma 105), Tal off camera"),
    ins_shot(3, I + "IMG_9886.MOV", 3.30, "LIVE 3b, same POV"),
    s("You ask for a", M + "IMG_9957.MOV", 9.0, "Dale walking through the rally paddock at night (luma 65)"),
    s("A driver called Mohammed", I + "IMG_9888.MOV", 9.5, "the rally car close (luma 86)"),
    s("goes full speed", G + "GX011860.MP4", 119.5, "Dale yelling in the rally car's passenger seat beside the driver, roll cage overhead: the actual ride (luma 20-24, kept with the gfx flag so the dark pass doesn't drop it; FLAG for the look)", gfx=True),
    ins_shot(4, G + "GX011862.MP4", 11.32, "LIVE 4 sync, Tal grinning (luma 57)"),
    s("This seems like a", M + "IMG_9957.MOV", 24.5, "the paddock tents at night (luma 50)"),
    s("A stranger drives you", I + "IMG_9890.MOV", 4.5, "a driver's hands on the wheel, night road (luma 69)"),
    s("until he decides", I + "IMG_4190.MOV", 11.0, "the host laughing by his gear at the beach wall (luma 56)"),
    ins_shot(5, I + "IMG_4190.MOV", 23.0, "LIVE 5 sound over the host holding the hookah, JORDAN shirt (luma 61)"),
    s("So Google Translate does", I + "IMG_4190.MOV", 17.5, "one of the hookah group, smiling in the back seat (luma 76; not speaking)"),
    s("You ask one of", G + "GX011872.MP4", 3.0, "the man Tal asked to host them, smiling under a street light (luma 27, kept with the gfx flag; FLAG)", gfx=True),
    s("So at eleven at", I + "IMG_4198.MOV", 59.0, "the dark slope lit by the phone (luma 52)"),
    ins_shot(6, I + "IMG_9902.MOV", 13.6, "LIVE 6 sound over the pillow on the dirt (luma 96)"),
    s("In the middle of", G + "GX011888.MP4", 1.5, "Dale at first light, cold (luma 52)"),
    s("and a man who", G + "GX011888.MP4", 12.0, "Dale at first light, hand on his head (luma 53); the fire itself measures luma 4-7 and is not shown"),
    s("Unfortunately, a group nearby", G + "GX011886.MP4", 1.5, "Tal lying on the slope looking up, awake (luma 58)"),
    s("In the morning", G + "GX011890.MP4", 1.5, "sunrise over the slope, a figure on the ridge (luma 105)"),
    s("The beach is basically", G + "GX011895.MP4", 4.0, "fisheye wide: the Dead Sea far below the slope (luma 125)"),
    s("But you're at the", I + "IMG_9907.MOV", 2.5, "the Dead Sea shore, a camel walking past (luma 174)"),
    s("so you float in", G + "GX011891.MP4", 118.0, "Dale floating in the Dead Sea at sunrise (luma 102)"),
    s("and come out covered", G + "GX011895.MP4", 24.0, "muddy feet and socks climbing (luma 106)"),
    s("Two days in", G + "GX011898.MP4", 4.5, "the truck bed over the Dead Sea, their shadow (luma 137)"),
    s("So you throw them", G + "GX011898.MP4", 74.5, "the pickup, a friend climbing in the back (luma 105)"),
    ins_shot(7, G + "GX011899.MP4", 6.66, "LIVE 7 sync, Tal in the truck bed (luma 113-116)"),
    s("Just like that", G + "GX011899.MP4", 20.0, "Dale grinning in the truck bed, Dead Sea behind (luma 129; face, not speaking)"),
    s("And somewhere on that", G + "GX011905.MP4", 24.5, "Dale skating down the desert road toward Petra (luma 114)"),
    s("Jordan, where if", I + "IMG_9906.MOV", 0.5, "END: Dale with his arms out on the Dead Sea shore, wide, sharp, bright (luma 164)"),
]
spec = {"name": "vo-so-i-heard-jordan",
        "reference": "DfLPPSOAlUv (Alex Page, Timor-Leste, 166.9 s) - skills/tal-video-editor/formats/ig-refs-2026-11-17.md section Q",
        "text": text,
        "voice_settings": {"stability": 0.22, "similarity_boost": 0.8, "style": 0.6, "use_speaker_boost": True, "speed": 1.16},
        "gap_max": 0.6, "gap_in": 0.6, "split_vid": 999, "split_over": 999,
        "cap_words": 3, "cap_size": 46, "cap_y": 1250, "cap_stroke": 2,
        "breaths": {}, "tail": 0.9, "pops": [], "sfx": [], "inserts": ins, "shots": shots}
json.dump(spec, open("C:/Users/taldo/Downloads/videos to edit/system/projects/vo-so-i-heard-jordan/edit.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
print(len(text.split()), "words", len(shots), "shots")
