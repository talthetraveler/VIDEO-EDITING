# Social Accords story carousel (Instagram, 1080x1350)

Renderer: `python system/scripts/make-accords-carousel.py <spec.json>` (one Chrome launch, ~25 s).
Contact sheet for review: `python system/scripts/carousel-sheet.py <slides_dir>`.
Agent research brief: `system/projects/carousels/BRIEF.md`. Built carousels: `system/projects/carousels/<slug>/`.

## THE MODEL - Tal's own published Frank Meeink carousel (2026-11-23, supersedes everything below)
Tal: "you need to do it from what I told you" (instagram.com/p/DeeX_p9jYwY). Frames:
`assets/references/social-accords-frank-meeink/slide1-8.png`. The renderer now draws exactly this:
full-bleed real photo + dark bottom fade, white TEXT logo THE/SOCIAL/ACCORDS (not the gold PNG),
"1/8" pill top-right, optional round then/now inset on the cover, yellow bar + kicker (chapter name),
two-line headline (white line, yellow line), a 45-60 word story paragraph, honest photo note
("LATER PHOTOGRAPH - NOT TAKEN IN PRISON"). Closer: grain, logo + yellow underline, "08 / 08",
huge condensed headline, 1-2 paragraphs, HUMANITY OVER HATE. 6-8 slides. No SWIPE text, no CTA.
Storytelling refs he added the same day (@meaningfulminute Nova + Helena Rubinstein, JBR Chutzpah
Coffee + Israeli inventions): `assets/references/storytelling-carousels-2026-11-23/` - hook =
achievement + twist, slide 2 = humble start with one vivid detail, *Name* bold italic and
[key number] yellow inside the paragraph.

## VIDEO CAROUSEL - slides that move (Tal 2026-12-04: "here they did it")
Ref: @buildersofmideast "This is what Palestinians think about Al Jazeera" (instagram.com/p/DgF3XR-DXdu,
6 slides, 4.7K likes). Frames: `assets/references/video-carousel-builders-mideast/frame1-6.png`.
Seen in Chrome, slide by slide (stills only, not downloaded):
- Most slides are MP4s, not photos. Dark charcoal background, brand logo top-right, "SWIPE ->" bottom-right.
- Layout per video slide: small mint kicker with place + date ("Gaza, March 2025:"), the real clip in a
  rounded frame with a thin mint border, then the quote/headline big in white with the key words in mint,
  "(translated from Arabic)" in small grey under it.
- The slide ANIMATES: the clip frame changes shape mid-slide (wide on top -> tall on the left with the
  quote moved to the right), and headline words build in one line at a time.
- Clips keep their own burned subtitles (MEMRI) and are credited in the kicker ("Live on Al Jazeera Arabic, Nov 2023").
- Mixed in: a tweet screenshot slide and a numbers slide (follower counts in boxed labels). Cover = video
  background + logo + 4-line headline with one coloured line.
Second ref (reel, not carousel): @yehudisoflo x @galikashtan - split-screen two clips in a centre band on
black, big white sentence-case captions above/below, one yellow key word. Same "clip in a band + big words" idea.
For us: same build in OUR look (Anton headline white/yellow, SA logo), 1080x1350, each video slide
5-15 s, real footage only, credited like a photo.
BUILT 2026-12-04 in make-accords-carousel.py: a slide with `"video": "src/x.mp4", "crop": "w:h:x:y",
"from": s, "to": s, "caps": [[a, b, "text with [yellow]"], ...]` ships as NN.mp4 (clip in a rounded
yellow-bordered box under the logo, our subtitles under the box, story panel at the bottom, -14 LUFS,
yuv420p tv). First one: carousels/myron-gaines-ucla (5 video slides + text closer).

## (older) Look (Tal's first drafts, 2026-11-22/23)
- Real brand logo top-left (`assets/brand/social-accords-logo.png`), dark top shade behind it.
- Real photo top ~2/3 fading into a dark panel; yellow bar + yellow ALL-CAPS kicker; ALL-CAPS
  headline with [bracketed] words in yellow; one or two sentences of body; credit bottom-left
  ("Photo: outlet / licence"); SWIPE -> bottom-right.
- Closer: text only, dark grain, huge Anton headline (white + yellow last line), one line of body,
  follow CTA, HUMANITY OVER HATE.

## Storytelling (measured from @jewishbusinessreport, 2 carousels, 2026-11-23)
Reference frames: `assets/references/jewishbusinessreport-carousel/slide1-5.png`.
- 5 slides: cover -> 3 story beats -> closer/CTA.
- Cover = the hook headline + "Swipe to read more ->"; no paragraph needed.
- Beats = a short chapter title ("A passion for simple food", "A pita changed everything",
  "Over 40 restaurants worldwide") + ONE dense paragraph (~40-50 words) of hard specifics:
  years, places, names, numbers.
- Each beat's photo shows THAT beat (the pita on the pita slide, the restaurant crowd on the growth slide).
- Slide number badge top-right on slides 2+.
- Last slide: mission line + follow ask ("Jewish stories deserve to be told. Follow us...").
What we took: cover read-more line, number badges, the follow CTA, denser fact paragraphs.
What we kept ours: colours, type, the kicker/headline/body layout (Tal: "keep the same writing and things on my posts").

## Rules (LESSONS 244)
Real photos of the real person only, each slide a different photo (near-identical frames from
one event count as the same), credited; never AI. Every fact has a URL in the carousel's SOURCES.md.
A photo whose caption does not name the person is dropped, not guessed.
