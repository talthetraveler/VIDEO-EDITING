# voice-transcribe.py - turn Tal's voice note (recorded in the Studio page) into text, locally.
#   python system/studio/voice-transcribe.py <audio file>      -> prints one JSON line {text, language, duration, sec}
# faster-whisper on the CPU, int8, model "small", language detected automatically (Hebrew, English, Arabic...).
# Nothing leaves the laptop: HF_HUB_OFFLINE=1 makes it use the cached model only (the "small" model is already in the
# Hugging Face cache on this machine; if it is ever missing this fails with a clear message instead of downloading).
# Browser recordings are webm/opus (Chrome) or mp4/aac (iPhone Safari); faster-whisper decodes both through PyAV.
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import gpu_paths  # noqa: F401

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")

def main():
    if len(sys.argv) < 2 or not os.path.exists(sys.argv[1]):
        print(json.dumps({"error": "no audio file"})); return 2
    t0 = time.time()
    try:
        from faster_whisper import WhisperModel
    except Exception as e:
        print(json.dumps({"error": f"faster-whisper is not importable: {e}"})); return 3
    try:
        try:
            model = WhisperModel("small", device="cuda", compute_type="int8_float16")
        except Exception:
            model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
    except Exception as e:
        print(json.dumps({"error": f"could not load the 'small' model from the local cache: {e}"})); return 4
    segments, info = model.transcribe(sys.argv[1], language=None, vad_filter=True, beam_size=5)
    text = " ".join(s.text.strip() for s in segments).strip()
    print(json.dumps({"text": text, "language": info.language, "languageProb": round(info.language_probability, 3),
                      "duration": round(info.duration, 2), "sec": round(time.time() - t0, 1)}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
