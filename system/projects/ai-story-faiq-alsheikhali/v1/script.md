# Faiq al-Sheikh Ali: "The finest community in Iraq: it's the Jews" — V1 script (NOT RENDERED)

Format: DeployTLV "THE STORY" in Social Accords gold (`formats/ai-story-reel.md` 0c). His real Arabic voice carries
it, captioned in English. The narrator (George, ElevenLabs `JBFqnCBsd6RMkjVDRZzb`, speed 1.12) only joins the bites
and gives the history. No dub (Tal's reference reel Df7CCaRtH76 used an English dub; we keep his voice).

**Source:** "المقابلة الكاملة للسياسي العراقي فائق الشيخ علي مع العربية" ("The full interview of Iraqi politician Faiq
al-Sheikh Ali with Al Arabiya"), Al Arabiya, YouTube **lAGJ4cutYew**, uploaded 10 Apr 2026, 36:10. Third-party, NOT
cleared, credited on every bite ("AL ARABIYA"). Downloaded to `A:/CLAUDE WORK/faiq/src.mp4` (1080p VP9 + Opus).
The channel logo (bottom right, x>1680) and the red set panel are cropped out of every bite; no lower-third appears
in the ranges used. The wide studio shot (1709.8-1712.76) is never shown.

**How the passage was found:** Al Arabiya's automatic Arabic captions (`src.ar-orig.vtt`) were searched for every
mention of Jews/Israel; the only passage about Iraq's Jews is 28:15-29:34. That span (1670-1785 s) was then
transcribed with **Groq whisper-large-v3, language "ar"** (detected language returned: **Arabic**), word timings
on. Every cut bite was transcribed again on its own to prove it starts and ends on the intended words (no host
voice, no dropped word). The earlier brief's "strongest 29:17-29:37" overlaps b4 below.

**What is deliberately left out of the same answer:** his Iran argument before it, his "half of Baghdad were Jews"
(historically about a third to 40%; the narrator gives the sourced figure instead), "and none other" after the
cold-open line (a comparison with other communities), the host's Gaza/Lebanon challenge, his reply about Gaza,
Lebanon and "the Zionist", and "in our Arab countries" before b4 (a claim about other countries).

## Bites and narration

| seg | who | source time | Arabic (whisper-large-v3, checked on the cut) | English on screen |
|---|---|---|---|---|
| b0 | FAIQ (cold open) | 28:42.25-28:49.40 | أرقى وأجمل وأعظم وأفضل وأرق طائفة بالعراق هي اليهود | The most refined, the most beautiful, the greatest, the finest, the gentlest community in Iraq: it's the Jews. |
| n1 | narrator | | | That's Faiq al-Sheikh Ali, a former member of Iraq's parliament. |
| b1 | FAIQ | 28:26.66-28:27.56 + 28:32.27-28:33.40 | شو بيهم اليهود؟ ... آني عراقي | What's wrong with the Jews? ... I'm Iraqi. |
| n2 | narrator | | | Iraq's Jewish community goes back about 2,600 years, to the Babylonian exile. In the early 1900s, about a third of Baghdad was Jewish. |
| n3 | narrator | | | Iraq's first finance minister was Jewish. So were members of its parliament. |
| b3 | FAIQ | 28:50.66-28:54.96 | لم يعتدوا على أحد. تفضل، هاي سجلات المحاكم ومراكز الشرطة | They never attacked anyone. See for yourself: the court records, and the police stations. |
| n4 | narrator | | | In June 1941, a mob turned on Baghdad's Jews. About 180 were killed. Some were saved by their Muslim neighbours. |
| n5 | narrator | | | By 1952, nearly the whole community, about 120,000 people, had left. They had to give up their citizenship, and their property was frozen. |
| b4 | FAIQ | 29:26.88-29:34.06 | شلناهم، سفرناهم، وديناهم لإسرائيل. اقتلعناهم من جذورهم، وسرقنا أموالهم المنقولة وغير المنقولة | We removed them, deported them, sent them off to Israel. We uprooted them from their roots, and we stole their property, movable and immovable. |
| n6 | narrator | | | By 2021, after twenty-six centuries, only a handful of Jews were left in Iraq. |
| n7 | narrator | | | And now, a former Iraqi lawmaker on Arab television, calling them the finest community in Iraq. |
| end | card | | | ~~FORGOTTEN~~ REMEMBERED. |

Built with `engine.py` (index.html + timeline.json, NOT rendered): **70.84 s** (voice ends 67.64 s + 3.2 s end card), 35 shots (30 a minute, shortest 0.92 s), 47 captions.

### Translation notes — machine-assisted, NOT certified

The Arabic is Iraqi dialect. The English is my plain rendering, checked word by word against the transcript; it
has not been checked by a native speaker or a certified translator.
- b0 أرقى / أجمل / أعظم / أفضل / أرق: most refined (or most civilised) / most beautiful / greatest / best / gentlest
  (or most tender). طائفة = community (also "sect"). هي اليهود has no verb tense in Arabic: "it's the Jews".
- b1 شو بيهم (heard by the model as one word, شفيهم): Iraqi "what's with them / what's wrong with them". آني = "I".
  Between the two lines he says "this point here is the crux" twice; that repetition is cut.
- b3 لم يعتدوا على أحد: "they did not attack / assault anyone". تفضل is "go ahead / here you are", used here
  as he points to the evidence; "See for yourself" is an idiomatic rendering, not a word-for-word one.
- b4 شلناهم (Iraqi شال, "took away / removed"), سفرناهم ("we made them leave / sent them abroad", rendered
  "deported them"), وديناهم لإسرائيل ("we sent them to Israel"), اقتلعناهم من جذورهم ("we uprooted them from their
  roots"), سرقنا أموالهم المنقولة وغير المنقولة ("we stole their movable and immovable assets", the legal phrase
  for property of every kind). "We" is his own word: an Iraqi speaking of his country.

## Fact ledger (narrator)

- Faiq al-Sheikh Ali, former member of Iraq's Council of Representatives: Wikipedia EN "Faiq Al Sheikh Ali" (member
  from 2014; born 1963 in Najaf; lawyer) and AR "فائق الشيخ علي" (two consecutive terms).
- Community about 2,600 years old, since the Babylonian exile: Wikipedia "History of the Jews in Iraq" (origins in
  the early sixth century BCE, exile of Judeans to Babylon, c. 597/586 BCE).
- About a third of Baghdad Jewish in the early 1900s: Wikipedia "History of the Jews in Iraq" ("up to 40% in
  Baghdad" at the beginning of the 20th century). "About a third" is the conservative reading of that range.
- First finance minister Jewish; Jewish members of parliament: Wikipedia "History of the Jews in Iraq" ("Iraq's
  first minister of finance, Sassoon Eskell, was a Jew and there were other Jewish MPs ... including Reuben Somekh").
- June 1941 (Farhud), about 180 killed: Wikipedia "Farhud" (1-2 June 1941; "about 180 Jewish Iraqis were killed";
  other estimates higher) and "Operation Ezra and Nehemiah" ("at least 180 Jews were killed").
- Some saved by Muslim neighbours: Wikipedia "Farhud", survivor testimony ("It was because of one Muslim neighbor,
  in fact, that we survived the Farhoud"; a local man "protected roughly 100 Jews in his neighborhood"). This is
  testimony, not a count: the narration says "some".
- About 120,000 left by 1952: Wikipedia "Operation Ezra and Nehemiah" (airlifted 120,000-130,000, 1951-1952; ended
  early 1952). The emigration law dates from March 1950.
- Had to give up citizenship; property frozen: Wikipedia "History of the Jews in Iraq" (March 1950 law allowed
  emigration "on condition of relinquishing their Iraqi citizenship"; March 1951 law to "permanently freeze all
  assets of denaturalized Jews").
- Three Jews left in 2021: Wikipedia "History of the Jews in Iraq" ("In 2021 only three Jews remained in Iraq"). WEAK: the sibling carousel's SOURCES.md notes Wikipedia's citation here is a blog, and the Nov 2026 museum coverage says 4-6 Jews in Baghdad. CHANGED 2026-11-23 before the first render: the reel now says "only a handful".
- "Twenty-six centuries": same as the 2,600-year line.
- "Calling them the finest community in Iraq": his own words, b0.

## Pictures

- V shots: his close-up only (crop in story.py), lip-synced, Al Arabiya logo and red panel cropped out, all `tall50`.
  n1 and n7 use silent close-ups of him (1696.0-1700.4 and 1716.2-1720.0) under the narrator.
- Photos, all public domain, credit on screen from PC in story.py:
  - dangoor.jpg: Commons "Family of Iraqi Chief Rabbi Hakham Ezra Dangoor in Baghdad, 1910.jpg" (copied from carousels/baghdad-jewish-museum; only 696x600, soft at full frame)
  - greatsyn.jpg: Commons "Great Synagogue of Baghdad.jpg", Eldorado Photo postcard. The card itself says "Interior of a Jewish Synagogue": which synagogue is unverified, so the credit says "SYNAGOGUE, BAGHDAD".
  - school59.jpg: Commons "Children in an Iraqi Jewish school in Baghdad 1959.jpg", Maurice Shohet.
  - farhudboat.jpg: Commons "Iraqi Jews reach British Mandatory Palestine after the Farhud pogrom in Baghdad of 1941.jpg", Moshe Baruch (960 px thumbnail).
  - imm1951.jpg: Commons "Immigrants 1951.jpg" (GPO, "Jewish Immigrants from Iraq leaving Lod Airport, 1951").
  - lod.jpg: Commons "IMMIGRANTS FROM IRAQ ARRIVING VIA NIICOSIA IN CYPRUS AT LOD AIRPORT.jpg", Hans Pinn, GPO, 11 Sep 1950.
  - tigris.jpg / sunset.jpg: Library of Congress, Matson Collection, matpc 16011 and 16009 (Baghdad 1932), 1024 px "v" files from tile.loc.gov, film border cropped.
- Agnes illustrations (paper collage; hands, objects, places; no faces): ledger, door, passport (re-made: the first take had small portrait faces in its stamps), keys, suitcases, exile, tik, chamber, nightstreet, emptysyn.
- NOT obtained: Wikimedia's image server returned HTTP 429 for this machine all session (a sibling carousel session hit the same). Wanted and worth swapping in later: Bendemann "Jews Mourning in Exile" (PD) for n2's exile shot, "Baghdad 1923 Bell Cornwallis Eskell Bourdillon.jpg" (PD) for n3, "Memorial plaque to Farhud Saints.jpg" (CC BY-SA 4.0) for n4. The Farhud project's photos were NOT reused: none has a recorded source or licence.
