"""python musiccheck.py PROJECT... : is the music really there? loudness of the music and voice stems, the quietest 5 s of music, and the finished file's loudness"""
import sys, subprocess, re, numpy as np
R = "A:/CLAUDE WORK/The_Social_Accords/"
def l(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6)
for d in sys.argv[1:]:
    m, v = l(f"{R}{d}/Edit_Project/build/stem_music.wav"), l(f"{R}{d}/Edit_Project/build/stem_dialogue.wav"); w = [db(m[i:i + 40000]) for i in range(0, len(m) - 40000, 40000)]
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{R}{d}/{d}_FINAL.mp4", "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    print(f"{d:32s} music {db(m):6.1f}  voice {db(v):6.1f}  quietest 5 s of music {min(w):6.1f} at {5 * int(np.argmin(w))} s  file {re.findall(r'I: +(-?[0-9.]+) LUFS', e)[-1]} LUFS peak {re.findall(r'Peak: +(-?[0-9.]+)', e)[-1]}")
