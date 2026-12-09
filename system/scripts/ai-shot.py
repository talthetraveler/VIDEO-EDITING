# AI B-roll shot with Agnes AI video (agnes-video-v2.0, free, Tal's key AGNES_API_KEY in system/.env). Runs on Agnes's servers, not the laptop GPU.
#   python system/scripts/ai-shot.py "<what the shot shows>" <out.mp4> [--seconds 5|10] [--image first_frame.jpg_url] [--wide]
# Tal 2026-11-15: "for the shots ... where I'm scrolling through a computer ... you can just find B-rolls, or generate with AI."
# RULES (LESSONS 133, memory missing-shots-graphics): hands, backs, objects, places. Never a face standing in for a real person,
# never a real brand UI, never an event that did not happen. Look at every result before it goes in a cut.
import json, os, re, sys, time, urllib.request, urllib.error, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for line in open(os.path.join(ROOT, ".env"), encoding="utf8"):
    if line.startswith("AGNES_API_KEY="):
        KEY = line.split("=", 1)[1].strip().strip('"')
STYLE = ("Realistic handheld documentary footage shot on a Sony camera, natural light, natural colors, slight camera shake, "
         "shallow depth of field, no text overlays, no logos, no visible faces. ")
NEG = "cartoon, illustration, CGI look, plastic skin, faces, watermark, logo, readable brand names, subtitles, distorted hands, extra fingers"
MODEL = "agnes-video-2.5-flash"   # 2026-11-15: agnes-video-v2.0 answers "temporarily unavailable"; 2.5 uses a new request shape

args = sys.argv[1:]
prompt, out = args[0], args[1]
secs = str(min(12, max(4, int(args[args.index("--seconds") + 1])))) if "--seconds" in args else "5"
body = {"model": MODEL, "prompt": STYLE + prompt + " Avoid: " + NEG, "mode": "text", "seconds": secs, "size": "720P",
        "aspect_ratio": "16:9" if "--wide" in args else "9:16"}
if "--image" in args:                     # first frame from a hosted image URL (keyframe mode allows only first/last frame)
    body.update(mode="keyframe", first_frame=args[args.index("--image") + 1])
H = {"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}


def call(url, data=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers=H)
    return json.load(urllib.request.urlopen(r, timeout=120))


res = None; t_sub = time.time()
while time.time() - t_sub < 3600:         # free key: about one video a minute, and the free queue is often full (503 video_queue_full)
    try:
        res = call("https://apihub.agnes-ai.com/v1/videos", body); break
    except urllib.error.HTTPError as e:
        msg = e.read()[:200]
        print(f"{int(time.time() - t_sub)}s submit {e.code} {msg}", flush=True)
        if e.code == 429 or e.code >= 500: time.sleep(90); continue
        sys.exit(f"submit failed HTTP {e.code}: {msg}")
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:   # the laptop's internet drops for a moment
        print(f"{int(time.time() - t_sub)}s network {str(e)[:80]}", flush=True); time.sleep(60)
if res is None: sys.exit("Agnes refused for an hour (queue full / rate limit). Try again later.")
vid = res.get("video_id") or res.get("task_id") or res.get("id")
print("submitted", vid, flush=True)
t0 = time.time()
while True:
    time.sleep(15)
    try:
        st = call(f"https://apihub.agnes-ai.com/v1/videos/{vid}")
    except Exception as e:
        print("poll error", str(e)[:100], flush=True); continue
    s = str(st.get("status", "")).lower()
    print(f"{int(time.time() - t0)}s {s} {st.get('progress', '')}", flush=True)
    if s == "completed": break
    if s == "failed": sys.exit("FAILED " + json.dumps(st)[:400])
    if time.time() - t0 > 1800: sys.exit("timed out after 30 min, video_id " + vid)
url = next(iter(re.findall(r'https?://[^"\s]+?\.mp4[^"\s]*', json.dumps(st).replace("\\/", "/"))), None)
if not url: sys.exit("completed but no mp4 link in: " + json.dumps(st)[:600])
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
open(out, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=300).read())
print("saved", out, os.path.getsize(out), "bytes")
w, h = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", out],
                      capture_output=True, text=True).stdout.strip().split(",")[:2]
print("size", w, "x", h, "- LOOK at a frame: Agnes 2.5 vertical clips sometimes come back lying on their side")
