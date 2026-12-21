# TRAVEL VIDEOS — THE SIDE QUESTER / TRAVELING AROUND THE WORLD WITH NO MONEY

> **What to POST, how often, and how it is packaged: `side-quester-growth.md` (Tal's rules, 2026-12-21).** This file is how it is CUT.

Tal, 2026-10-30: *"you're gonna need to know how to edit my travel videos."*
Then: *"u basically need to understand the framework and workflow, how it was able to edit."*

This file is that framework and that workflow. It comes from his Tab handoff (a zip of the
whole WhatsApp chat, Oct 13-29): his own SIDE QUESTER doc, the Episode 1 and 2 briefs, 458
voice notes, 48 PDFs and the kit Tab built so another editor could take over.

**Travel only.** Tal, 2026-10-30: *"anything with Israel is separate."* His street POV videos in
Israel, like "Meeting an Indonesian Christian in Israel", are NOT travel videos, even with a
traveler in them. They follow `TAL-EDITING-BIBLE.md` and THE STANDARD, and nothing here applies to
them. The Tab chat mixes both, so sort every clip, reel and note into one side first.

**Status.** The rules are his, in his words. The measurements are Tab's, not re-measured
here. **No travel cut has been approved yet**: he turned down Ep1 v4, so the long-form half is
taught, not proven. Replace anything he corrects; do not stack a second file beside this one.

**Read before any script: `assets/references/sidequester-kit/PRIVATE-RULES.md`.** What the
public story may and may not say. Gitignored on purpose, because this repo is public. Never
copy its contents into anything that gets pushed.

| where | what |
|---|---|
| `formats/no-money-voiceover.md` | how a voiceover tells a story: say it, see it. Read for every VO |
| `formats/no-money-templates.md` | the menu: 106 reel templates and the lead reference of each |
| `formats/no-money-recipes.md` | every reel format with exact timings, what he praised, songs |
| `formats/no-money-grades.md` | every color grade as an ffmpeg filter, letterbox sizes, text styles |
| `formats/no-money-episodes.md` | Ep1 lessons, Ep2, the India brief, what comes after, Tab's unfinished list |
| `formats/no-money-craft.md` | which rule wins when sources disagree, clip rules per format, recipes the menu only names, storyline patterns, cut and sound methods, YouTube graphics, what he said per reel, the "every country" series, bad data in Tab's files. **Read for every build** |
| `formats/ig-refs-2026-11-17.md` | the 45 reels Tal pasted 2026-11-17: narrator place pitch, "most influencers" VO, days/km diary, two-warnings story, text lists, POV text box, edge reveal, "dangerously ___", "traveled N km", charity VO, plus 8 groups (G1-G8) with recipes |
| `assets/references/sidequester-kit/` | local only: his full doc, the master playbook (466 reels, country plans, scripts), transcripts by country, the footage index, the recreate notes, his voice notes on travel, `findings/` (684 KB of reading notes on all of it, including each country's story) |
| `system/tools/sidequester/` | `footage_search.py`, `grade_match.py`, working here |

---

## PRODUCTION WORKFLOW (2026-12-09)

Section 2 "The steps, for every video" is the full order; this is the summary in the shared shape. **Travel only, never Israel.**

- **Inputs:** the brief (usually ONE reference reel + "recreate"), `reel_brief.py <shortcode> --save <project>` output, the
  country transcript, `PRIVATE-RULES.md` (local only).
- **Footage selection:** the sidequester index first (`footage_search.py "<line>" --country <c> --cinematic --sharp --stable`),
  then LOOK at a frame of every candidate (step 4). For newly indexed footage (INDEX.md): "b-roll / ambient" clips with motion
  for cinematic shots, "talking" clips for his real lines; an HDR transfer in the probe = tone-map before anything (section 5).
- **Script / VO:** his REAL lines first; every unverifiable fact flagged (step 7). TAL VOICE: step 7 uses his ElevenLabs voice,
  but the 2026-11-01 handbook (section 5) says a cloned voice is only a placeholder to judge a cut and the post uses his real
  read. So: `tools/tal-voice.py` with consent, labelled "placeholder voice" in the preview, until he says otherwise.
- **Inserts:** the gfx-kit (countries-pop, map-route, zero-dollars-card, phone-scroll-list); `grade_match.py` per clip; a
  recreation copies the reference's text look.
- **Captions:** copy the reference on a recreation; VO: 1-2 words, key word big with its picture; long form: sentence
  subtitles; ≥ 0.7 s on screen (section 5).
- **Music / SFX:** music-led reels; a recreation uses the reference's own song in the low-res PREVIEW only, named so he adds it
  on Instagram (step 9; plan `music.policy` "reference-song-preview-only"); talking videos none unless asked; -14 LUFS.
- **Pace:** the reference's exact cut times (step 6); shot floor 1.2 s unless an agreed flicker format (section 5); long form
  15-23 cuts/min (AUDIT 1a). `min-shot.mjs` fails recreations by design.
- **QA extras:** section 7 "Before he sees it"; the reference's audio laid under the cut, every cut on the same frame side by
  side; a still after tone-mapping; the face check (curly hair, clean-shaven).
- **Done =** a small preview with the song named; after his yes: HD -> Frame.io -> Metricool brand The Side Quester.
- **KEY DIFFERENCES:** vs every Israel format - a grade is required, music leads, only steady shots, the reference's own cut
  times; vs `nas-explainer` / `voiceover-broll` - the VO is a placeholder until his real read.

## 1. The show

> A seventeen-year-old leaves Miami with a backpack and camera, discovers that he can trade
> skills instead of money, begins relying increasingly on strangers, pushes the challenge
> farther across Asia and the world, comes home completely changed, leaves again, starts using
> the journey to help people, and continues seeing how far curiosity, creativity and human
> connection can take him.

*"That should be the lens through which every editor ... looks at the footage."*

**The premise, in one question (Tal, 2026-11-07):** *"Can I travel the whole world with no money, just by creating content for businesses?"* No money spent on food, beds or transport, but he makes money with his camera. Earning is part of the challenge, never a contradiction of it. Never frame a leg as a daily budget ("$5 a day").

**Two workflows run at once. Know which one the job is.**

| | ARCHIVE POSTS | THE CANONICAL SERIES |
|---|---|---|
| order | any country, any day | strictly chronological |
| goal | pages active, learn what performs | the flagship |
| rule | never claim old footage is happening today | told **as if it is happening now** |

**His order of priority, verbatim:** *"USE WHAT IS FINISHED. FIX WHAT IS ALMOST GOOD. FIND THE
BEST STORIES IN THE RAW FOOTAGE. ONLY SPEND HEAVY EDITING TIME ON STORIES THAT DESERVE IT."*

**The decision every clip goes through:**

| story | footage | make |
|---|---|---|
| great | great | PRIORITY |
| great | okay | voiceover / creative edit |
| weak | amazing | cinematic reel |
| weak | weak | don't use |

**Story laws, his words:**

- *"A country isn't the story. What happens to me inside the country is the story."* Never
  airport -> drone -> food -> monument -> hostel -> next country.
- The story is the chain reaction: one stranger leads to another, one yes leads to another.
- Never make it look effortless: *"I get rejected. I don't know where I'm sleeping."*
- *No plan -> something goes wrong -> meet a stranger -> completely unexpected experience.*
- *"NOT EVERY COUNTRY NEEDS ONE VIDEO."* Length follows the story, never a country rule.
- Real audio beats narration: *"I have no idea where I'm sleeping tonight"* said live is better
  than a voiceover saying *"I had no idea where I was sleeping that night."*
- *"Don't use ten average shots when four amazing ones tell the story better."*
- Leave it out if the footage does not exist and the story does not need it.
- Every question gets its answer, in order. Never lift a line for the hook if that leaves a hole.

**Voice.** First person, present tense, happening now: *"Guys, I just graduated high school and
I'm about to go on a crazy adventure."* Never a person looking back. Warm, a bit deadpan, a joke
every few lines, one sincere line near the end. Lists of three. The kit line: *my backpack, my
skateboard, my camera.* Every script line comes from his real words (transcripts, his book).
Flag every fact you cannot verify. **Never invent one.**

---

## 2. How Tab was able to edit: the workflow

**The secret is not the editing. It is the preparation.** Tab first turned everything into text
it could search, so choosing footage stopped being a guess. Five things were built once, then
used on every video:

| built once | what it is | where |
|---|---|---|
| **footage index** | one record per Frame.io asset, 52,978: what is on screen, who, country, camera, shot type, orientation, HDR, kids flag, transcript snippet, measured sharpness / stability / exposure, a `cinematic_ok` flag, and `links` grouping clips of one moment (see below) | `index/tal_footage_index.json` |
| **country transcripts** | every clip with speech, in capture order: story so far, best lines, plan, long-form order | `sources/transcripts/<Country>.md` |
| **reference library** | every reel he sent: hook words, every shot with its length, text, VO, song, grade | `pdf-text/*tal_reference_library.txt`, master Part B |
| **templates** | those reels grouped into 106 repeatable types, each with a recipe and his version | `formats/no-money-templates.md`, master Part A |
| **lessons** | every note he ever gave, as a permanent rule | `sources/editing/tal_editing_lessons.md`, `LESSONS.md` here |

**How the links were made** (`scripts/footage_index/chains.py` in the kit). Each folder was sorted by
file name, then 35 clips at a time went to a model as TEXT: name, length, who, shot type, the
description, the first 220 characters of speech. It returned groups of four types: same-moment
(13,092 links), activity (3,512), enter-place (2,209), talk-then-show (1,283). **Limits:** it judged
from words, never frames, so a link is a hint. It worked inside one folder, so **an iPhone line and
the Sony shot of that moment are never linked.** Drone clips were left out on purpose. 12,885 of
31,325 videos have no link at all.

### How the voiceover knows the story

Tal, 2026-10-25: *"I'm vlogging the story ... if I vlogged the whole Oman trip and spoke about what
happened ... then you can know how to build the story."* A voiceover is never invented. It is
rebuilt from what he already said on camera.

1. **Everything he said is transcribed:** about 15,000 clips with speech, one file per country in
   `sources/transcripts/`, in capture order.
2. **Each file turns that into a story:** what happened, trip beats, best lines, then a PLAN (story
   arc, episode outline, short reels to cut), then every scene with its talking clips and B-roll.
3. **Pick the story, write from his words.** His real lines come first, and the book fills gaps. The
   script keeps the reference's structure and swaps in his facts. See `no-money-voiceover.md`.
4. **Every line finds its clip.** Search the transcript for the words: the best shot is often the
   clip where he says it on camera.
5. **He records it, or it runs in his ElevenLabs voice.**

**Gaps.** Taiwan (691 clips), Jamaica, Italy and Dubai have transcripts but no story or PLAN yet;
write those from the transcripts before scripting. The edited-video files are transcripts only.

**Check every fact.** The story sections and transcripts are machine-made and can be wrong: the
Mongolia file says he "turns 28". Names and local-language lines are often off. Confirm against his
own words or the book, and flag what you cannot confirm.

### The steps, for every video

1. **Take the brief.** Usually one reel and a short note: *"recreate"*, *"nice edit"*, *"like this
   for every country"*. **Run `python system/tools/sidequester/reel_brief.py <shortcode> --save <project>` first: it prints the queue row, master row, template and library entry, and a reel brief that doesn't quote them is not ready to build (LESSONS 172)** (*"the reference library explains everything"*): hook, cuts, text, grade, song and which of his clips to use. Still look at every clip, then check the master, Part B. If it is new: download it low
   quality (*"I don't need references in full quality"*), contact sheet, transcribe, write down
   the hook words, every shot length, text, VO, song, grade.
   Then open `no-money-craft.md`: section 1 settles any conflict, section 2 says how to choose clips for that format, section 3 has the recipe if the menu only names it, and section 10 lists entries not to trust.
2. **Copy the TYPE, never the content.** His rule, 2026-10-26: *"if the reference shows someone in
   the first couple seconds and then it goes into the reel, you find that kind of clip."* Opens
   on someone talking -> open on Tal saying a real line. Someone running -> find Tal running.
   *"Doesn't need to match exactly ... level of quality"*: our story and shots differ, the
   quality and speed may not.
3. **Pick the story** from the country transcript: story so far, best lines, plan. Use his REAL
   lines. Check the master so a story is not used twice.
4. **Find the shots.**
   ```bash
   PYTHONUTF8=1 python system/tools/sidequester/footage_search.py "<what the line says>" --country mongolia --cinematic --sharp --stable --no-kids
   ```
   Read the `linked` lines: a talking clip and the shots that prove it are already paired. Then
   **pull a frame of every candidate and LOOK.** *"You gotta actually watch a clip, not just
   transcribe them."* The index is a retrieval hint, built Oct 26: 31,325 unique videos, 4,099
   flagged `cinematic_ok`. Anything added to Frame.io since then is not in it.
5. **Fill the sheet before cutting:** `time | line | picture word | shot | clip id`. Say it, see it
   (`no-money-voiceover.md`), then the mute test.
6. **Build on the reference's exact cut times**, 1080x1920 at 30 fps. Tone-map iPhone HDR first
   (section 5). Lay the reference's own audio under the cut and check every cut lands on the same
   frame, side by side. He rejected a recreate as *"not the same at all ... Whenever you hear a beat
   in the sound, you need to have a cut"*; this method fixed it. Use a song's own audio, never a
   version with the singer stripped out (*"like a bicycle ... it's weird"*: that warble was Tab's).
7. **VO.** His ElevenLabs professional voice (*"U can use v4"*; the key is in `system/.env`). A
   script built on his real lines, every unverifiable fact flagged.
8. **Check everything before he sees it** (section 7).
9. **Preview in chat.** One line, then the video, small: *"Stop sending me in HD."* The song stays
   in the preview (*"Need music"*) and is **named** so he can add it on Instagram. On a recreate that
   song is **the reference's own audio**, from the reel he gave, in the low-res preview only. A library
   track is not a stand-in (LESSONS 169). Keep a notes file:
   script, shot table, song, flags. If he asks to finish it himself, he wants only a Final Cut XML:
   *"You don't need the zip of the footages, I already have the footages."*
10. **After his yes:** HD final -> Frame.io -> **Metricool, brand The Side Quester** (*"traveling my
    videos goes to the sidequester"*; anything about Israel goes to The Social Accords).
11. **Add what he corrected** to `LESSONS.md`, the same turn.

**Where the footage is.** Frame.io, project THE SIDE QUESTER, is the map; the Seagate drive
(`A:\COPY 12`, read-only) is the fuller copy. Read originals from the drive when it is plugged in,
matching by name AND size. **File names repeat across countries (`C0058`, `IMG_0001`): cut by asset
id or full path, never by name alone.** Every clip's status is in the kit's `harddrive-listing.csv`.
On 2026-10-30, 9,869 videos (688 GB) on the drive were not in the index: Georgia, Canary Islands,
Thailand, Japan, Rhodes, California, Cyprus, Bulgaria, Albania, Portugal, South of France after
Portugal, Miami, Malaysia. Thailand, Malaysia, Japan and California are in the main story. Working
files go in `A:\CLAUDE WORK`, never in `COPY 12`. Never create or move folders on Frame.io.

**Sort by trip, not only by country.** Check when a clip was filmed: *"you had to check when the
videos was filmed."* Spain alone was two separate trips.

**Footage order inside every country (his):** finished long-form -> short-form edits -> iPhone /
iCloud -> GoPro -> Sony -> drone -> 360 -> photos. Long-form edits come first even when they are
weak: *"Think of them as a story map"*, then go back to the best source clips and rebuild.

---

## 3. The six kinds of travel video

Decide which one first. Numbers are Tab's measurements of his references.

| kind | when | source | look | sound | pace |
|---|---|---|---|---|---|
| **A. YouTube episode** | canonical series | **GoPro vlog folders first**, then Sony, drone | 16:9, **cinematic grade required** | real audio first, VO fills gaps | section 4 |
| **B. VO story reel** | great story, okay footage | his clips, literal to each line | natural unless the ref is graded | his cloned voice, music ~12 dB under, wall to wall | a cut every 1.1-2 s; 3.3-3.8 words/s |
| **C. Cinematic reel** | weak story, amazing footage | **Sony + drone only** (*"Nah it's cinematic"*), or native-vertical DJI | **match the reference's grade** | no VO, music to the last frame | hold, then burst: one 2.5-6 s setup, the drop, 0.4-1.1 s shots, a 1.3-2 s hero closer. Every cut on the music |
| **D. Short vlog** | a day or a chase | iPhone | natural phone colour | his sync talk IS the voiceover; a low song or live sound | talk 2-4 s, inserts 0.6-1.3 s, a 4-5 shot process run at 0.6 s |
| **E. Caption reel** | one idea, no story needed | his strongest moving clips | per reference | music only | 3-5 s hold under the caption, then 8-16 clips of 0.5-1.2 s on the beat |
| **F. Talking moment** | a great line to camera | one clip | natural | no music | *"choosing a really good moment if I'm speaking to the camera ... that could just be a video, just with captions"* |

Also: explainers about a place (*"explainer videos for different places ... SFX, VFX, voiceover
style"*), and the negotiation itself (*"people trying to get something for free by making
videos, and then join the process"*). A negotiation reel opens on the approach: *"This video should
just start with me going up to him."*

**Sound rules from his rejections:**

- **Never lay a voiceover over a shot where he is talking on camera** (China #04: *"The audio is wrong
  and clips should be checked before"*). His live line plays on its own lip-synced shot; VO goes only
  on shots where nobody speaks.
- No dead gaps. Tab found gaps of up to 3.5 s and a line that *"stopped speaking midway"*.
- A moving shot is fine when the moment itself is the point (the bungee: *"12 is ok"*).

**His bar for a shot:** *"you should always identify my best shots before putting them in."* The
Turkey reel earned *"Great"* only when redone with the best drone shots, all steady.

**Cinematic rules (C), from the 62 reels he sent on Oct 24:**

- Open on a strong shot that is already moving. No logo, black or fade-in. If the drone opener
  is weak, use the best iPhone clip: *"the first clip is not so nice."*
- **Tight close-ups of him between the big wides:** eyes opening, face, hands. *"That's the
  cinematic stuff."* Every cinematic reel.
- Every shot is a peak action, a person, or an icon of the place. No empty drone shots.
- Golden or blue hour, backlight, silhouettes.
- Type is small and elegant, 3-4% of frame height, never over a face.
- A horizontal clip goes letterboxed. **Never crop horizontal to fill vertical.**
- The 9:16 -> 4:3 format: shot 1 full-screen with the hook text, then on a beat a hard cut drops
  every other shot into a centred window, pure black bars, nothing in them:
  `scale=1080:810:force_original_aspect_ratio=increase,crop=1080:810,pad=1080:1920:0:555:black`
- **Music plays to the last frame.** Check the AUDIO STREAM's duration, not the file's. Render
  video only, then mux, or `-frames:v` cuts the audio short.

**Short vlog joins (D), how clips connect without a voiceover:** say it, show it (the line names
a thing, the next 0.6-1.3 s shot is that thing) · object carried across cuts · dialogue cut at
each speaker change · a recap line that skips time · time cards and day pairs (*"Good night"* ->
the door at dawn) · a hand in the lens · a whip · wide, wide, face at each chapter turn · implied
action (plan line -> wide -> after line; the swim is never shown). About half the cuts land
mid-sentence so the voice stitches the clips. Hook: a face and a stakes line in 2 s. For a long
vlog, a 6-8 s flash-forward, then a small *"3 days earlier"*.

**Photo reels:** people first, sharp portraits looking into the lens, elders, a person with an
animal. No animal-only or object-only shots.

---

## 4. YouTube long form

His references: Reuben Schmitz "Free World Trip" (15 episodes, the backbone), Kerr Rawden's
"£0.01" (31). **Quality bars he named: `Dd10WEzuHqY`, `DIEfg1DzwXS`.** Ep1's pace reference:
`N-ZenLrInoc`: *"Do not copy it. Use it to understand the feeling."*

**The episode template: docu hook, then "let me take you back" (Tal, 2026-11-07).** Open every episode on its most interesting place or moment and go into it documentary-style: *"I'm right now going to learn Tai Chi at this monastery... But in order to get here, let me tell you my journey."* Then the story plays in order back to that place, where the docu depth pays off. The iron ore train, the kung fu monastery and the Waorani are built this way, inside the series episode, not as separate specials. Standalone specials ("How to Ride the Most Dangerous Train on Earth With No Money") are a later option. Episodes run 5-15 min; longer stories go out as Part 1 and Part 2.

**Three things are REQUIRED** (his notes on Ep1 v4, which he did not like): a cinematic grade,
motion graphics, and enough real shots.

**Ep1 opens on his FACE in the desert** with a present-tense hook, then the map:
*"Yo, I'm in the middle of the desert, I've got no plan, no money ... wait, wait, wait, let me
tell you how I made it here."* He also described a Sony shot of him with his thumb out, with an
arrow pointing at him. Then: *"You should be using your own creative brain ... smarter than them."*

| measure | target |
|---|---|
| cuts/min, body | 15-23 |
| cuts/min, first 60 s | 25-50 |
| median shot | 1.5-2.5 s in VO, 3-8 s in conversations |
| mix | on camera 45% · VO over B-roll 25% · VO graphics ≤5% · natural + music 25% |
| VO <-> on-camera switches | 6-8 per minute; never over 20 s of VO without a face or natural sound |
| VO sentence | 10-14 words, alternating with a 3-6 word punch |
| VO speed | 2.6-3.0 words/s, a 0.5-1 s breath between beats |
| re-hook | something new every 45-75 s, a mini-arc every 2-5 min |
| music | steady under the voice, drops out for asks and confrontations, 0.5-1 s of silence before a reveal |
| captions | sentence subtitles, lower third |
| loudness | -14 LUFS, true peak ≤ -1 dBTP |
| delivery | 16:9, 1080p or better |

**VO carries:** recap, goal, time jumps, location, stakes, repeated-attempt montages, inner
feeling, the thesis, the close. **On camera carries:** every ask, reaction, decision, goodbye, the
low point. A VO line never describes what the picture already shows. The VO may undercut the
on-camera line: *"Let's go dude."* -> VO *"But it wasn't that simple."*

**Episode shape** (% of runtime, scales from 8 to 30 min):

| % | block |
|---|---|
| 0-1.5 | cold open, the best live moment, real audio only |
| 1.5-2 | series sting + HUD card |
| 2-3.5 | "last time" in 10-20 s: mission line, one sentence back, one measurable goal, a turn line |
| 3.5-4 | map, ≤3 s, only if geography matters |
| 4-15 | "but first" / arrival; plant the question the ending answers |
| 15-33 | the ask: walk in, pitch, no. A counter; montage the repeats in VO |
| 33-55 | the stranger, the chapter's heart: the yes, then the chain reaction |
| 55-80 | escalation; low point at 65-80%, a raw selfie, music out |
| 80-92 | payoff, stated with the number |
| 92-98 | reflective close: thank the stranger by name, one belief out loud |
| 98-100 | set up the next: *"CUT TO BLACK. NEXT EPISODE: INDIA"*. No "follow for more" |

**Devices:** HUD `DAY 41 · $ SPENT: 0 · COUNTRY 7 · TBILISI`, held ≤2 s; trade card GAVE -> GOT; name
tags for every stranger; a no's counter; maps that *"take seconds"*. Graphics colour code: red =
problem, green = win or money, blue = idea, yellow = the key word.

**Motion, his words:** *"animate everything"*, *"Remotion is the best way to edit"*, paper-cut
animation is fine, no Polaroids. When a line names something, show it: *"my backpack, my
skateboard, my camera"* needs that shot or a motion graphic. Name the school and show the school.
*"I want to travel the world"* gets fast cuts, not an old family photo. **VFX stay occasional
accents on a clean real-footage base** (Oct 23), and graphics show only the spoken words.

**Vertical clips in a horizontal film.** First look for a horizontal source: *"you should be using
the Sony clips or the GoPro vlog"* (Oct 24, 10:23 PM, overrides his earlier "make them
horizontal"). Only when the moment exists nowhere else: 4K vertical -> crop or face-tracked crop;
720p to-camera -> blur fill. AI outpainting invented a third person and failed. Tab's Luma video
reframe held up, on a handful of hero shots only.

**Missing shots.** AI is allowed only if it does not look AI, prompted as Sony A7 footage matching
the real clips, never a real person's face. No stock.

**Packaging, Tab's reading of the audits, not his rules:** `[Stake] | Traveling the World With No
Money Ep N`, a stake in every title; thumbnails with face (concern, not a smile), one prop, 0-3
words, a cardboard sign as the native prop; a stranger's quoted line beats everything. Weekly.

**Episode briefs:** Ep1 and Ep2 are written beat by beat with his exact VO in
`assets/references/sidequester-kit/sources/longform/tal_framework_doc.md`, and the clip-by-clip
paper edit is `pdf-text/00002574-Ep1_Edit_Plan_v2.txt`. Follow them.

**Shorts from each episode.** Mark 3-5 passages that work cold while building the long. Start on
that line, cut everything before it, condense by deleting, never reordering, to 55-65% of the
source. End on a high, before the long's payoff. No "watch the full video" card. Structure: *HOOK ->
PROBLEM -> ACTION -> UNEXPECTED TURN -> PAYOFF*. Test: *"Can this story stand alone in 20-60 seconds?"*
*"Do not make the team go through Turkey twice."*

---

## 5. Where this overrides the street standard

THE STANDARD in SKILL.md was written for his street videos. On travel videos these win, because
they are newer and more specific:

| topic | street standard | travel |
|---|---|---|
| **grade** | none | **Long form: cinematic grade required. A recreation: match that reference's grade, per clip** (Oct 25, 9:26 AM voice note: *"That's what really makes the video really cinematic"*). A vlog or talking clip: natural. Never one look for everything |
| **music** | none | Cinematic and caption reels are built on it and it plays to the last frame. VO reels run a steady bed. **Talking videos: none unless he asks.** A recreate uses the reference's own song; otherwise the track he names; flag commercial tracks |
| **captions** | white caps, 1-3 words, lower-middle | Copy the reference on a recreation. VO: 1-2 words, key word big with its picture. Long form: sentence subtitles. **Always:** only what is spoken, never over a face, one text layer at a time (hide captions under kinetic words) |
| **footage quality** | handheld is presence | *"Always use steady shots ... always use not shaky footage."* Sharp, stable, well exposed. No exceptions in reels; handheld stays only for raw vlog moments |
| **title box** | white box above the head | Only when the reference has one |

**Unchanged:** never cut anyone off · every promise paid on screen · no shot used twice · no denoise
or EQ on dialogue · -14 LUFS · preview in chat before Frame.io.

**HDR, the mistake he caught three times** (*"the color on this video is bad ... you downloaded the
HDR version"*). `ffprobe` every iPhone clip; `arib-std-b67` or `smpte2084` means HDR. Tone-map to
SDR BEFORE measuring or grading, and look at a still:
`zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`

**Never turn a vertical clip into a horizontal one, or the reverse, unless he asks.**

**Grade matching.** Measure the reference and our cut on the same grid, fit per clip, re-measure:
```bash
python system/tools/sidequester/grade_match.py --target desert_orange_storm --src clip.mp4 --strength 0.5
```
Presets live in the kit's `scripts/reflib/presets.json` (desert, green, snow, mountain, city).
`DMArsvVxOgm` is his grade model. `DcymL3TKSyQ` is the Mauritania iron-ore train in a sand storm: he called it a Western Sahara video and asked to study its grade, so only the grade is copied.

**Tab's Editing Handbook (2026-11-01, 27 pages, local in the kit as `Tal_Editing_Handbook.pdf`).**
For short reels it is the newest statement of his rules; long form stays in section 4. It agrees with
this file and `no-money-voiceover.md`. What it adds:

- **Shot floor: nothing under 1.2 s, no flash frames** (*"Never do a flash"*), except flicker formats
  he has agreed to. The handbook also gives VO shots of 0.5-2 s and cinematic bursts of 0.4-1.1 s.
  It contradicts itself there, so hold 1.2 s unless the reference is an agreed flicker format, and ask.
- **Talking moments** (T108): one 20-32 s take, no cuts, no music, word by word in bold white caps
  with a black outline and the spoken word in teal, under his chin.
- **Captions:** at least 0.7 s on screen, no capital after a comma, break where the speaker breaks.
  A word you can't make out is left uncaptioned and flagged, never guessed.
- **Cut lines, not whole clips.** His words play over the shot he said them in. The same moment from
  a second angle is a repeat. The journey never cuts back to a point the story has passed.
- **Time words are picture words:** "early", "after dark", "all night" each need a shot from that
  time of day. Two picture words in one line means two shots.
- **Zoom** only on an emotional or surprising word, onto a face doing something.
- **Audio:** when he holds the phone, raise the other person's lines, not his. A video with no
  talking gets 2 or 3 music options; the final choice is his.
- **Privacy:** if someone on camera says it won't be published, mute and blur that moment and keep
  the rest. Blur only the people needed or named.
- **Reject rule:** rejected twice means ask him what's really wrong before trying again.
- **Check the face.** The footage log can be wrong about who is who. He has curly hair, is
  clean-shaven and often wears a light-blue jacket.
- **Long form footage order:** GoPro vlog folders first, then Sony and drone.
- **Photo reels:** people first, sharp portraits into the lens, elders, a person with an animal.
- **Voice:** a cloned voice is only ever a placeholder to judge a cut, made with his consent from his
  own recordings, and only with his yes on that script. The final post uses his real read.

---

## 6. Tools

| job | tool |
|---|---|
| find footage | `footage_search.py`, then look |
| pull only what is used | `node system/scripts/frameio-discover.mjs`, `fetch-hq.mjs`. Project **THE SIDE QUESTER** (login confirmed here). Not yet run on this project |
| transcribe | `frameio-transcribe.mjs --words` |
| recreate a reference, word-locked captions and pop-ups | **Hypit**, local path only: `node skills/toolbox/hypit/bin/hypit.mjs`. See `REPOS.md`. ~6 min per 14 s. **It replaces outside reel-cloning services; never its paid generation** |
| motion: HUD, trade card, counters, cards, maps | Remotion (`system/src/`, `system/src/maps/RouteMap.tsx`), HyperFrames (local skills) |
| one effect at a number or punchline | `system/scripts/effect.mjs`, at most one per video |
| a documentary insert: route, counter, archive board | **lemo-opuscar**, drawn in code, no key. Always `LEMO_COLOR=bt709`. Tested on a vertical route + counter; a full style film not yet rendered |
| a hand-drawn circle or arrow on a detail | **p5.brush**, transparent frames, overlaid with ffmpeg. `scaleBrushes` once, never per frame |
| sound effects on the exact word | **`mix_sfx.py`** from `claude-youtube-editor`, measured +5 ms. Gain about -13, duck off, his own SFX (its library is not cleared) |
| raw 360 `.insv` to a level 9:16 that follows the people | **`system/tools/insv-reframe.py`**, ours (`REPOS.md`). Stitches with no Insta360 Studio. Tested on one X4 clip; preview only so far |
| cutting and titling from JSON, after the reframe | **Concat via `system/tools/concat-mcp.py`** (`REPOS.md`). Tal does not need to touch it. Frame-accurate cut measured; captions untested |
| dialogue-free B-roll cut to a song, long 360 takes included | **`beat-synced-edit`, our patched copy** (`REPOS.md`). Cuts within a frame of the beat, 1080x1920, bt709. Flat exports only, never a raw `.insv`; not yet run on a real 360 export. Music only, so never a conversation. `--max-scene` and `--beat-stride` set how many cuts |
| long-form title + 3 thumbnail ideas | `/packaging` rules in `claude-youtube-editor`, as text. Rendering a thumbnail needs a Gemini key and a face kit: not done |
| one frame at a time in a short window | **`watch-video`**, our patched copy. Fully local, no speech |
| his voice | ElevenLabs, his professional voice |
| music and SFX | his Sound Design folder on Google Drive, by mood, one track at a time. Licence unknown: say which track |
| caption, hook, script, plan | `ig-caption`, `ig-reel`, `ig-viral`, `ig-repurpose`, `ig-plan`, `ig-carousel`. Words only; the hook score is never a gate |
| cut check | `selfreview.mjs`, `min-shot.mjs`, `toolbox/ai-video-editor-cooked/` |
| schedule | Metricool, brand The Side Quester |

HeyGen's connector cannot compose or render from Claude Code; only its read tools work here. Use
the local HyperFrames skills.

**Not built yet (gaps, none of them guessed around):** the series HUD template · the trade card
template · a match-cut finder. Build the HUD and the trade card once and reuse them every
episode. Cutting to the beat now works for B-roll only (`beat-synced-edit`); a beat-cut section
inside a talking edit is still not built.

**Tab's repos are tested, with the numbers, in `REPOS.md` -> "The Tab handoff repos".** The ones
not listed above lost, or cannot run here. **`obi19999/smart-video-reframe` is a malware lure:
never download it.**

---

## 7. Before he sees it

His rule: *"Before you give it a video, you make sure it's perfect."*

- [ ] A frame every 2 s and at every cut, looked at full size
- [ ] Captions re-transcribed from the FINAL audio and diffed word for word
- [ ] Mute test: captions alone describe every shot
- [ ] No text over a face, no two text layers at once
- [ ] No shot under 1.2 s, no shot used twice (on a recreation, copy the reference's timing: `no-money-craft.md` section 1; more checks in its section 9)
- [ ] Music reaches the last frame (audio stream duration)
- [ ] No shaky, blurry or dark shot; no identifiable kids in close shots unless he cleared the clip
- [ ] HDR tone-mapped; a still checked by eye
- [ ] -14 LUFS, true peak ≤ -1 dBTP, measured on the file sent
- [ ] Read the transcript of the render top to bottom as a stranger: does each line follow?

**Never in a travel video:** anything political · anything in `PRIVATE-RULES.md` · a shot picked
without looking at it · music he did not name · a recap Tal has to sit through · an invented fact.

---

## 8. Still open — ask, do not guess

- The 1.2 s floor against the flicker formats (risk-over-regret, beat flicker, how-was-X, photo
  grids), which are built on 0.2-0.6 s cuts. Most of his favourite reels cut under it. Asked once, he
  answered *"it needs to be similar to reference"*. Working rule, `no-money-craft.md` section 1: copy
  the reference on a recreation and say so when sending; the 1.2 s floor holds everywhere else.
- Noise cleanup. On Oct 26 he asked for Adobe Podcast on every video; the rule in force is raw
  audio. Those notes were about Israel reels and VO. Default: raw, until he says otherwise.
- Whether horizontal cinematic footage may ever be cropped to vertical. Default: never.
- Facts: his age when he left, the Greece length, the Waorani money raised, the "40 countries" count.
  Every source differs. Ask before any script states one.
- Regular episode length: closer to 12-15 min or 20-30 min. Ep1 is settled at 5-7, max 8.
- Frame.io destination for approved travel finals.
- The cleared list of risky stories (in `PRIVATE-RULES.md`).
- Sponsor beats, thumbnail look, posting day.

## Watching the footage (Tal's plan, 2026-10-31)

Tal: *"watch a couple seconds of each video ... or screenshot of thumbnail so you know what's happening"*. Cheapest step first, so the costly look only happens on clips that earned it:

1. **Frames:** 3 per clip from the drive (`A:\CLAUDE WORK\watch\sample_frames.py`). No proxies, no space on C:.
2. **Local checks, free:** 2 seconds of each clip for shake, plus sharpness and exposure. Rejects never reach step 3.
3. **Cheap description:** one sheet per clip, written in the same fields as the index, so `footage_search.py` finds drive clips and Frame.io clips the same way.
4. **Final pick:** for each shot, line up 3 candidates and look at strips of the exact seconds used.

Three frames say what a clip is and whether it looks good. They do not prove a moment happened, so step 4 is never skipped.

## Tal's decisions, 2026-11-02 (these win)

- Episodes 12 to 20 minutes. Ethiopia can run shorter, as its own episode.
- Long form: non-copyright music only, or none. Short form: the reference reel's own song first, then his Drive tracks.
- Voiceover: his ElevenLabs pro voice.
- Short-form edits with weak wording become B-roll in long form. No B-roll or no storyline: AI video generation, never a real person's face.
- Plant people early: *"whenever I mention someone at the beginning, we can give like a hint."*
- He leaves picture format and episode splits to the editor's judgement.
