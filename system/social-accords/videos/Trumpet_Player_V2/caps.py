# look, joining rules and drawing: ../../_tools/caplib.py
import os, sys; EP = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); sys.path.insert(0, "A:/CLAUDE WORK/The_Social_Accords/_tools"); import caplib
TITLE = "POV: MEETING A STREET MUSICIAN\nFROM UZBEKISTAN 🇺🇿 IN ISRAEL 🇮🇱"; TITLE_ON, TITLE_Y = 4.2, 290
def main(inp, outp, AT, LEN, full=False): caplib.main(EP, inp, outp, AT, LEN, TITLE, TITLE_ON, TITLE_Y, full)
if __name__ == "__main__": import build; caplib.show(caplib.cues(EP, build.AT, build.LEN))
