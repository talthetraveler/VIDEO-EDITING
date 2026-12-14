# jew-stands-with-muslims - SOURCES (V1, 2026-12-13)

Rights status in plain words: **news footage is used under no licence** (commentary / news reporting, the same footing as
Iman V5). Nothing here is cleared. Tal decides before posting. Every news shot carries its on-screen credit.

## His footage
| asset | source | status |
|---|---|---|
| A-roll | `IMG_2872.MOV` (iPhone, HLG HDR, 89.7 s, filmed 2026-12-13), read in place, never modified. Tone-mapped ONCE into `JSWM_SDR_MEZZ.mov` (`tools/mezz.sh`, look in `tools/look.txt` = option B) | the speaker's own video, sent by Tal |

## News footage (film time = V1 review, before the 1 s outro)
| seg | film s | file | origin | on-screen credit | status |
|---|---|---|---|---|---|
| s01-sign | 6.97-8.70 | `ai-story-milwaukee-mosque/v2/src/ws_sign.mp4` from 1.0 s | WISN 12 News, 12 Dec 2026, youtube oyiTP843e_I (92.85-109.40) | MILWAUKEE · WISN 12 NEWS | news, not cleared |
| s02-drone | 8.70-12.15 | `.../src/fx_drone.mp4` from 4.0 s | FOX6 News Milwaukee, 12 Dec 2026, youtube ipu2hywXIt8 (52.0-61.05) | MILWAUKEE · FOX6 NEWS | news, not cleared |
| s03-david | 12.15-14.45 | `ai-story-milwaukee-mosque/v2/src/abc_david.mp4` (same file in ai-story-david-alston/v2/src) | ABC7 Chicago, 12 Dec 2026, youtube 6qDKs9O5adY (62.70-66.10); ABC7 credits the photo to LEROY SCARBOROUGH (his uncle, per FOX6) | DAVID ALSTON · FAMILY PHOTO VIA ABC7 | family photo published by news, not cleared |
| s04-hug | 14.45-16.90 | `.../src/fx_hug.mp4` from 2.6 s, zoomed 1.12 (FOX6 lower-third edge kept out) | FOX6, youtube ipu2hywXIt8 (124.50-134.05) | MILWAUKEE · FOX6 NEWS | news, not cleared |
| s05-pray | 20.10-23.07 | `.../src/nb_pray.mp4` from 0.5 s | NBC 26 (Green Bay), 12 Dec 2026, youtube CWYlsxrIhQE (48.60-53.78) - an **Oshkosh** mosque, labelled as such, not the Dawah Center | OSHKOSH, WIS. · NBC 26 | news, not cleared |
| s07-nigeria base | 29.10-32.34 | `iman/v5media/yt/reu.mp4` from 10.06 s | Reuters, youtube i6HPekduvw8 "Mass church kidnappings in Kaduna intensify focus on Nigeria" (21 Jan 2026) - the emptied church, aftermath only | REUTERS / AP | news, not cleared |
| s07-nigeria cards | 29.65-32.34 | `iman/v5media/web/ap1.png`, `ap2.png` | AP: "Survivors of Nigeria's Plateau attacks say soldiers failed to help as gunmen killed dozens" (9 Dec 2026) and "Gunmen abduct over 150 worshippers from 3 churches in Nigeria" (19 Jan 2026); screenshots made for Iman V5, the wounded-victim photo cropped out | (within REUTERS / AP) | screenshots of headlines, not cleared |
| s09-bondi | 33.90-35.60 | scratch `jswm/dl/bondi.mp4` (section 14-41 s) from 8.2 s, zoom 1.25 | 7NEWS Australia, youtube fWtkLipyEBM "Sydney unites at Bondi Beach Hanukkah vigil" (rabbis and families at the vigil; the 7NEWS lower third cropped out) | BONDI VIGIL, SYDNEY · 7NEWS | news, not cleared |
| s10-boulder | 35.60-37.23 | scratch `jswm/dl/boulder_fl.mp4` (section 70-80 s) from 8.20 s (shot 8.07-9.98; the fence shot before it has a handwritten political sign - not used) | CBS Colorado, youtube nNr3mDNahqQ "Boulder Jewish Community Center hosts vigil to bring community together after attack" (a woman at the memorial flowers) | BOULDER, COLO. · CBS COLORADO | news, not cleared |
| s11-people | 37.23-39.10 | `.../src/fx_people.mp4` from 0.6 s, zoomed 1.12 (FOX6 lower-third edge kept out) | FOX6, youtube ipu2hywXIt8 (61.30-65.03) | MILWAUKEE · FOX6 NEWS | news, not cleared |
| s12-type | 44.63-46.40 | `iman/v5media/yt/cbc.mp4` from 2.0 s | CBC News: The National, youtube EGQybfQUL-Y (hands typing) | CBC NEWS | news, not cleared |
| s13-quran | 48.63-51.00 | `.../src/nb_quran.mp4` from 0.3 s | NBC 26, youtube CWYlsxrIhQE (27.95-30.98), Oshkosh mosque | OSHKOSH, WIS. · NBC 26 | news, not cleared |

Downloaded but NOT used: AP Archive hVNGz6oCKJU (Manchester vigil; most of it is a politician being heckled), Times
xRWOlzg0y5M (the King at the Manchester synagogue; burned subtitles). Bondi/Boulder sections pulled with
`yt-dlp --download-sections` (1080p video only) into the session scratch folder, never the whole video.

## Tal's own films (Social Accords / @talthetraveler)
| seg | film s | file | what |
|---|---|---|---|
| s14-kids | 58.72-61.60 | `projects/pov-grateful/POV_GRATEFUL_RAW.mp4` from 11.0 s (shot 10.3-24.37) | kids together on the Tel Aviv beach |
| s15-hug | 61.60-63.73 | `projects/muslim-message/MUSLIM_MESSAGE_V2_RAW.mp4` from 8.4 s (shot 7.13-12.2, after the title card) | Tal hugging the Muslim man of "A Muslim man's message to the haters" |

## Drawn / typeset (not captured)
| asset | what | data |
|---|---|---|
| s06-usa map | dark map, the US lit red, a pin on MILWAUKEE, US flag | Natural Earth countries (`system/tools/maps/geo/countries.geojson`); flag drawn by `tools/prep.py` (13 stripes, 50 stars) - public domain design |
| s08-world map | world map, pins + labels BOULDER, MANCHESTER, SYDNEY | Natural Earth; the three places of the 2025 attacks on Jews he alludes to (Boulder June 2025, Manchester Oct 2025, Bondi Dec 2025) - **the labels are my choice, he names no city** |
| f-ng | Nigeria flag | Commons, public domain (file from Iman V5) |
| red boxes, hook text | typeset in Montserrat (OFL) | his words only |

## Sound
| asset | source | status |
|---|---|---|
| music | `ai-story-damascus-torah/v1/sfx/music.wav` = "Theme from Eternal Sunshine of the Spotless Mind" (Jon Brion, score), Tal's Drive library (Jordy folder), levelled copy | **commercial score, licence not established** - Instagram may mute it (same caveat as Iman V5) |
| SFX | `system/library/library.json`: sfx-rami-* (generated in-house), sfx-mg-mg_pop (own synth) | in-house |
| voice | the iPhone's own track, no denoise (room floor -61.7 dBFS in the voice band, measured) | his |

## Facts on screen (verified in `ai-story-milwaukee-mosque/script.md`)
- "19-YEAR-OLD / WEARING A SWASTIKA": suspect 19 (NBC, Police Chief Norman); "ballistic armor with a swastika on it" (NBC / AP). Text only: no face, no name, no symbol.
- "21-YEAR-OLD / MURDERED": David Alston, 21, volunteer security guard, killed (NBC, Medical Examiner). Nothing on screen says he stopped the gunman.
- Nigeria AP headlines: as captured for Iman V5.

---------------------------------------------------------------------------------------------------------------------------
# V2 additions (2026-12-13). Film times are V2 (`JSWM_V2_REVIEW.mp4`, 71.2 s, no outro)

| seg / fx | film s | asset | origin | on-screen credit | status |
|---|---|---|---|---|---|
| s01-mosque | 6.97-8.70 | `media/v2/mosque.png` = frame 6.5 s of `ai-story-milwaukee-mosque/v2/src/fx_drone.mp4` | FOX6, youtube ipu2hywXIt8 (the drone over the Dawah Center, daylight, sign readable). Tal's AP photo (police SUV, worshippers in the lot) NOT found | MILWAUKEE · FOX6 NEWS | news, not cleared |
| k-npr | 7.00-8.70 | `media/v2/clip_npr.png` (headless Chrome screenshot, cropped to the headline + byline + date; share buttons painted white) | https://www.michiganpublic.org/2026-12-11/milwaukee-mosque-was-targeted-in-shooting-by-a-19-year-old-gunman-authorities-say : NPR, Juliana Kim & Ava Berger, 11 Dec 2026. Headline: "Milwaukee mosque was targeted in shooting by a 19-year-old gunman, authorities say" (no name in the crop) | (clipping shows NPR + date) | screenshot of a headline, not cleared |
| s02-gunman | 8.70-12.40 | `media/v2/gunman.png` from `src_v2/attacker_telegraph.png` (Tal) | The Telegraph post (mirror selfie). Its headline ("Milwaukee gunman cited Britain's rape gangs...") cropped off - a claim the video doesn't make; masthead inpainted; **no name anywhere**. Tal overrode "never the attacker's face" for this video | THE TELEGRAPH | news photo, not cleared |
| f-swas | 11.45-12.40 | `media/v2/swastika.png` | drawn in code (red field, white disc, black swastika at 45 deg) on Tal's ask, as a ~1 s sticker in a condemnation context | - | drawn |
| s03-david | 12.40-14.45 | `media/v2/david.png` from `src_v2/david_alston_sign.webp` (Tal) | his family's photo (V1 traced it to his uncle via ABC7/FOX6); this wider copy came from Tal | DAVID ALSTON · FAMILY PHOTO | family photo published by news, not cleared |
| s05-cars, s06-line | 16.90-20.10 | `ai-story-milwaukee-mosque/v2/src/f7_cars.mp4`, `f7_line.mp4` | FOX6, youtube 7sEUnyYCfDk (police on Teutonia Ave; the police line) | MILWAUKEE · FOX6 NEWS | news, not cleared |
| k-pbs | 34.00-37.20 | `media/v2/clip_pbs.png` (headless Chrome, cropped to headline + date) | https://www.pbs.org/newshour/world/british-leader-says-vile-synagogue-assailant-attacked-jews-because-they-are-jews : PBS NewsHour / AP (Brian Melley, Ian Hodgson), 2 Oct 2025. Headline: "British leader says 'vile' synagogue assailant 'attacked Jews because they are Jews'" (no name in the crop) | (clipping shows the date) | screenshot of a headline, not cleared |
| s15-vigil | 42.20-44.63 | scratch `jswm/dl/bondi.mp4` from 19.6 s | 7NEWS, youtube fWtkLipyEBM (young people singing at the Bondi vigil) | BONDI VIGIL, SYDNEY · 7NEWS | news, not cleared |
| s16-ig | 44.63-48.63 | `src_v2/ig_profile_header.png` (Note bubble + Edit profile/View archive painted out, `media/v2/ig_header.png`), `ig_grid_1.png`, `ig_grid_2.png`; fly-out = `projects/muslim-message/MUSLIM_MESSAGE_V2_RAW.mp4` from 44 s | Tal's own @talthetraveler profile (captured by the coordinator) and his own reel "What makes you happy?" / "A Muslim man's message to the haters" | @TALTHETRAVELER | his own |
| s17-flurry | 48.63-51.00 | `src_v2/muslim_man_keffiyeh.png`, `muslim_woman_hijab.webp`, `muslim_women_group.webp` (Tal's picks); MUSLIM_MESSAGE frames 57 s and 84 s (his own); Commons `Eid_Al_Fitr.jpg` (FroyR, CC BY-SA 4.0) and `Eid_al-Fitr_1445_04.jpg` (Khoshhat, CC BY 4.0), 1400 px copies | Tal's three: provided by Tal, origin not recorded (stock-looking: **check the licence before posting**) | @TALTHETRAVELER · WIKIMEDIA COMMONS | Commons CC BY/BY-SA need the author named in the post caption |
| s14-mm | 40.45-42.20 | `projects/christians-jordan/CHRISTIANS_JORDAN_V2_RAW.mp4` from 13.4 s | his own film (Christians in white robes at the Jordan) | @TALTHETRAVELER | his own |
| s19-pov | 60.05-61.60 | `assets/references/Df0i--RRLjG/Df0i--RRLjG.mp4` frames 95.5 s, 88 s (cropped above its burned captions and its SA watermark); CHRISTIANS_JORDAN 19.8 s | his own reels "Meeting a Japanese Christian in Israel" and "Christians at the Jordan" | @TALTHETRAVELER | his own |
| s21-tape | 63.73-66.40 | `ai-story-milwaukee-mosque/v2/src/fx_tape2.mp4` from 1.0 s | FOX6, youtube ipu2hywXIt8 (police tape at the center) | MILWAUKEE · FOX6 NEWS | news, not cleared |
| f-star, f-crescent | 2.84-6.97 | `media/v2/star_david.png` (Tal's `src_v2/star_of_david_blue.png`, white keyed out), `media/v2/crescent.png` (drawn, green #008000, to Tal's spec) | - | - | his / drawn |
| sub-drop | 8.70, 13.94 | `media/v2/sub_drop.wav` | own synth (sine 95->32 Hz) - the library's sub-drops are on the offline A: drive | - | own |

Not used (and why): `src_v2/mosque_daylight.png` was a copy of the gunman selfie. The Muslim-figures collage and the group with the official were dropped by Tal. The Side Quester travel footage (Pakistan/Jordan) was left out because `assets/references/sidequester-kit/PRIVATE-RULES.md` keeps that persona apart from Israel content. "Meeting a Japanese Christian" was tried as the phone fly-out and dropped there because its burned captions doubled ours.
