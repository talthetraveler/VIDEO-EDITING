# writes premiere/HOW TO OPEN.txt for the Sivan V3 Premiere package (run after premiere-extras.py)
import json, sys
L = json.load(open(sys.argv[1]))['sivan-pov-v2']
mv = json.load(open('premiere/moves.json', encoding='utf-8'))
order = ["VID_20261014_162614_091.mp4", "VID_20261014_163456_092.mp4", "IMG_0206.mov", "IMG_0214.mov", "IMG_0215.mov", "IMG_0217.mov",
         "IMG_0219.mov", "IMG_0220.mov", "IMG_0223.mov", "IMG_0231.mov", "IMG_0232.mov", "IMG_0272.mov"]
by = {x['name']: x for x in L}
rows = [f"  {n:<30} {by[n]['mb']:>5} MB   in  NEEDS TO BE EDITED / {by[n]['folder'].split('NEEDS TO BE EDITED / ')[1].strip()}" for n in order]
txt = f"""SIVAN_V3 - Premiere Pro timeline (FCP7 XML)
============================================

The "Sivan / flowers" street video, current cut: 2:12, vertical 1080x1920, 30 fps.
media/SIVAN_V3_REFERENCE.mp4 is the finished render: your timeline should look and sound exactly like it.
Works in Premiere Pro 2024, 2025 and 2026, Mac or Windows.


1. DOWNLOAD
   a) This whole folder ("SIVAN_V3 - PREMIERE"), keeping the "media" folder next to SIVAN_V3.xml.
   b) These 12 original clips (4.9 GB) from the footage link, and put them INSIDE the "media" folder:

{chr(10).join(rows)}

      (11 are in the SIVAN folder, IMG_0272.mov is in its sub-folder NAS STYLE. The other files in the SIVAN
       folder are not used in this edit.)

2. OPEN
   a) Premiere: File > Import > SIVAN_V3.xml. It opens as a sequence called SIVAN_V3.
   b) Premiere will say the media is offline (the paths were written on another computer). In "Link Media"
      click Locate, open the "media" folder, pick the file it asks for, keep "Relink others automatically"
      ticked. Every clip, caption, logo and music file links.
   c) COLOUR - IMPORTANT: the iPhone clips (IMG_*.mov) are HDR (HLG). Set the sequence to Rec.709 / SDR and
      turn on Auto Tone Map Media (Sequence Settings > Color / Lumetri color management), or they come in
      washed out next to the reference. The glasses clips (VID_*.mp4) are already SDR.


3. WHAT IS ON THE TIMELINE
   V1  every shot, at its exact in/out on the original clip, with the 9:16 crop (Effect Controls > Motion >
       Scale / Position). The last 1.9 seconds are the Social Accords outro, taken from the end of
       SIVAN_V3_REFERENCE.mp4.
   V2/V3  the captions as transparent full-frame PNGs, the exact look of the reference (yellow first line,
       white lines, "Link in bio" at the end). Retime, move or delete freely. V3 is only where two overlap.
   V4  the Social Accords logo, top right (SA_LOGO.png), over the film, not over the outro.
   A1/A2  the original sound under each shot. On most shots the sound comes from the glasses clip even
       when the picture is the phone, because her voice is clearest there - keep it that way.
   A3/A4  the music (SIVAN_V3_MUSIC.wav): Max Richter "On the Nature of Daylight", already cut, levelled and
       faded exactly as in the reference, ducking under every line. Leave its volume at 0 dB.
   SIVAN_V3.srt  the same captions as text, if you prefer Premiere's own caption track (then turn V2/V3 off).


4. NOT IN THE XML - PLEASE ADD BY HAND (each one is also a marker on the timeline, with the numbers)
"""
for m in mv:
    txt += f"\n   {m['at']} - {m['to']}  {m['what']}\n      {m['how']}\n"
txt += """
   Also not in the XML: the noise cleanup on the voices (light wind/street reduction) and the loudness
   levelling between shots. Match the reference by ear (voices around -16 dB, music about 9 dB under them).
   The reference's whole mix is then turned down 1.3 dB so its peaks stay under -1 dBTP; do the same on
   export (target about -14 LUFS, true peak under -1 dBTP).


5. CHECK
   Put media/SIVAN_V3_REFERENCE.mp4 on a track above everything at 50% opacity, or side by side, and scrub
   through: every cut should line up. The crop numbers were checked by arithmetic against the render (shots
   line up within 2 pixels) but could not be tested inside Premiere - if a shot sits a little off, nudge
   Position.

Export: H.264, 1080x1920, 30 fps, high bitrate, AAC 48 kHz.
"""
open('premiere/HOW TO OPEN.txt', 'w', encoding='utf-8', newline='\r\n').write(txt)
print(len(txt), 'chars')
