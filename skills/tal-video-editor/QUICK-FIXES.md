# QUICK FIXES: Tal's plain-words notes mapped to the exact change

Source: the guide "Let Claude edit your reels" that Tal shared on 2026-12-12 (*"This is good for my editing"*). It is a
beginner's guide, and most of it is already in THE STANDARD, usually stricter. This file keeps the parts that add something:
1. the take rule,
2. a table that maps a note to its fix,
3. three filming tips to pass back to Tal.

Where the guide and the house rules disagree, the house rule wins; the table says so in its last column.

## The take rule (talking-to-camera takes, retake-heavy footage)
- **When he repeats a sentence, keep only his LAST complete take of it**, unless an earlier take is clearly better.
  - A last take that trails off ("so something incredible...") is not complete. Nazareth C0476 2026-12-10 kept take 2 only
    because the script matched it.
  - Before choosing, compare every take of the line in the word timings.
- **Cutting pauses:**
  - Cut pauses longer than about 0.4 s inside a talking stretch.
  - Leave about 0.15 s of air between sentences.
  - Never clip the first or last word of a sentence. The standard pads are 0.12 s before the first word and about 0.45 s
    after the last, and they win over the guide's 0.1 s.
- Ground-truth every boundary against the real audio (RMS every 20 ms), never the transcript alone (LESSONS on collapsed
  WhisperX word ends: Iman V4).

## If Tal says this -> do this
| his note | the fix | house rule that applies |
|---|---|---|
| "cuts feel too fast" / "it's rushed" | leave about 0.15 s between sentences; hold reaction shots longer | reactions breathe longer (THE STANDARD) |
| "a word is cut off" / "glitch" | widen that cut 0.1 s each side, then re-check the whole film with re-transcription and 10 fps strips at every cut | the gates are not the check (LESSONS 2026-12-10) |
| "it kept the wrong take" | use the take he names; otherwise the last complete one | take rule above |
| "captions are hard to read" | about 20% bigger, moved up onto the chest, clear of the face | 1-3 words, white with an outline, lower-middle (THE STANDARD); never 5 words |
| "music is too loud" | halve the music level (about -6 dB) and re-export | bed 15-20 dB under the voice |
| "first frame is black" | trim it; run blackcheck | never an empty screen |
| "put a hook on screen" | bold title at the top for the first 3 s with his words | title style per format |

## Filming tips to pass back to Tal when footage is hard to cut
- Pause a full second before redoing a line, so the cut point between takes is obvious.
- Film somewhere quiet. Clear audio gives clean captions and less denoise.
- Say the last, best take all the way to the end of the sentence.

## What the guide does NOT change here
- **Check-in before export.** The guide shows a cut list and waits for an OK first; Tal said "go faster", so we cut, verify
  ourselves and send the preview.
- **Folders.** We keep our own layout: `FOOTAGE IN` / projects, and Frame.io after approval.
- **Music.** Always a track he has the rights to, as the guide says.
