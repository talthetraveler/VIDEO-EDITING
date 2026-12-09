# YEARS IN SECONDS ("7 Years in Dubai in 40 seconds" life-recap)

Reference: Instagram reel `DPHe1svk772`, Rashid Lumunye, "7 Years in Dubai in 40 seconds", 19M views (his own caption). Tal, 2026-11-09: "make this, 2 years traveling the world with no money in 45 seconds like this." Files: `assets/references/DPHe1svk772/` (`DPHe1svk772.mp4` 720x1280, 25 fps, 47.9 s; `sheet_1fps.jpg`, `cuts_raw.txt`, `f_caption.png`). The video itself is never committed to git. MEASURED 2026-11-09.

## What it is
A personal-archive recap. One person, one fact per shot, strictly chronological: arrival, struggle (shared beds, slept at the airport, no job), first job, first camera, first car, mum flown in, followers, golden visa. Every shot is the creator's own phone clip, selfie or photo, and **a short line of on-screen text says what happened**. No VO, no talking, no transitions, no effects. The text is the narration and the picture is the proof. The arc is "from nothing to everything", so the order IS the story and the viewer watches the face and the surroundings get better.

## Measured
| | |
|---|---|
| Length | 47.93 s, 720x1280 (9:16), 25 fps, about 4 MB |
| Cuts | 30 detected (scene score above 0.3) = 31 shots, 37.6 cuts/min |
| Shot length | mean 1.55 s, median about 1.9 s, range 0.96-3.96 s (the 0.2 s one is one blurred Times Square frame inside a longer shot). Cut rhythm is NOT locked to the music |
| Three speeds | 0-17 s about 1.8 s per shot (the struggle, slower, you read each line); 17-31 s about 1.2 s (the climb); 31-48 s about 1.1 s (the success burst), last shot held 1.9 s |
| Text per shot | one line, 2-6 words ("Left Uganda to Dubai", "Landed on a 3-Month Tourist Visa", "Bought My First Camera $500"), plus a year in brackets in the middle third, plus one emoji on about a third of them. Some shots carry TWO lines in sequence (the line changes mid-shot: "still no job" then "stocking food for an entire month"; "Visa expiring" then "visa runs to Oman") |
| Text style | white, bold rounded sans (TikTok/Proxima-like), a thin black outline plus soft shadow, centred, 2 lines max, about 5.5% of frame height per line. **Position is high: first line at 18-21% of frame height** (y about 260 of 1280), clear of the face that fills the lower half. Some shots move it to mid frame when the face is up high ("tried sales" at 31%). No box, no highlight colour, no animation seen at 1 fps (appears with the shot, changes by hard swap) |
| Title | the FIRST shot carries the title in the same style and place: "7 Years in Dubai in 40 seconds" plus a flag and plane emoji. No separate title card. The hook is the claim (years + place + seconds), over a happy full-body shot of him on a high ledge with the skyline |
| Picture | his own archive at mixed quality: front-camera selfies, a document, banknotes, a camera in hand, polished shots at the end. Quality rises through the video and that is the point. Faces are in about 22 of 31 shots, almost always looking down the lens |
| Sound | no narration; a music track only (tiny Whisper on the audio returned repeated non-English fragments, language prob 0.96 pt, i.e. a looped vocal/music bed, not a person talking; the picture shows nobody speaking to camera). Loudness -14.1 LUFS (an Instagram normalisation figure, LESSONS 58, not a mix target). Music bed with an onset period of about 0.52 s (autocorrelation peaks at 0.52, 1.04 s: about 115 BPM). Cuts fall on 2, 3, 4 beats at once, not every beat |
| End | the last shot is the payoff object held up to the lens, smiling ("Golden Visa Holder"), held 1.9 s, hard end, no outro, no CTA |

## Validation of the instruments (LESSONS 53)
- Scene detector: run on the reference itself and checked against its own 1 fps contact sheet. Cuts at 2.44, 4.0, 5.84, 7.56 land on the visible changes (Uganda selfie, airport selfie, shared bed, job hunting). It found the 0.2 s blur frame and merged nothing visible. It does NOT see text swaps inside a shot, so text-change counts come from the sheet, not the detector.
- Cut count = 30 over 47.9 s; the sheet shows 31 distinct pictures. Agreement.
- Onset autocorrelation was not given a known tempo to find; the 0.52 s peak repeats at 1.04, so it is read as "a steady pulse", not a tempo claim.

## Where it differs from the other formats
- vs `move-one-walk-montage.md`: Move is 200 shots at 5 frames, music is the editor, no words, one figure in the same spot. This is 31 shots at 1.5 s, the TEXT is the editor, the figure is anywhere, faces and objects. Move is rhythm; this is narrative.
- vs `cinematic-trailer.md`: the trailer is dialogue, black gaps and a drop. This has no dialogue, no black, no drop, no title card; it never rests.
- vs `no-money-voiceover.md`: that format is VO over B-roll with captions as the voice. Here nothing is spoken; the line sits ABOVE the picture the way `line-above-picture-no-plan.md` does, but changes every 1-2 s and gets a year or an emoji.
- vs Tal's house caption rule (THE STANDARD: ALL-CAPS, lower-middle): this reference uses Sentence/Title case at the TOP third, so the face and the thumb/skateboard stay free. For a recap with a face in the lower half, copy the reference.

## Recipe for Tal ("2 years traveling the world with no money in 45 seconds")
1. First shot: his best full-body or face shot, title on it: "2 Years Traveling the World With No Money". Hold about 2.4 s.
2. Then one beat per country or moment, chronological or escalating (struggle to wins): where he is, what he did, in 2-6 words, present tense, a place name on every beat: "Hitchhiked out of Ulaanbaatar", "A stranger picked me up". An emoji on about a third.
3. Cut speed: first third about 1.8 s, then about 1.2 s, then about 1.0 s, last shot held about 1.9 s on the warmest face.
4. Money line, true: "no money for food, beds or transport"; money comes from content. Never "$ a day", never "zero dollars", no running counters, no dates or a country count (series rules).
5. Faces: his own, and adult hosts looking at the lens. Never identifiable children close.
6. Music: a bed at about 115 BPM from the approved source, not the reference's song. Live audio is not needed (no talking in the reference).
7. Text placed in the top third (about 18-20% of frame height), outline plus shadow, two lines max.

## Honest limits
- Speech check: whisper-tiny on the audio, plus the contact sheet; the tiny model hallucinates on music, so "no narration" rests on the picture (nobody talks, text carries the story) more than on the transcript. No word timings exist. 720p proxy, 25 fps, creator is not Tal: structure, pace and technique only; his pictures and words are never reused.
- Fonts were identified by eye as bold rounded sans, not matched to a named font.
- The year-in-brackets habit is dropped for Tal: no dates on screen.
