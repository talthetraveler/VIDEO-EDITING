# caption-rehear.py - does each beat's caption text say what a SECOND, stronger listen hears?
#   python system/scripts/caption-rehear.py <slug>
# Why (2026-12-19, dose-5323): the caption read "It's more moving to Israel"; she says "It was moving to Israel". The
# transcript was wrong and the line was not English. Re-hears each rendered beat (Groq whisper-large-v3) and prints every
# beat whose words differ from the caption text (cues.json, so captionFix is included). A DIFF means: listen again, and
# pick the version that is grammatical English. It also prints the whole caption text as sentences, to be READ.
import sys, os, re, json, glob, subprocess, tempfile, difflib, requests
SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(SYS, "projects", sys.argv[1])
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
cues = json.load(open(os.path.join(P, "cues.json"), encoding="utf-8"))["cues"]
bd = sorted(glob.glob(os.path.join(P, "beats_*")), key=os.path.getmtime)[-1]
key = next(l.split("=", 1)[1].strip() for l in open(os.path.join(SYS, ".env"), encoding="utf-8") if l.startswith("GROQ_API_KEY="))
norm = lambda s: [w for w in (re.sub(r"[^a-z0-9']", "", x.lower()) for x in s.split()) if w]
for n, b in enumerate(cfg["beats"], 1):
    f = os.path.join(bd, f"{n:02d}.mp4")
    cap = " ".join(c["text"] for c in cues if c["beat"] == n)
    if not cap: continue
    wav = os.path.join(tempfile.gettempdir(), f"rehear_{n:02d}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    r = requests.post("https://api.groq.com/openai/v1/audio/transcriptions", headers={"Authorization": f"Bearer {key}"},
                      files={"file": ("b.wav", open(wav, "rb"))}, data={"model": "whisper-large-v3", "response_format": "json", "language": "en"})
    os.remove(wav); heard = r.json().get("text", "").strip()
    same = norm(cap) == norm(heard)
    print(f"{'same' if same else 'DIFF'} {n:02d} cap:   {cap}" + ("" if same else f"\n        heard: {heard}"))
