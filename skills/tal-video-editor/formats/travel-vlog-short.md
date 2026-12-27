# TRAVEL-VLOG SHORT: one real street conversation, 45 to 60 seconds

Tal, 2026-12-27, for the Tel Aviv protest night: *"4 shorts that tell stories, with me speaking and questioning people, like 45 seconds, 50 seconds,
maybe 1 minute maximum ... similar to Seal on Tour and all these other travel vloggers."* He then sent a Nate Friedman reel as a reference.

**Status:** measured from references. No short in this format has been approved yet.

## What was measured
**Seal On Tour** (8 shorts, 15 to 66 s; pictures of 4 and words of 5 checked):
- One real conversation from start to finish. 0, 1, 2, 8 and 16 cuts: mostly unbroken takes.
- A title at the top from the first to the last frame, usually a quote from the person: "You is guest", "Your telling lies".
- Wide footage sits as a near-square picture in the middle with a blurred or black background. Captions sit low inside the picture.
- Captions 1 to 5 words, small, bold: **yellow = the host, white = the other person**.
- Only street sound. No music, no effects.
- Opens on his greeting or question in the first second. Turns the camera to himself for the reaction. Ends on a reaction or one line of what he thinks.
- Views, for scale: 16 s perfect-timing joke 611K; 23 s 126K; 20 s 116K; 52 s Dearborn talk 66K; 66 s free juice 29K. Short and funny travels furthest.

**Nate Friedman, DhZFpYeThIW** (80 s, 62.5K likes):
- The first words are the hard question. Title box for the first ~6 s, then a small show logo.
- 11 cuts in 80 s, median ~7 s. Cuts between a wide two-person shot (full width on black) and a full-height close-up.
- One word at a time, white with a dark edge. No music.
- Short follow-up questions, each built on the last answer. Ends on the answer that says it all.

## Our version
1. First second: his question, or the strongest line of the answer. No walking in, no explaining.
2. **One person or one situation per short.** Question, answer, follow-up, turn, ending. Never a list of unrelated quotes.
3. 45 to 60 s. Cut dead air and repeated words, never someone's sentence.
4. Vertical clips fill the screen. Wide clips are cropped to the speaker when the face stays sharp; when two people matter, use the wide picture.
5. Captions: his words gold, other people white, English only, never on a face.
6. Title on top: what someone said or what happened, in plain words. No bait that the clip does not answer.
7. Street sound, cleaned lightly. No music under an argument.
8. **Tal's tone: curious and warm, never a gotcha.** Take the structure of the interview reel, not the trap. On politics let each side finish its thought,
   and never cut an answer so that it says something else.
9. A crowd shot or a sign goes in only if it explains the line being said.

## The kit: `system/social-accords/travel-vlog-short/`
Order for a night of raw camera files (4K wide, English or mixed):
1. `ingest.py` (words of every clip), `prox.py` (small copies), `read.py 1 60` (read them all), `sheet.py` / `strip.py` (see them).
2. Write the short in `shorts.py`: clip, from, to, where the frame looks (`f`), who says what (`say`, or `tr` with exact times).
3. `vlog.py look <key>` (pictures in a minute) and `pre.py <key>` (listening check). Fix. Only then `vlog.py all <key>` (about 3 min).
4. `check.py <key>` on the finished file, `sh.py <key>` for one still a second plus the last frame (it must be a face), then send.

What worked on the first night (143 clips, nine shorts): start on the question; a zoom of 1.15 to 1.35 on the answer gives a second "camera"; kindness between
strangers (a free drink, a free ride, a free haircut) is as strong as the hard questions.

## Second shape: the best of the night, very fast (Tal, 2026-12-27)
For a night with real action, make one of these next to the single conversations. 50 to 60 s, about 20 shots, 1.5 to 4 s each.
Scariest line, how he got in, danger, question + warm answer, danger, something funny, question, danger, question, run, his own thought.
Title on top the whole time in its own strip (`band=380, title_y=245, title_s=999`), second line in Tal gold. Real street sound. LESSONS 312.

## Square look (Tal's screenshot, @arthurhilltravel Short, 2026-12-27)
Measured from the still, scaled to 1080x1920 (one still: layout only, no cuts or sound):
- Picture 1080x1080, from y=420 to 1500. Behind it the same frame, zoomed to fill and strongly blurred.
- White title box about 730 wide, two centred lines, y=292 to 444, so it covers the top 24 px of the picture. Bold black sans, about 62 px, line step 74.
- Theirs has the country flag above the box. Tal wants it INSIDE the title. Emoji flags do not draw on Windows: the engine draws it (`{il}`).
- Captions about 720 wide, on the picture, baseline about y=1275. Theirs are yellow with a black outline; ours keep his gold for him and white for others.
Ending with "Comment LINK": LESSONS 313.
