# FORMAT — Street Q&A, one person ("Dose of Society" style)

Tal, 2026-12-19: *"study how this video is edited deeply so you can recreate it exactly ... I'm going to give
you clips that are similar."* Three reels from **@doseofsociety**, measured 2026-12-19 (low-res copies + study
in `assets/references/dose-of-society-2026-12-19/`, gitignored):

| reel | who | length | likes | comments |
|---|---|---|---|---|
| Da3BSRDNznw | Matt Damon, London rooftop | 63.7 s | 70K | 638 |
| DgdA46EI_BS | Beyhan, Istanbul (in New York) | 60.0 s | **951K** | 9.6K |
| Dg7_lzNonqm | Rath, Ghana (in a rainy city) | 77.3 s | 11K | 3.3K |

**What it is:** ONE stranger, ONE camera, ONE deep question, the answer cut tight, and a name and city at the end.
No B-roll, no music, no graphics, no title card, no outro. The whole edit is the cuts and the captions.
This is NOT `street-interview.md` (many people, one question, a chorus). Here one person carries the reel.

> **WHAT MATTERS (Tal, 2026-12-19, after the first study):** *"You don't need to copy the exact same caption style.
> It's okay if you change it up a bit. But the idea is just so you can see how it's in the middle, how the camera's
> focused on her, the audio, clean up the back audio."* So the priorities, in order:
> 1. **The person is centred and the camera stays on them.** Face in the middle of the frame, top third, chest-up.
>    If a take drifts off-centre, reframe the crop on the face; never let them sit at the edge.
> 2. **Clean audio.** Their voice clear, the street noise behind pulled down: `"denoise": "auto"` (DPDFNet) in
>    edit.json, and prove the words still transcribe the same. This OVERRIDES section 5 below (they leave the street raw).
> 3. The question-then-answer shape and the tight jump cuts.
> 4. Captions: close is enough. The `dose` style below is a near match; changing it up is fine.
>
> **Tal coaches the interviewer on camera** (2026-12-19): *"I tell her what to say ... then she asks the question ...
> then she messes it up. So just use the last version."* Only her final clean ask is heard. Measure the pitch of every
> question beat (hers ~225-260 Hz, his ~90-150 Hz); a question Tal asked himself becomes a silent card over the guest
> listening (`"card": "<question>"` + `"audio": {"id", "at": <a silent gap>}` in the beat's push). Footage is iPhone
> Dolby Vision HLG: `system/scripts/iphone-sdr.py` converts it (libplacebo, DV applied) before cutting; build-edit does it
> automatically (LESSONS 2026-12-19). A matrix-only change looks exactly as washed out as the raw HDR.

Below, **[M]** means measured on the files, and **[E]** means judged by eye from frames.

## 1. How it is shot

- **One iPhone, vertical, handheld by the interviewer**, at the subject's eye level and about an arm's length
  away. The framing runs from chest up: the head sits in the top third, with the eyes at about 25-30 % of the
  height. The subject is centred, and you can see a recognisable place behind them (a shop window, a rooftop
  skyline, a stone street). **[E]**
- **A branded handheld mic**: a black foam windscreen with a printed logo, held by the interviewer, entering from
  the bottom centre. The mic is a BRAND ELEMENT: it is the only logo in the reel. **[E]**
- Natural daylight, no lights and no grade beyond the phone's own look. The audio comes from the mic. **[E]**
- The interviewer is never seen. Their voice is heard asking each question.

## 2. Story shape (the same in all three) **[M from the transcripts]**

1. **0-3 s: the question, asked off camera, over the subject LISTENING** (the mic is pulled away to the
   interviewer, so it is out of frame). The question is deep and personal: *"Your last heartbreak, was it your
   fault or theirs?"*, *"What's an experience that changed your life?"*, *"What matters way less than you thought
   it would?"* That is the hook: the viewer wants the answer, and the face is already reacting.
2. **The answer, with short follow-ups.** The interviewer pushes deeper 3-5 times in 2-6 words each: *"How long
   were you guys together?" "Did you see it coming?" "Did it hurt?" "Do you have to see her?"* Every follow-up
   is kept. It is the rhythm of the reel, and each one is a small hook.
3. **The advice or message turn** near the end: *"What advice would you give to someone who...?"*, *"If you could
   say something to your daughter right now?"* That gives the emotional payoff.
4. **The ending: "Can I have your name and where you're from?"**, then *"My name is Beyhan. I'm from
   Istanbul."* The video holds on the smile for about 1 s after the last word, then ends. There is no end card. **[M]**

Length 60-77 s, 204-216 words, **169-206 words a minute** **[M]**: dense, with no air.

## 3. The cuts **[M]**

| | Matt | Beyhan | Rath |
|---|---|---|---|
| cuts | 15 | 24 | 12 |
| cuts / min | 14.1 | 24.0 | 9.3 |
| median shot | 2.79 s | 2.20 s | 4.60 s |
| air after the last word, before the cut (median) | 0.33 s | 0.18 s | 0.26 s |
| cut to the next word (median) | 0.10 s | 0.03 s | 0.10 s |

- **Every cut is a jump cut inside one continuous take.** They remove the pauses, "um"s, restarts and slow
  stretches, and keep only the words.
- **Cut tight:** about 0.2-0.3 s of air after the last word, and the next shot starts with the next word already
  coming (0.0-0.1 s). Our own house rule (0.12 s before, ~0.45 s after) is looser at the tail: for this format,
  keep **0.2-0.3 s after** and **<=0.1 s before**, still never clipping a word.
- **Hide the jump with a punch-in.** On a jump inside an answer, the next shot is digitally scaled about 115 %
  (centre-weighted on the face), then back to 100 % on the next jump. The scale changes at the cut and is never
  animated. Seen frame by frame on Beyhan at 5.93 s. **[E]**
- **The question to answer cut:** the opening question (mic out of frame) cuts hard to the answer (mic in frame).
- The cut rate follows the speaker. A fast talker with many restarts (Beyhan) gets about 24 cuts a minute; a
  calm talker with long sentences (Rath) gets about 9, and holds up to 20 s when the thought is unbroken.
  Cut on the thought, not on a clock.
- No transitions, no whooshes, no zoom moves. **[M: no music or SFX was found; E: no transitions on any sheet]**

## 4. Captions **[M on 720x1280 frames, scaled to 1080x1920]**

Two looks, the same font:

| | opening QUESTION | everything after (answer + follow-ups) |
|---|---|---|
| position (text centre) | **y ≈ 0.62** (over the chest) | **y ≈ 0.84** (low, just over the mic head) |
| text block height | ≈ 6.5 % of the frame (≈125 px at 1920) | ≈ 3.4 % (≈66 px at 1920) |
| words per caption | 1-2 ("Your last" / "heartbreak," / "or theirs?") | 1-3, about 2 on average (131 changes for 204 words on Beyhan) |
| hold | as long as the words take | median 0.43-0.67 s |

- **Font: a geometric sans that reads as Futura (Medium/Book)**, white, **sentence case with real punctuation**
  (commas, full stops, question marks), a **soft dark drop shadow, no outline, no box**. **[E]** On this
  machine use **Century Gothic** (`C:/Windows/Fonts/GOTHIC.TTF`, the regular weight, not the bold) as the
  nearest installed face. Jost (free, OFL) is a closer Futura clone, but it is not installed.
- **Captions appear by a hard cut, with no pop, fade or build** (checked frame by frame at 30 fps). They change
  on the word timing, and there is no caption during silence.
- No key-word colour, no emphasis, no caps. The plainness is the style.
- The follow-up questions use the SAME small lower captions as the answer. Only the opening question gets the
  big mid-frame look.

## 5. Sound **[M]**

- **No music.** Between words the level is about 8-10 dB under speech (Beyhan -24 dB vs -17 dB speech), and the
  spectrogram there shows only broadband street noise, with no tonal lines. None of the three posts has a song
  attached.
- Live street ambience under everything, untouched. No SFX.
- Platform loudness is about -14 LUFS (IG normalises; it says nothing about their mix).

## 6. Recreating it with Tal's clips

1. Read the whole transcript. Find the question, the follow-ups, the advice or message line, and the name/city line.
2. Open on the question over the listening face (0-3 s). If Tal asked it with the mic on him and his face is in
   frame, start on the subject's reaction instead; the question audio carries it.
3. Cut the answer to the words: 0.2-0.3 s tail, <=0.1 s lead, every pause, "um" and restart out. Alternate
   100 % / 115 % scale on the jumps inside an answer.
4. Keep every follow-up question. End on the name and city, then hold the smile for about 1 s.
5. Captions as in the table above (needs the `dose` caption style, below). No music, no title, no B-roll.
6. Tal's own brand rules still apply on top: the logo top right (`stamp-logo.py`) and the 1 s gold SA ending
   screen, unless Tal says this format goes without them. **Ask him on the first one.**

**Pipeline status 2026-12-19:** built. `"captionStyle": "dose"` in edit.json, `"question": true` on the opening
beat's push; measured against the reference frames (question width 740 px = theirs, answer 502 x 67 px vs 555 x 66).
The old note, kept for the record: the two-size captions were **not built yet**. They need a `"captionStyle": "dose"` in `phrase-captions.py` / `render-caption.py`
(big question cue at y 0.62, small answer cues at y 0.84, Century Gothic, shadow, no outline) and a per-beat
`"question": true` flag. Build it on the first real clip and test it against `study/f_q.png` / `study/f_a.png`.
