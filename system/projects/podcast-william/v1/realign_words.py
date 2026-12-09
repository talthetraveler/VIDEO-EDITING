# Force-align an existing words.json (engine format [{w,s,e}]) onto its own voice.wav with WhisperX wav2vec2.
# Keeps every word's TEXT, replaces only the timings. Windows never overlap: the audio is split at measured silences
# (>= 0.12 s under -40 dB), each word goes to the window it overlaps most, each window is aligned on its own.
# The Groq original is kept as words.groq.json.   usage: python realign_words.py <folder>
import sys, os, json, shutil
import numpy as np
import whisperx

d = sys.argv[1]
if not os.path.exists(os.path.join(d, "words.groq.json")):
    shutil.copy(os.path.join(d, "words.json"), os.path.join(d, "words.groq.json"))
W = json.load(open(os.path.join(d, "words.groq.json"), encoding="utf-8"))
audio = whisperx.load_audio(os.path.join(d, "voice.wav"))
sr = 16000
dur = len(audio) / sr
hop = 160
rms = np.array([np.sqrt(np.mean(audio[i * hop:(i + 1) * hop] ** 2)) + 1e-9 for i in range(len(audio) // hop)])
db = 20 * np.log10(rms / max(rms.max(), 1e-9))
quiet = db < -40
cuts, i = [0.0], 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]:
            j += 1
        if j - i >= 12:
            cuts.append((i + j) / 2 * hop / sr)
        i = j
    else:
        i += 1
cuts.append(dur)
regions = [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a > 0.05]
assign = {}
for k, w in enumerate(W):
    ov = [max(0, min(w["e"], b) - max(w["s"], a)) for a, b in regions]
    r = int(np.argmax(ov)) if max(ov) > 0 else int(np.argmin([abs((a + b) / 2 - w["s"]) for a, b in regions]))
    assign.setdefault(r, []).append(k)
# keep assignment monotonic in word order
model, meta = whisperx.load_align_model(language_code="en", device="cpu")
out = [dict(w) for w in W]
bad = 0
for r in sorted(assign):
    idx = assign[r]
    a, b = regions[r]
    seg = {"start": a, "end": b, "text": " ".join(W[i]["w"] for i in idx)}
    res = whisperx.align([seg], model, meta, audio, "cpu", return_char_alignments=False)
    aw = [w for sg in res["segments"] for w in sg.get("words", [])]
    if len(aw) != len(idx) or any("start" not in x for x in aw):
        bad += 1
        print(f"  region {a:.2f}-{b:.2f}: {len(aw)} vs {len(idx)} words, keeping groq: {seg['text']}")
        continue
    for i, x in zip(idx, aw):
        out[i]["s"], out[i]["e"] = round(x["start"], 3), round(x["end"], 3)
order_bad = sum(1 for i in range(1, len(out)) if out[i]["s"] < out[i - 1]["s"] - 0.01)
json.dump(out, open(os.path.join(d, "words.json"), "w", encoding="utf-8"), indent=0)
print(f"{len(regions)} regions, {len(out)} words, {bad} regions kept groq, {order_bad} out-of-order starts")
for g, a in zip(W, out):
    if abs(g["s"] - a["s"]) > 0.15:
        print(f"  moved {g['w']:14} {g['s']:6.2f} -> {a['s']:6.2f}")
