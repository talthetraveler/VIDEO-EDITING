"""Writes edit.json for viral-vo-chatgpt-hotel (vo_build4.py). Source clips read-only."""
import json
P = 'A:/COPY 12/a pakistan/gopro 1 vlog/DJI_%s_D.MP4'
c = lambda t: P % t
C0184, C0203, C0208, C0209, C0212, C0214 = c('20250803211335_0184'), c('20250803223639_0203'), c('20250803224552_0208'), c('20250803224838_0209'), c('20250803231805_0212'), c('20250803234648_0214')
C0216, C0218, C0227, C0228, C0233, C0236 = c('20250803235024_0216'), c('20250804000733_0218'), c('20250804011543_0227'), c('20250804012529_0228'), c('20250804051652_0233'), c('20250804052011_0236')
C0244, C0247, C0248, C0257 = c('20250804151818_0244'), c('20250804155708_0247'), c('20250804160149_0248'), c('20250804171858_0257')
text = ("So apparently, if you ask ChatGPT that in the middle of the night, in the mountains of northern Pakistan, "
        "right after you fly off your skateboard and cut your hand, it gives you exactly one hotel. "
        "So you start walking up a hill, a random guy picks you up, drops you right at the door, "
        "and you walk in, find the owner, and pitch him your videos. "
        "So you wait for the boss, and the first thing she tells you is, we don't want your video, "
        "we want you to stay for free, this is your home. "
        "Then out comes a yak that's been cooking for fifteen hours, and fifteen of her friends, who all speak perfect English. "
        "The next day, they still don't want the video, so you make it anyway, with your drone, in about five minutes. "
        "And by the afternoon, a family you met at that hotel has pretty much adopted you, "
        "and somehow, ChatGPT left that part out.")
I = lambda v: {'in': v}
inserts = [
    dict(open=True, clip=C0236, **I(7.9), dur=5.0, post=0.1, caps=[],
         why="COLD OPEN (LESSONS 234: his live line first). Tal on camera that night: 'I asked ChatGPT, where is a good place that I could offer a video for, to stay for free?' (Groq 8.1-12.9). The hook title carries the words, so no small captions under it"),
    dict(after='pitch him your videos.', clip=C0216, **I(64.95), dur=5.3, pre=0.12, post=0.12,
         caps=[dict(t0=0.05, t1=1.62, text="You're gonna have to talk to my wife"), dict(t0=1.9, t1=2.95, text="She's the owner"),
               dict(t0=3.4, t1=4.25, text="She's the boss?"), dict(t0=4.25, t1=5.25, text="Yeah, she's the boss")],
         why="SYNC: the owner's husband at the desk (Groq 65.00-70.20). Cut before Tal's 'Okay' at 70.20: check the tail on the render"),
    dict(after='this is your home.', clip=C0218, **I(25.4), dur=6.1, pre=0.12, post=0.12,
         caps=[dict(t0=0.08, t1=2.1, text='So sometimes we open up our doors'), dict(t0=3.1, t1=3.95, text="What's the harm?"),
               dict(t0=4.55, t1=6.05, text='My rooms are empty, right?')],
         why="SYNC: the owner, why she said yes (Groq 25.48-31.22). Before it she says she gets 'a lot of students who are traveling through who sometimes don't have enough money'"),
    dict(after='speak perfect English.', clip=C0228, **I(10.15), dur=1.9, pre=0.12, post=0.12,
         caps=[dict(t0=0.08, t1=0.85, text="That's what happens"), dict(t0=0.85, t1=1.85, text='when you travel with no plan')],
         why="SYNC: Tal at the dinner table (Groq 10.24-11.76)"),
    dict(after='left that part out.', clip=C0257, **I(20.25), dur=2.2, pre=0.15, post=0.1,
         caps=[dict(t0=0.1, t1=1.15, text='This is why we travel'), dict(t0=1.15, t1=2.15, text='for moments like this')],
         why="END on his own live line in Hunza at the family's lunch place (Groq 20.36-22.14). tail covers it (LESSONS: insert after the last word)"),
]
shots = [
    dict(insert=0, clip=C0236, **I(7.9), x=0.78, why='cold open: Tal (black shirt, right) says it; his friend beside him'),
    dict(at='So apparently', clip=C0212, **I(8.6), alt=[dict(clip=C0203, **I(4.0))], why='the road at night, headlights, people walking'),
    dict(at='in the mountains of', clip=C0184, **I(1.0), why='the Karakoram from the car window that afternoon'),
    dict(at='right after you fly', clip=C0209, **I(9.45), alt=[dict(clip=C0208, **I(12.0))], nosplit=True, why='his bleeding hand held to the lens (between his words 9.3-11.5)'),
    dict(at='it gives you exactly', clip=C0216, **I(0.4), why='walking into the lodge'),
    dict(at='So you start walking', clip=C0212, **I(10.6), alt=[dict(clip=C0203, **I(2.0))], why='walking the road at night'),
    dict(at='a random guy picks', clip=C0214, **I(6.0), alt=[dict(clip=C0208, **I(12.6))], why='the real ride (23:46 file time), the car in the headlights'),
    dict(at='drops you right at', clip=C0216, **I(8.3), why='the lodge door, night outside'),
    dict(at='find the owner', clip=C0216, **I(19.0), why='the owner at the desk'),
    dict(at='pitch him your videos', clip=C0216, **I(50.0), x=0.6, why='the phone held out to the owner, his videos on it'),
    dict(insert=1, clip=C0216, **I(64.95), x=0.6, why="SYNC 'talk to my wife, she's the boss'"),
    dict(at='So you wait for', clip=C0218, **I(2.5), why='the long table, the owner sitting at the far end'),
    dict(at='the first thing she', clip=C0218, **I(12.2), x=0.45, y=0.55, zoom=1.4, nosplit=True, why='closer on her'),
    dict(at='we want you to', clip=C0227, **I(12.75), x=0.6, nosplit=True, why='Tal and the owner side by side, smiling (he is silent here)'),
    dict(at='this is your home', clip=C0233, **I(16.0), why='the room they slept in'),
    dict(insert=2, clip=C0218, **I(25.4), x=0.45, y=0.55, zoom=1.3, why="SYNC 'what's the harm? my rooms are empty'"),
    dict(at='Then out comes a', clip=C0228, **I(2.3), why='the dinner platters'),
    dict(at='and fifteen of her', clip=C0228, **I(5.6), why='the room full of her friends'),
    dict(insert=3, clip=C0228, **I(10.15), why="SYNC 'that's what happens when you travel with no plan'"),
    dict(at='The next day', clip=C0244, **I(9.5), why='Hunza in daylight'),
    dict(at='so you make it', clip=C0248, **I(5.5), why='his drone video on the phone, his hand (a girl at the left edge is outside the x 0.5 crop: check)'),
    dict(at='in about five minutes', clip=C0247, **I(4.6), why='editing it in the template app'),
    dict(at='And by the afternoon', clip=C0257, **I(14.2), why="the valley from the family's lunch place"),
    dict(at='has pretty much adopted', clip=C0257, **I(16.4), why='the terrace where the family took them for lunch (no faces close)'),
    dict(at='and somehow', clip=C0233, **I(2.95), x=0.4, nosplit=True, why='Tal and his friend laughing, arms round each other (between his words)'),
    dict(insert=4, clip=C0257, **I(20.25), why='END live line'),
]
spec = {
    'name': 'viral-vo-chatgpt-hotel',
    'reference': 'DfLPPSOAlUv (Q, Alex Page Timor-Leste, Tal: "GREAT REFERENCE TO COPY"): second-person present chain, each step undercut. Structure from LESSONS 234 (Ban Gioc): his live line first, VO after, live lines where the twist lands, live end.',
    'look': 'B',
    'voice_settings': {'stability': 0.22, 'similarity_boost': 0.8, 'style': 0.6, 'use_speaker_boost': True, 'speed': 1.16},
    'gap_max': 0.6, 'gap_in': 0.6,
    'split_vid': 1.45, 'split_over': 2.4,
    'cap_y': 1344, 'cap_size': 52, 'cap_stroke': 4, 'cap_words': 3, 'cap_upper': True,
    'cap_keys': ['chatgpt', 'free', 'video', 'videos', 'hotel', 'boss', 'home', 'yak', 'fifteen', 'adopted', 'drone'],
    'cap_key_color': [255, 214, 10],
    'hook': 'I asked ChatGPT where to sleep for free', 'hook_key': 'CHATGPT', 'hook_color': 'yellow', 'hook_dur': 5.1, 'hook_y': 300,
    'breaths': {}, 'tail': 2.75, 'pops': [], 'sfx': [],
    'text': text, 'inserts': inserts, 'shots': shots, 'allow_short': True,
}
json.dump(spec, open('edit.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('words', len(text.split()), 'shots', len(shots))
