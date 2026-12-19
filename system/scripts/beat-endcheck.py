# beat-endcheck.py - is the LAST word of every beat really in the render?
#   python system/scripts/beat-endcheck.py <slug>
# Why (2026-12-19, dose-5329): whisper timed the interviewer's "father?" at 21.84-22.00 but it really ends ~22.40; the
# beat ended at 22.22 and Tal heard the question "clipped". Transcript times cannot catch that - only listening can.
# This re-transcribes each rendered beat (beats_*/NN.mp4) with Groq whisper-large-v3 and checks that the beat's last
# spoken word (from edit.json) is heard near its end. Control: on 5329's old beat 3 (cut at 22.22) it must report
# "father" missing; cut at 22.42 it must report it heard.
import sys, os, re, json, glob, subprocess, tempfile, difflib
import requests

SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = sys.argv[1]
P = os.path.join(SYS, "projects", slug)
cfg = json.load(open(os.path.join(P, "edit.json"), encoding="utf-8"))
bd = sorted(glob.glob(os.path.join(P, "beats_*")), key=os.path.getmtime)[-1]
key = next(l.split("=", 1)[1].strip() for l in open(os.path.join(SYS, ".env"), encoding="utf-8") if l.startswith("GROQ_API_KEY="))
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())

bad = 0
for n, b in enumerate(cfg["beats"], 1):
    words = [norm(w) for w in (b[4] or "").split() if norm(w)]
    push = b[6] if len(b) > 6 and isinstance(b[6], dict) else {}
    if not words or push.get("card"):
        continue
    f = os.path.join(bd, f"{n:02d}.mp4")
    wav = os.path.join(tempfile.gettempdir(), f"endcheck_{n:02d}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    r = requests.post("https://api.groq.com/openai/v1/audio/transcriptions", headers={"Authorization": f"Bearer {key}"},
                      files={"file": ("b.wav", open(wav, "rb"))},
                      data={"model": "whisper-large-v3", "response_format": "verbose_json", "language": "en"})
    heard = [norm(w) for w in r.json().get("text", "").split() if norm(w)]
    os.remove(wav)
    last = words[-1]
    tail = heard[-3:]
    ok = any(difflib.SequenceMatcher(None, last, h).ratio() >= 0.75 for h in tail)
    bad += not ok
    print(f"{'ok  ' if ok else 'MISS'} beat {n:02d}  last word {last!r:16} heard ...{' '.join(heard[-4:])}")
print(f"{slug}: {bad} beat(s) whose last word is not heard at the end")
sys.exit(1 if bad else 0)
