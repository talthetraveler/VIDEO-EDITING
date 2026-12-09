"""vo.py <take> <speed>: one ElevenLabs take of the script in TAL VOICE (take E settings), cached by text+settings.
Writes A:/CLAUDE WORK/zero-dollar-recreate/work/vo_<take>.mp3 + .json (alignment) and prints word timings."""
import json, os, sys, base64, urllib.request
ENV = r"C:\Users\taldo\Downloads\videos to edit\system\.env"
VOICE = "3s5Mlp2AkrifV1ZooVYY"  # TAL VOICE professional
W = "A:/CLAUDE WORK/zero-dollar-recreate/work"
TEXT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "script.txt"), encoding="utf8").read().strip()
take, speed = sys.argv[1], float(sys.argv[2])
vs = dict(stability=0.22, similarity_boost=0.80, style=0.60, use_speaker_boost=True, speed=speed)
mp3, js = f"{W}/vo_{take}.mp3", f"{W}/vo_{take}.json"
if not os.path.exists(js):
    key = [l.split("=", 1)[1].strip().strip("\"'") for l in open(ENV, encoding="utf8") if l.startswith("ELEVENLABS_API_KEY=")][0]
    body = json.dumps({"text": TEXT, "model_id": "eleven_multilingual_v2", "voice_settings": vs}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
                               data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    j = json.load(urllib.request.urlopen(r, timeout=180))
    open(mp3, "wb").write(base64.b64decode(j["audio_base64"]))
    json.dump(dict(text=TEXT, settings=vs, alignment=j["alignment"]), open(js, "w", encoding="utf8"))
al = json.load(open(js, encoding="utf8"))["alignment"]
words, cur, c0, last = [], "", None, None
for c, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
    if c.isspace():
        if cur: words.append([cur, round(c0, 3), round(last, 3)])
        cur, c0 = "", None
    else:
        c0 = a if c0 is None else c0; cur += c; last = b
if cur: words.append([cur, round(c0, 3), round(last, 3)])
json.dump(words, open(f"{W}/vo_{take}.words.json", "w"), indent=0)
print(len(words), "words", words[-1][2], "s", round(len(words) / words[-1][2], 2), "w/s")
print(" ".join(f"{w}@{a}" for w, a, b in words))
