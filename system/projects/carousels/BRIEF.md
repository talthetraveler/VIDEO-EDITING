# Social Accords story carousels — research brief

Account: The Social Accords (Instagram), tagline HUMANITY OVER HATE. Warm, human,
hopeful stories of people who changed, crossed a divide, or helped "the other side".
Never political point-scoring, never a gotcha, never preachy.

Each carousel = 4 or 5 PHOTO slides + 1 closing TEXT slide (5-6 slides total).
It must TELL THE STORY in order and be informative: hook -> where they came from ->
the turn -> what they do now -> closer. Specific facts (names, places, years, numbers)
beat vague lines. The hook slide must make someone stop scrolling.

## THE MODEL: Tal's own published Frank Meeink carousel (instagram.com/p/DeeX_p9jYwY) — copy it
8 slides: 1 cover "A STORY OF TRANSFORMATION / HOW A NEO-NAZI / [BECAME AN OBSERVANT JEW]" ->
2 "THE BEGINNING" -> 3 "THE FIRST CRACKS" -> 4 "AN UNEXPECTED CONNECTION" -> 5 "FROM HATRED TO
ACCOUNTABILITY" -> 6 "AN UNEXPECTED DISCOVERY" -> 7 "FAITH AND RECOVERY" (today) -> 8 closer
"HATRED IS LEARNED. / [IT CAN BE UNLEARNED.]".
- Aim for 6-8 slides (5-7 photo slides + the text closer). More chapters when the story has them.
- head = TWO short lines: first line white, second line yellow -> write it as "Line one\n[Line two]"
  (e.g. "Prison challenged\n[everything he believed]"). Each line max ~20 characters.
- body = SHORT: 20-30 words, 2-3 lines max (Tal 2026-11-23: "there shouldn't be so many words on the bottom"). Real specifics (names, places, years, numbers), honest
  ("His work cannot erase the past — but..."). The cover has a body paragraph too.
- credit = an honest photo note + source, e.g. "Archival photo · Aish.com",
  "Later photograph — not taken in prison · Ynet". Never imply a photo shows a moment it doesn't.
- Optional on the cover: "inset": "photos/now.jpg" = a round then/now photo of the same person.
- closer: head 2-4 short lines (last ones in [ ]), body may be 2 short paragraphs split by "\n\n".
Each photo should show THAT slide's beat when a real photo of it exists.

EVERY HEADLINE IS A COMPLETE SENTENCE (Tal 2026-11-23: "it has to be complete sentences. That's a rule."):
"He was a gang member sentenced to 24 years in prison.
[Now he is a Hasidic Jew]" - never fragments like "Gang member. 24 years in prison.".
No slide counter (no "1/8") - removed at Tal's request.

COVER TITLE = the most eye-catching line in the post (Tal 2026-11-23: "title should be more
eye-catching"). Short punchy fragments, the shock first: "Born in Lebanon.
[Forced out. Now the UAE's rabbi.]",
"This Bahraini woman
[fights all forms of hate]". Never a soft label like "A refugee's son".
Avoid the word ISRAEL in the cover headline (Tal 2026-11-23: "rather not") - lead with the person and the twist; Israel can appear inside the story.
Every headline must make literal sense on its own ("From a market to Yad Vashem" didn't - "She visited Yad Vashem" does).
Text amount: a bit less than the Frank post, about @meaningfulminute's amount: 20-30 words.

Storytelling tricks Tal pointed at (@meaningfulminute, @jewishbusinessreport, 2026-11-23):
- Cover hook = achievement + twist ("He saved 2,000 people at Nova.\n[Then Hamas took him]") or a
  huge promise ("The Jewish immigrant who\n[built the entire beauty industry]").
- Slide 2 = the humble/plain beginning with one vivid concrete detail ("twelve jars of her
  mother's face cream").
- In body text: the person's name once as *Name* (renders bold italic) and the 1-2 key
  numbers/phrases in [brackets] (render yellow).

## Fit check FIRST
The account posts people who crossed a divide, left hate/extremism, helped "the other side",
or use their platform to bring people together.

UPDATED by Tal 2026-11-23 for the names he hands over: *"write about what they kind of spoke
about their Judaism or anything related to Jewish ... that's how we're going to tie it in"*
(e.g. Dr. Phil: what he has said about Christians and Jews / his connection to the Jewish people).
So for a NAMED person the story is: who they are -> what they have said or done about Jews,
Judaism, antisemitism, Christians-and-Jews, Jewish friends/heritage -> why it matters -> today.
Rules: every quote/claim sourced (prefer their own words in interviews/speeches/posts, quoted
accurately and briefly); keep it warm and human, about people, NOT partisan attacks on
anyone; no war imagery. Skip only if unidentifiable/ambiguous, or if there is genuinely
nothing sourced connecting them to Jews/Judaism - then report in 3-4 lines.
Never invent a connection or a quote.

## Photos — the rule Tal cares about most
- BEST pictures, that SHOW the slide's people or moment (Tal 2026-11-23 on the Coptic set: "two pictures of churches ... doesn't make sense ... make sure it's the best pictures"). A generic building/landscape stand-in is a last resort; search news photo pages (AP/Reuters/AFP via articles) before settling for one.
- REAL photos of the ACTUAL person (or the actual event), found online. NEVER AI-generated,
  never AI-upscaled/"enhanced", never a stock photo or a lookalike.
- Confirm identity: the page the photo comes from must say it is that person. If unsure, drop it.
- Every slide a DIFFERENT photo. Largest resolution you can get (aim >= 1000 px on the short
  side; never below 700). No collages, no burned-in text/watermarks, no screenshots of video
  players with UI. A clean frame grab of the person from a published interview is OK.
- Prefer Wikimedia Commons / official org pages / the person's own site / reputable news.
- Download with curl using the honest header `-A "SocialAccordsCarousel/1.0 (research)"`.
  Do NOT fake a browser user-agent or try to get around a block — if a site refuses, use another.
  Wikimedia rate-limits fast. upload.wikimedia.org returns 429 for hours; fetch from
  `https://thumb.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<File_name>/1920px-<File_name>` (md5 of the
  underscored name; standard widths 1920/1280/960 only - others give 400). That host worked all day on 2026-11-23.
  `system/projects/carousels/_fetch_pending.py <slug>...` does it for every missing photo listed in SOURCES.md.
- After downloading, run `file` on it (must be an image, not HTML) and LOOK at it with the Read tool.
- Credit line per slide: `Photo: <outlet or photographer>` (+ licence if Commons, e.g. `CC BY-SA 4.0`).

## Facts
Every claim must come from a source you actually read. Put each source URL in SOURCES.md.
If sources disagree, use the cautious version. Do not invent quotes.

## Output (in your folder system/projects/carousels/<slug>/)
1. `photos/` — the downloaded images (descriptive filenames).
2. `spec.json` — exactly this shape (the renderer is system/scripts/make-accords-carousel.py; do NOT run it):
```json
{"out": "slides", "slides": [
  {"photo": "photos/x.jpg", "pos": "50% 25%", "kicker": "Two to four words",
   "head": "Short headline with [yellow words] in brackets.",
   "body": "One or two sentences of real detail.", "credit": "Photo: Outlet"},
  {"final": true, "head": "Two\nshort\n[lines.]", "size": 170,
   "body": "One closing sentence."}
]}
```
   - `pos` = CSS object-position so the FACE sits in the upper-middle of a 1080x890 crop at the top.
   - head: max ~10 words (it is ALL CAPS, 63px, ~22 characters per line, max 3 lines). Bracket the 2-4 words that matter.
   - body: max ~40 words (cover slide: max ~20 or omit).
   - Several agents run at once: Wikimedia will 429 you - pause 5+ s between Commons files and
     fall back to official/news pages rather than retrying in a loop.
   - final head: 2-4 very short lines, punchy (renders huge, ~170px Anton, ~10 characters per line at 170px).
3. `SOURCES.md` — every fact with its URL, and every photo with its page URL + credit/licence.
4. Reply with: the slide texts, which photos you used and why you trust they show the person,
   anything you could NOT verify, and any risk (e.g. a sensitive photo).

- A wide GROUP photo (2-3 people) that a portrait crop would cut down to one face: add "fit": "group" to the slide (optional "top": "14%") - the whole frame shows across the top over a blurred copy of itself.
