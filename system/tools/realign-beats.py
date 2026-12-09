# realign-beats.py - re-time the words of every beat a project USES, one beat at a time (2026-11-27).
# Tal: "the captions are wrong, they're not timed the same place." Measured: WhisperX aligning a whole clip's long,
# unpunctuated Groq segments slips by up to 1.3 s where voices are far away or a line has a false start ("What is
# a..." then "What is your message to the world?"). Aligning ONE beat at a time, with that beat's own words (Groq,
# transcribed on just that window), puts every word back where it is said.
#   python system/tools/realign-beats.py <slug>        (reads every edit*.json in the project)
# Rewrites the words inside each beat's span in the cached transcript (a .pre-realign.json backup is kept once) and
# marks them "realigned"; phrase-captions then times the karaoke from them.
import json, os, re, subprocess, sys, tempfile, glob, urllib.request
import whisperx

SYS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = sys.argv[1]
P = os.path.join(SYS, "projects", slug)
T = os.path.join(SYS, "projects/_frameio/cache/transcripts")
SRC = json.load(open(os.path.join(SYS, "projects/_frameio/cache/local-sources.json"), encoding="utf-8"))
env = dict(l.split("=", 1) for l in open(os.path.join(SYS, ".env"), encoding="utf-8").read().splitlines() if "=" in l and not l.startswith("#"))

def groq(path, a, b):
    wav = os.path.join(tempfile.mkdtemp(), "a.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", path, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    bd = "----rb"; body = b""
    for k, v in [("model", "whisper-large-v3"), ("response_format", "json"), ("language", "en"), ("temperature", "0")]:
        body += f"--{bd}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
    body += f"--{bd}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n".encode() + open(wav, "rb").read() + f"\r\n--{bd}--\r\n".encode()
    for _ in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request("https://api.groq.com/openai/v1/audio/transcriptions", data=body,
                headers={"User-Agent": "realign/1.0", "Authorization": "Bearer " + env["GROQ_API_KEY"].strip(), "Content-Type": f"multipart/form-data; boundary={bd}"}), timeout=120)
            return json.load(r).get("text", "").strip()
        except Exception as e:
            err = e
    raise err

beats = {}
for spec in glob.glob(os.path.join(P, "edit*.json")):
    for b in json.load(open(spec, encoding="utf-8")).get("beats", []):
        cid = ((b[6] or {}).get("audio") or {}).get("id") or b[0]
        at = ((b[6] or {}).get("audio") or {}).get("at", b[1])
        if cid in SRC:
            beats[(cid, round(at, 2), round(at + b[2] - b[1], 2))] = 1
model, meta = whisperx.load_align_model(language_code="en", device="cpu")
audio_cache = {}
by_clip = {}
for (cid, a, z) in sorted(beats):
    by_clip.setdefault(cid, []).append((a, z))
for cid, spans in by_clip.items():
    tf = os.path.join(T, cid + ".json")
    tr = json.load(open(tf, encoding="utf-8"))
    bak = tf.replace(".json", ".pre-realign.json")
    if not os.path.exists(bak):
        json.dump(tr, open(bak, "w", encoding="utf-8"), ensure_ascii=False)
    path = SRC[cid]["path"]
    audio = whisperx.load_audio(path)
    dur = len(audio) / 16000
    words = tr["words"]
    # merge overlapping spans (the hook and the body often reuse the same line)
    merged = []
    for a, z in sorted(spans):
        if merged and a <= merged[-1][1] + 0.05:
            merged[-1][1] = max(merged[-1][1], z)
        else:
            merged.append([a, z])
    for a, z in merged:
        wa, wz = max(0.0, a - 0.15), min(dur, z + 0.15)
        text = groq(path, wa, wz)
        if not text or not re.search(r"\w", text):
            print(f"  {cid[-6:]} {a:7.2f}-{z:7.2f}  (no speech heard - left as is)"); continue
        r = whisperx.align([{"start": wa, "end": wz, "text": text}], model, meta, audio, "cpu", return_char_alignments=False)
        new = [{"word": w["word"], "start": round(float(w["start"]), 3), "end": round(float(w["end"]), 3), "realigned": True}
               for w in r.get("word_segments", []) if "start" in w and "end" in w]
        if not new:
            print(f"  {cid[-6:]} {a:7.2f}-{z:7.2f}  (aligner returned nothing - left as is)"); continue
        old = [w for w in words if wa <= w["start"] < wz]
        words = [w for w in words if not (wa <= w["start"] < wz)] + new
        words.sort(key=lambda w: w["start"])
        moved = ""
        if old:
            o0 = next((w["start"] for w in old if re.sub(r"\W", "", w["word"].lower())), None)
            moved = f"first word {o0:.2f} -> {new[0]['start']:.2f}" if o0 is not None else ""
        print(f"  {cid[-6:]} {a:7.2f}-{z:7.2f}  {len(old)} -> {len(new)} words  {moved}  | {text[:70]}")
    tr["words"] = words
    tr.setdefault("aligned", {})
    if isinstance(tr["aligned"], dict):
        tr["aligned"]["realigned_beats"] = True
    json.dump(tr, open(tf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done", slug)
