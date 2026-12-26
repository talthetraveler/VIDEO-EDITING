# the finished film against the original recordings: words per line, music under the voice, captions on faces, pictures at every cut
import sys, os, re, json, subprocess, requests, wave, time, difflib
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor as TP
import build as b
from shots import *
D, WHAT = sys.argv[1], sys.argv[2]; FILM = sys.argv[3] if len(sys.argv) > 3 else f"{b.PRJ}/{b.NAME}_FINAL.mp4"; os.makedirs(D, exist_ok=True)
KEY = next(l.split("=", 1)[1].strip().strip('"') for l in open(r"C:/Users/taldo/Downloads/videos to edit/system/.env", encoding="utf-8") if l.startswith("GROQ_API_KEY="))
def hear(f, a, d, tag, lang="en"):
    p = f"{D}/{tag}.flac"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a):.3f}", "-t", f"{d:.3f}", "-i", f, "-map", "0:a:0", "-ac", "1", "-af", "loudnorm=I=-18:TP=-2", "-ar", "16000", p], check=True)
    for k in range(5):
        q = requests.post("https://api.groq.com/openai/v1/audio/transcriptions", headers={"Authorization": "Bearer " + KEY}, timeout=60, files={"file": ("a.flac", open(p, "rb"))}, data={"model": "whisper-large-v3", "language": lang, "response_format": "json", "temperature": "0"})
        if q.status_code == 200: return q.json()["text"].strip()
        time.sleep(3 * (k + 1))
    return f"<{q.status_code}>"
if WHAT == "words":
    G = [x for x in X if x[4] and x[0] not in b.JOIN]
    def one(x):
        d = sum(b.LEN[g[0]] for g in b.group(x[0])); f, o = src(x[4]); L = "en"; r, w = hear(FILM, b.AT[x[0]], d, "film_" + x[0], L), hear(f, x[5] - o, d, "orig_" + x[0], L); c = " ".join(t[2] for g in b.group(x[0]) for t in CAPS[g[0]])
        nz = lambda s: re.findall(r"[a-z0-9’'א-ת]+", s.lower().replace("’", "'")); return f"{x[0]} match {difflib.SequenceMatcher(None, nz(r), nz(w)).ratio():.2f}\n  film: {r}\n  orig: {w}\n  caps: {c}"
    with TP(4) as ex: [print(r) for r in ex.map(one, G)]
if WHAT == "mix":
    def rd(n): q = wave.open(f"{b.EP}/build/stem_{n}.wav"); return np.frombuffer(q.readframes(q.getnframes()), np.int16).reshape(-1, 2).mean(1) / 32768
    v, m, s = rd("dialogue"), rd("music"), rd("sfx"); db = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-6); SR = 48000
    for x in X:
        for a, e, t in CAPS[x[0]]:
            i, j = int((b.AT[x[0]] + a - x[5]) * SR), int((b.AT[x[0]] + min(e - x[5], b.LEN[x[0]])) * SR); vv, mm = db(v[i:j]), db(m[i:j]); print(f"{x[0]:4s}{vv:6.1f} voice {mm:6.1f} music  gap {vv - mm:5.1f} {'<< LOW' if vv - mm < 7 else '<< music thin' if vv - mm > 17 else ''}  {t}")
    al = v + m + s; k = 24000; e = [db(al[q:q + k]) for q in range(0, int(b.T * SR), k)]; print("quietest half second", round(min(e), 1), "at", np.argmin(e) / 2)
if WHAT == "pictures":
    cap = cv2.VideoCapture(FILM); n = int(cap.get(7)); want = {}
    for x in X:
        a, l = b.fr(b.AT[x[0]]), b.fr(b.LEN[x[0]]); pts = [0, l // 4, l // 2, 3 * l // 4, l - 1]
        if x[0] in ("W1", "G3", "K1", "F3", "T1", "S1", "S2"): pts = sorted(set(pts + [l // 8, 3 * l // 8, 5 * l // 8, 7 * l // 8]))
        for q in pts: want[a + q] = x[0]
    want[min(n - 1, b.fr(b.T) + 15)] = "END"; T_, k = [], 0
    while True:
        ok, im = cap.read()
        if not ok: break
        if k in want: im = cv2.resize(im, (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{want[k]} {k / 30:.1f}", (4, 16), 0, .5, (0, 0, 255), 1); T_.append(im)
        k += 1
    c = 10; T_ += [np.zeros((384, 216, 3), np.uint8)] * (-len(T_) % c); rows = [np.hstack(T_[q:q + c]) for q in range(0, len(T_), c)]
    for q in range(0, len(rows), 4): cv2.imwrite(f"{D}/film{q // 4}.jpg", np.vstack(rows[q:q + 4]), [1, 88])
    print(k, "frames,", len(want), "looked at")
