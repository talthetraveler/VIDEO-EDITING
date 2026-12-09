# caption-offset.py - is each karaoke word lit up when it is SAID in the rendered video? (2026-11-27, Tal: "the
# captions are wrong, they're not timed the same place")
# Independent of the captioner: Groq whisper word timestamps on the RENDERED file's audio, matched word-by-word
# against the build-emitted cues.json (karaoke: one cue per word, "at" = when that word turns yellow).
#   python system/tools/caption-offset.py <render.mp4> <cues.json>
import json, os, re, subprocess, sys, tempfile, difflib
import urllib.request

render, cuesf = sys.argv[1], sys.argv[2]
SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env = dict(l.split("=", 1) for l in open(os.path.join(SYS, ".env"), encoding="utf-8").read().splitlines() if "=" in l and not l.startswith("#"))
tmp = tempfile.mkdtemp()
wav = os.path.join(tmp, "a.mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", render, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", wav], check=True)
boundary = "----capoff"
body = b""
for k, v in [("model", "whisper-large-v3"), ("response_format", "verbose_json"), ("timestamp_granularities[]", "word"), ("language", "en")]:
    body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n".encode() + open(wav, "rb").read() + f"\r\n--{boundary}--\r\n".encode()
req = urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions", data=body,
                             headers={"User-Agent": "caption-check/1.0", "Authorization": "Bearer " + env["GROQ_API_KEY"].strip(), "Content-Type": f"multipart/form-data; boundary={boundary}"})
words = json.load(urllib.request.urlopen(req, timeout=300))["words"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
heard = [(norm(w["word"]), w["start"]) for w in words if norm(w["word"])]
cues = json.load(open(cuesf, encoding="utf-8"))["cues"]
lit = []                                         # (word, time it turns yellow)
for c in cues:
    ws = [w for w in re.sub(r"[^\w'’ ]", " ", c["text"]).split()]
    k = c.get("key", 0)
    if k < len(ws) and norm(ws[k]):
        lit.append((norm(ws[k]), c["at"]))
sm = difflib.SequenceMatcher(a=[w for w, _ in lit], b=[w for w, _ in heard], autojunk=False)
d = []
for blk in sm.get_matching_blocks():
    for i in range(blk.size):
        d.append((lit[blk.a + i][1], lit[blk.a + i][1] - heard[blk.b + i][1], lit[blk.a + i][0]))
d.sort()
import statistics as st
offs = [x[1] for x in d]
print(f"matched {len(d)} of {len(lit)} lit words")
print(f"caption minus speech: median {st.median(offs):+.3f}s  mean {st.mean(offs):+.3f}s  "
      f"late>0.25s: {sum(o > 0.25 for o in offs)}  early<-0.25s: {sum(o < -0.25 for o in offs)}")
for seg in range(0, len(d), max(1, len(d) // 8)):          # drift over the film
    part = d[seg:seg + max(1, len(d) // 8)]
    print(f"  {part[0][0]:6.1f}s-{part[-1][0]:6.1f}s  median {st.median(x[1] for x in part):+.3f}s")
bad = [x for x in d if abs(x[1]) > 0.3]
for t, o, w in bad[:25]:
    print(f"  {t:6.2f}s {o:+.2f}s '{w}'")
