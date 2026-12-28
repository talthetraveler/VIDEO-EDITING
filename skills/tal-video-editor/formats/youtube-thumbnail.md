# YouTube thumbnails for Tal's long films

References he sent 2026-12-28 (`assets/references/youtube-thumbnails-2026-12-28/`, local only): the search page for "I snuck into" (Nico Grigg, Airrack, Cortez Seay, LMCine: "prolly will be like this", "great") and Drew Binsky's video page (18 thumbnails looked at). Looked at, not measured.

## What they share
- **One big face, his, looking into the lens**, eyebrows up, a little worried. About a third to half of the height of the frame, on the left or in the middle, almost never on the right.
- **One clear thing behind him** that says the place in half a second: a hunter, a police car, a village, a man in uniform. A flag when the country matters.
- **No text on Drew Binsky's.** The title does that job. The "I snuck into" ones add at most a red arrow or one or two words.
- **Bright, warm skin, strong colours, sharp everywhere.** Even night scenes are lit so they read small.
- **Titles in the first person or a plain place:** "I Lived With...", "I Drove 100 Miles Along...", "Entering...", "Inside...".

## How we make ours
1. Real frames first. Look for him in selfie view with the thing itself behind him in the same shot. That beats any cut-out.
2. If there is no such frame, cut him out and put him over his OWN shot of the same place and night, and tell him it is a composite.
3. Never fake the story: no people, police, fire or places that were not there, no changed expression, no pose he did not do. He can take the pose himself (finger on lips, look over the shoulder) in the same clothes.
4. "I snuck into" only when he really did. Otherwise "I Went Inside".
5. 1280x720, under 2 MB, then look at it at 168 px wide before sending.
6. Send three that change ONE big thing (what is behind him) for Test & Compare, and recommend one.

Built for the protest film: `longform/thumb/mk.py` on the A drive (cut-out with the u2net person model + GrabCut, skin and colour lift, soft dark edge behind him).

## Second round, same day: "Generate best thumbnail like reference"

The first three used one calm talking face. What made the second round work:
- **Search for the face first, the place second.** Scan every selfie clip four times a second for a big, straight, sharp face, make one sheet, then pull EVERY frame of the best second at full size and pick the sharpest. The best look lasts about ten frames.
- **Natural light on the face stays, the colour cast goes down** (a red lamp turned the skin purple when saturation went up). Raise brightness, keep saturation of the person low, raise it on the background only.
- **Two edges:** a soft, picture-following edge where hair meets a bright background, a hard clean edge on neck, jaw and shoulders. The soft one everywhere leaves dotted noise on dark backgrounds.
- **A number on the picture must be in the sources file.** One number was from memory and had no source, so it was replaced by one a newspaper reported.
- **An arrow must not point at one stranger's face.** With a crowd of officers there is no safe spot: no arrow.
- **SEO words come from YouTube's own search suggestions,** not from guessing: `suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=...`. Use them in the title, the first two lines of the description and the chapter names.
