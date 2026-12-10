# FORMAT — Nas-style Story / Explainer

## TOP LESSONS (read before building; from LESSONS.md, 2026-12-09)

Also read `../LESSONS-CORE.md`. Line numbers are LESSONS.md's. Add one line here whenever a correction changes this format.

1. Transcribe the take the moment it lands and compare it with the script before gathering B-roll. — L5186
2. A country named on screen gets its flag; a key name gets the big gold word. — L5363
3. With a country list said back to back, put 0.25-0.3 s breaths before the names so each flag gets a beat. — L4602
4. No Palestinian flag graphic, even when the words name Palestinians; the words and real footage stay. — L5227
5. Every B-roll shot illustrates the exact word under it; a place gets a map with its name, or real footage of it. — L4722-4723
6. A line about GOING somewhere shows the place, not a portrait of the speaker. — L4983-4986
7. Never a white caption over a white card; the card carries the words. — L5364
8. Check every bite's out-point against the NEXT speaker's first word in the word timings. — L5364
9. Ask of every beat "is this more surprising than my hook?" If yes, it goes in the hook. — L5365
10. Speech is cleaned with DPDFNet at 12 dB by default; never above 18. — L4673-4676
11. SFX stay 5-9 dB under the voice. — L5230
12. His yellow is his gold #FACC27; never invent a shade. — L5234
13. After a one-word caption build, compare the cue count with the word count. — L4601
14. A host-led story cut runs at HIS NAS pace: ~21 cuts/min, median shot ~2.4 s, a music bed under every second, a big key word on every headline noun/number (Christians v4, 2026-12-10). V1 at 15/min with no bed was rejected. — LESSONS 2026-12-10
15. Hold the hook's strongest picture >= 3 s before the first cutaway (Montana on v4: "see them a bit more before you move away so fast"). — LESSONS 2026-12-10
16. A text claim shows the text ("named in the Quran" = the verse on screen, name in gold); B-roll never opens on a sign/poster; captions pop word by word; SFX on every B-roll cut and list beat; NAS cuts DO get a grade; an interview gets punch-ins every sentence. — LESSONS 2026-12-10 Nazareth



## PRODUCTION WORKFLOW (2026-12-09)

Step-by-step order for this format; numbers are the CURRENT RECIPE's and its measured references'. Method for the script and
the plan table: `../SCRIPT-TO-SCREEN.md`. INDEX.md = `system/projects/<slug>/index/INDEX.md` from `tools/footage-index.py`: per clip `shot_kind`, capture time, language, `speakers` (with `--diarize`), moments tagged `[question] [reveal] [emotion] [stat] [place] [date] [hook] [laugh] [audio]`, `flags`.

- **Inputs:** Tal's SCRIPT (or a voice note of it) + footage HE shot (him to camera + his B-roll). Targets
  `tal-nvidia-israel-2026-12-05`, `sa-birhan-all-jews-white-2026-12-05`.
- **Footage selection:** `shot_kind` "talking, mostly continuous speech" = his A-roll takes; match each to its script line by
  the transcript BEFORE gathering B-roll (TOP LESSON 1). "b-roll / ambient, no speech" clips are the picture pool, chosen by
  the noun the line names (TOP LESSON 5). `[place]` and `[stat]` moments mark lines owed a map/flag or a number title. A clip
  flagged "timings from whisper, not forced alignment" is aligned before any cut lands on a word.
- **Script / VO:** his own recorded words. **TAL VOICE only for a BRIDGE line he did not record** (plan row `speaker`
  tal/narrator, `hear.source` "tal_voice", `consent-voice.json`), never the hook or the CTA, which are his face (recipe 1, 10).
  A fact about a person is said by that person (tal-scriptwriting Rule 0). Fact ledger in plan.json.
- **Inserts:** run `python system/library/search.py --for-plan` first. `build-edit:titleword` for every number and key
  term; `pops` `"icon"` flag on every country word until the flag pop is built (recipe "Not built yet"); `tools:geomap` for a
  place; `leak` only at chapter changes, `whip` on punch-ins (recipe 8).
- **Captions:** `"captionStyle": "nvidia"` (y 0.633; `"capSize": 50` for a guest host like Birhan); `nissim` / `fabian` only
  for those SA story types; `nocap` while a title word is up or over a white card (recipe 6).
- **Music / SFX:** a CLEARED bed under every second, 15-20 dB under the voice, `musicDrop` for a punch line; `hit` on
  reveals only; SFX 5-9 dB under the voice (TOP LESSON 11). -14 LUFS, -1 dBTP (recipe 9).
- **Pace:** 19-34 cuts/min, median shot 1.7-2.1 s, 150-165 wpm, A-roll 36-45 %; every pause and breath cut (recipe 5;
  NVIDIA 19/min, Birhan 34/min).
- **QA extras:** `qa-gate.mjs`, selfreview, caption-sync, min-shot; each bite's out-point against the next speaker's first
  word (TOP LESSON 8); a still on every title word and every flag; read the plan's fact ledger once more.
- **Done =** hook ≤ 6 s in HIS shot with the surprise and a number; every noun pictured on its word; ends on his CTA, then
  the 1 s gold outro; no `placeholder` fact left.
- **KEY DIFFERENCES:** vs `voiceover-broll` - Nas is a SCRIPT read in several takes over his own B-roll, 19-34 cuts/min at
  150-165 wpm, with title words, flags, maps and a music bed; VO+B-roll is ONE continuous to-camera take at ~40-42 cuts/min
  and 193-199 wpm, receipts instead of title words, no gold word. vs `ai-explainer` - Nas is his face and his voice; the AI
  explainer has no footage of his and an AI narrator. vs `pov-walk-up` / `pov-kindness` - those have no script, no
  narration, no inserts: the stranger's words are the whole video.

## CURRENT RECIPE (2026-12-05) — NAS Daily style. Read this first; the evidence is below it.

**Input:** a SCRIPT + footage HE shot (him to camera + his own B-roll) (ROUTING.md section 0). **Target:** his own
"Tal x nvidia in ISRAEL" (65 s); for a host who is not Tal, the SA "Birhan - All Jews Are White" (94 s). Older
measurements below lose wherever they disagree with the two 2026-12-05 boxes.

1. **Hook in <= 6 s, in HIS shot**: the surprise with a number ("I have just arrived in a country where NVIDIA is putting
   200,000 AI chips"). The question and the reveal are **his face saying it**, never a title over B-roll (his notes at
   14.8 s / 32.3 s). **The most surprising picture of the story goes in the hook**, and the body stops repeating it
   (LESSONS 2026-12-05, Hanukkah: "that part is the most interesting, so that should be in the intro").
2. **Shape:** hook -> open question -> backstory -> turn -> proof (the authority's own 10 s bite + a source block) ->
   value -> CTA to camera. Guest story (Birhan): the stereotype in the host's mouth -> evidence -> "see for yourself"
   -> proof on the street -> history as VO over archive/AI -> today -> widen (one shot + gold name per country, 0.5-0.9 s)
   -> the thesis on literal pictures -> CTA. Cut redundant Q&A ("where are you from") down to the line that matters.
3. **Every noun gets its picture ON the word** (cuts land ~2 frames before the word onset), every number a big title.
   Never a still of the speaker while he talks.
4. **A country named = its flag on the word; a key name or term = a big gold title word** ("BETA ISRAEL"). Tal asked
   for flags twice (Birhan 24.4 s, 70.5 s) and in NVIDIA and Flight 1073. No Palestinian flag graphic (LESSONS 290).
5. **Pace:** 19-34 cuts/min (median shot 1.7-2.1 s), 150-165 wpm, A-roll 36-45 %, every pause and breath cut.
6. **Captions:** `"captionStyle": "nvidia"` (Arial, white, faint shadow, sentence case, 2-4 words, y 0.633; Birhan =
   `"capSize": 50`). `"nissim"` (Montserrat Bold + a yellow Arabic line) for an SA guest story with a translation;
   `"fabian"` (serif + gold Anton key word) for a two-person love story. Captions hide while a title word is up.
   Never a white caption over a white card (LESSONS 2026-12-05) - give that beat `nocap`. Not `"nas"` (moved, see below).
7. **Title words:** Anton big word + a small serif lead-in (`titleword` pops): white with a tan 3-D extrude (NVIDIA), or
   gold #D2A038 with a white keyline (Birhan; keyline look not built yet).
8. **Transitions:** hard cuts on the word; a light-leak only at chapter changes; whip/zoom blur on punch-ins and fast
   moves; `glitch-flash` only for a Nissim-style SA guest story (`"trans"` per beat).
9. **Sound:** a music bed under every second, ~15-20 dB under the voice; drop it out for a punch line (`"musicDrop"`);
   an SFX hit on REVEALS only (`"hit"`), never on plain A-roll cuts. Master -14 LUFS, -1 dBTP (do not copy Birhan's
   -11 LUFS / +0.9 dBTP). DPDFNet cleanup as in THE STANDARD.
10. **End:** CTA to camera ("Stop watching hateful content ... come to Israel"), then the gold SA outro, **1 s**
    (`make-outro.mjs`; the references hold it 2.8-5 s, the house rule wins).

**Build:** `build-edit.mjs` + `phrase-captions.py` with the opt-in keys in the "Built 2026-12-05" box below. **Not built
yet** (box lists, and `IMPLEMENTATION-AUDIT.md` for what is really in the code): flag pop under a title word (use `pops`
`"icon"` meanwhile), the gold keyline title, 3-D object rain, the one-lit-person spotlight, a source block, the archive
look, text behind the subject. Gates: selfreview, caption-sync, min-shot, then look at the frames.

---

> ## 2026-12-10 — 5th reference: Tal's own "chirstian americans v4" (host + team interviews) — MEASURED. NEWEST: wins where it disagrees
>
> Private, unposted (local analysis only). Full study, every shot with its source, and a V1-vs-v4 table:
> `assets/references/christians-v4-tal/STUDY.md`. Tal: *"way more exciting, everything. It's like my NAS daily style."*
>
> | | v4 (this) | NVIDIA / Birhan (boxes below) |
> |---|---|---|
> | length · pace | 93.9 s (90.9 + 3 s black) · **34 shots, 21.1 cuts/min, median 2.37 s**, 8.5 words/cut | 19/min, 2.1 s · 34/min, 1.67 s |
> | words | 271 at **173 wpm**, speech on 94.5 % of the runtime | 164 / 150 wpm |
> | captions | **condensed bold WHITE CAPS** (Oswald-like), soft drop shadow, no outline, **2-3 words**, built word by word, y ~0.66-0.69 | `nvidia`: small Arial sentence case, y 0.633 |
> | key words | **a big line of its own, ~2.5x the caption**, yellow (CHRISTIAN, BAPTIZED, 2000, ISRAEL) or white (AMERICA, PROFESSIONAL TEAM): 8 in 91 s | Anton title words |
> | B-roll | history over photos/archive/aerial/website; a globe + plane on "came to Israel" | same idea |
> | transitions | light-leak burns x3, white/pink flashes x3, whip x1, hard cut under a held title | leaks x7, whips x5 |
> | music | one stereo bed ~117 BPM, ~15-17 dB under the voice, continuous | bed under every second |
> | end | host's thesis, then **3 s of black, no logo** (Montana: needs the logo) | CTA + 1 s outro |
> | loudness | -18.5 LUFS, **+0.4 dBTP** (clips; do not copy) | -14 / -1 |
>
> **Where this overrides the recipe:** for a host-led story with interviews, the running caption is v4's condensed white
> caps (2-3 words) rather than `nvidia`'s small sentence case; on white/bright footage add a dark outline (V1 measured 45 %
> of captions on white robes). The key word is a big line on its own. **Where v4 is weaker than the recipe and is NOT the
> target:** no logo/outro (house rule: logo + 1 s outro), the strongest picture dropped at 1.9 s, stock/web shots of unknown
> licence, a flag on screen, clipping master. Build: `captionStyle "karaoke"` + `capFont "anton"` + `capColor` white +
> `karaokeOutline` for the caption; `pops` `titleword` (gold #FACC27, `shadow "drop"`) for the key words; `trans`
> leak/flash/whip; `kinetic-headline` / `timeline` / `lower-third` inserts for numbers and names.

> ## 2026-12-05 (later) — 4th reference: Birhan "All Jews Are White" (SA, Tal: *"cool nas daily video"*) — MEASURED
>
> Tal's own Frame.io, `SOCIAL ACCORDS / SHOT IN ISRAEL / FINAL VIDEOS / TO REVIEW`. Host is NOT Tal: Birhan, an
> Ethiopian-Israeli woman, selfie to camera + two street guests + VO over archive/AI. Full numbers, all 54 shots with
> words, and Tal's 5 notes: `assets/references/sa-birhan-all-jews-white-2026-12-05/` (NOTES.md, shots.txt). Measured off
> frames (1 fps sheet, 10/5 fps strips, full-res crops), Groq words, spectra — no playback.
>
> **Tal's notes on it (the brief):** 14.6 s *"dont need to say where r u from"* → keep only "Are you Jewish? / Yes, of
> course", drop redundant Q&A · 24.4 s *"add ehtopia flag???"* · 27.5 s *"BETA ISRAEL IN BIG?"* → the key term as a big
> gold title word · 47.7 s he will re-record the Sigd line ("…gather every year…") · 70.5 s *"put flags of the
> country??"* → **a flag with every country name. Flags asked twice — build the flag pop.**
>
> | | Birhan (this) | vs NVIDIA / Nissim / Fabian (box below) |
> |---|---|---|
> | length · pace | 94.3 s + 2.8 s gold SA outro · **54 shots = 34/min, median 1.67 s** | NVIDIA 19/min, Fabian 33/min |
> | wpm | **150** (VO 143, CTA 155) | NVIDIA 164, SA guest stories 192–200 |
> | split | host/street A-roll 36 %, B-roll 61 %, collage 3 % | NVIDIA ≈45 % A-roll |
> | B-roll on the word | **cuts median 0.06 s (2 f) before the word onset** (36 cuts) | same rule |
> | captions | Helvetica/Arial-class **medium**, white #FEFBF6, sentence case + punctuation, 2–5 words, ≈50 px (0.046 W), **centre y 0.636**, faint shadow, whole phrase hard on; hidden while a title word is up | = `"nvidia"` at `"capSize": 50` |
> | title words | serif lead (Baskerville-class bold, white, soft shadow) + **Anton gold #D2A038 with a thin white keyline offset ~6 px up-left** (+ dark brown drop shadow ~8 px down-right on the country names); hook word 0.82 W, cap 0.11 H, y ≈0.30; country names cap 0.10 H, y ≈0.69; **fade + rise ~25 px over 6 frames** | NVIDIA: white Anton + tan 3-D extrude |
> | text behind subject | **her hair passes in front of "ARE WHITE"** (person matte) | new |
> | transitions | **light-leak burn ×7 at chapter changes only** (8–10 f, 2–3 f near-white); **whip/zoom blur ×5** (1–2 f) on street punch-ins and into the country run; one double exposure; rest hard cuts on the word | Nissim glitch-flash, Fabian leak |
> | B-roll classes | archive (sepia/B&W, Ken Burns, **stepped ~6 fps motion**), **AI video** (elder + animated flare; one per country), Sigd news footage (broadcaster bug **blurred**), engraving map, stock aerial, painting; **scanlines + dust on B-roll**, A-roll clean | NVIDIA AI stills |
> | music | hot bed (gaps −15…−29 dB vs voice −15): **beat with HF ticks under to-camera parts, soft bed under the history VO (25–83 s), beat returns on the 82.8 s leak into the CTA**; no drop-out stingers; tempo/track unknown | Nissim drops out on punch lines |
> | SFX | whoosh/riser on leaks (82.8: side HF +33 dB; 1.7 sweep), whips +15 dB; cuts overall +13.4 vs +9.1 dB random — fewer hits than NVIDIA | NVIDIA hits on reveals |
> | loudness | **−11.0 LUFS, +0.9 dBTP** (hot master, over full scale) | NVIDIA −15.6 |
> | end | CTA to camera in a new outfit/place → gold flash → SA outro **2.8 s** (house rule = 1 s) | NVIDIA hard end |
>
> **Structure to copy:** (1) **hook = the stereotype in the host's own mouth** + title (0–1.7 s) → (2) the evidence wall
> (collage of hateful posts, 3 s, muffled) → (3) the turn "…I want you to see for yourself" → (4) **proof on the street**
> (strangers, two-shot ↔ punch-in on each answer) → (5) self-reveal → (6) history as VO over archive/AI with **every noun
> on its word**, chapter = leak → (7) today (news footage of the event) → (8) **widen: one AI shot + gold name per
> country word, 0.5–0.9 s each** (with flags, per Tal) → (9) the thesis on literal pictures ("different skin colours" =
> hands of many tones at candles) → (10) CTA to camera, music beat back in → outro.
>
> **New for the pipeline (build list, most-asked first):** flag pop beside a word/title (Tal ×2); gold-Anton
> **keyline** title look (gold fill, offset white outline, dark drop shadow; fade+rise 6 f) as a `titleword` option;
> per-word country run preset (beats cut on word onsets, gold name, caption suppressed); text-behind-subject (needs a
> person matte); hate-content collage wall; archive look (sepia/B&W + scanlines + dust + stepped 6 fps); double-exposure
> dissolve; blur a broadcaster bug; music section switch (beat ↔ soft bed) at chapter leaks. Already there: `"nvidia"`
> captions, `"leak"`/`"whip"` transitions with sounds, `titleword` (white/tan look only).

> ## 2026-12-05 — THE TARGET NOW: Tal's own NVIDIA cut + two Social Accords stories (MEASURED)
>
> Tal: *"exactly like this, to this level. Every sound effect, every detail, everything."* In this format **Tal gives a
> SCRIPT plus footage HE shot** (him to camera + his own B-roll) and we cut it NAS-style. Three references, each
> measured from its frames (every shot on a contact sheet), Groq word timings and the audio. **Where these disagree
> with anything below in this file, these win** — they are his newest work. Files and full numbers:
> `assets/references/tal-nvidia-israel-2026-12-05/`, `sa-nissim-ig-DfXceQEiWTw-2026-12-05/`,
> `sa-fabian-avi-ig-DeDBrNIosDd-2026-12-05/` (each has NOTES.md).
>
> **Honest status of the first one:** "Tal x nvidia in ISRAEL.mp4" is a public Frame.io share made by the editor
> account "Dudepix Buddy", status *Needs Review*, NOT in Tal's own Frame.io account. It carries two notes from Tal —
> they are part of the target:
> - **14.8 s** (editor used B-roll + a "What is this COUNTRY?" title): *"Nooo here- I have a shot of me saying, What is
>   this country???"* → **the hook question is HIS face saying it, not a title over B-roll.**
> - **32.3 s** ("in Israel" over the NVIDIA-building-with-flags shot): *"Right here in ISRAEL!!?!!"* → the reveal must
>   hit harder — his line / his face / a bigger beat, not a quiet label.
>
> | | **Tal x NVIDIA** (the target) | Nissim (SA, 5 Nov) | Fabian & Avi (SA, 3 Oct) |
> |---|---|---|---|
> | type | Tal to camera, ONE script, news explainer | host + guest life story | host + couple love story |
> | length | **65 s**, no outro card | 145 s + 5 s gold SA outro | 106 s + 5 s gold SA outro |
> | cuts/min · median shot | **~19 · 2.1 s** (22 shots; CEO bite 10.3 s) | ~27 · 1.9 s | ~33 · 1.3 s |
> | wpm | **164** | 200 | 192 |
> | captions | small white sans (Arial/Helvetica-like regular), **sentence case, ~0.042 W (≈45 px @1080), centre y 0.633**, 2–4 words, no box, faint shadow | **Montserrat Bold** (matched), sentence case + punctuation, white #FEFDFC, ~0.06 W (≈64 px), **centre y 0.634**, 1–3 words, soft shadow | bold old-style **serif** (closest installed: Georgia Bold — not exact), white, **thin dark outline + shadow**, 2–5 words, can wrap to 2 lines, centre y 0.65 |
> | translation line | none | **Arabic, yellow #EDE251, ~0.045 W, centre y 0.683**, under every caption | Arabic, gold #C3A960, under every caption |
> | title words | **Anton**, white #FBFBFB with hard 3-D extrude/offset shadow; a small **serif caps lead-in** above ("I HAVE JUST ARRIVED" / "What is this" → "IN A COUNTRY" / "COUNTRY?"); flag icons under "NOT AMERICA"/"NOT CHINA"; numbers big ("200,000", "10,000 workers", "10 MILLION PEOPLE") | hook only (0–5 s): **Montserrat ExtraBold small lead + huge Anton word** ("AS A / MUSLIM", "HE BECAME A / CHRISTIAN", "GANG", "THIS MAN", "WAS RAISED"), MUSLIM = 0.63 W wide, cap height 0.12 H, upper third; "ISRAEL" reveal at 110 s; place label "NISSIM GREW UP" small caps over the aerial | white serif line + **gold Anton key word below it** ("He is from / LEBANON", "ISRAEL", "12 YEARS", "AVI", "9 YEARS MARRIED") |
> | logo | none | THE SOCIAL ACCORDS wordmark top-right all through (white + gold #C6A043 "ACCORDS") | none |
> | end | CTA to camera over a **green-screen collage of hateful news thumbnails**, Jensen picture-in-picture card pops in, "AND COME TO ISRAEL" title, hard end | value line → his own music video → gold SA outro (5 s) | "This is another story from Israel that the headlines do not show you" → outro |
> | loudness | −15.6 LUFS, −1.3 dBTP (master, not an IG download) | −14.1 (IG-normalised) | −14.1 (IG-normalised) |
>
> **THE RECIPE (do this, in this order):**
> 1. **Hook in 6 s, in his own shot.** Open on Tal moving to camera (low-angle wide, walking in, crouching) and say the
>    surprise with the number: *"I have just arrived in a country where NVIDIA is putting 200,000 AI chips."* The words
>    are built ON the shot (title words appear with the line, a 3-D object layer — falling chips — over him). Then the
>    "Not X, not Y" contrast on his punch-in with a flag icon per country. Then the scale fact ("10 MILLION PEOPLE")
>    over an aerial. **The question ("What is this country?") and the reveal ("…in Israel") are HIS FACE** (his notes).
> 2. **Every noun gets its picture on the word**: NVIDIA → logo, chips → chip render on black, "AI factories" → aerial
>    of the campus, "10,000 workers" → the building + counter title, "1 in 8 workers" → a crowd with ONE person lit and
>    the rest dimmed, "the CEO" → the CEO's own bite. B-roll classes used: his own A-roll (≈45 %), AI-generated stills/
>    moves where no footage exists (NVIDIA building in Israel, rooftop people, aerials, the crowd), press/stock product
>    renders, a news clip with its Hebrew ticker left on, a screen UI. **Never a still of the speaker while he talks.**
> 3. **Let the authority speak**: one 10 s bite of the CEO, captioned, with a small **source block** (outlet + date) on
>    the frame. A second short bite later as the callback ("…and called it a second home").
> 4. **Turn → value → CTA** to camera, fast, no outro card: *"Stop watching hateful content … come to Israel."*
> 5. Stories with a guest (SA reels): hook stacked in kinetic Anton words over archive/AI childhood images → "Here's my
>    story" from the guest → host narration over AI/archive period images (raid, studio, wedding) and the guest's
>    interview → the turn → the guest in his world today → the value line → outro.
>
> **Motion and transitions (counted on frames, 25/30 fps):**
> - **VHS-glitch + white flash** (Nissim, 18 times, one per story beat): 4–6 frames of horizontal tear/static over the
>   outgoing shot → **2–3 frames pure white** (the logo's gold "ACCORDS" stays visible) → a 1–2 frame burnt light-leak
>   wipe into the next shot. ≈0.4 s total. Sheet: `sa-nissim…/transition-glitch-flash.jpg`.
> - **Zoom/whip blur** in and out of aerials and on the host's fast moves (2–4 frames of heavy motion blur).
> - **Light-leak flash** (Fabian & Avi, 5 times): orange/red burn to near-white, ~0.2 s, at each chapter.
> - **Archive look** on old photos/AI period images: RGB split (chromatic aberration), vignette, warm/sepia or B&W, film
>   texture. Present footage stays clean and natural.
> - Tracked **glow on a held sign** (the guests' flags get an outer glow and stay pinned to the card).
> - NVIDIA: **raining 3-D chips** around Tal, flag icon pops, picture-in-picture card of the CEO with logo, green-screen
>   collage background, one-lit-person-in-a-crowd.
>
> **Sound (measured; I cannot listen — these are spectra and level tests, not ear calls):**
> - **Music bed under every second** (stereo side channel constant, ~15–20 dB under the voice). NVIDIA: it carries a
>   3.4 s no-voice reveal (10.2–13.6 s) alone. Tempo read ~103–117 BPM (beat tracker, low confidence); not identified.
> - **SFX on the reveals, not on every cut.** NVIDIA: stereo broadband transients +12–15 dB at 3.5 (NVIDIA→200,000),
>   10.2 (building reveal), 16.1 (chip on black: also a low-end hit), 32.1 ("IN ISRAEL": low hit +18 dB), 33.0 and
>   38.2 (CEO); plain A-roll cuts (5.9, 7.9, 12.1, 18.4, 58.2) carry ~0. Cuts overall +12.4 dB vs +7.7 dB at random
>   moments — whoosh/hit class, exact samples unknown.
> - **Nissim: music DROPS OUT for the punch lines** (6.8–7.5 s before "a country you will never guess"; 120.3–121.1
>   "but it does not"; 125–127 "I just changed what I rap about") then **the guest's own song** plays clean for the
>   montage (127.5–132.5). Glitch transitions carry a noise burst on about half (side-HF +21–46 dB at 8.8, 20.4, 57.9,
>   82.6, 91.6, 123.7).
> - Fabian & Avi: music swells at the chapter flashes (6–8 s, 32–35 s) and a low hit on 18.5/100.3.
>
> **What our pipeline does NOT do yet** (build-edit.mjs / phrase-captions.py / `captionStyle: "nas"`): glitch+white-flash
> and light-leak and zoom-blur transitions with their sounds (ai-story-kit/engine.py has whip/flash/leak + whoosh — port
> them); a hard-cut music-dropout stinger; Anton title words with a small lead-in line and 3-D extrude shadow in the
> footage pipeline; a Montserrat-Bold small sentence-case caption at y 0.634 ("nas" is Bahnschrift with a gold word at
> 0.72 — wrong for all three); a serif + outline caption style with a gold Anton key word under it; a second-language
> line in yellow under every caption at 0.68 (subLine exists — check colour/size); flag/icon pops under a title word;
> 3-D object rain; tracked glow on a held object; one-lit-person spotlight; source-citation block on an interview bite;
> green-screen collage behind the host; archive-photo look (RGB split + vignette + texture).

> ## Built 2026-12-05 — the missing pieces, all OPT-IN (defaults unchanged, byte-checked)
>
> Measured off frames of the three references above (720x1280, scaled x1.5), rendered, and compared side by side with
> crops of his frames; sizes and positions land within a few px (side-by-side sheets were checked by eye, stills only —
> no playback). Scripts: `render-caption.py` (looks), `phrase-captions.py` (captions + pops), `build-edit.mjs`
> (title, transitions, sounds, music drop), `make-transition-fx.py` (leak / burn / tear layers).
>
> **1. Caption looks** — `edit.json "captionStyle"`, used by `phrase-captions.py` (beats built with `"nocap": true`):
> | style | look | default size · y | words/caption |
> |---|---|---|---|
> | `"nissim"` | Montserrat Bold, sentence case + punctuation, white #FEFDFC, soft shadow | 64 · 0.634 | 3 |
> | `"fabian"` | Source Serif 4 Black (tracked −0.03 em; closest installed face), white, thin black outline + shadow, wraps to 2 lines | 93 · 0.65 | 5 |
> | `"nvidia"` | Arial Regular, white, faint shadow | 48 · 0.633 | 4 |
>
> Override with `"capSize"`, `"capY"`, `"capWords"`. The FIRST line is pinned at capY; extras hang below it.
> - Translation line: a phrase in `phrases.json` with `"sub": "…"` → nissim draws it yellow #EDE251 (centre ≈0.683),
>   fabian gold #C3A960; `"subLine": false` turns it off.
> - Fabian key word: mark it — `{"start": 11.3, "end": 12.6, "text": "He is from *Lebanon*", "sub": "هذا من لبنان"}` →
>   "He is from" in serif, **LEBANON** in gold #FACC27 Anton under it (1.5x the serif size). A marked word mid-line stays
>   in the serif line and is repeated below.
>
> **2. Title word** (Anton big word, small lead-in, hard 3-D tan extrude #8E7F58) — two ways:
> - held opener: `"title": "What is this
COUNTRY?", "titleStyle": "word", "titleHold": 2.0,
>   "titleWord": {"size": 154, "leadSize": 90, "leadFont": "serif", "y": 0.44}` (last line = big word; `y` = its centre).
> - timed on a word (many per video, pops in with the usual 0.22 s scale): in `"pops"`:
>   `{"beat": 1, "word": "country", "titleword": true, "lead": "What is this", "big": "COUNTRY?", "size": 154, "y": 0.44, "hold": 1.5}`.
>   Nissim hook: `"leadFont": "montserrat", "shadow": "drop", "align": "left", "squeeze": 0.82, "size": 271, "x": 175`.
>   Measured: COUNTRY? = Anton 154, ISRAEL = 221 (`"leadSize": 82`), MUSLIM = 271 squeezed 0.82. No sound unless `"sfx": "whoosh"`.
>
> **3. Transitions** — per beat, in its push object (7th field); the cut INTO that beat. Frame-exact (counted on `n`):
> | `"trans"` | picture | sound (default) |
> |---|---|---|
> | `"glitch-flash"` | Nissim: 5 frames VHS tear over the outgoing shot → 3 frames white → 2 frames light-leak blob | `glitch` 6 frames before |
> | `"glitch"` | the 5-frame tear alone | `glitch` |
> | `"leak"` | Fabian: warm burn to near-white, clears over 6 frames | `whoosh` |
> | `"flash"` | white 0.9 → 0.14 over 4 frames | `whoosh` |
> | `"whip"` | 4 frames of horizontal motion blur | `whoosh-short` |
>
> `"transSfx": false` or a name swaps it; `"hit": true` (impact, −6 dB) or `"hit": "boomshort"` puts a hit ON the cut —
> **reveals only** (NVIDIA: 3.5, 10.2, 16.1, 32.1 s; plain A-roll cuts get nothing). `"sfxVol"` (dB) shifts all.
> Sounds come from `projects/ai-story-rami-bassam/v4/sfx` (the ai-story-kit library), then `_pov_assets/sfx`.
> Example beat: `["<id>", 12.0, 14.5, 0.5, "the reveal", null, {"nocap": true, "trans": "glitch-flash", "hit": true}]`
>
> **4. Music drop-out on a punch line** (needs `"music"`): `"musicDrop": [[6.84, 0.64], {"beat": 12, "at": 0.3, "d": 0.8}]`
> — film seconds, or seconds into a 0-based beat; ramps `"musicDropFade"` (0.04 s). Checked on a sine: full level to
> t, silent t..t+d, back by t+d+0.04.
>
> **Not built yet:** row-displacement tears inside the glitch (ours: streak overlay + RGB split), flag/icon pops under a
> title word (use `pops` `"icon"`), 3-D object rain, tracked glow on a held sign, one-lit-person spotlight, source
> citation block, green-screen collage, archive look. The fabian serif is the closest installed face, not his exact one.

> *(A 2026-09-27 pointer box ("1-2 caption words, ~180 wpm, 29-39 cuts/min") moved to `../archive/SUPERSEDED-2026-12-05.md` #N1. The CURRENT RECIPE and the 2026-12-05 boxes at the top win.)*

Script or VO drives the picture. Faster visual progression than a street
conversation. Information delivered warmly. **[S]**

*(The 2026-09 NAS Daily channel table (22 cuts/min, 132 wpm, captions y 0.76, 4-6 words, median 157 s) moved to `../archive/SUPERSEDED-2026-12-05.md` #N2. Replaced by the CURRENT RECIPE at the top and by "NAS DAILY AS OF 2026-09" at the bottom, which already called this table out of date.)*

## The retired myth

**This is not a one-minute format any more.** Median is 157s. Anyone citing
"That's one minute" is citing 2016. **[M]**

## Cut rate tracks information density, not excitement

The densest video in the sample was the most factual (26.8 cuts/min); the
slowest was the emotional payoff (16.4). **Speed up for information, slow down
for feeling** — not the other way round. **[M]**

## Caption engine note

Tal's stored `caption.text` is ALL-CAPS, which made proper-noun scoring light
nearly every word. `scripts/lib/emphasis.mjs` detects shouty input, drops the
case heuristics and uses a case-blind names gazetteer. But `caption.words[]`
**preserves original casing**, so the sentence-case NAS look works with no
recaption — index emphasis against `words[]`, never `text`. **[M]**

Presets: `caption/nas_caption.json` (`highlight: "keyword"`),
`title/nas_card.json`.

## Failure states

- **Applying this cut rate to a street conversation.** It shreds the held faces
  that format lives on. This is an explicit rule. **[S]**
- Karaoke-highlighting every word — this format is semantic emphasis
- Putting captions at y 0.67 (that is the street format's position)
- A big stat shown as a number over stock footage instead of its own beat

---

# SOCIAL ACCORDS IN NAS STYLE — measured from two of his own, 2026-09-27

> **A third, 2026-09-28: Julius / Save a Child's Heart** — same arc, 199 wpm,
> ~28 cuts/min, with the subject's sit-down interview and the org's name
> shouted to camera. Measured in `voiceover-broll.md`, which also holds the
> script -> B-roll method (PIVOT / NOUN / LIST / ABSTRACT / SUBJECT) that
> both formats use.

Tal handed over `MATTHEW NO LIMITS new intro` and `OUR BIG KITCHEN V4`:
*"these are both nas daily style videos, study every shot, look at the script,
transcribe ... understand the sound design and music."*

**Both end on the Social Accords logo. These are HIS brand's videos in NAS
style — so where they disagree with the NAS Daily numbers above, THESE WIN.**
Every shot was looked at (contact sheets in `assets/analysis/nas-daily/`),
both were transcribed with word timings, and the audio was measured.

## The numbers — and where they overturn the table above

| | Matthew | Kitchen | the NAS table above said |
|---|---|---|---|
| runtime | 96s (86s + 10s end card) | 143s (133s + 9s end card) | median 157s |
| real shots | 42 | 87 | |
| **cuts/min** | **29** | **39** | 22 |
| **median shot** | **1.55s** | **1.13s** | 2.4s |
| shots under 1s | 2 | **37** | 15% |
| **speech rate** | **183 wpm** | **175 wpm** | 132 wpm |
| pauses ≥0.3s | **1.0s in 87s** | **2.2s in 136s** | |
| **caption words on screen** | **1–2** | **1–2** | 4–6 |
| loudness | −15.5 LUFS | −16.6 LUFS | |

**Faster, tighter, fewer words on screen than NAS Daily itself.** Cut rate
tracks information: Kitchen (a dense history lesson) runs 39/min; Matthew (a
character story) 29/min.

Cut counts were validated, not trusted: Matthew held at 41–45 across detector
thresholds 0.18–0.35 (robust); Kitchen swung 87–111 because whip transitions
and push-ins register as several "cuts" — hits under 0.35 were checked on the
contact sheet and dropped as artifacts of one shot.

## The story arc — identical in both

| beat | Matthew | Kitchen |
|---|---|---|
| **1. Hook = the surprising fact, in the first sentence** | "This is my new friend Matthew. He has Down syndrome, his father passed away from cancer…" | "This kitchen exists because of a teenager who survived the Holocaust" |
| **2. Scale / stakes** | "…so today he works at a cafe to help his single mom" | "…and now it serves more than **300,000 meals per year**" |
| **3. The hand-off line** | "Here's the story." | "Let me take you back 80 years ago." |
| **4. Backstory** | 20 years teaching; the same problem every year | Hungary, age 14, Auschwitz, the camp kitchen |
| **5. The obstacle** | "no one was willing or able to hire them" | "everyone around her was starving" |
| **6. The turn** | "Kia took a huge **leap of faith**" | "Margaret did something incredibly dangerous" |
| **7. What exists now** | No Limits Coffee Shop — work, earn, prove it | Our Big Kitchen, born in COVID, friends and neighbours joined |
| **8. The subject in their own voice** | "I am Matthew" / what he does at work | the founder: "Everyone's welcome to receive a meal" |
| **9. The value, stated plainly** | "Sometimes people don't need you to do everything for them. They just need someone to give them a chance." | "You can be a Jew, a Muslim, a Christian, a Hindu… if you are hungry, this kitchen feeds you." |
| **10. Callback to the opening** | — | "80 years ago Margaret shared what little food she had… and today this place feeds those in need" |
| **11. Brand line** | "So what are the limits?" | "Now **that** is the story of Our Big Kitchen." |
| **12. End card** | Social Accords, ~10s | Social Accords, ~9s |

The host is **personally inside** the story in Kitchen ("my grandmother was
from Hungary… survived Auschwitz too") — that is the emotional peak, placed
after the history and before the values.

## Captions

- *(The 2026-09-27 caption spec (1-2 words, an inline yellow/gold key word, lower-middle) moved to `../archive/SUPERSEDED-2026-12-05.md` #N3. Current captions: the CURRENT RECIPE at the top (`"nvidia"` / `"nissim"` / `"fabian"`).)*
- **Burned captions were hand-corrected where speech recognition fails.**
  Matthew's own lines transcribe as nonsense ("I work at a scoop of food");
  the video shows "I SERVE / I'M PUSHING / I CLEAN TABLES". With a speaker
  who has a speech difference, a human writes the caption. Always.

## Visual devices — each one a deliberate beat

1. **Archival photo + a yellow circle drawn round the face** that matters.
2. **A big number gets its own full-screen beat**, counting up: 296,793 → 300,000.
3. **A document with yellow highlighter** on the key line (the eulogy, "in 2019").
4. **AI-generated period imagery with ONE consistent character** — Margaret in
   Hungary, the transport, the camp kitchen — where no footage can exist.
5. **The identity montage**: one different person per word, ~0.6s each —
   *a Jew / a Muslim / a Christian / a Hindu / an atheist / young / old / poor /
   homeless*. The values line, made visible.
6. **Host to camera in two settings**: on location, and a clean white studio
   for the direct-address bridge.
7. **The subject to camera** in their own words ("I am Matthew").
8. Storefront / doorway reveal on "But this café…".

## Sound

- **A music bed under every second of speech**, never dropping out — its
  stereo component is constant through speech and pauses alike (a mono voice
  has none). Roughly **12–15 dB under the voice.**
- **Pauses are removed.** 1–2 seconds of silence ≥0.3s across the whole film.
  Every breath is cut.
- **No SFX on ordinary cuts.** Measured against 300 random moments as a
  control: cuts carry *less* high-frequency energy than chance, and fewer
  spikes than chance predicts. The picture changes on the voice's rhythm alone.
- **A real whoosh on the ONE structural transition** — the whip into the
  flashback ("Let me take you back"): stereo high-frequency +22 dB against
  +12 dB mono. Its stereo spread is what proves it is an effect and not the
  voice's "s". The "80 years ago" callback, by the same test, is just the voice.
- **End card**: Matthew keeps the music under it; Kitchen's is near-silent.
- **Kitchen's true peak is +0.7 dBFS — it clips.** Do not copy that; hold −1 dBTP.

## Honest limits of this analysis

- Watched = contact sheets of every shot + transcripts + audio measurement.
  Not continuous viewing — the renderer cannot play video.
- The music was measured, not identified. Whether it is licensed library
  music, and what it is, is unknown — **never lift it** (CLAUDE.md §1 Rights).
- Transcription errors in the source analysis: "Fieder" = Feder, "Lysi" =
  legacy, "OPKLA" = the kitchen's LA name. Matthew's closing line did not
  transcribe reliably.


## `"captionStyle": "nas"` (built 2026-09-27): spec moved

The usage spec (Bahnschrift SemiCondensed, a gold key phrase 1.4x on the line below, block centre y 0.72, `captionKeys`) is in `../archive/SUPERSEDED-2026-12-05.md` #N4. The 2026-12-05 measurement found it wrong for all three of his newest NAS-style references; use `"nvidia"` / `"nissim"` / `"fabian"` (the "Built 2026-12-05" box at the top). The option still exists in the code and `voiceover-broll.md` section 5 still points at it for his own VO films.

---

# NAS DAILY AS OF 2026-09: his last 9 reels (measured 2026-09-28)

Full file: `skills/toolbox/tal-reference-library/instagram-2026-09-28/nasdaily.md`. **The top table of this file is out of date for
NAS himself:**

| | table above (older NAS) | **NAS now (median of 9)** |
|---|---|---|
| runtime | 157 s | **122 s** |
| cuts/min | 22 | **28.6** |
| words per cut | ~6 | **~4.9** |
| wpm | 132 | **140** |
| captions | no stroke, y~0.76, 4-6 words | **solid black outline ~4-5 px + shadow, y~0.645, 1-6 words (median ~3)**; lemon-yellow #F8F800 key word **inline at the same size** in about half the cards; red for negative words; real emoji inline; a separate condensed ALL-CAPS yellow "punch word" layer |
| end card | - | NASDAILY. (stories) / NAS.COM WEEK N (business) |

**His top three are all "access stories"**: an insider place, a physical reveal
on frame 1, the guest speaking on camera, a white flash at each section change,
a values/callback ending. **The top two show the ending in the first seconds
and pay that image off at the end.**

**Consequence for `"captionStyle": "nas"`:** it was matched to his Social
Accords videos (gold word 1.4x on its own line, no outline). It now matches
neither NAS himself nor Tal's own narrated films (white, no gold word,
`voiceover-broll.md` section 5). Use `captionKeys: []` for Tal's narrated films;
a "NAS 2026" look (outline + inline yellow) would be a new style, not built.
