"""_sq-listen.py - LISTEN to a finished reel before it is chosen for posting.

    python scripts/_sq-listen.py <video.mp4> [...more]

Why: Tal, 2026-12-22, after the Turkey "Can a video pay for a whole country?"
reel was scheduled off its title and a contact sheet: "You should have watched
it and listened to it." Frames alone do not show a weak voiceover, a bad joke or
an unfinished story. Every reel is now HEARD (transcript) and SEEN (contact
sheet) before it goes on the schedule.

Local faster-whisper (small, int8, CPU) - the Groq key on this laptop expired
2026-12-22 (401 expired_api_key). Cached per file name + size in
projects/_frameio/cache/sq-listen/, never re-run.
"""
import json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "projects/_frameio/cache/sq-listen"
CACHE.mkdir(parents=True, exist_ok=True)
_model = None


def model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
    return _model


for f in sys.argv[1:]:
    p = Path(f)
    key = re.sub(r"[^\w.-]+", "_", p.name) + "_" + str(p.stat().st_size)
    out = CACHE / (key + ".fw.json")
    if out.exists():
        r = json.loads(out.read_text(encoding="utf-8"))
    else:
        segs, info = model().transcribe(str(p), vad_filter=True, beam_size=1)
        r = {"language": info.language, "duration": info.duration,
             "segments": [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segs]}
        out.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
    speech = sum(s["end"] - s["start"] for s in r["segments"])
    print(f"\n=== {p.name}  {r['duration']:.1f}s  speech {speech:.0f}s  lang {r['language']}")
    print(" ".join(s["text"] for s in r["segments"]) or "(no speech)", flush=True)
