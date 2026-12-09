import os
T = "assets/references/sidequester-kit/sources/transcripts/"
base = os.path.dirname(os.path.abspath(__file__)) + "/../"
common = """
## Render
Built by `system/projects/_songreel/songcut.py` (540x960 preview only, queued through `_queue/EXTRA.txt`). Overlay PNGs by `make_overlay.py` in this folder. No 1080, no Frame.io, no music bed. **The audio in `preview.mp4` is the reference's own song, PREVIEW ONLY; replace before any post.**
"""
def w(slug, txt):
    open(base + slug + "/NOTES.md", "w", encoding="utf8").write(txt + common)

w("list-wouldnt-tell-my-mom", f"""# list-wouldnt-tell-my-mom
Reference: DBoEAFJKcwt (Francois Pearce, 5.3 s, one static shot, title + ~19 flag lines). Tal's note: "Do This".
## Copied
One static shot 5.3 s (ref 5.32). Title centred, 2 lines in the ref, 3 lines here (longer title), ~46 px at 1080 wide, y ~345. List left-aligned: flag x150, text x200, first line y570, pitch 47.5 px (ref measured 45-47), ~34 px Roboto regular, white with soft dark shadow. Flags are drawn images (flaglib from recreate-skate) because the Windows emoji font has no flags. 16 lines (ref 19).
Title: "Things that happened to me traveling with no money I wouldn't tell my mom about".
## Background clip
`A:/COPY 12/Jordan q/sony clips/C0002.MP4` in 21.0 for 5.3 s, x .5: Tal sitting still on a bed in a plain room, hands clasped. 16:9 clip cropped to 9:16, so he is large in frame and his face sits behind the text. He is talking in the source (audio replaced by the song).
## Facts (Tal's own words or reel titles)
- Laos, zip-lined in shoes held together by screws: `{T}Laos.md` ("I just zip lined ... 490 meters, with shoes that are held together by screws").
- Ecuador, stuck on a branch in the Amazon: `{T}Ecuador.md` ("we're stuck on this branch right here in the water"). Lemon ants: Ecuador.md ~line 286 (IMG_5857, "The lemon ants ... Very delicious").
- Zambia, Victoria Falls edge: 1080 reels "Zambia - pov you sit on the edge of Victoria Falls".
- Mauritania, iron ore train: `{T}Mauritania.md` (boarding chapter) and 1080 reel "Mauritania - the iron ore train". "across the desert" is my wording.
- Tanzania: reel "I went hunting with a tribe that speaks in clicks".
- Pakistan: reels "hitchhiking on a watermelon seller's bike" and "invited to his house 20 minutes after meeting". I wrote "was invited home by a stranger after 20 minutes".
- Vietnam: vo-cao-bang-cave-with-a-stranger script. Philippines: vo-philippines-zipline-stuck. Oman: interaction-oman-camels title. Cuba: interaction-cuba-skate-hold title. Mongolia: interaction-mongolia-car-dies title. Indonesia: reel "hitchhiked to Jakarta ... promised three kids".
- India, Ooty: Edited_videos.md ("I'm staying at his house tonight"). He was introduced by the houseboat owner, so "stranger" is a slight stretch.
## UNVERIFIED / caveats
- Japan "stuck for 24 hours with no money": only the delivered file name "Mongolia - Stuck in Japan for 24 hours with no money.mp4" and Tal's own candidate list. I did not read the content. Cut the line if unsure.
- "ate caiman" NOT used: only a summary line mentions it, no transcript of him eating it.
- Nothing about fare dodging, Israel, politics or romance. The train line says "rode".
""")

w("angels-pool-edge", """# angels-pool-edge
Reference: DcYogI-uYmJ (Joe Hattab, 12.5 s, 3 shots: selfie in the pool at the lip with a rainbow 6.63 s, closer selfie 1.10 s, camera over the edge 4.80 s). Tal: "Angels pool". No text (the ref has none).
## Shots (Tal's flat iPhone clips, `A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/`)
1. IMG_5856-1.MP4 in 10.45, 4.35 s: smiling selfie at the lip.
2. IMG_5857.MP4 in 10.9, 2.28 s: same spot, laughing, falls behind. (1+2 = 6.63 s, the ref's long first shot from two takes: one jump cut.)
3. IMG_5856-1.MP4 in 18.2, 1.1 s: closer selfie.
4. IMG_5857.MP4 in 3.6, 4.8 s: camera tips over the edge, rainbow, spray, the drop.
Windows from interaction-victoria-falls-edge and vo-victoria-falls-edge-v5. No 360 footage, no reframes queued. Total 12.53 s (ref 12.54).
## Caveats
Tal's own name in the v5 script is "Angel's Pool". Tal is shirtless in the pool (as in the ref).
""")

w("japan-traveled-km-fuji", """# japan-traveled-km-fuji
Reference: De93WpLtWzO (TOVA, 10.7 s, 14 shots on a ~0.67 s beat, one small white two-line label on the first shot: "traveled 9545km only to see this", snow monkeys). Tal: same for Japan, only the kilometres change.
## Copied
Cut times are the reference's own (2.13 s first shot, then 14 shots of 0.60-0.74 s on its 89 BPM beat), total 10.7 s. Two-line label ~36 px semibold white, soft shadow, centred, y ~.51, first shot only.
## The number: 5800 km (origin UNVERIFIED)
Tal's series order puts Indonesia directly before Japan, but no clip or transcript says which airport he left. Great-circle Jakarta (CGK) to Tokyo (HND) = 5,784 km (Narita 5,840); Bali (DPS) to Tokyo = 5,561 km. I used "5800km" (Jakarta assumed). If he flew from Bali the honest number is ~5,600. Written without a comma, like the ref ("9545km").
## Footage and the big caveat
All Japan, `A:/COPY 12/japan/iphone clips/`: IMG_3492 (glass-dome window, HLG), 3506 (blossom viewpoint), 3484 and 3483 (mountain road near Fuji, cloud), 3464 and 3465 (Shibuya), 3489 and 3476 (dome cabin day and dusk), 3440 and 3446 (Tokyo street from a go-kart), 3474 (train window), 3485 (lake promenade), 3489 in 10.0 (Tal smiling, last shot).
**Mount Fuji's peak is not visible in any clip I looked at (cloudy, 21 Apr 2024). The Sony videos from that stretch are Kyoto restaurant food, no Fuji. So "only to see this" sits over dome, road and street shots, not a hero Fuji.** Tal may want to supply a clear Fuji clip.
""")

w("dont-travel-the-world-dangerously", """# dont-travel-the-world-dangerously
Reference: DfccnO_NWpj (Dani, 14.7 s: 3 s walking shot with hook, then 0.37-1.1 s cuts of smiling locals, each captioned "dangerously ___"). Tal: "Don't travel the world".
## Copied
Hook 3.03 s: 3 centred lines "Don't travel the world. / It's one of the MOST DANGEROUS / things you can do" (MOST DANGEROUS in the heavier weight), ~44 px, block centre y .42. Then 18 cuts on the reference's own cut times (1.10, 1.04, .63, .60, .80, .73, .74, .86, .77, .67, .53, .60, .43, .37, .37, .36, .37 s; its song is ~143 BPM and the cuts sit on that grid). Captions ~32 px semibold white at y .534: "dangerously welcoming" x4, "generous" x4, "hospitable" x5, "kind" x5. Total 14.37 s (ref 14.74).
## Clips (A:/COPY 12/..., window = 30% into a verified beat of an earlier finished spec)
Hook: a pakistan/gopro 1 vlog/DJI_20250810135638_0022_D.MP4 in 2.0 (POV motorbike ride, busy street, no faces close).
Then: Egypt Sharif (interaction-egypt-sharif-dinner beat 1), Vietnam woman (vietnam-tet 1), Mauritania man laughing (ramadan 1), Jordan Bedouin woman (camels 4), China shop worker (china-decathlon 0), Western Sahara man in hi-vis (hosp-wsahara-home 0), Cuba woman (cuba-giving 4), Pakistan street seller (pak-street-seller 6), Taiwan man (taiwan-taken-in 4), Jamaica man (jamaica-giving 3), Jordan tent host (jordan-camel-tea 2), Indonesia man (indonesia-eid-family 6), Western Sahara crew (sahara-engine-room 6), Vietnam man in yellow (vietnam-tan-happy 10), Mongolia driver (mongolia-turnaround 3), Egypt host (egypt-borat-welcome 0), Taiwan cook (taiwan-shop-dinner 3). Exact paths and in-points are in `edit.json`.
## Caveats
No Israel. Some shots are motion-blurred at 0.37 s; there may be a child at the edge of the Jordan frame and a baby in the Egypt host shot (not close); see the report for frames I flagged. Hook wording is Tal's own, no claim about any country.
""")

w("pov-sidequested-amazon-tribe", f"""# pov-sidequested-amazon-tribe
Reference: DIZgr0oq2-s (Francois Pearce, 11.9 s: white box with small black text in the lower middle on the first 2.6 s, then ~1.4 s shots of the activity). Tal's note (voice-typed): "Now ur burning with a tribe I the Amazon jungle".
## Reading of "burning"
I read it as HUNTING: `{T}Ecuador.md` has Tal with the Waorani elder Minigua: "this is the gun that they used to go hunting with. I'm gonna try it now", "tomorrow we're gonna go hunting", "going hunting for monkeys tomorrow". The dictation could also mean "living" or "learning" with a tribe. Text used: "POV: you side quested a little too hard and now you're hunting with a tribe in the Amazon jungle". Change the verb in `make_overlay.py` if Tal meant another.
## Copied
Box measured from the ref by pixels: x .133-.878, y .684-.811, small radius, black regular text, 3 lines centred, ~44 px. Shot lengths 2.60, 1.37, 1.57, 1.40, 1.40, 1.43, 2.13 s (11.9 s).
## Clips (A:/COPY 12/Ecuador/sony videos/, from interaction-ecuador-blowgun and vo-ecuador-tribe-v5)
00091 in 0.3 (Minigua making a dart, chest-up crop, text on); 00098 in 0.2 (grinning with the blowgun); 00091 in 31.5 (aiming, from behind, shoulders up); 00098 in 4.8 (dart target, a fruit in the tree); 00090 in 13.6 (Tal, the lesson); 00091 in 3.5 (Minigua with darts); 00090 in 4.3 (Tal laughing).
## Caveats
Every crop is chest-up or higher (the men wear traditional dress); I checked stills and dropped a shot showing a bare back-side. NO rain ceremony, NO Waorani song clips.
""")
print("ok")
