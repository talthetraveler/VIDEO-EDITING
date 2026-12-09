"""Speech to text with word timings: Groq first, faster-whisper on the CPU if it is unreachable."""
import json
import re
import uuid
import urllib.request

from . import config, media


def _key(name):
    if not config.ENV_FILE.exists():
        return None
    m = re.search(rf"^{name}=(.+)$", config.ENV_FILE.read_text(encoding="utf-8"), re.M)
    return m.group(1).strip().strip('"') if m else None


def _groq(path):
    k = _key("GROQ_API_KEY")
    if not k:
        raise RuntimeError("no Groq key")
    b = uuid.uuid4().hex
    body = []
    for n, v in (("model", "whisper-large-v3-turbo"), ("response_format", "verbose_json"),
                 ("timestamp_granularities[]", "word"), ("timestamp_granularities[]", "segment")):
        body.append(f'--{b}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n'.encode())
    body.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.flac"\r\n'
                f'Content-Type: audio/flac\r\n\r\n'.encode() + open(path, "rb").read() + b"\r\n")
    body.append(f"--{b}--\r\n".encode())
    rq = urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions", b"".join(body),
                                {"Authorization": "Bearer " + k, "User-Agent": "curl/8",
                                 "Content-Type": "multipart/form-data; boundary=" + b})
    d = json.load(urllib.request.urlopen(rq, timeout=180))
    return {"text": d.get("text", ""), "language": d.get("language"), "words": d.get("words", []),
            "segments": [{"start": s["start"], "end": s["end"], "text": s["text"]} for s in d.get("segments", [])]}


def _local(path):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, info = m.transcribe(str(path), word_timestamps=True)
    words, out = [], []
    for s in segs:
        out.append({"start": s.start, "end": s.end, "text": s.text})
        words += [{"word": w.word.strip(), "start": w.start, "end": w.end} for w in s.words or []]
    return {"text": " ".join(s["text"] for s in out), "language": info.language, "words": words, "segments": out}


def transcribe_file(path, cache, start=None, dur=None):
    cache = config.Path(cache)
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    flac = cache.with_suffix(".flac")
    if not media.audio16k(path, flac, start, dur):
        raise RuntimeError("no audio in that file")
    try:
        d = _groq(flac)
    except Exception:
        d = _local(flac)
    cache.write_text(json.dumps(d), encoding="utf-8")
    flac.unlink(missing_ok=True)
    return d
