# FORMAT DIFFERENCES — all 50 format files on one page (2026-12-09)

Use it to keep formats apart: a kindness video is never cut like a POV interview or a Nas explainer. Pick the format with
`ROUTING.md`, then build from the format file (its CURRENT RECIPE and PRODUCTION WORKFLOW win over this summary). Numbers come
from each file's recipe or measured references and `system/AUDIT-2026-12-09/routing.md` §1a; "—" = not measured. **P** =
provisional, nothing approved yet.

**The four questions that separate families:** Whose camera? (his POV / his to-camera / nobody's / someone else's) · Who
talks? (strangers / Tal live / Tal's take / TAL VOICE bridge / AI narrator) · Is there a script? · Is there music?

| family | camera | who talks | script | music | caption default |
|---|---|---|---|---|---|
| **1. POV street** | his POV | strangers + Tal live | no | none, or a soft bed Tal picks | yellow karaoke / yellow caps |
| **2. Kindness** | his POV (+ 2nd cam) | the person helped | no | none unless he asks | classic / Arno block / STANDARD white |
| **3. Narrated with his footage** | his to-camera + his B-roll | Tal (take or script); TAL VOICE only for bridges | yes | cleared bed | nvidia / nas |
| **4. No footage of his (AI)** | found footage + designed / AI stills | AI narrator (George) + real people's bites | yes | shaped bed (musicshape) | arno / deploy / obsession |
| **5. Someone else's footage** | their cameras | their own voices | no (podcast: plan first) | podcast: 10 previews; split: none | his style on the seam / 6-8 words |
| **6. Stills** | photos | — | text | — | slide text |
| **7. Travel (never Israel)** | his travel archive | his real lines; cloned VO = placeholder | per template | music-led, reference's own song in preview | copy the reference |
| **8. Provisional / long** | any | any | — | — | — |

## The table

| format | purpose | footage | voice | captions | music | cut rate | signature device |
|---|---|---|---|---|---|---|---|
| **1 · pov-walk-up** | ONE stranger, a surprising identity, myths tested | Meta/iCloud POV, one hour of clips | Tal + stranger live; never generated | karaoke yellow `[252,254,0]`, 3 words, y 0.623 | soft bed 8-10 dB under, Tal picks | ~5/min (505K reel), 197-231 wpm, air removed | his unanswered question as the hook; jump cuts full↔1.17x |
| 1 · pov-meta-glasses | many strangers: greetings, "what makes you happy" | Meta POV, many clips | strangers live | YELLOW CAPS 1-2 words, y 0.75-0.78 | none | 15-40/min, 1 stranger / 1.2-2 s | COMPILATION-ORDER: strongest 3rd-4th, never two alike |
| 1 · giving-things | handing out water, flowers, hugs, notes | POV folders | strangers live | (file stale: gold 72 %) use STANDARD | low/none | 25-55/min (many), 3-6/min (one) | the gift seen in frame |
| 1 · street-interview | one question, many strangers | street | strangers | white caps + gold word | — | 2-8 s per person | the same question re-asked |
| 1 · portraits-of-strangers | "POV you photograph people across the world" | walk-ups + stills | strangers | classic | beat 143.5 BPM | 3 beats per still | `polaroid-fx.py` flash + instant print |
| 1 · human-story | one person carries a whole video | his footage | the person | white caps + gold, y 0.60 | low | 60-120 s, slow | title held 30-40 s (old proj-* loop) |
| **2 · pov-kindness** | Tal helps ONE person; a transformation | POV (+2nd cam) | the person + Tal | Arno block or classic | **none unless asked** (≥12 dB under) | cutaways 1.1-2.5 s; 30-75 s | interview laid over the work (`push.audio`) |
| 2 · kindness-test | a stranger quietly tested, chooses well | KIDNESS TEST folders | the stranger says WHY | STANDARD white (two looks flagged) | none unless asked | 12-25/min, 2.5-4.5 s/shot | setup → test → decision → payoff, never cut off the deciding face |
| 2 · two-camera-kindness | one encounter, POV + long lens | two cameras | the people | white caps 1-3 words + Hebrew line | none | 18.7/min, median 2.28 s | A/B angle every 1.5-3 s |
| 2 · erez-fast-cut | staged surprise, little dialogue | two cameras | little | none / note | one ambience bed, no song | 0.3-1.0 s shots (fails min-shot by design) | wide → 4-frame zoom 2.2-2.4x → tight |
| 2 · emotional-montage | feeling over information, no speech | any | none | white, soft shadow | music-led | 45-90 s, — | the music carries it (no measured Tal ref) |
| **3 · nas-explainer** | a SCRIPT + his footage: surprise, explain, CTA | his to-camera + his B-roll | Tal; TAL VOICE for bridges only | `nvidia` y 0.633 | cleared bed 15-20 dB under, drops | 19-34/min, 150-165 wpm | hook ≤6 s in his shot; title words, flag on every country |
| 3 · voiceover-broll | one to-camera take, B-roll on every noun | one take + archive | his take (never stops) | `nas`, capY 0.61, no gold | bed ~18 dB under, booms | ~40-42/min, 193-199 wpm | PIVOT/NOUN/LIST/ABSTRACT/QUOTE tags; receipts over blurred A-roll |
| 3 · voiceover-broll-breakdown | evidence: every shot of his two VO films | — | — | — | — | ~40 and ~28/min | shot-by-shot table |
| 3 · social-accords | fast talking head (Montana edit) | to-camera | the speaker | white sentence case 1-2 words | — | ~41-44/min, cutaway 1.3-1.5 s | yellow location cards |
| 3 · talking-head | one person to camera, no script, held | to-camera | the speaker | white caps + gold | — | moderate | the held take |
| 3 · talking-to-camera-effects | effects on Tal to camera (P, guide) | to-camera | Tal | stacked (Juliet Simone) | — | — | zoom on a word, logo in hand, vanish, split |
| 3 · cutout-host-story | a speaker cut out over changing backgrounds | to-camera | the speaker | white 1-4 words + gold serif italic word | — | 17-18/min, 176-224 wpm | person matte over new worlds |
| 3 · narrated-stranger-story | travel stranger, his VO (P) | travel | his cloned VO | — | SFX map | ~20-26/min, 131 wpm | host ≤40 %; tone curve only grade |
| **4 · ai-story-reel** | a real kindness story, told by narrator + real people | news package / creator film; AI stills only where no camera | George at 1.1 + real bites | `arno` + gold #E0B056, y 1180 | `house`, shaped | 24-29/min refs, ~66 s | cut-out pop-in on "this man"; "Until one day" |
| 4 · ai-explainer | explains a THING: deal, mechanism, history | real proof + designed graphics | kit narrator + the subject's own voice | obsession / deploy / arno | shaped: drop before the turn, sub-drops | footage-led 58-87/min; designed 9-18 hard cuts | every number its card, one LOOK A-F |
| 4 · motion-recreation | rebuild a motion-graphic reference | none | — | the reference's | the reference's | ±1 frame on cuts | frame-exact copy of the motion, not content |
| (not a format) IMPLEMENTATION-AUDIT | what is really built for AI/Nas (52 built, 14 missing) | — | — | — | — | — | read before promising a device |
| **5 · podcast-rulebook** | his master rulebook for podcast clips | full episode | real voice only | 6-8 words, accent word | 10 previews, Tal picks | ~60 s | plan + design sheet + music previews BEFORE production |
| 5 · podcast-clip | measured house pass (rulebook wins) | episode | real voice | five specs inside (use rulebook) | bed | 26-41 changes/min, 230-260 wpm | HEADLINE title card |
| 5 · split-debate | two people from a stream/debate | their cameras | their own | `classic` on the seam | none measured | ~7-19 changes/min | stacked halves + full-screen cut + whoosh |
| **6 · accords-story-carousel** | SA Instagram carousel | photos / short video slides | — | slide text, text logo | — | 6-8 slides, 1080x1350 | no SWIPE/CTA |
| **7 · no-money-travel** (parent) | The Side Quester, travel only | travel archive (sidequester index) | his real lines; cloned VO = placeholder | copy the reference | music-led; reference song in preview | the reference's cut times; long form 15-23/min | grade required, steady shots only |
| 7 · no-money-interaction | one real moment with a local, title on top | Meta POV travel | the people | title card on top | — | simple | his proven travel format, no VO |
| 7 · no-money-voiceover | say it, see it | travel | his VO | 1-2 words, key word big | steady bed | 35-50/min, median 1.15 s | every VO word has its shot |
| 7 · no-money-craft / -recipes / -templates / -grades / -episodes | travel rule book: conflicts, 106-template menu, timings, grades, Ep1-5 | — | — | — | — | template medians 0.5-1.1 s | read for every travel build |
| 7 · cinematic-trailer | a trailer of his trip | travel + loops | his VO in the dialogue slot | — | score-led | 54/min | Hollywood trailer structure |
| 7 · ig-refs-2026-11-17 | 45 travel reels in 8 groups | travel | mixed | per group | per group | 30-75/min | cold open on his live line, VO after the reveal |
| 7 · line-above-picture-no-plan | "What's your five year plan?" | travel | none | the line above a 5:4 band | song | 15 s | text above the picture |
| 7 · move-one-walk-montage | one walk across the world | travel | none | none | song | 5-frame shots | the figure on the same spot every shot |
| 7 · this-is-me-from-zero | "This is Tal, 0 followers…" day-one intro | travel | his VO, third person | — | — | 29.6/min | third-person self-intro list |
| 7 · aesthetic-beat-montage | "POV: …" line + hand-cover turn | travel | none | POV text | beat-led | ~58/min on the beat | hand-over-lens transition |
| 7 · country-template-reels | people of the world / welcome to <country> | travel | none | title styles | song | 16-24/min | 3:2 band, per-beat caption |
| 7 · name-line-then-places-burst | "My name is… I travel" + places burst (17 s) | travel | one live line | — | song | 39-63/min | one line, then a burst |
| 7 · one-take-reveal-pan | face reacts, camera swings to the view | one take | — | — | song | 0 cuts | the single pan reveal |
| 7 · quote-then-rich-burst | a quote answered by one word over a burst | travel | none | quote + one word | song | ~72/min, median 0.5 s | one-word payoff |
| 7 · years-in-seconds-recap | "2 years in 45 seconds" life recap | archive | — | one fact per shot | song | 37.6/min | strictly chronological, one fact per shot |
| **8 · nonprofit-story / startup-tech / longform / longform-to-shorts** | an organisation / a product / 3+ min / one long source → many shorts | any | — | — | — | guessed (P) | `longform-index.mjs` / `longform-build.mjs` |

## The confusions that cost a rejection (say which one you are making)

- **Kindness ≠ POV interview.** Kindness: a help or a test, the payoff is a face changing or the stranger saying why; no karaoke
  yellow, no myth Q&A, usually no music. POV walk-up: an identity conversation, myths tested, yellow karaoke, ~5 cuts/min.
- **POV interview ≠ Nas explainer.** POV has no script, no narration and no inserts beyond a title and a pop; Nas has a script,
  his to-camera hook with a number, title words, flags, maps and a music bed.
- **Nas ≠ voiceover + B-roll.** Nas = script over his own B-roll at 19-34/min; VO+B-roll = ONE take that never stops at ~40/min
  with receipts.
- **AI story ≠ AI explainer.** Story = a PERSON's turn carried by the real people; explainer = a THING, question → mechanism →
  proof → twist, designed graphics.
- **Travel ≠ Israel.** A grade, music and steady shots are required in travel and forbidden or absent in the Israel street
  formats; the cloned voice is a placeholder in travel.
- **TAL VOICE** speaks only in family 3 (bridges, with consent) and as a travel placeholder; never in families 1, 2, 4, 5.
