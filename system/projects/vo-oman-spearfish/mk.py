import json
# vo-oman-spearfish: T96 "does it actually work?" local-craft VO (ref DY6x8Cvjrjr, Andrew Fraser's Bajau goggles).
# Tal's real day: 20 Aug 2025, Bar Al Hikman, Oman. Two local men he had just met went fishing with a spear; he tagged along;
# they got one lobster ("Yeah, we got one lobster" is his own line, 0697). All clips DJI_20250820133151-135803.
# Changed from the kit draft (files/tal_refs_batchB_oct26 / reel_brief):
#  - no "$0" / "zero dollars" lines (PRIVATE-RULES $0 honesty; Tal was paid in Oman, e.g. 0345, 0595) -> hook asks "does it work?"
#  - no boat-for-a-video beat: that was Wadi Shab on 15 Aug (0371), a different day and place
#  - no "tribe in Papua New Guinea ... hunt some people" (0689) and no 0697 tail "This is Sharmuta" (an Arabic insult)
#  - honest verdict: the locals did the catching
#  - render 1 showed the catch on the spear is a blue crab, not a lobster: his live "we got one lobster" stays (his words),
#    the VO no longer claims lobster in the hook and owns it at the end ("Pretty sure it's a crab")
# Voice: take E settings at speed 1.0 (documentary pace). LESSONS 238: "Hikman" respelled for the voice only.
G = "A:/COPY 12/oman/gopro vlog/DJI_20250820"
c = lambda k: f"{G}{k}_D.MP4"
text = ("These two Omani guys hunt with nothing but a spear. But does it actually work? Let's find out. "
        "I'd just met them on the beach in Bar Al Hikman. They were going fishing, so I tagged along. "
        "No rods. No nets. Just a spear, the flats, and a lot of walking. "
        "They read the water for movement. "
        "Then one quick strike. Did they get it? "
        "One spear. One lobster. Pretty sure it's a crab. Honestly? They did all the work. But it actually works.")
S = dict(
    name="vo-oman-spearfish",
    format="no-money-voiceover T96 'does it actually work?' (ref DY6x8Cvjrjr)",
    references_used=["DY6x8Cvjrjr"],
    source="Tal's Oman GoPro clips 20 Aug 2025 (0687-0698), Oman corpus",
    text=text,
    pronounce={"Hikman": "Hikmahn", "Omani": "Oh-mahni"},   # take 3: "Hick-maan" was heard as "Hikmont", "Omani" as "Amani"
    voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.0),
    voice_take="E settings at speed 1.0 (calm documentary narrator, like the reference)",
    gap_max=0.5, gap_in=0.15,
    breaths={"Let's find out.": 0.3, "Honestly?": 0.35},
    look="A", allow_short=True,
    target_shot=1.5, split_vid=2.2,
    cap_size=50, cap_words=3, cap_y=1300,
    pops=[dict(at="it actually works.", text="it actually works.", color="yellow", dur=1.4)],
    pop_hide_caps=True, tail=1.0,
    inserts=[
        dict(after="a lot of walking.", clip=c("133428_0688"), **{"in": 11.4}, dur=3.65, why="live: he has no idea what they're hunting",
             caps=[dict(t0=0.14, t1=1.2, text="I don't know what"), dict(t0=1.2, t1=2.2, text="we're looking for"),
                   dict(t0=2.2, t1=2.9, text="Maybe lobster?"), dict(t0=2.9, t1=3.65, text="I don't know. No idea")]),
        dict(after="for movement.", clip=c("134521_0693"), **{"in": 0.0}, dur=3.4, why="live: they spot one",
             caps=[dict(t0=0.0, t1=1.1, text="Wait, I think they"), dict(t0=1.1, t1=1.85, text="actually see a lobster"),
                   dict(t0=1.92, t1=3.4, text="Maybe we'll get some lunch")]),
        dict(after="Did they get it?", clip=c("135644_0697"), **{"in": 2.0}, dur=4.75, why="live: the payoff in his words, cut before 'This is Sharmuta' (7.2)",
             caps=[dict(t0=0.18, t1=1.2, text="Yeah, we got"), dict(t0=1.2, t1=2.4, text="one lobster"),
                   dict(t0=2.4, t1=3.6, text="Hunter-gatherer life"), dict(t0=3.6, t1=4.7, text="on this island")]),
    ],
    shots=[
        dict(clip=c("133151_0687"), **{"in": 3.4}, why="HOOK: the spear, a man running the sand with it"),
        dict(clip=c("134811_0695"), **{"in": 3.0}, at="But does it actually work", why="two men walking the shallows"),
        dict(clip=c("134559_0694"), **{"in": 0.5}, at="Let's find out", why="Tal, shirtless, to camera"),
        dict(clip=c("133151_0687"), **{"in": 17.5}, at="I'd just met them", why="one of them with the spear"),
        dict(clip=c("133151_0687"), **{"in": 22.5}, at="They were going fishing", why="Tal with the man behind him"),
        dict(clip=c("135020_0696"), **{"in": 5.0}, at="No rods. No nets.", why="Tal holding the spear"),
        dict(clip=c("134559_0694"), **{"in": 7.0}, at="the flats, and a lot of walking", why="walking out onto the flats"),
        dict(insert=0, clip=c("133428_0688"), **{"in": 11.4}),
        dict(clip=c("134811_0695"), **{"in": 6.0}, at="They read the water", why="a man reading the water"),
        dict(insert=1, clip=c("134521_0693"), **{"in": 0.0}),
        dict(clip=c("134811_0695"), **{"in": 26.0}, at="Then one quick strike", why="the strike", nosplit=True),
        dict(clip=c("134811_0695"), **{"in": 35.5}, at="Did they get it?", why="the lobster comes up on the spear", nosplit=True),
        dict(insert=2, clip=c("135644_0697"), **{"in": 2.0}),
        dict(clip=c("135803_0698"), **{"in": 29.5}, at="One spear. One lobster.", why="the man holding the spear up with the catch"),
        dict(clip=c("135644_0697"), **{"in": 4.0}, at="Pretty sure it's a crab", nosplit=True, why="the catch close on the spear: a blue crab (render 1 check, 2026-11-20)"),
        dict(clip=c("134811_0695"), **{"in": 42.0}, at="Honestly? They did all the work.", why="the two men with the catch"),
        dict(clip=c("135644_0697"), **{"in": 9.5}, at="But it actually works", nosplit=True, why="END: Tal laughing with the spear and the man"),
    ])
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("ok", len(S["shots"]), "shots,", len(text.split()), "words")
