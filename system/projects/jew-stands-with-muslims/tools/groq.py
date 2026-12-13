# groq.py <media> <out.json> [ss] [t] - Groq whisper-large-v3 verbose_json (segments + words) of a file or a span of it
import sys, os, json, subprocess, urllib.request, uuid, time, tempfile
ENV = "C:/Users/taldo/Downloads/videos to edit/system/.env"
key = next(l.split("=", 1)[1].strip().strip('"\'') for l in open(ENV, encoding="utf-8", errors="ignore") if l.strip().startswith("GROQ_API_KEY="))
src, out = sys.argv[1], sys.argv[2]
mp3 = tempfile.mktemp(suffix=".mp3")
span = (["-ss", sys.argv[3], "-t", sys.argv[4]] if len(sys.argv) > 4 else [])
subprocess.run(["ffmpeg", "-v", "error", "-y", *span, "-i", src, "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "16000", "-b:a", "64k", mp3], check=True)
b = uuid.uuid4().hex
parts = [f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in
         [("model", "whisper-large-v3"), ("language", "en"), ("response_format", "verbose_json"), ("timestamp_granularities[]", "segment"), ("timestamp_granularities[]", "word")]]
parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode() + open(mp3, "rb").read() + b"\r\n")
parts.append(f"--{b}--\r\n".encode())
req = urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions", data=b"".join(parts),
                             headers={"Authorization": f"Bearer {key}", "Content-Type": f"multipart/form-data; boundary={b}", "User-Agent": "transcriber/1.0"})
for i in range(4):
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.loads(r.read()); break
    except urllib.error.HTTPError as e:
        print("http", e.code); time.sleep(15)
os.remove(mp3)
json.dump(d, open(out, "w", encoding="utf-8"), indent=1)
print(d.get("text", ""))
print(" ".join(f"{w['word']}[{w['start']:.2f}-{w['end']:.2f}]" for w in d.get("words", [])))
