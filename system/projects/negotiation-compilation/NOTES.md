# negotiation-compilation (Reel A)

Tal, 2026-11-18: *"a compilation of all the negotiations, like 1.5 minute video, can I make you a video? can I make you a
video? then yes yes yes yes, then all the places, in one video, not Taiwan but all spots"*.

Builder: `A:/CLAUDE WORK/reels/shorts/tools/build.py`. Live sound only: no music, no voiceover. Spec shape copied from
`sleep-free-hotel-rejections` (approved). Captions: `captions.json`, made by `phr.py` from each beat's `say` plus the Groq
large word times cached in `A:/CLAUDE WORK/reels/shorts/work/negotiation-compilation/`. Five captions in two beats are
hand-timed from the audio level trace (`extra` in edit.json). Not rendered yet.

**84.2 s, 28 beats.** Act 1 runs 0-23.9 s (10 asks), Act 2 runs 23.9-45.2 s (9 yeses), Act 3 runs 45.2-74.3 s
(8 payoffs), and the ending runs 74.3-84.2 s.

## Title and the country count

"I asked businesses in **16** countries: can I make you a video?" (3 lines, no flag, held for the whole reel:
`title_hold: 0`, as Tal asked for the sleep-for-free montage in LESSONS 201. For the 4.4 s version, set `title_hold: 4.4`.)

The 16 countries were counted from the beats, not taken from any claim: China, Philippines, Greece, Pakistan, Thailand,
India, Mongolia, Indonesia, Ecuador, Taiwan, Sri Lanka, Egypt, Vietnam, Laos, Oman, Jordan.
- 10 of them have the ask itself on camera (Act 1).
- Sri Lanka and Egypt add an on-camera yes (Act 2), which makes 12.
- Vietnam, Laos, Oman and Jordan appear only as payoffs. In each one, his line on camera says he got the thing by making
  videos for the business (Jordan's ask is in GX012238, which is not used because his arm covers the lens).

If Tal wants the number to count only asks that are seen on screen, the title becomes "10 countries".

## Shots (source, in-out, country, why)

**ACT 1: the asks.** Ten asks in ten countries. No country repeats, and no two of the same kind of place sit side by side
(restaurant / ATV / boat / hotel / restaurant / jeep / restaurant / boat / restaurant / go-kart).
1. China: `A:/COPY 12/china/gopro vlog/DJI_20250727151957_0013_D.MP4` 28.64-30.40. "I make you a video and you give us food for free." HOOK: his face and the manager's from frame 1, the whole ask in one breath. Out before "What do you think?".
2. Philippines: `A:/COPY 12/PHILLIPINES/phone clips/IMG_2082.MP4` 6.38-9.66. "I want to make for you a promotion video for your ATV company." His face in profile.
3. Greece: `A:/COPY 12/Greece/360 vids/temp_video_1697029542228.mp4` 3.66-6.20. "I can make a video for you and you take me boat tour." Both men in frame (Kastellorizo harbour).
4. Pakistan: `A:/COPY 12/a pakistan/gopro 1 vlog/DJI_20250803235024_0216_D.MP4` 26.15-29.00. "And we wanna make here a promotion video for your hotel." His face close, the owner behind him. x 0.15.
5. Thailand: `A:/COPY 12/Thailamd/iphone clips/IMG_4541.MP4` 33.80-36.26. "I want to make a video for the restaurant." Khao San counter. Landscape, so `layout: middle`. A short "so" at the tail is kept whole and not captioned.
6. India: `A:/CLAUDE WORK/reels/shorts/work/insv/VID_20231027_171629_00_533/aim7.mp4` 11.06-13.62. "I make you video for Jeep, and you give me for free?" Our earlier 9:16 reframe of his 360 clip.
7. Mongolia: `A:/COPY 12/a mongolia/gopro vlogf/GX012788.MP4` 26.30-28.12. "And I want to make a video for the restaurant." The owner in pink. x 0.85.
8. Indonesia: `A:/COPY 12/indonesia/phone clips/IMG_3721.MP4` 1.46-3.28. "I make for you the video promotion." His face, a boatman (the boat to Bali).
9. Ecuador: `A:/COPY 12/Ecuador/sony videos/00530.MTS` 17.56-19.30. "I will make a reel for you." His face and the owner in the cap. Sony 60i, so `deint` and `layout: middle`.
10. Taiwan: `A:/COPY 12/taiwan/iphone clips/IMG_9301.MP4` 2.46-5.50. "And in exchange, I will make you a promotional video and give you the video." A go-kart counter. His voice; his face is not in frame. This is the only Taiwan beat.

**ACT 2: the yeses.** In a new order. No country sits next to itself, and the two "Yes. Deal." beats are kept apart.
11. China: same clip as the hook, 31.30-33.18. "Oh yeah, I think so." The manager smiling.
12. Sri Lanka: `A:/COPY 12/sri lanka/gopro vlog/DJI_20250824190851_0141_D.MP4` 10.97-14.00. "Done. Perfect. Deal." / "Okay, easy." A handshake with the waiter at 13.4-13.9. `layout: middle`.
13. Philippines: `IMG_2082.MP4` 17.30-19.30. "Okay, sure." / "It works?" / "Yes." Out before "Really?".
14. Pakistan: `A:/COPY 12/a pakistan/gopro 1 vlog/DJI_20250804001341_0223_D.MP4` 9.88-12.50. The owner: "One reel, one night's stay is perfectly fine."
15. India: `aim7.mp4` 13.90-15.75. "This is deal?" / "Let's do it, bro." A handshake at 15.4.
16. Egypt: `A:/COPY 12/Egypt/sony vidoes vlog/C1560.MP4` 6.93-8.40. "Yes. Deal." (one night for one video). `layout: middle`.
17. Indonesia: `IMG_3721.MP4` 9.70-13.15. "You take me?" / "Yes, we will do it." Zoom 1.5, x 0.15, y 0.3, to crop a thumb out of the lower right.
18. Greece: `temp_video_1697029542228.mp4` 12.62-14.95. "Yes." / "Deal." / "Thank you, brother."
19. Ecuador: `00530.MTS` 25.24-27.94. "And that's it." / "Perfect. Deal."

**ACT 3: what the yeses bought.** No two of the same kind side by side (ATV / hotel / food / boat / hotel / horse / food / boat).
20. Philippines: `A:/COPY 12/PHILLIPINES/phone clips/IMG_2074.MP4` 0.30-4.66. "I'm on this ATV right now for free by making a promotional video." He is grinning in a helmet. This pays off beats 2 and 13.
21. Vietnam: `A:/COPY 12/Vietnam/iphone clips/IMG_7065.MP4` 0.00-4.30. "I'm staying here for free by shooting a promotional video for a hotel." The pool, with mountains behind.
22. Laos: `A:/COPY 12/Laos/IPHONE CLIPS/IMG_6363.MP4` 4.25-7.62. "We got all this food for free by making them a promotional video." The table, then him with a friend. The camera swings, and it ends on the food.
23. Oman: `A:/COPY 12/oman/gopro vlog/DJI_20250815145534_0374_D.MP4` 0.00-3.60. "All right, so I got the boat ride for free by making some videos." On the pier with the boats. x 0.6. The cut comes before "I'm gonna give him my salad".
24. India: `A:/COPY 12/India/phone clips/IMG_0679.MP4` 1.56-5.60. "I'm staying at one of the nicest hotels in India for free. I'm making them a video." Palms, backpack.
25. Jordan: `A:/COPY 12/Jordan q/goprp VLOG/GX012240.MP4` 0.28-2.60. "Alright, so I'm on the horse right now." Helmet on, at the stable from the GX012238 deal.
26. Sri Lanka: `A:/COPY 12/sri lanka/iCloud Photos/IMG_6949.MP4` 0.25-4.75. "Yo, right now we just got all this food for free just by making some videos for this place. Check it out." It ends on the plates.
27. Indonesia: `A:/COPY 12/indonesia/phone clips/IMG_3724.MP4` 10.80-13.40. "Check this out. Look at this boat right here." The fast boat.

**ENDING**
28. Mongolia: `A:/COPY 12/a mongolia/gopro vlogf/GX012492.MP4` 17.02-26.95. "This tour I'm doing for free by creating content. That's how you do it. You don't need money to travel the world. You just need a passion." Selfie on the horse tour in the steppe, light-blue jacket. This is his warmest line in the batch, and it is also the reel's thesis. x 0.55.

## How each beat was checked

- **In/out points:** Groq word times, then a 20/40 ms level trace around every cut (scratchpad `en.py`, `tr.py`). Cuts
  were moved into measured dips: CN 28.64, PH 6.38, GR 3.66 / 6.20, PH 19.30, PK 9.88, EG 6.93, GR 14.95, EC 25.24 / 27.94,
  IN 1.56 / 5.60, LA 7.62, MN 17.02, TW 5.50.
- **Picture:** I looked at 3 to 6 real frames per beat (single ffmpeg grabs). Rejected: Oman 0327 (a lap fills the frame),
  Egypt C2047 (dark, faces tiny), Jordan GX012238 (his arm across the top of the lens), Taiwan IMG_9058 yes (a masked face
  filling the lens), Cuba C0488 (says "mountains of Cuba" over a town street), Egypt C0387 room (a friend asleep on the bed).
- **Not used, on purpose:**
  - Mauritania C0387/C0395: he is still before the Mauritania border there, so it is Western Sahara (disputed, political).
  - The Oman/Kas ferry ask: the country is ambiguous.
  - Every clip that states money (Mongolia 100,000 MNT, the Oman villa "30 rial", Pakistan "25,000").
- `val.py` passed. Every caption maps into a beat, every caption line fits 960 px, there is no beat under 1.2 s, no basename
  clashes in the work dir, and every source exists. Title line 3 measures 986 px at 80 px, so `title_png` shrinks the
  title to fit.

## Caveats

- **Greece:** Kastellorizo is a Greek island, but LESSONS 222 files that day trip under TURKEY on Frame.io (it is a day
  trip from Kas). It counts as one country either way, because no other Greece or Turkey clip is in the reel.
- **Sri Lanka yes (beat 12):** the man on the chest cam has short straight hair. He is probably Tal's travel friend, not
  Tal. The Groq words there were out of order, so those captions are hand-timed: "Done. Perfect. Deal." is timing
  measured, wording unverified.
- **Ecuador (beats 9, 19):** the room is noisy (floor -21 dB), so the level trace cannot separate the words. The yes
  captions come from Groq alone. Wording unverified.
- **Indonesia ask (beat 8):** Groq heard "I make for you to video promotion", and the caption reads "the video promotion".
  Wording unverified. A second voice ("I'm lucky...") follows right after the out-point.
- **Indonesia yes (beat 17):** 720p zoomed 1.5x, so it will be soft. A sliver of the thumb may survive at the lower right.
  Check the still.
- **India jeep (beats 6, 15):** the source is a 540x960 reframe, so it will be soft at 1080.
- **Thailand (beat 5) and Taiwan (beat 10):** loud rooms. The out-points are in the best dips the trace shows.
- **Taiwan:** used once (beat 10), as asked.
- **"For free":** every "for free" is his own voice on camera. Nothing on screen claims $0 or a budget (PRIVATE-RULES).
- **Kids:** none in close-up in any used beat. **Israel or politics:** none. **AI shots:** none.
- **Pakistan yes (beat 14):** the owner's voice is 10-13 dB over the room. The builder's per-beat level rider should lift
  it, so listen to it.
- **Before sending**, look at stills of beats 3, 6, 12, 17 and 22 (a reframe, two soft sources and a swinging camera),
  and read `cues.json` as English.
