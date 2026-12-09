import json
# vo-cuba-lights-out: T95 accidental-trip confession -> one piece of advice (ref DZxwI21uY_N, KARO's Iceland reel).
# Hook = one word per flash cut. Story = Tal's book p156-157 (150 lb of donations, 50 lb limit, missed flight, next flight two
# hours later, landed 2 pm in Havana, the lights went dark). Asides = what his Cuba clips really show (interaction-cuba-taken-home:
# a stranger put his bags on his motorbike, took him home, a pig in the house; interaction-cuba-giving*: door-to-door supplies,
# medicine "we don't have this here").
# Changed from the kit draft (tal_ref_DZxwI21uY_N): no Natalie / "girl from a bar" (PRIVATE-RULES romance + third person),
# no "kid eating lunch alone" (unconfirmed he wants it), no invented farm/waterfall asides.
# Voice: take E (stab 0.22 / style 0.6 / speed 1.12). LESSONS 238: no foreign names to respell here (Cuba, Havana read fine);
# the VO track is re-transcribed and diffed against this text before sending.
I = "A:/COPY 12/cuba/iphone clips/"
S_ = "A:/COPY 12/cuba/sony clips/"
text = ("I accidentally landed in Cuba as the lights went out. "
        "And if I could give anyone one piece of advice, go before you're ready. "
        "So how did I land in a blackout? Not clickbait. "
        "I spent three days driving house to house, collecting donations. Medicine, water filters, solar lights. "
        "A hundred and fifty pounds. The airline let me bring fifty. Then I missed my flight. Thank you, me. "
        "So I got on the next one. Two p.m., Havana. And the lights went dark. "
        "See, when you go before you're ready, you stop planning and start saying yes. "
        "Like a stranger who put my bags on his motorbike and took me to his farm. He has a pig in his house. "
        "Like jumping into a river under a waterfall. Old cars, everywhere. "
        "And the fifty pounds that made it? Door to door. Medicine they can't get here. "
        "So go before you're ready. You never know.")
hook = ["I accidentally", "landed in Cuba", "as the lights went out"]   # 3 flash chunks: vo_build4 blocks shots under 0.6 s (5 chunks gave 0.39 / 0.52)
hook_clips = [(I + "IMG_7811.MP4", 2.5, .5), (I + "IMG_7875.MOV", 0.3, .5), (S_ + "C0339.MP4", 9.5, .2)]   # render 1: IMG_8430 is dark (lum 27) and the builder drops dark shots
shots = []
for k, (w, (c, a, x)) in enumerate(zip(hook, hook_clips)):
    sh = dict(clip=c, **{"in": a}, x=x, nosplit=True, why=f"HOOK flash word {k + 1}: {w}")
    if k:
        sh["at"] = w
    shots.append(sh)
R = lambda c, a, at, why, x=.5, **k: dict(clip=c, **{"in": a}, at=at, x=x, why=why, **k)
shots += [
    R(S_ + "C0339.MP4", 12.0, "And if I could give anyone", "his face, smiling (render 1 x .2 at 11.0 cropped to his ear)", x=.55),
    R(S_ + "C0520.MP4", 8.3, "go before you're ready", "on the road with his bags", x=.55),
    R(I + "IMG_7874.MP4", 2.0, "So how did I land in a blackout", "the Capitol with the lamp post (8430 dark: dropped)"),
    R(I + "IMG_7874.MP4", 4.0, "Not clickbait", "the Capitol with the lamp post"),
    R(S_ + "C0339.MP4", 52.0, "I spent three days driving", "the bag of supplies being opened", x=.5),
    R(I + "IMG_7829.MP4", 19.0, "Medicine, water filters, solar lights", "a solar light handed through a window"),
    R(I + "IMG_8304.MP4", 18.0, "A hundred and fifty pounds", "the bags of supplies on the ground"),
    R(I + "IMG_7811.MP4", 10.0, "The airline let me bring fifty", "the airport baggage hall"),
    R(I + "IMG_7811.MP4", 20.0, "Then I missed my flight", "his face, deadpan", nosplit=True),
    R(S_ + "C0411.MP4", 1.0, "So I got on the next one", "classic cars on a jungle road"),
    R(I + "IMG_7875.MOV", 0.8, "Two p.m., Havana", "the Capitolio pan"),
    R(I + "IMG_7920.MP4", 0.2, "And the lights went dark", "Havana at dusk (8430 dark: dropped)", nosplit=True),
    R(I + "IMG_8588.MP4", 1.5, "See, when you go", "the blue classic car"),
    R(I + "IMG_8290.MP4", 1.0, "start saying yes", "saddled horses"),
    R(S_ + "C0519.MP4", 0.0, "Like a stranger who put my bags", "the man with his bags on the motorbike", x=.45),
    R(S_ + "C0520.MP4", 3.0, "and took me to his farm", "heading to his house", x=.55),
    R(S_ + "C0521.MP4", 0.0, "He has a pig in his house", "the pig"),
    R(S_ + "C0174.MP4", 25.0, "Like jumping into a river", "the waterfall pool, people jumping"),
    R(S_ + "C0411.MP4", 5.0, "Old cars, everywhere", "classic cars"),
    R(I + "IMG_8304.MP4", 15.0, "And the fifty pounds that made it", "an elderly man with the supplies"),
    R(I + "IMG_7829.MP4", 19.8, "Door to door", "her laugh at the window", nosplit=True),
    R(S_ + "C0337.MP4", 25.0, "Medicine they can't get here", "the medicine handed over", x=.4),
    R(S_ + "C0339.MP4", 12.5, "So go before you're ready", "his face, smiling", x=.55),
    R(S_ + "C0139.MP4", 2.0, "You never know", "END: him at the waterfall pool, held (render 1 x .6 and render 2 x .2 missed him)", x=.35, nosplit=True),
]
S = dict(
    name="vo-cuba-lights-out",
    format="no-money-voiceover T95 accidental-trip confession (ref DZxwI21uY_N)",
    references_used=["DZxwI21uY_N"],
    source="Tal's book You Never Know p156-157; interaction-cuba-taken-home, interaction-cuba-giving 1-3 (his own clips)",
    text=text,
    voice_settings=dict(stability=0.22, similarity_boost=0.8, style=0.6, use_speaker_boost=True, speed=1.0),
    voice_take="E settings at speed 1.0: at 1.12 this text came out 228 wpm; the reference runs ~163",
    gap_max=0.5, gap_in=0.15,
    breaths={"So how did I": 0.35, "See, when you go": 0.4, "So go before": 0.45},
    look="A", allow_short=True,
    target_shot=0.9, split_vid=1.6,
    cap_size=46, cap_lower=True, cap_words=3, cap_y=1300,
    pops=[dict(at=w, text=w.upper(), color="white", dur=d, y=980) for w, d in zip(hook, [0.75, 1.05, 1.4])],   # each pop spans its whole flash shot
    pop_hide_caps=True, tail=0.8,
    shots=shots)
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
import subprocess; subprocess.run(["python", __file__.replace("mk.py", "groups.py")], check=True, cwd=__file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
print("ok", len(shots), "shots,", len(text.split()), "words")
