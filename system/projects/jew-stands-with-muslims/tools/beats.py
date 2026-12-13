# beats.py - writes edit.json: the A-roll beats (source seconds), every in/out ground-truthed on the SOURCE audio energy
# (tools/speech.py, 10 ms voice-band RMS, floor -61.7 dB) and on Groq snippets of the ambiguous spans (scratch g_*.json).
# Pads: in = first speech - 0.12 s, out = last speech + 0.25-0.30 s (the last beat + the moved salaam hold longer).
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "local-jswm-img2872"
B = [  # in, out, zoom, why
    (0.00, 6.97, 1.00, "HOOK: 'Assalamu alaikum and shalom. This video is to my Muslim brothers and sisters from a Jew to remind you that I stand with you.' (0.21 s breath kept: one thought)"),
    (7.20, 17.15, 1.12, "'Recently, a mosque was attacked by a 19-year-old wearing a swastika, and a 21-year-old was murdered while trying to protect his own community.' (0.65 s pause before removed)"),
    (18.68, 24.84, 1.00, "'I don't understand that this is the world we're currently living in, where people are being attacked because of their religion.' (1.9 s pause before removed)"),
    (30.28, 44.45, 1.12, "'We are living in a world where disagreement has become dehumanization ... Nigeria ... around the world Jews ... because of their religion' - FALSE START 28.12-30.16 ('we are living in a world where this') dropped: his last complete take"),
    (46.90, 54.29, 1.00, "'And seeing this happening to the Muslim community breaks my heart because no one should be attacked or hated because of their religion.' - REPEAT 45.24-46.86 ('and seeing this happening') dropped, last take kept"),
    (54.74, 58.74, 1.12, "'So I'm using my social media platform to speak against all forms of hatred.' (out 0.16 s before the 'And' of a false start at 58.90)"),
    (62.86, 69.75, 1.00, "'And I want to remind my Muslim brothers and sisters that I stand with you. And this hatred is unacceptable.' - TWO FALSE STARTS dropped: 58.90-60.18 'and to remind my bro-' and 60.48-61.37 'and to remind my' (Groq on each span), plus the 1.6 s pause"),
    (72.96, 81.15, 1.12, "'We should have the same enemy, which is extremism. And we should be fighting for a better future for our kids. And fighting for humanity together.' - FALSE START 71.66-72.62 ('We should be fighting.') dropped"),
    (83.44, 89.20, 1.00, "'I'm sorry with what's currently happening and I needed to make this video to remind you that you're not alone.' (the salaam he said before it at 81.7 is moved after it)"),
    (81.56, 83.25, 1.12, "ENDING: 'Assalamu alaikum.' moved to the very end - said as a sign-off (falling, after a pause), it bookends the opening greeting and lets 'you're not alone' land first"),
]
cfg = {
    "_brief": "Jew stands with Muslims (Social Accords) - one selfie take at home (IMG_2872, iPhone HLG), tightened into 10 jump-cut beats; Iman V5 toolchain.",
    "format": "voiceover-broll", "layout": "vertical", "grade": False, "captionStyle": "nissim", "capWords": 3, "capY": 0.68,
    "captionFix": {"assalamu alaikum": "Assalamu alaikum", "as-salamu alaykum": "Assalamu alaikum", "america": "America", "nigeria": "Nigeria",
                   "jews": "Jews", "muslim": "Muslim", "christians": "Christians", "19-year-old": "19-year-old"},
    "inserts": ["v1 nocap windows"], "out": "JSWM_V1_BROLL_RAW.mp4", "arollOut": "JSWM_V1_RAW.mp4",
    "beats": [[ID, a, z, 0.5, why, None, {"exact": True, "nocap": True, "manual": True, "z": [zz, zz], "x": 0.5, "y": 0.40}] for a, z, zz, why in B],
}
json.dump(cfg, open(os.path.join(P, "edit.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
t = sum(round((z - a) * 30) / 30 for a, z, _, _ in B)
print(len(B), "beats", round(t, 3), "s")
