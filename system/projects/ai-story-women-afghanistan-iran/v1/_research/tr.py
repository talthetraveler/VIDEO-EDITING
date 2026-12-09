# tr.py ID [lang] -> tr/ID.json + prints segments with times (Groq whisper-large-v3, whole clip, audio only)
import sys, os, json, subprocess
S = os.path.dirname(os.path.abspath(__file__))
i = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else None
out = f"{S}/tr/{i}.json"
if not os.path.exists(out):
    fl = f"{S}/tr/{i}.flac"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/clips/{i}.mp4", "-ac", "1", "-ar", "16000", "-c:a", "flac", fl], check=True)
    cmd = ["curl", "-s", "https://api.groq.com/openai/v1/audio/transcriptions", "-H", "Authorization: Bearer " + os.environ["GROQ_API_KEY"], "-F", f"file=@{fl}", "-F", "model=whisper-large-v3", "-F", "response_format=verbose_json", "-F", "timestamp_granularities[]=word", "-F", "timestamp_granularities[]=segment"]
    if lang: cmd += ["-F", "language=" + lang]
    r = subprocess.run(cmd, capture_output=True, text=True).stdout
    d = json.loads(r)
    if "segments" not in d: print(r[:300]); sys.exit(1)
    json.dump(d, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    os.remove(fl)
d = json.load(open(out, encoding="utf-8"))
print("lang", d.get("language"))
for s in d["segments"]:
    print(f"{s['start']:7.2f}-{s['end']:7.2f} {s['text'].strip()}")
