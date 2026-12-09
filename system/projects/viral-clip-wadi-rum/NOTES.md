# viral-clip-wadi-rum: "I had a hotel for tonight. Then a Bedouin invited me"

C of the 1118 viral trio (creative-director brief, 2026-11-18). CLIP reel: one real night, live sound, title on top.
Builder: `A:/CLAUDE WORK/reels/shorts/tools/build.py` (live sound, per-beat denoise, -14 LUFS), captions by `phr.py`.
Queued in `_queue/A14.txt` (`# 1118 viral viral-clip-wadi-rum`). Nothing sent to Tal or Frame.io.

## Why this one (the creative case)
- **Hook, first 1.5 s:** frame 1 is his face at golden hour on a Jordan roadside, first words "All right, and now it's just me. All alone with no plan." The pill title above it holds the twist: "I had a hotel for tonight. Then a Bedouin invited me".
- **Why it shares:** it is the choice everyone wishes they'd make (a sure bed vs. a stranger's tent and goats), and it ends on his own thesis line, "This is what life's about, sharing moments like this with strangers": the line people send to a friend.
- **Patterns combined:** his proven interaction format (one real exchange, long live takes, title on top, no VO, `no-money-interaction.md`); his most viral country (Jordan: the 239K and 156K watermelon reels); what he says goes viral (Muslim hospitality, "habibi", "stuck with no place to sleep", 2026-11-01 / 11-08); VIRAL-PASS (hook on frame 1, one punch-in on the payoff "but I prefer this", two titles, ends on the warmest second, loop-friendly).
- **Why this story:** unbuilt (no GX012050-069 clip is in any earlier spec), and it has a twist no other reel has: he had already traded content for a hotel night (GX012052) and chose the Bedouin tent anyway (GX012059).

## Titles
- `title` (pill, whole reel): "I had a hotel for tonight. / Then a Bedouin invited me" + Jordan flag.
- `title_options`: "pov: you pick a Bedouin tent over your hotel 🇯🇴", "This is why I travel 🇯🇴". Post caption: "This is what life's about. Sharing moments like this with strangers."

## Beats (all `A:/COPY 12/Jordan q/goprp VLOG/`, GoPro 4K 25p, 31 May 2025, read-only)
| # | clip | in-out | why |
|---|---|---|---|
| 1 | GX012051 | 0.48-5.60 | HOOK: face, golden hour, "now it's just me, all alone with no plan" |
| 2 | GX012051 | 7.64-9.78 | "Don't know where I'm gonna sleep" (skips the camera swing 4-7 s) |
| 3 | GX012052 (sound 23.4-30.95) | picture GX012052 @6.0 | "I told them I can make content for them... they can host me tonight". His own phone shot shows a readable chat, so the picture is the dusk road from the same clip |
| 4 | GX012056 | 0.0-5.75 | "Okay, we just got invited to stay here with these Bedouins" (car interior, 12 min after 17:09) |
| 5 | GX012057 | 19.35-23.95 | "I guess my plans changed... This is why I travel" |
| 6 | GX012059 | 1.3-5.6 | the host's welcome, both laughing in one selfie: "Habibi... Yalla habibi, Bedouin good!" |
| 7 | GX012059 | 8.8-10.55 | "Look, I had a hotel to stay tonight," |
| 8 | GX012059 | 10.55-18.0, zoom 1.25 | PUNCH-IN: "but I prefer this. This is more interesting. Sleeping with the goats tonight. And the Bedouins." |
| 9 | GX012061 | 7.4-9.3 | the tea on the fire: "So preparing some tea tonight" |
| 10 | GX012061 | 12.7-18.2 | END: "This is what life's about, sharing moments like this with strangers", his smile |

Expected length ~46 s. Captions: `captions.json` from `phr.py` (+ one hand fix: the tea caption held to 9.28 s).

## Facts and sources (all his own live words, Groq on the clips + `sources/transcripts/Jordan.md` lines 708-719)
- Alone, no plan, nowhere to sleep: GX012051. The hotel-for-content deal: GX012052 ("I reached out to this place about making content for them... he said that they can host me tonight"). Invited by Bedouins: GX012056/57. "I had a hotel to stay tonight, but I prefer this": GX012059. Tea and the strangers line: GX012061.

## Caveats
- **Consent:** at 18:02 (GX012065, not used) someone says "This is camera, you see? I don't have problem. But Bedouin, no camera." I read it as the host being fine with the camera while other Bedouins are not, so only the host appears (beat 6, one selfie) and no group shot is used. **Tal should confirm.** The host looks like a young man; if he is under 18, beat 6 needs Tal's yes (kids-never-close rule).
- **Translations / hearing: UNSURE** on beat 6 ("Habibi, it's good. Yalla habibi, Bedouin good" in a re-read; the first Groq pass heard "Sleep!" and "Bedouin goat"). The hidden line "it's good" is not shown. Beat 9 is heard as "preparing for the sea/ski tonight"; the transcript index has "preparing some tea tonight" and the picture is the kettle on the fire, so the caption says tea: wording unverified.
- Picture is dark from beat 4 on (night, lamp, firelight, a 1.5 s lamp glare in beat 8). LESSONS 196: dark is fine; the last frame is his lit, sharp smile.
- GX012052 and GX012061 Groq whole-clip timings were stretched; words for GX012061 (0-18 s) and GX012059 (0-6 s) in the work folder were replaced by a `seg.mjs` re-read (marked `_patched` in those JSONs).
- Excluded: GX012053/055 (politics talk), GX012195 (mentions Israel), GX012050 (driver exchange too garbled to caption honestly).
- **Cold-open variant** (VIRAL-PASS 1): `coldopen/edit.json` opens on "Look, I had a hotel to stay tonight, but I prefer this" (GX012059 8.85-12.75, alias clip `2059c`) then plays the cut. Not queued: render it only after the main preview passes; it writes `coldopen/preview.mp4`.
- Preview not yet looked at (queued). Status updated below once rendered.
