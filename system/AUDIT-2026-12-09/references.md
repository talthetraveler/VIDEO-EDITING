# Reference library audit, 2026-12-09 (read-only; nothing modified)

Method: PowerShell/Python walk of assets/references (sizes via file sums), token match of each folder name and each member shortcode against references.md and skills/**/*.md (node_modules/repos skipped). "Cited by format" = token found in skills/tal-video-editor/formats/*.md (50 .md files present, brief said 51). "Catalogue status" = MEASURED/LISTED word within about 4 lines of the folder token in references.md, else MENTIONED (token present, no status word), else NO. This is a text heuristic, not a parse of a table. sidequester-kit is PRIVATE (never pushed): noted only, contents not copied.

## 1. Totals
- Folders: 138 (brief said 139). Video files inside them: 403. Folders with at least one video: 114. Folders with no video: 24 (carousels, caption/title-card stills, openart-prompts, sidequester-kit text-only, several 2026-12-05 ig-* folders that kept only frames and transcripts).
- Catalogue (references.md): 127 lines contain MEASURED, 42 LISTED (title and URL only, never watched). By folder: 114 MEASURED, 15 MENTIONED, 9 not present by folder name.
- Cited by at least one format file: 132 of 138.
- ORPHANS (folder exists, no format cites it): 6. caption-gold-italic-animated (no video, catalogue says MEASURED), title-card-jamaica-ghana-2026-11-20 (no video, MEASURED, only LESSONS.md cites it), tal-own-reels (671 MB, 27 videos; 17 of its 26 member IDs are catalogued but only 6 are cited in a format; the folder itself is Tal's highest-precedence material), tiktok-aidan-7693943349891304717 (video, not catalogued, but country-template-reels.md names Aidan), youtube-longform (no video), openart-prompts-2026-11-24 (empty text only).
- Not catalogued by folder name (9): ig-2026-11-21, instagram-harvest (its 6 accounts are catalogued under IG-2026-09-28), openart-prompts-2026-11-24, pov-hook-ref-2026-11-26, pov-refs2-2026-11-26, tal-own-reels, tiktok-aidan-..., video-carousel-builders-mideast, youtube-longform. Of these, pov-hook-ref and pov-refs2 ARE cited by pov-walk-up.md.
- Bundle folders where most members are neither catalogued nor cited: instagram-harvest (61 member IDs, 6 catalogued, 9 cited), podcast-edit-refs-2026-11-26 (9 / 1 / 0), podcast-refs-2026-11-23 (29 / 16 / 5), refs-2026-11-23b (14 / 3 / 3), ig-2026-11-17 (52 / 9 / 52), ig-2026-11-27 (5 / 1 / 5), tal-viral (16 / 0 / 14), copy-refs-2026-11-29 (7 / 7 / 3).
- GHOSTS (IDs cited in a format or the catalogue with no folder or file of that name): 288 shortcodes. 286 of them appear only as TEXT inside the private sidequester-kit (Tab's travel templates; the kit has zero video files), so the videos are not on this disk. 2 appear nowhere. These are cited mostly by no-money-craft.md, no-money-templates.md, no-money-recipes.md, no-money-voiceover.md. Folder-path ghosts (a cited assets/references/<x> that does not exist): none beyond the "ig-"/"yt-" prefix fragments. The 42 LISTED catalogue rows are also ghosts in the sense that no analysis exists.

## 2. Style index (router: "edit this like X")
| Style / creator | Reference folders / IDs | Format file |
|---|---|---|
| NAS Daily / Social Accords story (Matthew No Limits, Our Big Kitchen) | nas-daily, sa-birhan-..., sa-fabian-avi-..., sa-nissim-..., tal-nvidia-israel-2026-12-05 | nas-explainer.md, narrated-stranger-story.md (yt-XNfhCDX_aQE) |
| Montana Tucker / social-accords fast talking head | romeo-montana-refs, instagram-harvest/montanatucker | social-accords.md, talking-head.md, kindness-test.md |
| MD Motivator / The World Sucks kindness test | instagram-harvest/mdmotivator, voiceover-broll-drive-2026-09-28 (KT-1..3), study/2-updated, 3-enhanced-audio, 4-revised | kindness-test.md, giving-things.md |
| Erez fast cut (two cameras) | instagram-harvest/erez.v1 | erez-fast-cut.md |
| Tal POV walk-up (Nissim ~1.5M, pastor, teachers) | Df0i--RRLjG, pov-DeXlBu5R0Tu, pov-DewAic1INGP, pov-hook-ref-2026-11-26, pov-refs2-2026-11-26, pov-extras-2026-11-26 | pov-walk-up.md, pov-meta-glasses.md, pov-kindness.md (DerKqMcIZWC, homeless-day-tal-edit) |
| Tal's own VO + B-roll (VO-1, VO-2) | voiceover-broll-drive-2026-09-28, tal-own-vo-DT77olYDAJI, study/tal-dooreck, tal-dooreck-julius | voiceover-broll.md, voiceover-broll-breakdown.md |
| Travel / Side Quester (Tab) | sidequester-kit (PRIVATE), tab-finished, tal-viral, tal-viral-2026-11-29, ~45 single-ID folders, yt-* long-forms | no-money-travel / -craft / -templates / -recipes / -voiceover / -interaction / -grades / -episodes |
| Country template reels (Aidan, DCB2GfbsCFZ, DR7WUo_iAAh, DRXzUQdkpYA, DRw49dUDE2N, DVi6-vOCPwc, DY9xrzPoJST, DYk_VCsshJA, Dexo.., Deyx.., Dfl6..) | those IDs | country-template-reels.md |
| Aesthetic beat montage / one-take reveal / years recap / move walk | C-0yIm-ykQo, DCJ9miNxCxz, DH579seyGPO, DUJUIrwkpvX; DKfol4cvifn; DPHe1svk772; Qz7yyfet7jQ, DeFGdNVtr97 | aesthetic-beat-montage.md, one-take-reveal-pan.md, years-in-seconds-recap.md, move-one-walk-montage.md |
| Portraits of strangers / quote then burst / name line burst | C8Ijt77Mliq, DdOzBfCoUN1, DfEKzdHCNNu; C-AevfTo_Ma, DVEVY0biK95; C7o8OY9pXuE | portraits-of-strangers.md, quote-then-rich-burst.md, name-line-then-places-burst.md |
| AI story reel (Comma Effect look) | ai-story-reels, ai-stories-2026-11-24, abrahams-daughters-c6, sheikh-musa, arno-mubin, ig-DgK4cCHNUBT, ig-DfMFQO6t4B9 | ai-story-reel.md |
| AI explainer (12-05 batch) | ~16 ig-*-2026-12-05 folders | ai-explainer.md, IMPLEMENTATION-AUDIT.md |
| Podcast clip (DiploAct energy) | podcast-refs-2026-11-23, podcast-edit-refs, podcast-level-refs, refs-2026-11-23b | podcast-clip.md, podcast-rulebook.md |
| Cinematic trailer | cinematic-trailer-XZG1FzyB8DI, vimeo-462366773, yt-5A_4_k1nwzk, DdHYDeaRTLL | cinematic-trailer.md |
| Cut-out host story | copy-refs-2026-11-29 | cutout-host-story.md |
| Talking to camera with effects (creator-stack) | creator-stack-113, DffAyPyBO4r | talking-to-camera-effects.md |
| Captions: yellow / classic / gold italic | caption-yellow-Df8FR3ro9e5, caption-classic-..., caption-gold-italic-animated | pov-meta-glasses.md sec 6; portraits-of-strangers.md; (gold italic: none) |
| Split-screen debate | pov-zoom-emoji-pops | split-debate.md |
| Carousels | storytelling-carousels, social-accords-frank-meeink, jewishbusinessreport-carousel, video-carousel-builders-mideast | accords-story-carousel.md |
| Drew Binsky long-form | yt-* long-forms | no-money-craft.md "Long-form model" |

## 3. Gaps
- Asked-for styles with NO measured reference folder or format rule: Ghost Editor (liked 2026-12-01; only LESSONS.md and REPOS.md mention it, 0 catalogue rows, no format); Dhar Mann / call-someone-you-love (format lives in skills/toolbox/video-editor/references/formats/, outside tal-video-editor/formats, and no reference folder for it); NAS Daily as a creator is covered only by Tal's two Social Accords cuts (nas-daily), not NAS's reels.
- Measured but never turned into a format rule: caption-gold-italic-animated, title-card-jamaica-ghana-2026-11-20, tal-own-reels (20 of 26 member IDs uncited by any format), instagram-harvest (about 52 of 61 members not cited), ig-2026-11-17 (only 9 of 52 have a catalogue row of their own; all 52 are cited, but in one grouped file), podcast-edit-refs, the tal-viral folder (0 of 16 members catalogued).
- Folders with no video yet "measured": 24 have none, so their numbers cannot be re-verified from the file (e.g. ig-Ddg_B1-gXCf, ig-DgGWaDZRkwD, ig-DgfgxCjNsPx all have frames and transcript only).
- 42 catalogue rows are LISTED (never watched) and must not be described.

## 4. Can the model use them at edit time?
- Machine-readable per-reference summaries are weak. Only 1 reference folder holds stats.json files (tal-own-reels, 33 of them, schema: file, dur, resolution, cuts_at_0_20, cuts_per_min, avg_shot_s, band) plus 5 in system/projects/_refs/study. 64 folders hold some measurement file (cuts.txt, shots.json, bands.json, audio.txt). 113 folders have a yt-dlp info.json (uploader, duration, views). 100 have a transcript, 91 a contact sheet or frames.
- Everything else is numbers in prose in references.md (about 110 folders have a cuts/min, shots or wpm figure in nearby text) and in the format files. A router cannot query them without reading 894 lines.
- Proposal: one references.json, one row per reference: {id, creator, style, format[], path, has_video, status, duration_s, cuts_per_min, avg_shot_s, shots, wpm, caption, sources[]}. A draft covering all 138 folders is at system/AUDIT-2026-12-09/references-index.draft.json. Only values found in existing files were used. style is null everywhere because no file carries a clean style tag; the format[] list is the real routing key. key_numbers.source says stats.json (exact) or references.md regex (verify before trusting). Bundles carry bundle_members counts instead of per-member rows; a second pass should explode them.

## 5. Disk
- assets/references total: 7,648 MB (7.47 GB by PowerShell-equivalent file sum). 
- Biggest: instagram-harvest 1305 MB, voiceover-broll-drive-2026-09-28 1251 MB (5 source videos, originals of VO-1/VO-2/KT), tal-own-reels 672, ig-2026-11-17 656, refs-2026-11-23b 486, tab-finished 327, podcast-refs-2026-11-23 303, romeo-montana-refs 276, tal-viral-2026-11-29 184, sidequester-kit 149 (private), ai-story-reels 135, pov-refs2 132. These top 12 are about 5.9 GB. CLAUDE.md says nothing is kept local; these are the candidates, but this audit deletes nothing.

## Per-folder table (138)
Columns: folder | MB | videos | sheet | transcript | measurement files | catalogue status | cited by format
| folder | MB | videos | sheet | transcript | meas. files | catalogue | formats |
|---|---|---|---|---|---|---|---|
| AfEV3OB5Jrk | 103.5 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| C-0yIm-ykQo | 1.0 | 1 | Y | - | 0 | MEASURED | aesthetic-beat-montage.md |
| C-AevfTo_Ma | 6.2 | 1 | Y | - | 0 | MEASURED | quote-then-rich-burst.md |
| C7o8OY9pXuE | 2.2 | 1 | Y | Y | 3 | MEASURED | name-line-then-places-burst.md, no-money-craft.md, no-money-grades.md, no-money-templates. |
| C8Ijt77Mliq | 3.2 | 1 | - | - | 0 | MEASURED | portraits-of-strangers.md |
| DCB2GfbsCFZ | 2.4 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DCJ9miNxCxz | 0.6 | 1 | Y | - | 0 | MEASURED | aesthetic-beat-montage.md |
| DH579seyGPO | 1.4 | 1 | Y | - | 0 | MEASURED | aesthetic-beat-montage.md |
| DHv-7gRt4tm | 0.7 | 1 | - | - | 0 | MEASURED | no-money-templates.md |
| DKfol4cvifn | 0.2 | 1 | - | - | 0 | MEASURED | one-take-reveal-pan.md |
| DPHe1svk772 | 2.6 | 1 | Y | - | 0 | MEASURED | years-in-seconds-recap.md |
| DR7WUo_iAAh | 7.4 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DRXzUQdkpYA | 1.7 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DRmsrIhDrvL | 1.1 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DRw49dUDE2N | 2.4 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DUJUIrwkpvX | 6.1 | 1 | Y | - | 0 | MEASURED | aesthetic-beat-montage.md |
| DUNrX8zkTn6 | 4.2 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DUthF_2j-oP | 3.7 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DV8-j_CDt0m | 1.6 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DVEVY0biK95 | 3.6 | 1 | Y | - | 0 | MEASURED | no-money-templates.md, quote-then-rich-burst.md |
| DVRKn2sjCpi | 1.6 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DVi6-vOCPwc | 6.7 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DWRaq9xEQfd | 1.5 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DWWh0BmDmny | 1.1 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DWbsundjoYM | 1.4 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DWg9EfWj4_l | 2.3 | 1 | - | Y | 0 | MEASURED | ig-refs-2026-11-17.md, no-money-grades.md, no-money-voiceover.md |
| DWjeCATkRig | 1.2 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DX10Xrhs7cW | 4.4 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DY9xrzPoJST | 3.3 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DYk_VCsshJA | 0.5 | 1 | Y | - | 0 | MEASURED | country-template-reels.md |
| DYr9un-O66q | 1.3 | 1 | Y | - | 0 | MEASURED | no-money-grades.md |
| DZV4abXOSrE | 5.7 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| Dc_v5GuTROa | 3.3 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DdHYDeaRTLL | 2.7 | 1 | Y | - | 1 | MEASURED | cinematic-trailer.md, no-money-grades.md |
| DdOzBfCoUN1 | 0.7 | 1 | - | - | 0 | MEASURED | portraits-of-strangers.md |
| DeFGdNVtr97 | 0.7 | 1 | Y | - | 1 | MEASURED | line-above-picture-no-plan.md, move-one-walk-montage.md |
| DeRyrlPRtEo | 3.9 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DerKqMcIZWC | 42.6 | 1 | Y | Y | 0 | MEASURED | pov-kindness.md |
| DexOwL-CtJa | 5.7 | 1 | Y | Y | 3 | MEASURED | country-template-reels.md |
| DeyXUv9uY4k | 1.5 | 1 | Y | - | 0 | MEASURED | country-template-reels.md |
| Df0i--RRLjG | 37.7 | 1 | Y | Y | 3 | MEASURED | pov-walk-up.md |
| DfEKzdHCNNu | 0.7 | 1 | - | - | 0 | MEASURED | portraits-of-strangers.md |
| DfPAhqyKXq2 | 3.4 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DfUCjrqIrTL | 5.5 | 1 | Y | Y | 1 | MEASURED | no-money-voiceover.md |
| DfUsHxmRL6f | 2.1 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DfW-5TIz2QC | 4.2 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| DffAyPyBO4r | 21.4 | 1 | Y | Y | 3 | MEASURED | talking-to-camera-effects.md |
| Dfl6Fw9Mt5a | 0.8 | 1 | Y | - | 0 | MEASURED | country-template-reels.md |
| E_MfrwyIqpo | 28.6 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| Kt4pYz0y8xY | 62.1 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| Qz7yyfet7jQ | 15.7 | 1 | Y | - | 1 | MEASURED | move-one-walk-montage.md |
| UB-F9a3SHiU | 93.2 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| abrahams-daughters-c6-2026-11-25 | 74.5 | 1 | Y | Y | 4 | MEASURED | ai-story-reel.md |
| ai-stories-2026-11-24 | 40.9 | 4 | Y | Y | 12 | MEASURED | ai-story-reel.md, podcast-clip.md |
| ai-story-reels | 134.5 | 45 | Y | - | 0 | MEASURED | ai-story-reel.md |
| arno-mubin-popin-2026-12-05 | 19.2 | 1 | Y | - | 0 | MEASURED | ai-story-reel.md |
| caption-classic-what-makes-you-happy | 0.2 | no | - | - | 0 | MEASURED | portraits-of-strangers.md |
| caption-gold-italic-animated | 0.1 | no | - | - | 0 | MEASURED | NONE |
| caption-yellow-Df8FR3ro9e5 | 47.0 | 1 | Y | Y | 4 | MEASURED | pov-meta-glasses.md, pov-walk-up.md |
| cinematic-trailer-XZG1FzyB8DI | 18.3 | 1 | Y | Y | 1 | MEASURED | cinematic-trailer.md |
| copy-refs-2026-11-29 | 44.0 | 7 | Y | Y | 25 | MEASURED | cutout-host-story.md |
| creator-stack-113 | 0.8 | no | - | - | 0 | MEASURED | talking-to-camera-effects.md |
| homeless-day-tal-edit | 52.0 | 1 | Y | Y | 3 | MEASURED | pov-kindness.md |
| ig-2026-11-17 | 656.4 | 50 | Y | Y | 150 | MEASURED | ig-refs-2026-11-17.md |
| ig-2026-11-21 | 39.5 | 3 | Y | - | 2 | NO | giving-things.md, no-money-voiceover.md |
| ig-2026-11-27 | 41.4 | 5 | Y | Y | 15 | MEASURED | this-is-me-from-zero.md |
| ig-DS-Viv5jv9Z-2026-12-05 | 18.0 | 1 | Y | Y | 1 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-story-reel.md |
| ig-DaxyCl-kjV3 | 5.5 | 1 | Y | Y | 0 | MEASURED | podcast-clip.md |
| ig-Dd3wxLQttl0 | 3.4 | 1 | Y | Y | 0 | MEASURED | ai-story-reel.md |
| ig-DdDvS3ZC1gg-2026-12-05 | 6.8 | 1 | Y | Y | 2 | MEASURED | ai-explainer.md |
| ig-DdbcjHet2Bo | 3.3 | 1 | Y | Y | 0 | MEASURED | ai-story-reel.md |
| ig-Ddg_B1-gXCf-2026-12-05 | 0.1 | no | - | Y | 0 | MEASURED | voiceover-broll.md |
| ig-De9Mk8GphXi-2026-12-05 | 19.6 | 1 | - | Y | 2 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-explainer.md |
| ig-DeZAw23S31i-2026-12-05 | 1.7 | no | Y | Y | 1 | MENTIONED | ai-explainer.md |
| ig-DeoY3BsSaH--2026-12-05 | 1.8 | no | Y | Y | 1 | MEASURED | ai-explainer.md |
| ig-Dez7Jh-smFp-2026-12-05 | 14.8 | 1 | Y | Y | 2 | MENTIONED | ai-explainer.md |
| ig-DezNk6biQ5d | 11.9 | 1 | Y | Y | 0 | MEASURED | podcast-clip.md |
| ig-DfFHYOJtB9y-2026-12-05 | 6.2 | 1 | Y | Y | 2 | MENTIONED | IMPLEMENTATION-AUDIT.md, ai-explainer.md |
| ig-DfFZ1E8ufOG-2026-12-05 | 2.1 | no | Y | Y | 2 | MENTIONED | ai-explainer.md |
| ig-DfIkFJ-oR6S | 6.1 | 1 | Y | Y | 0 | MEASURED | podcast-clip.md |
| ig-DfLPQ-9kXWe | 15.5 | 1 | Y | Y | 0 | MEASURED | podcast-clip.md |
| ig-DfMFQO6t4B9 | 3.5 | 1 | Y | Y | 0 | MEASURED | ai-story-reel.md |
| ig-DfPxxvsSp6E-2026-12-05 | 12.1 | 1 | - | Y | 0 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-explainer.md |
| ig-Dfo4Qn5Ce2t-2026-12-05 | 10.1 | 1 | Y | Y | 2 | MENTIONED | ai-explainer.md |
| ig-DfwmvCkydzn-2026-12-05 | 11.8 | 1 | Y | Y | 1 | MEASURED | ai-explainer.md |
| ig-DgGWaDZRkwD-2026-12-05 | 10.2 | no | Y | Y | 3 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-explainer.md |
| ig-DgK4cCHNUBT-2026-11-25 | 17.4 | 1 | Y | Y | 1 | MEASURED | ai-story-reel.md |
| ig-DgKb-8QySub-2026-12-05 | 1.7 | no | Y | Y | 1 | MENTIONED | ai-explainer.md |
| ig-DgLqSBnuVA5-2026-12-05 | 27.5 | 1 | Y | Y | 1 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-story-reel.md |
| ig-DgS9LxSiwSI-2026-12-05 | 11.0 | 1 | Y | Y | 1 | MEASURED | ai-explainer.md |
| ig-DgXGYZGyTVH-2026-12-05 | 1.9 | no | Y | Y | 1 | MENTIONED | ai-explainer.md |
| ig-DgaoGGrx6Z1-2026-12-05 | 6.9 | 1 | Y | Y | 2 | MENTIONED | ai-explainer.md |
| ig-DgfgxCjNsPx-2026-12-05 | 3.6 | no | Y | Y | 1 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-explainer.md |
| ig-DghtN6QtY6d-2026-12-05 | 15.5 | 1 | Y | Y | 1 | MEASURED | ai-explainer.md |
| ig-DgiZ-6vJgw3-2026-12-05 | 11.8 | 1 | Y | Y | 1 | MEASURED | IMPLEMENTATION-AUDIT.md, ai-explainer.md |
| instagram-harvest | 1305.0 | 62 | Y | Y | 15 | NO | erez-fast-cut.md, no-money-recipes.md, pov-walk-up.md |
| jewishbusinessreport-carousel | 1.5 | no | - | - | 0 | MEASURED | accords-story-carousel.md |
| nas-daily | 43.3 | 2 | - | - | 0 | MEASURED | nas-explainer.md |
| openart-prompts-2026-11-24 | 0.0 | no | - | - | 0 | NO | NONE |
| podcast-edit-refs-2026-11-26 | 52.1 | 10 | - | Y | 5 | MEASURED | podcast-clip.md, podcast-rulebook.md |
| podcast-level-refs-2026-11-26 | 29.3 | 3 | Y | Y | 10 | MEASURED | podcast-clip.md |
| podcast-refs-2026-11-23 | 302.7 | 25 | Y | Y | 93 | MENTIONED | ai-story-reel.md, podcast-clip.md |
| pov-DeXlBu5R0Tu | 51.2 | 1 | Y | Y | 4 | MENTIONED | pov-walk-up.md |
| pov-DewAic1INGP | 12.2 | 1 | Y | Y | 4 | MENTIONED | pov-walk-up.md |
| pov-extras-2026-11-26 | 33.6 | 3 | Y | Y | 9 | MEASURED | nas-explainer.md, pov-walk-up.md |
| pov-hook-ref-2026-11-26 | 13.7 | 1 | Y | Y | 3 | NO | pov-walk-up.md |
| pov-refs2-2026-11-26 | 131.8 | 4 | Y | Y | 16 | NO | pov-walk-up.md |
| pov-zoom-emoji-pops | 33.8 | 2 | Y | - | 0 | MEASURED | split-debate.md |
| refs-2026-11-23b | 486.4 | 16 | Y | Y | 69 | MEASURED | ai-story-reel.md, podcast-clip.md |
| romeo-montana-refs | 275.7 | 5 | Y | Y | 5 | MENTIONED | kindness-test.md |
| sa-birhan-all-jews-white-2026-12-05 | 2.1 | no | Y | Y | 1 | MEASURED | nas-explainer.md |
| sa-fabian-avi-ig-DeDBrNIosDd-2026-12-05 | 0.8 | no | Y | Y | 1 | MEASURED | nas-explainer.md |
| sa-nissim-ig-DfXceQEiWTw-2026-12-05 | 1.8 | no | Y | Y | 1 | MENTIONED | nas-explainer.md |
| sheikh-musa-2026-11-24 | 0.5 | no | - | - | 0 | MEASURED | ai-story-reel.md |
| sidequester-kit | 148.8 | no | - | Y | 0 | MEASURED | no-money-episodes.md, no-money-templates.md, no-money-travel.md, pov-walk-up.md |
| social-accords-frank-meeink | 3.2 | no | - | - | 0 | MEASURED | accords-story-carousel.md |
| storytelling-carousels-2026-11-23 | 1.2 | no | - | - | 0 | MEASURED | accords-story-carousel.md |
| tab-finished | 327.3 | 13 | Y | Y | 2 | MEASURED | no-money-interaction.md, no-money-voiceover.md |
| tal-nvidia-israel-2026-12-05 | 0.5 | no | Y | Y | 1 | MENTIONED | nas-explainer.md |
| tal-own-reels | 671.5 | 27 | Y | Y | 33 | NO | NONE |
| tal-own-vo-DT77olYDAJI | 48.5 | 1 | Y | Y | 3 | MEASURED | no-money-voiceover.md |
| tal-viral | 100.0 | 16 | - | - | 0 | MEASURED | no-money-interaction.md, pov-meta-glasses.md |
| tal-viral-2026-11-29 | 184.3 | 3 | Y | Y | 0 | MEASURED | no-money-interaction.md, pov-meta-glasses.md |
| tiktok-aidan-7693943349891304717 | 2.3 | 1 | Y | Y | 3 | NO | NONE |
| title-card-jamaica-ghana-2026-11-20 | 5.8 | no | - | - | 0 | MEASURED | NONE |
| video-carousel-builders-mideast | 0.8 | no | - | - | 0 | NO | accords-story-carousel.md |
| vimeo-462366773 | 30.5 | 1 | Y | - | 0 | MEASURED | cinematic-trailer.md |
| voiceover-broll-drive-2026-09-28 | 1251.4 | 5 | - | - | 0 | MENTIONED | kindness-test.md, voiceover-broll.md |
| youtube-longform | 1.3 | no | Y | Y | 0 | NO | NONE |
| yt-0e3GPea1Tyg | 25.3 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
| yt-5A_4_k1nwzk | 30.5 | 1 | Y | Y | 0 | MEASURED | cinematic-trailer.md |
| yt-DhquWR68ARU | 5.5 | 1 | Y | Y | 0 | MEASURED | no-money-voiceover.md |
| yt-Eg16loquTyk | 5.8 | 1 | Y | Y | 1 | MEASURED | no-money-voiceover.md |
| yt-XNfhCDX_aQE | 25.3 | 1 | Y | Y | 0 | MEASURED | narrated-stranger-story.md |
| yt-YlvcFJOE-OE | 4.3 | 1 | - | - | 0 | MEASURED | no-money-voiceover.md |
| yt-cnmS5H2Lwiw | 8.6 | 1 | Y | Y | 1 | MEASURED | no-money-voiceover.md |
| yt-fudHDyirZeY | 6.2 | 1 | Y | Y | 0 | MEASURED | no-money-voiceover.md |
| yt-jZlWScl9wS8 | 28.2 | 1 | - | Y | 0 | MEASURED | no-money-voiceover.md |
