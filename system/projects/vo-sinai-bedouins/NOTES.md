# vo-sinai-bedouins: NOTES

**Reference:** `DWSUBbDD99r` (Drew Binsky, Hadzabe, 115.1 s, G2). Measured: hook = "I just spent three days with one of the
world's last hunter-gatherer tribes, and here's what happened" over an on-camera moment, then a dense VO recap with live
moments, cuts about every 5 s (median 5.2 s), 3.95 words/s, small white sentence-case captions, 2-3 lines, y ~0.72.

**What was copied:** the hook shape word for word in his situation ("I spent three days ... and here's what happened"), the
recap told in order with the live moments carrying the people, slow cutting (holds on whoever is speaking), small sentence-case
captions at 0.70 H (44 px, 4 words). **Not copied:** the dense VO (TAKE E is a bridge only), the face-filter gag.

**Numbers (dry run):** 93.9 s, 22 shots, median 3.0 s, ~14 cuts/min (reference ~12/min), VO only ~26 s of it; ten live moments.

**Voice:** TAKE E, gap 9.0. `tail` is 14.4 s on purpose: the reel ends on a live insert placed after the last VO word, and
vo_build4 sets the length to (last VO word + tail), so a normal 0.5 s tail would cut the final insert to 0.4 s (seen in the
dry run, fixed). **The same trap may affect `vo-ban-gioc-swim-to-china` (its last two inserts follow the last VO word and
its tail is 0.3).**

## Script
VO: I spent three days hitchhiking the Sinai desert with almost no money, and here's what happened.
LIVE C2044 (Tal, at the camp): "All right, so right now we just arrived to this tent camp. I don't even know how we got here.
Randomly we were hitchhiking, we met this guy who knew this guy, and we ended up getting in his car."
VO: A night there cost eighteen dollars each, so I offered the owner a deal instead.
LIVE C2047 (Tal, off camera; the owner listening): "Tomorrow I wake up, I make you a review. The best review you've ever heard.
And I make you a video."
VO: He turned it down.
LIVE C2047 (the owner): "I will not take money from you because you write me a good review. If I don't take money, I will not
take money even if you make the review or not." + "It is not about the money, it is not about the video, it is not about the review."
VO: We slept in hammocks, so we'd wake up for the sunrise. And in the morning, we woke up to this.
LIVE C1860: "You made this all for us?" "Yeah." "Only for us?" "Yeah." "Thank you so much." "You're welcome."
VO: Then we hitchhiked down the coast, and on our last morning, a Bedouin man waved us into his home for tea.
LIVE C0762: "Sure, it's no problem? We go drink tea in your home?" "Come, yeah." "Wow, thank you, my friend."
VO: I asked him why he opens his home to everyone.
LIVE C0764 + C0809 (the host): "This Bedouin hospitality?" "Yes." "Open the home for all people?" "For all, yeah. Anyone who
comes here can eat." / "You can go inside, you can go tea, you can sleep, you can go. Because it's all one family, the Bedouins here."
VO: And when we got up to leave, he wouldn't let us.
LIVE C0811 (END): "No, please. We'll get dinner for us. This is for guests. I mean, this is guest for home. We not go, we make
something. It's for you." "Shukran. Thank you."

## Facts (Egypt.md; 2018 Sony trip with his friend, Scenes 8-12, Jun 30 - Jul 2)
- "Three days": his own framing of this trip ("I have three days, and I decided that I wanna go travel", Tal -Egypt.mp4). The
  dated clips span Jun 30 - Jul 2. OK.
- "Almost no money": his framing; the interaction notes say "hitchhiking on almost no money". "No money" alone was avoided.
- Arrived at the camp by a chain of rides: C2044 (13:57). OK.
- "A night there cost eighteen dollars each": **the owner's words in C1865 (59.6 s, the next morning): "it is $18 per person"**,
  said about "the night in the camp". The VO puts it before the offer; the order of knowing is inferred. FLAG (small).
- The offer (review + video) and the refusal of money: C2047 (14:17). The owner's words, live. OK.
- Hammocks to wake up for the sunrise: C1853 (18:11) "We're sleeping actually right here in the middle of the tent ... They
  offered us to stay in their little bungalows ... we want to wake up to the sunrise." OK.
- Breakfast for them: C1860 (next morning). Who cooked it is not said in the VO (the clip does not show it clearly).
- Down the coast: Scene 11 (Jul 1, arriving in Dahab). Last morning: C0762 at 09:50 on Jul 2; they flew out that day (Scenes 13-17). OK.
- Host's lines: C0764, C0809, C0811, all his own words (Rule 0).

## Clips (`A:/COPY 12/Egypt/sony vidoes vlog/`, 3840x2160 Sony)
C0799 in 3.5 (hook: thumb out on the highway, from behind) | C1866 in 1.0 (running down a desert track, dogs) | LIVE C2044 in
0.84, 8.8 s | C1854 in 1.0 (the camp huts under the mountains) | C2047 in 4.0 (the owner at night, zoom 1.5, y 1.0) | LIVE C2047
in 14.0, 6.6 s | C2047 in 46.0 | LIVE C2047 in 60.55, 8.45 s + chained 73.5, 4.25 s (all zoom 1.5, y 1.0, which frames the owner
like interaction-egypt-camp-owner's crop) | C2043 in 1.5 (thatched shelter at night, lanterns) | C1855 in 4.0 (camp wide,
CINEMATIC) | C1861 in 4.0 (the breakfast spread) | LIVE C1860 in 0.56, 4.6 s + chained 8.84, 2.75 s | C1868 in 7.0 (flagging a
pickup) | C0810 in 19.0 (tea on the fire) | LIVE C0762 in 0.0, 3.75 s | C0810 in 36.0 (the men at the fire) | LIVE C0764 in 0.08,
8.25 s + chained C0809 in 0.0, 7.45 s | C0811 in 0.3 | LIVE C0811 in 2.38, 13.95 s (END).
Word timings: Groq, cached in `A:/CLAUDE WORK/reels/shorts/work/interaction-egypt-camp-owner/`, `.../interaction-egypt-bedouin/`,
new for C2044 in `.../vo-sinai-bedouins/`.

## Faces under VO
None of Tal. The owner is on screen under "so I offered the owner" and "He turned it down" (listening); the men at the tea under
"I asked him why" and "And when we got up".

## Caveats
- **Left out on purpose:** how they entered Egypt (the border, Scene 7), the hour-long police passport check (C2044 9.9 s on),
  the Sinai checkpoints talk (C0004), the airport trouble (Scenes 13-17), his friend's name. None of it is in the reel.
- C1860 picture is blown out (bright doorway) and the chained "Thank you so much / You're welcome" shows a wooden beam; weak
  frames under good audio. CHECK at ~42-49 s; drop the chained 2.75 s if it reads as nothing.
- C0764: the host says "Yes, this hospital"; captioned "Yes". C0811 Groq hears "This will get dinner for us"; captioned "We'll
  get dinner for us" (the corpus transcript's wording). **Wording on these live captions is unverified.**
- C2047 zoom 1.5 / y 1.0 is set from the earlier crop, not from a frame at that zoom; CHECK the owner's face is in frame.
- 2018 footage: the reel is in the past tense throughout, no "today", no year.
