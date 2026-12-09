# faster-whisper tiny (Whisper speech-to-text model, ~75 MB)

A normal git file, NOT Git LFS, so it downloads anywhere a plain GitHub download works.

- Model: OpenAI Whisper **tiny** (multilingual, 39M parameters), converted to CTranslate2 format by SYSTRAN
  (source: https://huggingface.co/Systran/faster-whisper-tiny). Licence: **MIT** (OpenAI Whisper weights are MIT).
- Good enough for rough captions and finding moments; for final captions use a bigger model (small/medium) or
  WhisperX alignment, as the main pipeline does.

## Use it (Python)

```bash
pip install faster-whisper
```

```python
from faster_whisper import WhisperModel
model = WhisperModel("models/faster-whisper-tiny", device="cpu", compute_type="int8")   # folder path, works offline
segments, info = model.transcribe("video.mp4", word_timestamps=True)
print("language:", info.language)
for s in segments:
    for w in s.words:
        print(f"{w.start:7.2f} {w.end:7.2f}  {w.word}")
```

## Make an .srt caption file

```python
from faster_whisper import WhisperModel
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02}:{int(m):02}:{int(s):02},{int((s % 1) * 1000):03}"
model = WhisperModel("models/faster-whisper-tiny", device="cpu", compute_type="int8")
segs, _ = model.transcribe("video.mp4", word_timestamps=True)
with open("video.srt", "w", encoding="utf-8") as f:
    for i, s in enumerate(segs, 1):
        f.write(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n\n")
```
