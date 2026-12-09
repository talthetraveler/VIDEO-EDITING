# FORMAT — Cut-out host story ("Women Changing the World" look, @sherisesinabundance)

Tal, 2026-11-29, sending two of her reels: *"I love this, so I want to watch every detail so you can copy this, sound
effects, editing ... copy exactly the editing style, so I'll give you the raw video of someone speaking, you can do the
same."* Input = raw talking-head footage of a speaker. Output = this look. Measured 2026-11-29 (every second looked at as
frames, every 0.1 s at the pop-ins, Groq word timings, cuts + punch scale, demucs 4-stem sound map). Files:
`assets/references/copy-refs-2026-11-29/` (DfMrqjyALy_ Joyce Banda 20K likes, DSudOsyjbSi SZA 442K likes, `more/` = 5
more of her reels incl. DMsRcS0BIRS 559K). Nobody listened: sound findings are measured, not heard.

## The numbers

| | Joyce Banda (DfMrqjyALy_) | SZA (DSudOsyjbSi) | her other 5 |
|---|---|---|---|
| length | 42.5 s | 50.3 s (+0.3 black) | 37-55 s |
| speech | 224 wpm, from 0.0 s | 176 wpm | 180-205 wpm |
| cuts | 12 (17/min), median 2.5 s, 8 are jump cuts in her take | 15 (18/min), median 2.1 s | 9-29 shots |
| host on screen | ~70% (always composited) | ~45% | 20-50% |
| music bed | ~18 dB under the voice, 129 BPM, quiet | ~16 dB under, 152 BPM, bass-led hip-hop | - |
| loudness | IG-normalised, not her mix | | |

## The structure (constant across 7 of her reels)
1. **Hook in the first 4 s**, two families: "You've seen what happens when men [run the world / hoard power]. Here's what
   happened when a woman [did / shared it]." (4 of 7, incl. her 3 biggest) or a hard stat ("She was 18 when she stopped the
   world's biggest banks..."). The two "men" are shown as cut-outs beside her head; the woman pops in on "a woman".
2. **"We're talking about <NAME>."** + a name sticker (below) by ~5 s.
3. **The proof run**: one short fact per 2-5 s, each SHOWN (an article with the headline highlighted, a photo, B-roll of
   the thing said - the line is the shot list). Numbers get the gold word ("$30,000", "1,400 free meals", "35 Luxury Cars").
4. **The pivot ~85% in**: "And maybe most powerful of all..." / "She didn't rule from a palace..."
5. **The CTA question to the viewer**, host back on screen: "Imagine if the US did this... Would we be better off? Let me
   know in the comments." / "So who's an artist that makes you proud to be their fan? Tag them below." Ends on it.

## The look, element by element (all measured on her frames, 720x1280 scaled to 1080x1920)
- **The host is CUT OUT of her background** (person matte) and composited over a different background per beat: a park,
  a playground, the article page she's citing, concert footage of the subject, a waving flag (Malawi, then the US for
  "Imagine if the US..."), a globe. She stays the same size, lower-centre, head at ~0.30 H. Between backgrounds: hard cut
  or a warm **orange/yellow light-leak flash** (~0.3 s, 4.0-4.3 s in Joyce).
- **Cut-out people beside her head** (Trump/Vance, Musk/Tate, the subject): each slides in from a frame edge in ~0.3-0.4 s
  with a little overshoot, then drifts slowly; a globe rises behind them (1.0-1.3 s) and the subject pops on top of it on
  "a woman" (2.5-2.9 s). All gone on the next background.
- **Name sticker**: torn-edge white paper strip, grey regular sans ("Joyce Banda"), centre-right at ~0.60 H, with the
  subject's cut-out photo sliding up from the bottom-left corner beside it (4.6-5.1 s, ~0.4 s).
- **Article cards**: a real news page (white, black serif headline) fills the top half, slowly panning sideways; the
  headline gets a **yellow highlighter** (237,212,0) sweeping across it; the host cut-out sits over the lower half.
  A tweet screenshot works the same way (green highlight on the line that matters).
- **Photo cards**: a photo on a white page, sliding in, a bold black caption above it ("She launched", "to ocean cleanup").
- **Full-screen B-roll** (no host) for the strongest facts: the subject on stage, the work being done.
- **Captions**: small white bold sans, 1-4 words, centred at ~0.74 H (~40 px cap height at 1080 wide, soft shadow, no
  box), changing with the phrase. **ONE gold-yellow serif ITALIC word or phrase with a soft glow** (sampled 228,235,71 to
  237,212,0), larger, on its own or under the white line, 2-5 times a reel, on the number / the name / the striking
  detail. **The single most important line once in a white pill, black text** ("when a woman did").
- **Grade**: none on the host; B-roll as found.

## The sound
- **Music bed under the whole reel, low** (16-18 dB under the voice), a steady beat (129-152 BPM), no drop. Track not
  identified: Tal picks one in Instagram's library or from his own music.
- **SFX on every graphic entrance and background change**: a low whoosh/hit (measured as the loudest transients in the
  non-voice stems, -23 to -28 dB, ~500-900 Hz, landing within 0.05 s of the pop / transition: 1.14, 4.10, 5.27, 10.68,
  13.27, 18.99, 21.11, 25.59, 27.59, 29.14 s in Joyce). The rest of the transients sit on the music's beat. Our own
  whoosh/pop (`scripts/make-sfx.py`) stands in - no third-party sound.

## Building it from Tal's raw talking-head footage
1. Transcribe + align (existing pipeline); write the beat list: hook / name / one fact per 2-5 s / pivot / CTA - each beat
   names its background (article, photo, B-roll, flag, place) and its pop-ups (cut-out people, name sticker, gold word).
2. **Person matte**: `npx hyperframes remove-background <clip> -o host.webm` (verified here, ~1 s per frame on CPU: a
   45 s take is ~25 min). Same tool cuts out the people / photos for the stickers.
3. Sources: real article pages (screenshots, cited), real photos/B-roll (credited, never generated unless Tal says so),
   flags (public domain).
4. Compose in HyperFrames (one scene per beat: background layer -> host matte -> stickers -> captions), SFX on each entrance,
   music bed at -18 dB under the voice, then the usual gates (captions against the final audio, flash frames, -14 LUFS).
**Status 2026-11-29: studied, storytelling mapped line by line (below); NOT built.** Tal: *"no, I'll give you the
footage to do it with ... you just need to study how to edit, like the storytelling ... I'll give you the video like
Sheri does."* Wait for his take; never test-build this look on other footage of his (LESSONS 286).

## The storytelling, line by line (2026-11-29: every sentence of 7 reels read; Joyce + SZA as frames at each sentence)
Sheets = one frame at the start and middle of every sentence with the sentence under it (rebuildable from
`*.words.json` + the mp4s in `assets/references/copy-refs-2026-11-29/`).

### The script she reads (same skeleton in all 7: a written script read in one take, no pauses, no "um")
| part | where | her words (pattern) | job |
|---|---|---|---|
| HOOK | 0-4 s | "You've seen what happens when men **run the world**. Here's what happened when a woman **did**." / "...men **hoard power** ... a woman **shared it**." / "...men **tell our stories** ... a woman **tells the truth**." Or one shocking fact: "She was 18 when she stopped the world's biggest banks from drilling on her sacred lands." / "Two nights of concerts, $2 million for trans youth." | a contrast pair where line 2 mirrors line 1's verb, or age/number + an impossible-sounding deed |
| NAME | 4-6 s | "We're talking about **NAME**, the **[role]** who turned **[her X]** into **[Y]**." ("...the artist who turned her platform into direct action") | names her and states the one thesis every fact below proves |
| PROOF RUN | 6 s to ~80% | 4-7 sentences, each "**She** + strong verb + concrete object + number": "She sold the presidential jet and 35 luxury cars." "She fought corruption, firing 10 officials in just a week." "She funded $30,000 for mental health care..." | evidence, no opinion. Order: the most VISUAL/surprising deed first (sold the jet), then the human one (saved mothers' lives), the systemic one (poverty, corruption), the future one (girls back in school). One setback may humanise ("After her label dropped her, she worked at a coffee drive-thru") |
| PIVOT | ~80-85% | "**And maybe most powerful of all**, she showed that..." / "She didn't rule from a palace, she led from the people's side. One woman, one voice, one country at a time." | from deeds to meaning: the value the facts add up to, often a rhythmic triplet |
| CTA | last 4-6 s | a question to the viewer + one action: "Imagine if the US did this ... Would we be better off? Let me know in the comments." / "So who's an artist that makes you proud to be their fan? Tag them below." | turns the story onto the viewer; ends on the ask, never on a summary |

### What is on screen for each line (rule: every clause SHOWS what it says, literally)
Joyce Banda (DfMrqjyALy_):
- "men run the world" -> Trump and Vance cut-outs beside her head, a globe rises behind them; "a woman did" -> Joyce
  cut-out pops on top of the globe, white pill "when a woman did". Host in a park.
- "We're talking about Joyce Banda" -> host now at a playground; torn-paper name sticker + Joyce cut-out from bottom-left.
- "When she became president of Malawi" -> white news page, headline "Joyce Banda: Malawi's first female president"
  highlighted yellow, gold "president of Malawi". **A claim gets its real headline.**
- "she didn't just talk about helping people" -> full-screen B-roll of her TALKING at a podium (the word "talk", shown).
- "She sold the presidential jet and 35 luxury cars" -> news page "Malawi sells jet to avert food crisis" + the jet photo,
  host over the lower half, gold "presidential jet"; "With that money" -> a second article on the same fact.
- "she bought grain and medicine" -> orange light leak, then photo cards of grain, then of pills (the objects themselves).
- "She turned her back on extravagance" -> full-screen crowd B-roll; "choosing service over status" -> host on a field.
- "She saved mothers' lives ... safe births" -> white page, Joyce cut-out bottom-left, photo cards of mothers and nurses
  stacking in, gold "mother's lives".
- "lifted women out of poverty, creating loans and training programs" -> her foundation's web page.
- "She fought corruption, firing 10 officials in just a week" -> article "sacks cabinet amid corruption row", highlighted.
- "put girls back in schools ... end child marriage" -> host over schoolgirls B-roll, then article "How girl activists
  helped to ban child marriage in Malawi", gold "child marriage".
- PIVOT "She didn't rule from a palace, she led from the people's side" -> host over B-roll of her among people;
  "One woman" -> full-screen portrait (gold); "one country at a time" -> Malawi flag waving full screen (gold).
- CTA "Imagine if the US did this" -> host over a US flag; "sold jets to feed kids, fired the corrupt" -> full-screen
  plane B-roll, gold "Sold jets" / "corrupt."; "Would we be better off? Let me know in the comments" -> host back in
  the park.

SZA (DSudOsyjbSi): the same hook (Musk and Tate cut-outs, SZA pops in on "a woman shared it"), host in a dark studio;
name -> SZA cut-out bottom-left, then her concert footage behind the host. The whole PROOF RUN is full-screen B-roll with
NO host: tree planting for "planting trees", a food bank for "SNAP benefits were frozen", kids carrying pizza boxes for
"1,400 free meals" (gold), her real tweet with the line highlighted green for "a fan's chemotherapy ... kidney donor",
a photo card for "She launched a 100% sustainable merch line", event photos for "$30,000 for mental health care". The
host comes back ON "And maybe most powerful of all"; B-roll of her with fans under the pivot; host again for the CTA,
gold "Tag them below!".

### The hook pop-outs, frame by frame (DfMrqjyALy_ 0.6-3.6 s at 10 fps, DSudOsyjbSi 0-6 s at 5 fps)
- The "men" are HEAD-AND-SHOULDER cut-outs that peek from BEHIND the host (host always in front): heads ~0.17 W, at
  or a little above her head height, one each side, overlapping her silhouette edge. Not floating photos.
- Joyce: Trump rises from below behind her left shoulder (0.3 s, slight overshoot) on "men"; Vance slides in from the
  right edge 0.1 s later; a globe (~0.6 W, top near y 0) rises behind them over 0.4 s; on "a woman" (2.0 s) Joyce rises
  from behind the globe's top to sit on it (0.3 s); the white pill "when a woman did" lands 0.1-0.3 s later. All of it
  stays, drifting a few px, until the hard cut at 4.0 s; the next shot is a different background with the name sticker.
- SZA: Musk and Tate already sit beside her head from frame 0 (no entrance); SZA rises from behind her head, top
  centre, on "a woman" (2.0-2.2 s).
- Her host framing: face ~0.30-0.33 W, eyes ~0.30 H, lower-centre. A wider take gets punched in to that.

## Built 2026-11-29: Save a Child's Heart (Dr. Ami Cohen), Social Accords, host = Ethiopian presenter
`system/projects/cutout-sach/build.py` writes the HyperFrames page (A:/_work/cutout-sach/hf). Machinery to reuse:
pause-trim of the take (gaps > 0.42 s, 0.12 s before / 0.30 s after words, frame-rounded so video, cut-out and voice
stay locked) with `src()` mapping source time to output time; per-segment punch-in from `faces.json`
(`scripts/face-eyes.py`, face -> 0.30 W, eyes -> 0.31 H, never below scale 1) applied to the cut-out AND the own-background
video; SCENES (own / image with Ken Burns / video / white page / colour / full-screen photo or video, optional
black-and-white-to-colour), CARDS (video card on the top half, host in front, untimed wrapper shown by GSAP: a timed
wrapper around a timed video is a lint error), ARTICLE (screenshot on a white page + yellow highlighter divs swept with
scaleX on the spoken words), STICKERS (rise/left/right/top/bottom/pop entrances, behind-head z 26-31 vs front 60),
torn-paper NAME, one PILL, GOLD word list, LEAKS, synthesized SFX on every entrance, music bed at -25 dB from a
-7.8 LUFS track. Cut-outs: `npx hyperframes remove-background <still>` works on single images; bake a bottom fade into
the PNG alpha (CSS masks do not survive the renderer).

### The editing rules this adds up to
1. **The sentence is the shot list.** Every clause (2-3 s) gets the picture of exactly what it names: the jet for "jet",
   grain for "grain", a flag for "country", a podium for "talk". Abstract words get the person doing them.
2. **Proof beats opinion.** A claim is shown as its real headline or the subject's own post, highlighted. Numbers are
   said twice: spoken + gold word.
3. **The host is on camera at the joints:** hook, name, pivot, CTA. In the proof run she is either cut out over the
   evidence (Joyce, ~70% host) or gone while B-roll carries it (SZA, ~45%).
4. **The hook's contrast is VISUAL:** the "men" are recognisable faces beside her head; the woman pops in ABOVE them on
   the mirrored line. The viewer sees who the story is about before anything else.
5. **The background changes on every new fact.** A location change of the host (park -> playground -> field) marks a new
   section even while she stays on camera.
6. **Gold = the one concrete thing of the sentence** (number, object, name); the pill = the one line of the video
   ("when a woman did").
7. **End on the viewer's question with the host back on screen,** often in the opening location: the loop closes.

### For Tal's own video (when his take arrives)
- Ask nothing; take what he sends. Transcribe, write his sentence list into the table above (HOOK / NAME / PROOF /
  PIVOT / CTA). If a part is missing from his read (no pivot, no CTA), say so with the preview; never invent his words.
- Per sentence, pick the picture by rule 1: his own footage first (years of POV with the people he talks about), then
  real articles/posts (screenshot + highlight, source noted), real photos/B-roll (credited), flags, maps. Nothing
  generated unless he says so.
- His positioning stays: warm, never propaganda, never a "gotcha". Her "men run the world" contrast becomes a contrast in
  his video only if HE says it; the edit never adds a villain he did not name.
