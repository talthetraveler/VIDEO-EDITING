# GLITCH HUNT (2026-12-06). Tal: "you see that there are glitches with this? ... both of them, they have like glitches."

Find and fix every visible glitch in your stories. A glitch = anything that looks broken on a phone: a 1-3 frame flash of a
different picture (source cut / stale first frame / wrong in-point), a jump or stutter inside a shot, a frozen frame where
motion should be, a black/blank/half-loaded frame, a caption that flickers or jumps, a logo/overlay that pops in, a hard
audio click or a word cut off.

Tools (in system/projects/ai-story-kit/): `python framescan.py <video> timeline.json` (flashes, jumps not at a planned cut,
stutter), `python cutscan.py draft.mp4 timeline.json` (a second jump within 5 frames of a cut = stale/wrong first frame),
`python audioscan.py "<name> V1.mp4"` (clicks; most are the intentional impact hits on WHO/years/last word - check against
the <audio> sfx in index.html). NOTE: fast real camera motion (sports, whip pans, handheld) also scores as "jumps": LOOK
before you call it a glitch.

FOR EVERY FLAG: extract the frames at full rate around it and LOOK, e.g.
  ffmpeg -ss <t-0.2> -t 0.5 -i final_draft.mp4 -vf "scale=135:240,tile=15x1" -frames:v 1 strip.jpg
(scratch files only in C:\Users\taldo\AppData\Local\Temp\claude\1b32f1a5c62b844e\d805ccf2-05d2-4875-8beb-cf55318cf9c8\scratchpad\glitch-<story>\).
Also skim the whole film at 10 fps (tile sheets) for anything the scanners miss.

FIX in story.py (the usual: move a clip's @in-point past a source cut, shorten a shot so it ends before one, swap a broken
clip), re-crop/trim local src files if needed (keep originals in src/_orig/). Then rebuild as in FIX-BRIEF-2026-12-06.md
(touch voice.wav + words.json first if no narration changed, so nothing re-transcribes; run fix_words.py if the folder has it
and words changed; engine.py > _eng.log; musicshape.py; jscheck). Check the new in-points against the source again.
NEVER render or run hyperframes. Don't edit shared kit files.

HAND BACK per story: each flag -> real glitch or motion (with the time), what you changed, anything you could not fix.
