# crazy-moments-vlog (Reel B)

Tal, 2026-11-18: *"or just crazy things I did, like cool vlogs, I'm right now here, I'm doing this, any vlogs or funny
moments with locals"*.

Builder: `A:/CLAUDE WORK/reels/shorts/tools/build.py`. Live sound only, no music and no voiceover. The spec shape is copied
from `sleep-free-hotel-rejections`. Captions are in `captions.json`, made by `phr.py` from each beat's `say` and the Groq
large word times cached in `A:/CLAUDE WORK/reels/shorts/work/crazy-moments-vlog/`. Not rendered yet.

**79.2 s, 10 beats, 10 countries, one moment per country.** The title sits on top for the whole reel (`title_hold: 0`):
"My craziest moments with locals around the world". There is no number in it, so no count has to be defended. Every beat
except the elephants, the airag and the Borat welcome opens on his own present-tense vlog line ("I'm in the middle of
Ecuador right now...", "Got picked up by some Bedouins right now", "We're singing right now...").

Beats alternate kinds: ride, police, wildlife, home welcome, singing, food, ride, singing, ride, view. The two singing
beats (4 and 7) are never adjacent, and neither are the three rides (0, 6, 8). The two night clips (4 and 6) are kept apart.

## Shots (source, in-out, country, why)

0. Ecuador: `A:/COPY 12/Ecuador/iphone clips/IMG_5934.MP4` 0.00-4.95. "I'm in the middle of Ecuador right now and I'm just holding on to the back of these people. Vamos!" HOOK: his face on frame 1, holding on to a motorbike with his skateboard. Beat 0 of interaction-ecuador-gringo-loco, cut after "Vamos!".
1. China: `A:/COPY 12/china/gopro vlog/DJI_20250727220111_0064_D.MP4` 5.98-14.10. "This number one police officer in China. What do you want to say to my friends in the USA?" / "Hello, hello, hello, bro." A train-station officer, both of them grinning. `layout: middle`. The cut lands in a dip, before the "I love you" exchange.
2. India: `A:/COPY 12/India/sony clips/C0454.MP4` 5.20-16.20. "Oh my god! It's okay. It's okay. Relax, relax. Oh no. Oh no." A herd of wild elephants passes the safari jeep. Unchanged from interaction-india-elephants-wild beat 3, including its x track.
3. Egypt: `A:/COPY 12/Egypt/iCloud Photos/IMG_0492.MP4` 3.10-11.60. "Hello, my name is Borat. This is my home. Enter, please. Welcome, welcome." The Bedouin host's welcome, then Tal walks in through the hole in the wall. Unchanged from interaction-egypt-borat-welcome beat 0.
4. Pakistan: `A:/COPY 12/a pakistan/gopro 1 vlog/DJI_20250806225927_0537_D.MP4` 32.85-42.40. "We're singing right now some American music with this Pakistani man. Now we're gonna sing Adele. Hello, it's me. I've been." A night ride on the watermelon seller's cart. `layout: middle`. Cut before the headlight flare at 43-44 s.
5. Mongolia: `A:/COPY 12/a mongolia/gopro vlogf/GX012510.MP4` 15.80-21.40. "This is a horse milk." "Yeah." "It's good." In a ger with a Kazakh family: the bowl of airag handed over, then he drinks it. x 0.3.
6. Oman: `A:/COPY 12/oman/gopro vlog/DJI_20250815233936_0467_D.MP4` 0.00-5.95. "Got picked up by some Bedouins right now. Let's go." Midnight, in the back of their car, laughing. `layout: middle`.
7. Jamaica: `A:/COPY 12/JAMAICA/GOPRO VLOG/DJI_20251125201224_0347_D.MP4` 69.70-79.80. Tal sings "Is this love" at him and he still won't sing: "No, me in a mood now. Me can't sing now." "All right, no problem." "Yeah, man." He grins the whole time. `layout: middle`.
8. Spain (Barcelona): `A:/COPY 12/albania/gopro vlog/DJI_20250930155214_0028_D.MP4` 0.00-7.26. "Hello, excuse me. You're driving this way?" "Yes." "I can hold on to you with skateboard?" "Okay." "Where are you from?" "I'm from Bangladesh." Out at 7.26, in the dip before his "Ah".
9. Vietnam (ENDING): `A:/COPY 12/Vietnam/iphone clips/IMG_8120.MOV` 0.00-8.20. "Locals heard me screaming, so now they came up here and they thought I was hurt, but I was just screaming because of the view, and now they're taking photos of me. Let's go!" A mountain top in cloud, his face next to the grinning local. iPhone HLG, so `hdr: true`, `layout: middle`. Out after "Let's go!" (the clip is 9.6 s long).

## How it was checked

- Most windows reuse in-points from built interaction-* reels: ecuador-gringo-loco, china-police, india-elephants-wild,
  egypt-borat-welcome, pakistan-watermelon-bike, oman-bedouins-midnight, jamaica-wont-sing and skate-hold-on-barcelona.
- I re-checked every cut on a 40 ms level trace. Spain moved to 7.26 and Vietnam to 8.20. China's out-point at 14.10 is
  in a measured dip.
- I looked at 2 to 4 real frames per beat (single grabs, sheets in the scratchpad).
- Captions were cross-checked against the kit's corpus transcripts where Groq disagreed. For Jamaica and Vietnam the
  corpus matches the typed lines word for word.
- `val.py` passed: every caption maps into a beat and fits 960 px, there are no basename clashes, and all sources exist.

## Not used, and why

- Jordan race car (IMG_0271): the Meta-glasses frames are near-black and blurred at the ask.
- The Oman "Are you famous? 50-50" clip: Groq transcribed it in Arabic, so the captions can't be timed.
- The Oman cargo boat with camels: he gets on a residents-only boat by riding in a stranger's car, which is on the
  PRIVATE-RULES ask-first list (sneaking onto ferries).
- Maasai counting: dark, and the setup takes 13 s.
- Zimbabwe dance lesson: the dancer is called a teen in its spec (a minor).
- The Egypt goat: a second Egypt beat.
- China one-dollar meal and Vietnam karaoke: a second China and a second Vietnam beat.

## Caveats

- **Egypt (beat 3):** the host is holding a toddler, mid-shot, not a close-up. Groq did not hear "Borat". The corpus
  reads "Hello, my name Borat... Come to my home", and the line kept is the earlier spec's "my name is Borat... That's my
  home". Wording unverified.
- **Jamaica (beat 7):** Groq heard "No, man, I'm out of here, I can't sing now". The corpus agrees with the patois lines
  used, "No, me in a mood now. Me can't sing now". Jamaica is the separate special in his series order. That doesn't
  matter for an archive reel, but say so if this is meant for the main series.
- **Holding on to moving vehicles (beats 0 and 8):** this is not on the PRIVATE-RULES ask-first list, and it has gone
  out in earlier reels, but it is the riskiest behaviour in the reel.
- **Spain (beat 8):** the clip is filed under `albania/gopro vlog`. The earlier spec and its notes place it in Barcelona.
- **India (beat 2):** the "It's okay / Relax" lines are probably the safari guide's, not Tal's. The picture is the
  elephants only.
- **Night beats (4 and 6):** dark by nature (LESSONS 196: dark is fine).
- **Mongolia (beat 5):** the ger is noisy, so the in-point at 15.80 falls under background chatter, not a word of a speaker
  we caption.
- **No Israel, nothing political, no AI shots, no money claims, no Taiwan.**
