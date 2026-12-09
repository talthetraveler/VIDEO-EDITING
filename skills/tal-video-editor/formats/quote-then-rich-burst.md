# QUOTE THEN ONE-WORD PAYOFF BURST ("The true version of rich")

Source: `C-AevfTo_Ma` (@joshukzz, caption "The true version of rich", 3.6M likes, 4.2K comments). MEASURED 2026-11-09 (Tal: "or a video like this"). Files in `assets/references/C-AevfTo_Ma/` (720x1280 download, info.json, `frames/sheet.png` 6 fps contact sheet, `frames/t.png` 1:1 text crop).

## What it is
An 8.3 s reel with ONE idea: a quote people say (`"I want to be rich when I'm older"`), answered by one word (`Rich`) laid over a burst of the life you can already have. No voice, no story, no explanation. The viewer fills the argument in, which is why it shares and gets 4K comments (people argue and agree). It is the one-line-then-pure-footage family of `no-money-templates.md` (T24, DVEVY0biK95) with two differences: the line is a QUOTE that the footage contradicts, and the payoff is a single repeated word that stays on screen through every cut.

## Measured (instruments checked, LESSONS 53)
- 8.30 s, 720x1280, 30 fps, VP9 + AAC, 249 frames. Control for the cut detector: frame-difference on 72x128 gray, threshold 3x median + 4; ffmpeg `scene` filter returned NOTHING at 0.12 and 0.25 so it was rejected, and the frame-diff result was matched against the 6 fps contact sheet (every claimed cut shows a different place).
- **Shots: 11 (10 cuts), 72 cuts/min overall.** Cuts at 3.07, 3.47, 4.03, 4.53, 4.97, 5.53, 6.07, 6.50, 6.93, 7.47. Shot 1 (the hook) is one continuous handheld take, 0 to 3.07 s. Then nine hard-cut shots of 0.40 to 0.56 s (median 0.5 s) and a last hold of about 0.83 s. Only hard cuts, no transitions.
- **Hook (0 to 3.07 s):** selfie POV while hiking on snow, face FILLING the frame, eyes wide, hand over mouth ("shock"); on the second half the arm whips round to point at the view (fast whip-pan blur, then the mountain at dusk). Face + motion + the quote, all in the first frame.
- **Montage (3.07 to 8.3 s), all scenic and human-sized, vertical:** dusk camp with two sleeping bags; selfie in helmet on a ridge (the second face); friends running arms out in a meadow; two people sitting looking at peaks; legs dangling over a ledge; tent on a green slope at golden hour; hiker on pink snow at sunset; hiker by a turquoise river; person crouching at the water; lone hiker facing the peaks (end hold). Pattern: ONE person small in a huge landscape, 3 of 9 shots with a second person, golden or pink hour in 8 of 9. No grade added; it is the light.
- **Text, exact words:** (1) `"I want to be rich when I'm older"` with curly quotes, sentence case, 0 to 3.07 s, hard cut off. (2) `Rich`, capital R only, 3.07 s to the end, constant over every cut (never animates). Both: white, regular weight, Helvetica/SF-style sans, soft thin dark shadow, no outline, no box, centred, baseline at y = 51% of the frame (the middle, NOT lower-middle). Sizes at 720 wide: line (1) 477 px wide = 66% of the frame, cap height about 17 px (about 46 px font at 1080); `Rich` cap height about 25 px (about 58 px font at 1080). This is the style of Instagram's own text tool, kept on purpose.
- **Audio:** no speech found (energy only, not transcribed, so "no speech" is not proven). Constant music bed, -14.1 LUFS integrated (IG normalisation, LESSONS 58), LRA 1.1 LU, true peak -4.1 dB. Onset autocorrelation 120 to 126 BPM (the control, a synthetic 120 BPM click track, returned 121 to 123 on the same code, so the instrument is good to about +/-3 BPM). Cuts land about one per beat after the hook (0.5 s grid at 120).
- **Grade/camera:** no grade, no letterbox. Hook is phone selfie; montage is a mix of phone, action camera, and drone-height wides. Slow subject, locked or gently moving shots.

## Why it works (shareable)
1. The quote is something everyone has said or heard; the first second is a stranger's face reacting to it.
2. One word as the whole payoff = zero reading, the footage does the persuading.
3. Every shot is a place you want to be and it is free: the message is "rich = this", and "when I'm older" is the thing being corrected.
4. Under 9 s, so it loops and gets rewatched; comments fill with "so true".
5. Ends on a person looking at the view, an invitation, no CTA.

## Recipe for Tal
- Line (1): `"I want to be rich when I'm older"` (or a sibling quote he has really heard; keep it a real quote, no "$ a day"). Open on HIS face, mid-motion, reacting, in the first frame.
- Cut at 120 BPM so any 120 BPM bed lands: hook 3.0 s (6 beats), nine shots of exactly 0.5 s, closing hold 1.0 s = 8.5 s.
- Footage rule: ONLY places and moments his trip actually gave him (free scooter, sea caves, sunset, a cliff, a host's table). Golden/blue hour, drone wides are best, one person small in frame. No money numbers, no people we have not cleared.
- Text: copy the style above (Arial regular as the stand-in, white, soft shadow, y 50%). `Rich` stays on every shot after the hook.
- Music at delivery only (the coordinator adds the bed); give the BPM.
- First build: `A:/CLAUDE WORK/reels/recreate-C-AevfTo_Ma/` (Cyprus, 2024-10: free scooter, Ayia Napa/Cape Greco drone).
