import json
# vo-log-siargao: T5 "Log" VO diary (reference DIEfg1DzwXS / Dd10WEzuHqY, @robinquintin_ mini-doc; Tal: "the level I was
# expecting for my YouTube videos"). Story = Tal's own book p89-90: the day he hitchhiked around Siargao, 35 rides.
# Every line is from the book; nothing invented. Kept out on purpose (PRIVATE-RULES): the no-ticket ferry, Hannah/romance,
# close kids (IMG_0927/0928/1014 and the truck of schoolkids 0941/0942 not used).
P = "A:/COPY 12/PHILLIPINES/phone clips/"
D = "A:/COPY 12/PHILLIPINES/drone/"
text = ("One morning in Siargao, I gave myself a challenge. Hitchhike around the entire island, with no plan and no destination. "
        "First, breakfast. I offered a little smoothie shop a video for their page, and they said yes. "
        "So I filmed the bowls, and then I ate the one I had just filmed. "
        "Then I walked to the road, and a truck slowed down. "
        "After that, a pickup. A motorbike. A tricycle. "
        "Some drivers spoke English, others barely said a word, but smiles filled the silence. "
        "By the afternoon, I reached Del Carmen, and somehow I ended up in the mayor's office, "
        "pitching a video for Sugba Lagoon in exchange for a tour. "
        "He made a few calls. And then, it couldn't be approved. "
        "I walked out smiling anyway. That morning, I was on the side of the road asking strangers for rides. "
        "That afternoon, I was pitching the mayor. "
        "The rest of the day was just motion, one ride after another. "
        "By sunset, I had circled the whole island. "
        "Thirty-five rides. Thirty-five strangers. "
        "And a reminder that connection is still the most valuable currency in the world.")
S = dict(
    name="vo-log-siargao",
    format="no-money-voiceover T5 'Log' diary (mini-doc), reference DIEfg1DzwXS + Dd10WEzuHqY",
    references_used=["DIEfg1DzwXS", "Dd10WEzuHqY"],
    source="Tal's book, You Never Know, p89-90 (Siargao hitchhike day); clips IMG_0993-1077, drone 2024-02-28",
    text=text,
    voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.0),
    voice_take="E settings at speed 1.0: the Log reference runs 102-146 wpm, take E at 1.12 came out 182 wpm",
    gap_max=0.55, gap_in=0.16,
    breaths={"Thirty-five rides.": 0.7, "By sunset,": 0.5, "And a reminder": 0.5},
    look="A",
    target_shot=2.0, split_vid=2.8,
    cap_font="C:/Users/taldo/Downloads/videos to edit/assets/brand/fonts/BarlowCondensed-BlackItalic.ttf",
    cap_size=96, cap_color=[255, 255, 255], cap_upper=True, cap_words=3, cap_stroke=3, cap_y=1300,
    hook="Log: Siargao", hook_key="SIARGAO", hook_color="yellow", hook_y=300,
    pops=[dict(at="Thirty-five rides.", text="35 RIDES", color="yellow", dur=1.2)],
    tail=0.8, pop_hide_caps=True,
    inserts=[
        dict(after="a truck slowed down.", clip=P + "IMG_1018.MP4", **{"in": 0.0}, dur=6.5,
             why="live: Tal on the back of the truck, his own words",
             caps=[dict(t0=0.0, t1=0.7, text="LET'S GO"), dict(t0=0.7, t1=1.92, text="HITCHHIKING RIGHT NOW"),
                   dict(t0=1.92, t1=2.86, text="IN THE PHILIPPINES"), dict(t0=2.86, t1=4.56, text="ON THE BACK OF THIS TRUCK"),
                   dict(t0=4.84, t1=5.64, text="LOOK AT THAT"), dict(t0=5.74, t1=6.5, text="LET'S GO")]),
    ],
    shots=[
        dict(clip=P + "IMG_1016.MP4", **{"in": 0.3}, why="HOOK: Tal's face, riding the back of a truck through town, waving"),
        dict(clip=D + "DJI_0026.MP4", **{"in": 1.0}, at="I gave myself a challenge", why="the island from above: coconut road"),
        dict(clip=P + "IMG_1033.MP4", **{"in": 4.0}, at="Hitchhike around the entire island", why="him on his skateboard holding onto a motorbike"),
        dict(clip=D + "DJI_0027.MP4", **{"in": 2.0}, at="with no plan", why="the long empty road, a tricycle in the distance"),
        dict(clip=P + "IMG_0993.MOV", **{"in": 0.2}, at="First, breakfast.", why="the snack bar sign"),
        dict(clip=P + "IMG_0995.MP4", **{"in": 0.0}, at="I offered a little smoothie shop", nosplit=True, why="staff at the counter, from behind"),
        dict(clip=P + "IMG_0996.MOV", **{"in": 0.3}, at="and they said yes", why="the blender: it's happening"),
        dict(clip=P + "IMG_0998.MOV", **{"in": 0.3}, at="So I filmed the bowls", why="the bowls he filmed, overhead"),
        dict(clip=P + "IMG_1008.MP4", **{"in": 1.0}, at="and then I ate", why="him eating it"),
        dict(clip=P + "IMG_1015.MP4", **{"in": 2.0}, at="Then I walked to the road", why="his feet and board on the road"),
        dict(clip=P + "IMG_1018.MP4", **{"in": "RUNIN:0"}, at="and a truck slowed down", why="the same truck take, running into his live line"),
        dict(insert=0, clip=P + "IMG_1018.MP4", **{"in": 0.0}),
        dict(clip=P + "IMG_1020.MP4", **{"in": 1.0}, at="After that, a pickup.", why="back of the pickup, fields and hills"),
        dict(clip=P + "IMG_1038.MP4", **{"in": 2.0}, at="A motorbike.", why="riding pillion"),
        dict(clip=P + "IMG_1046.MOV", **{"in": 0.0}, at="A tricycle.", why="in the tricycle with the driver"),
        dict(clip=P + "IMG_1034.MP4", **{"in": 3.0}, at="Some drivers spoke English", why="riders next to him on the road"),
        dict(clip=P + "IMG_1016.MP4", **{"in": 2.4}, at="but smiles filled the silence", why="his big smile on the truck, waving"),
        dict(clip=P + "IMG_1026.MP4", **{"in": 1.0}, at="By the afternoon, I reached Del Carmen", why="municipal hall, LGU Del Carmen shirt"),
        dict(clip=P + "IMG_1028.MP4", **{"in": 0.5}, at="and somehow I ended up", why="the handshake in the office"),
        dict(clip=P + "IMG_1030.MP4", **{"in": 0.5}, at="pitching a video for Sugba Lagoon", why="the official at her desk"),
        dict(clip=P + "IMG_1031.MP4", **{"in": 0.5}, at="He made a few calls.", why="the desk, keyboard"),
        dict(clip=P + "IMG_1029.MP4", **{"in": 5.0}, at="And then, it couldn't be approved.", why="his face as it lands"),
        dict(clip=P + "IMG_1019.MP4", **{"in": 5.0}, at="I walked out smiling anyway.", why="back on a truck, hills ahead"),
        dict(clip=P + "IMG_1033.MP4", **{"in": 9.8}, at="That morning, I was on the side", nosplit=True, why="skating behind a motorbike, holding on (IMG_1015 later half came out sideways with schoolkids: dropped)"),
        dict(clip=P + "IMG_1028.MP4", **{"in": 2.9}, at="That afternoon, I was pitching the mayor.", why="the handshake in the office (IMG_1027 was the floor)"),
        dict(clip=P + "IMG_1077.MOV", **{"in": 0.0}, at="The rest of the day was just motion", why="from a tricycle: the Siargao banner"),
        dict(clip=D + "DJI_0027.MP4", **{"in": 6.0}, at="one ride after another", why="coconut road, traffic"),
        dict(clip=P + "IMG_1049.MOV", **{"in": 0.0}, at="By sunset, I had circled", why="a water buffalo on the road at dusk"),
        dict(clip=D + "DJI_0026.MP4", **{"in": 5.0}, at="Thirty-five rides.", why="the island road from above"),
        dict(clip=P + "IMG_1076.MP4", **{"in": 2.5}, at="Thirty-five strangers.", why="a tricycle driver and riders"),
                dict(clip=P + "IMG_1055.MP4", **{"in": 0.5}, at="And a reminder", nosplit=True, why="END: him on the back of a motorbike at dusk, held"),
    ])
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("ok", len(S["shots"]), "shots,", len(text.split()), "words")
