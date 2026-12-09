# A music bed for one story from Tal's own library (Google Drive "Sound Design / Background Music", copied to A:/CLAUDE WORK/...).
# Tal 2026-11-24, after his Sheikh Musa reel: "copy the SFX and the VFX ... I've given you Google Drive, video, music ... all that you have".
# Run inside a version folder:   python ../../ai-story-kit/pickmusic.py "<Mood>/<file>.mp3" [start_seconds]
# Writes sfx/music_lo.wav at the level the engine expects (the same mean level as the old shared bed), with a fade in and a fade out,
# long enough for the whole film. Every story used to share ONE bed copied from an old project; now each gets its own track.
import sys, os, re, subprocess
LIB = "A:/CLAUDE WORK/reels/shorts/music/drive-sound-design/Background Music"
src = os.path.join(LIB, sys.argv[1])
start = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
assert os.path.exists(src), src


def vd(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"mean_volume: ([-\d.]+)", e).group(1))


ref = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../ai-story-elie-wiesel/v1/sfx/music_lo.wav")
dur = 95.0
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(dur), "-i", src, "-ar", "44100", "-ac", "2", "sfx/_m.wav"], check=True)
gain = vd(ref) - vd("sfx/_m.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "sfx/_m.wav", "-af", f"volume={gain:.1f}dB,afade=t=in:d=0.6,afade=t=out:st={dur - 3}:d=3", "sfx/music_lo.wav"], check=True)
os.remove("sfx/_m.wav")
open("sfx/MUSIC.txt", "w", encoding="utf-8").write(f"{sys.argv[1]} from {start}s (Tal's Drive library)\n")
print("music ok", sys.argv[1], round(vd("sfx/music_lo.wav"), 1), "dB mean")
