# vo-five-meals-one-video: NOTES (G1 builder, 2026-11-17)

**Voice:** TAKE E (stability 0.22, similarity 0.8, style 0.6, speaker boost, speed 1.12), gap_max/gap_in 9.0. VO words: 101. Shots: 22. Inserts: 5.

**Status:** queued in _queue/EXTRA.txt (one line), not yet rendered or looked at.

**Reference:** DE08-9SRIOd (Eli Snyder, top 5 countries for food 2024, 82.3 s, 4.0 w/s, ~44 cuts/min, numbered countdown, country name as the gold key word).
**Copied:** the countdown frame ("these are five meals ...", "Number five, India" ... "And number one, China"), the country as a big yellow pop (#5 INDIA ...), a closing question to the viewer. Not copied: "top / best" ranking (he never ranked them): the order is ours, rising to the biggest table, and the script says "five meals", not "best five".
**Rule 0:** four of five items are his own sync line from the day (India, Sri Lanka, Taiwan, China); Thailand comes from the approved vo-thailand-recap script.

## Facts
- "nearly fifty countries, almost never paying for food": approved scripts (vo-nobody-told-you-door-open, vo-world-average-cost)
- India: India/phone clips/IMG_1441 "I just secured free food for the next three days ... six meals all for free ... They said no at the beginning ... What do you have to lose?"
- Sri Lanka: DJI_20250823111912_0862_D "pulled up to this restaurant, closed the deal ... all this food for free ... And we're getting paid"; "the day we landed with no money" = 0834 (03:53 the same day, "no money ... hitchhiking out of the airport")
- Thailand: approved vo-thailand-recap "in Bangkok, Toy decided to trust me, and the plates just kept coming" (no Thailand transcript file exists to re-check)
- Taiwan: IMG_9141 "literally the best sushi I've ever had in my life, and I'm eating it for free"; "famous": Taiwan.md "the Japanese sushi place, the famous one"
- China: DJI_20250727152921_0019_D "almost seven dishes for free"; Beijing per China.md scene 10

## Caveats
- Taiwan insert timing: Groq word times in IMG_9141 are off (it put "is" at 4.98-13.44); speech onset measured at 13.0 s from audio energy, caption timing approximate.
- India and Sri Lanka: no food B-roll found on disk; those items ride on his selfie sync lines (his own voice, no silent lips).
- IMG_1440 ("until I asked them") is Tal under trees, smiling: check lips on the render.
- Order 5->1 is editorial (smallest to biggest spread), not his ranking.

- coordinator: removed too-short shots [('named Toy', 0.46), ('kept coming', 0.59), ('So which one', 0.44)] (final voice timing differed from the dry run); previous shot spans those words.
- coordinator (Tal 2026-11-17: 'the voice not to sound like AI, so maybe be fast'): speed 1.12 -> 1.16, gap_max/gap_in 9.0 -> 0.6.
