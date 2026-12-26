"""python newver.py OLD NEW : a new version folder with the shared captions and music; the old version is left alone"""
import sys, os, shutil, re
R = "A:/CLAUDE WORK/The_Social_Accords/"; O, N = sys.argv[1:3]; a, b = R + O + "/Edit_Project", R + N + "/Edit_Project"; assert not os.path.exists(b), b + " exists"
shutil.copytree(a, b, ignore=shutil.ignore_patterns("build", "_cues", "__pycache__", "*.log", "music_bed.wav")); s = open(b + "/build.py", encoding="utf8").read()
assert f'NAME = "{O}"' in s; s = s.replace(f'NAME = "{O}"', f'NAME = "{N}"')
assert s.count("ambience(); timeline()") == 1; s = s.replace("ambience(); timeline()", 'ambience(); sys.path.insert(0, "A:/CLAUDE WORK/The_Social_Accords/_tools"); import musiclib; musiclib.bed(EP + "/music_bed.wav", AT, T, OUTRO, MUSIC); timeline()')
k = '          "beats": beats}'; assert s.count(k) == 1
s = s.replace(k, '          "music": {"file": EP + "/music_bed.wav", "start": 0, "level": .66, "under_voice": .27, "sections": [{"at": X[0][0], "mood": "all"}], "under": globals().get("DUCK", []), "dips": globals().get("LIFT", [])}, "beats": beats}'); open(b + "/build.py", "w", encoding="utf8").write(s)
c = open(a + "/caps.py", encoding="utf8").read(); t = re.search(r'TITLE = (".*?"); TITLE_ON, TITLE_Y = ([\d.]+), (\d+)', c).groups()
open(b + "/caps.py", "w", encoding="utf8").write(f'''# look, joining rules and drawing: ../../_tools/caplib.py
import os, sys; EP = os.path.dirname(os.path.abspath(__file__)).replace("\\\\", "/"); sys.path.insert(0, "A:/CLAUDE WORK/The_Social_Accords/_tools"); import caplib
TITLE = {t[0]}; TITLE_ON, TITLE_Y = {t[1]}, {t[2]}
def main(inp, outp, AT, LEN, full=False): caplib.main(EP, inp, outp, AT, LEN, TITLE, TITLE_ON, TITLE_Y, full)
if __name__ == "__main__": import build; caplib.show(caplib.cues(EP, build.AT, build.LEN))
''')
print("made", b)
