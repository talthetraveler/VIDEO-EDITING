# survive-series-intro — NOTES

Series intro for "Can I survive a day in ___" (The Side Quester). Builder session 2026-11-17, for the coordinator's
ig-references batch. Nothing sent to Tal or Frame.io; no git push.

## Reference and what was copied
- **DccHBfIKiUv** (alena's art, "Can I survive a day in downtown Fort Worth by trading my art for food?"), ig-refs-2026-11-17
  section L, plus **L+** (Tal's own series plan, his words). Tal on the reference: *"BRO I LOVE THIS, we can literally copy this"*.
- Copied: the question as the hook, word-chunked in a big warm cream/yellow serif with a dark outline in the top third
  (`survive_overlay.py`, Cooper Black, #F8D876 on a dark-brown edge), changing every ~1 s on the spoken words, one quick
  real shot per chunk, **no small caption while the title is up** (ref shots 1-3). Small captions start after the questions.
- Not copied: her chest-cam asks (this is an intro, not an episode), any of her footage (technique only).

## Script (TAKE E, his words, grammar only)
> Can I survive a day in Taiwan? Can I survive a week in Taiwan? Can I survive a month in Thailand with no money? Can I
> survive two years of traveling the world with no money? Well, in this series, you're gonna see how I go all around the
> world without paying for a single thing, only by using my camera and making videos of businesses. I don't have
> Instagram followers, but I know how to make videos and edit them with CapCut templates, and within five minutes, I can
> have a professional video for a business. Follow me as I go on this challenge.

Changes from his message: typos, "2 years" -> "two years", "5 minutes" -> "five minutes" (spelled the way it is said,
VO-STYLE-SPEC 2b), "Then:" dropped before the CTA. 105 words. Voice: ElevenLabs PRO voice, TAKE E
(stability 0.22, similarity 0.8, style 0.6, speaker boost, speed 1.12), gap_max/gap_in 9.0 (natural pauses kept).

## Shots (in order; all source files read-only)
| # | on the word | clip | in (s) | why |
|---|---|---|---|---|
| 0 | (open) | `A:/COPY 12/taiwan/drone/DJI_0057.MP4` | 1.0 x=0.3 | Q1 'a day in Taiwan': his drone flying up a mountain river under the red arch bridge, Taiwan (4K, cinematic in the index). Chosen over the Taroko gorge clip IMG_9252, which is only 1280x720 and would be soft at 1080. Title chunks on top, no small caption (ref) |
| 1 | Can I survive a week | `A:/COPY 12/taiwan/iphone clips/IMG_9020.MOV` | 1.0 x=0.35 | Q2 'a week in Taiwan': the east-coast road beside the sea, a journey over days (vo-know-before-taiwan) |
| 2 | Can I survive a month | `A:/COPY 12/Thailamd/drone videos/DJI_0640.MP4` | 1.0 | Q3 'a month in Thailand': Koh Lipe from his drone (vo-thailand-recap) |
| 3 | Can I survive two years | `A:/COPY 12/a. Mauritania/Iron train GoPro/DJI_20250316102259_0535_D.MP4` | 2.0 | Q4 'two years ... the world': world montage 1/2, the iron ore train across the Sahara (Mauritania) |
| 4 | traveling the world with | `A:/COPY 12/Egypt/sony vidoes vlog/C0145.MP4` | 8.0 x=0.85 | Q4 world montage 2/2: his thumb out on the road (Egypt) = traveling with no money |
| 5 | Well, in this series | `A:/COPY 12/oman/iCloud Photos/dji_mimo_20250816_132638_20250816142639_1755410580432_video.MOV` | 4.0 | 'in this series': Tal skating an empty Oman road, wide, his face too small to read lips |
| 6 | how I go all | `A:/COPY 12/a mongolia/gopro vlogf/GX012440.MP4` | 1.0 x=0.45 | 'all around the world' 1: handshake at a nomad family's yurt door, Mongolia |
| 7 | around the world | `A:/COPY 12/a pakistan/iCloud Photos/dji_mimo_20250806_165024_20250806165024_1754482189749_video.MOV` | 2.0 | 'around the world' 2: speedboat on a turquoise lake in the Pakistan mountains (drone, cinematic) |
| 8 | without paying for | `A:/COPY 12/japan/iphone clips/IMG_3492.MOV` | 0.5 | 'without paying': the glass-dome room in Japan he got for a video (vo-skate-across-the-world-v6) |
| 9 | a single thing | `A:/COPY 12/china/gopro vlog/DJI_20250727152921_0019_D.MP4` | 3.0 | 'a single thing': the table of free dishes in Beijing (vo-five-meals-one-video) |
| 10 | only by using my camera | `A:/COPY 12/indonesia/sony clips/00039.mp4` | 1.0 x=0.5 | 'using my camera': his hand launching the drone toward a waterfall, Indonesia (no speech in the clip) |
| 11 | and making videos of businesses | `A:/COPY 12/a pakistan/gopro 1 vlog/DJI_20250808103301_0641_D.MP4` | 4.0 x=0.1 | 'making videos of businesses': Tal bent over his camera filming a hotel room, Pakistan (his line 'start doing some videos here' ends at 3.2 s, before the in-point) |
| 12 | I don't have Instagram followers | `A:/CLAUDE WORK/reels/shorts/gfx-kit/profile-card/out/survive-intro-profile.mp4` | 0.0 | gfx-kit profile-card: a generic profile card (no Instagram UI/logo, no handle, no numbers), NO FOLLOWERS stamp slams on 'followers' |
| 13 | but I know how | `A:/COPY 12/china/gopro vlog/DJI_20250727152259_0016_D.MP4` | 9.0 x=0.5 | 'I know how to make videos': his hand filming a restaurant's dishes on his phone, Beijing (vo-china-v5) |
| 14 | and edit them with | `A:/COPY 12/china/gopro vlog/DJI_20250727172518_0034_D.MP4` | 6.0 x=0.48 | 'edit them with CapCut templates': his phone with CapCut open, Beijing; his own words in this clip: 'I open CapCut, which is free to use. I use a template' (picture only, muted) |
| 15 | and within five minutes | `A:/CLAUDE WORK/reels/shorts/work/survive-series-intro-gfx/promo_grid.mp4` | 0.0 | 'within five minutes ... a professional video for a business': 9 of his real business promos pop up into a 3x3 wall (gfx/promo_grid.py) |
| 16 | Follow me as I go | `A:/COPY 12/Africa Tour - Ethiopia, tanz, vic falls/iCloud Photos/IMG_5857.MP4` | 10.0 | END: his grin on the lip of Victoria Falls, bright and sharp; his only words in the take ('Look at this place') end at 1.74 s, so no lip-flap |

## Graphics
1. **profile-card** (new gfx-kit graphic, `A:/CLAUDE WORK/reels/shorts/gfx-kit/profile-card/`, HyperFrames + GSAP,
   params `gfx/kit/survive-intro-profile.json`, out `gfx-kit/profile-card/out/survive-intro-profile.mp4` + `.sfx.wav`).
   A generic creator card: his face as the avatar (still of `A:/COPY 12/taiwan/iphone clips/IMG_9763.MP4` @3.3 s, Taiwan
   lantern festival, cropped, `gfx/kit/avatar.jpg`), the name "Tal", "travel videos", three stats (posts / followers /
   following) whose values are **grey placeholder bars, never a number**, a yellow "Follow" pill, and a red rubber stamp
   **NO FOLLOWERS** that slams on the spoken word "followers". No Instagram UI, logo, gradient ring, wordmark or handle.
   Sound: its own synthesized stem (whoosh, pop, tick, slam, shimmer; `_shared/sfx.py`, no third-party audio).
2. **promo grid** (`gfx/promo_grid.py` -> `A:/CLAUDE WORK/reels/shorts/work/survive-series-intro-gfx/promo_grid.mp4`,
   ffmpeg). A 3x3 wall of 9 of his real business videos; tiles fade + slide in one by one (centre, corners, edges,
   0.13 s apart), then all play. Dark kit-style backdrop, rounded corners, no text, no audio. The 9 clips:
| tile | clip | in (s) | what |
|---|---|---|---|
| 0 | `A:/COPY 12/PHILLIPINES/edited content/copy_5A678878-76C9-434C-957A-0378E647D1E6.MP4` | 4.5 | Philippines: resort bar, bartender shaking a drink |
| 1 | `A:/COPY 12/PHILLIPINES/edited content/copy_618BA334-610F-4316-BC74-2BCC67D6F9FD.MP4` | 6.5 | Philippines: pizza going into a wood oven |
| 2 | `A:/COPY 12/PHILLIPINES/edited content/copy_445B1FC8-C5B7-4BE1-8ABE-52D0B89A5FA7.MP4` | 8.5 | Philippines: Cent-Rale restaurant skewers |
| 3 | `A:/COPY 12/Greece/edited vidoes/06836A05-AE7A-4981-A7F5-455877C11329.MP4` | 6.5 | Greece: private boat tour, Lefkada |
| 4 | `A:/COPY 12/Turkey/edited videos/copy_E9193490-8247-4D7C-BD67-138065D226E0.MOV` | 3.5 | Turkey: hillside hotel with pool |
| 5 | `A:/COPY 12/indonesia/edited content/copy_C1D7E575-EA3B-4D20-AF60-BC5AF9893BC6.MP4` | 8.5 | Indonesia: restaurant interior |
| 6 | `A:/COPY 12/indonesia/edited content/copy_45C33202-2FA4-417A-A686-0C55D96B7BB6.MP4` | 2.5 | Indonesia: jungle hostel pool from the drone |
| 7 | `A:/COPY 12/cuba/short form edite d/copy_698BE7D0-0B05-4627-951E-00AB39F3ED2C.MOV` | 6.5 | Cuba: cafe interior |
| 8 | `A:/COPY 12/PHILLIPINES/edited content/copy_2D63AA3C-2AF6-4274-B1A0-690AB5C9E5C9.MOV` | 6.5 | Philippines: burger at a hostel restaurant |

## Facts and where they come from
- "a day / a week in Taiwan", "a month in Thailand", "two years of traveling the world with no money": **his own series
  plan, his words** (ig-refs section L+, 2026-11-17). They are questions, not claims; the reel does not state that he did
  each one. Thailand month: vo-traveled-the-world-no-money ("In Thailand, I tried to go a whole month without paying for
  a bed"), so the premise is real.
- "without paying for a single thing": **his framing (PRIVATE-RULES $0 flag)**. Kept in his voice only, never as on-screen
  text; no money is shown being handed over. Flagged for the coordinator: a viewer could catch "a single thing" against
  the flights he paid for; it is Tal's own line.
- "making videos of businesses", "CapCut templates", "within five minutes": his words in this script; matches his own
  footage ("I open CapCut, which is free to use. I use a template", china DJI_20250727172518_0034_D; "using these pre-made
  templates ... make an edited video in a couple minutes", Africa C0074). He says "two minutes"/"a couple minutes" in
  the clips and "five minutes" here: no conflict (within five).
- "I don't have Instagram followers": his line. The graphic shows **no follower number** (a count would be invented).
- No Israel, nothing political. Kids: none close (the Laos drone-launch clip with children around was rejected).

## Caveats
- **Unverified until the preview renders and is looked at** (see the report for render status). The render queue was
  starving the A14 lane behind a growing EXTRA.txt for 3+ hours on 2026-11-17/18.
- Shot lengths depend on the voice take: `gfx/set_timing.py` (run in the queue line after a VO_DRY) drops any shot that
  would be under 0.62 s and logs it to `timing.log`; check that log for drops.
- The grid clips are from his "edited content / edited videos" folders (business B-roll edits he made). Whether each
  one is the exact file delivered to that business is not verified; they are his own edits of real businesses.
- Several grid tiles carry the business's own logo/sign (Qdita cafe, Cent-Rale). That is the promo itself, not added.
- The CapCut UI appears on his own phone in shot 14 (real footage, not a graphic). CapCut is named in the VO (his words).
- "Instagram" is said in the VO; no Instagram UI, logo, handle or number is drawn anywhere.
- Avatar still is from a night festival selfie (IMG_9763, 1280x720), soft at the card's 230 px: acceptable as an avatar.
- End shot IMG_5857 is 720x1280 (iPhone, 1.5x up at 1080): fine in the 540 preview, slightly soft in a 1080 final.
- Faces of Tal: shot 16 (grin, no speech after 1.74 s in the take) and the avatar. Shot 5 (skating) and 11 (filming,
  head down) show him without readable lips. No lip-flap under the VO by construction; confirm on the sheet.
- No music bed (coordinator adds it). SFX: only the profile card's own synthesized stem at -4 dB.

## Re-applying the titles on a 1080 final
The titles are NOT burned by vo_build4; `survive_overlay.py` composites them afterwards from `edit.json["overlays"]`
(timeline seconds, written by `gfx/make_overlays.py` from the build's `words.json`). For a final:
```
cd "/a/CLAUDE WORK/reels/shorts/tools"
REEL_FULL_OUT="<final dir>/raw.mp4" python vo_build4.py "<project>/edit.json"
python survive_overlay.py "<project>/edit.json" "<final dir>/raw.mp4" "<final dir>/raw_o.mp4" && mv -f "<final dir>/raw_o.mp4" "<final dir>/raw.mp4"
```
The overlay PNGs are drawn at 1080x1920 (`overlay/`), so the final text is sharp; the script copies the audio untouched
and encodes CRF 18 at >=1080 wide. Same voice take (cached by text + settings), so the overlay times still match. If the
script text or voice settings change, re-run the dry run, then `python gfx/make_overlays.py`, then rebuild.

## 2026-11-18 voice update (coordinator, Tal: "the voice not to sound like AI ... be fast")
- `voice_settings.speed` 1.12 -> 1.16, `gap_max`/`gap_in` 9.0 -> 0.6 (trims long pauses, keeps breaths).
- Script rewritten as natural comma-chains (his words unchanged; questions 2-4 run on in one breath, "so follow me ..." joins the last line).
  Every shot anchor ("Can I survive a week", "Well, in this series", "Follow me as I go", ...) still matches the new text. Previous spec: `edit.v1.json`.
- Not rendered yet; the queued A14 lines read this edit.json when they run.
