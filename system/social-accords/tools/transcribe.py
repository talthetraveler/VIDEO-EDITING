# Local word-level transcription (faster-whisper large-v3, GPU). Nothing leaves this machine.
#   python transcribe.py <out_dir> <media...>     -> <out_dir>/<name>.json (segments + words) and <name>.txt
import sys, os, json, site
for sub in ("cublas", "cudnn", "cuda_nvrtc"):          # CUDA DLLs come from the pip nvidia-* wheels
    for base in [site.getusersitepackages()] + site.getsitepackages():
        d = os.path.join(base, "nvidia", sub, "bin")
        if os.path.isdir(d): os.add_dll_directory(d); os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]
from faster_whisper import WhisperModel
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
m = WhisperModel("A:/tools/whisper-models/faster-large-v3", device="cuda", compute_type="int8_float16")
for p in sys.argv[2:]:
    name = os.path.splitext(os.path.basename(p))[0]
    jp = os.path.join(out, name + ".json")
    if os.path.exists(jp): print("cached", name); continue
    segs, info = m.transcribe(p, language="en", word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    S = []
    for s in segs:
        S.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                  "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for w in (s.words or [])]})
    json.dump({"file": os.path.basename(p), "duration": info.duration, "segments": S}, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    with open(os.path.join(out, name + ".txt"), "w", encoding="utf-8") as f:
        for s in S: f.write(f"[{s['start']:7.2f}-{s['end']:7.2f}] {s['text']}\n")
    print("done", name, len(S), "segments", flush=True)
