# THE COUSCOUS CHAMPIONS - an Israeli chef and a Palestinian-Italian chef - AI explainer V1 (2026-12-12)

Tal, 2026-12-12: sent ynet's Instagram post (ynetglobal, Dg0hycnIyM_) - "Make an explainer also about this".
Format: `formats/ai-explainer.md` / `ai-story-reel.md` (a story of two people), ai-story-kit, 40-50 s, George 1.1.
Warm, never political. House rule: **no Palestinian flag graphic** (LESSONS 290) - words and real footage only; Italy (and the
festival's Sicily map) may get a map/flag.

## SCRIPT
- h1: An Israeli chef and a Palestinian-Italian chef just won a world cooking championship. Together.
- h2: It all started with tahini.
- n1: At Sicily's Cous Cous Fest, where chefs from around the world compete, Tze'ela Rubinstein was randomly assigned to help Shadi Hasboun.
- n2: He needed tahini. He asked her to make it, because he trusted her.
- n3: She grew up in Israel and has lived in Tuscany for twenty-six years. His father is Palestinian, and he grew up in the West Bank.
- n4: This September, they cooked as one team, and won.
- n5: Their dish was called "The Taste of the Other": watermelon instead of tomato, sumac, pine nuts, and kubbeh made with couscous.
- n6: Not everyone liked it. People in both their communities asked why, especially now.
- n7: Tze'ela -> quote card: "Change can only happen when we make the effort to humanise the other."
- n8: Shadi -> quote card: "Peace is possible between people, between one person and another."
- n9: A world championship, and a friendship that survived a war. And it all started with tahini.
- end: thesocialaccords.org (gold), 1 s outro.

## FACT LEDGER
| claim | source |
|---|---|
| won the Cous Cous Fest world championship in San Vito Lo Capo, Sicily, "in September" (year not stated; ynet Dec 2026 -> 2026, the festival's 29th edition ran 18-27 Sep 2026) | ynetnews.com/food/article/hkr13rzemx (Noga Shavit-Raz); italia.it festival listing |
| "It all started with tahini."; "I was randomly assigned to help Shadi in the kitchen"; he asked her to make tahini because he trusted her | ynet |
| she, 59, moved to Tuscany 26 years ago; Cooking in Toscana; lives in Lucca | ynet |
| he: born in Italy to a Palestinian father and an Italian mother, grew up in the West Bank, family back to Italy 1991; Arezzo-based | Hyphen (1 Oct 2024); The Ethicalist (Nov 2024) - NOT "Palestinian-born" |
| dish "The Taste of the Other": panzanella + fattoush, watermelon for tomato, rind for cucumber, lemon, sumac, raisins, pine nuts, kubbeh made with couscous | ynet |
| "Not everyone welcomed our collaboration"; Jewish community members asked "why ... at this particular time"; he faced tough questions from family, friends, community | ynet |
| "Change can only happen when we make the effort to humanise the other." (Rubinstein) | Hyphen 2024 |
| "Peace is possible between people, between one person and another." (Hasbun) | The Ethicalist 2024 |
| "friendship has endured through war and political divisions" | ynetglobal Instagram caption |
| 2024: neither reached the final; separate teams (Israel / Palestine) | Hyphen, The Ethicalist - the win is a later edition |
Unconfirmed / left out: team name "Cous Cous Fest United" (URL slug only), "fried croquette", Bethlehem, his restaurant's name,
"met three years ago" (conflicts with 2024 accounts), audience size.
Rights: ynet photo, festival/TV footage are third party, not cleared, credited.

## BUILD V1 (2026-12-12, builder) - `v1/story.py`, render-ready, NOT rendered
Voiced lines = the SCRIPT above word for word (George 1.1). Read-back of the finished voice (Groq, per segment) matches every line;
Groq hears "Tze'ela" as "Zeyla" and "Hasboun" as "Hasbown" (the TTS pronunciation; listen once). n7 / n8 are voiced as the quote only
(no "she says"): the quote card shows the chef's photo and name from the first frame, so the card carries the attribution.
On-screen spelling: **Shady Hasbun** (his own site chefshady.it, the arezzo24 / La Nazione articles and ynet's own photo captions use it;
the narration line keeps the script's "Shadi Hasboun" - same sound). Tze'ela = ynet's spelling.
No fact changed. The pictures add no claim beyond the ledger (map labels Lucca = her home, Arezzo = his, both in the ledger).

### Picture sources (nothing cleared; every one credited on screen)
| file in v1 | what | source |
|---|---|---|
| p_holddish.jpg | both chefs holding the winning plate, night, San Vito | ynet article photo "Courtesy Cous Cous Fest" (`ynet-pic1.yit.co.il/picserver6/wcm_upload/2026/12/05/B111Aogzeml/1s.jpg`); the same moment as ynetglobal's Instagram post Dg0hycnIyM_ (an image post - yt-dlp: "no video"; the embed page carries no media, so the ynet file is used) |
| p_plate.jpg | the plate "WORLD CHAMPIONSHIP COUSCOUS FEST 2026 UNITED" with the dish | ynet, Courtesy Cous Cous Fest (`.../HJWW0jeGeXl/...`) |
| p_dish.jpg | "The Taste of the Other", close | ynet, Courtesy Cous Cous Fest (`.../SkrZAiezlXx/...`) |
| p_tz_kitchen (used inside q_tzeela.mp4) | Tze'ela in her kitchen | ynet, Courtesy (`.../HJzZCjeMxXl/...`) |
| p_tz_toscana.jpg | Tze'ela in her Cooking in Toscana apron (cropped so her husband Mauro is out of frame - he must not read as Shady) | ynet, Courtesy (`.../SJIZAjlGl7e/...`) |
| p_tz_class.jpg | Tze'ela teaching a cooking class, laughing | cookingintoscana.it (`wp-content/uploads/2015/02/IMG_5032.jpg`) |
| p_cc2/4/5/7/8/9/11/13, p_both, p_sh_show | the 2026 festival: on stage with the trophies, the dish, the San Vito rooftop, Shady's selfie with the crowd, Shady's Dec 2026 cooking show | arezzo24.net article "Lo chef di Arezzo Shady Hasbun vince il Cous Cous Fest ..." (`wp-content/uploads/Shady_cous-cous-N.jpeg`, `2026/11/Chef-Shady-Shady-Hasbun-e-Tzeela-Rubinstein-1.jpg`, `2026/12/Chef-Shady-Cooking-Show-Sicilia-1.jpg`) |
| p_corr.jpg | both with the trophy jugs | corriere.it/cook, 29 Sep 2026 (`dimages2.corriereobjects.it/uploads/2026/09/29/6abba7194595f.jpeg`) |
| p_sh_tv.jpg, cs12 (inside q_shady.mp4) | Shady on a TV kitchen set; Shady portrait | chefshady.it (`wp-content/uploads/2025/05/Chef-Shady-Gallery-8-scaled.jpg`, `2025/06/Chef-Shady-Gallery-12-2048x1365.jpg`) |
| p_hands.jpg | hands rolling couscous | repubblica.it/il-gusto, 11 Sep 2026 (`repstatic.it/content/contenthub/img/2026/09/11/121100852-...jpg`) |
| c_watermelon, c_sumac, c_pine, c_tahini, c_tahini_b, c_lucca, c_sanvito | ingredient and place photos | Wikimedia Commons: Sliced Watermelon (Harsha K R, CC BY-SA 2.0); Sumac.jpg (Webaware, CC BY-SA 3.0); Siberian pine nuts-1 (Eugene Zelenko, CC BY-SA 4.0); Tahina.JPG (Gilabrand, CC BY-SA 3.0); Tahini with oil (Miansari66, CC0); 02 Lucca seen from Torre Guinigi (Myrabella, CC BY-SA 3.0); San Vito Lo Capo view (Mateusz Giełczyński, CC BY 3.0) |
| fbw_stage / fbw_sparkA / fbw_sparkB | the 2026 final on stage; the sparklers when Cous Cous Fest United won | Cous Cous Fest's own Facebook video, 26 Sep 2026, "Vince il Cous Cous Fest 2026 la squadra Cous Cous Fest United!" (facebook.com/CousCousFest/videos/1383483033993703), 1080x1920, one phone take |
| ra_street / ra_chef / ra_plate / ra_cous / ra_aerial | the festival street sign, the competition kitchen, couscous close, San Vito Lo Capo from the hill | RAI TGR Sicilia "Torna il Cous Cous Fest a San Vito Lo Capo", 18 Sep 2026 (rainews.it/tgr/sicilia/video/2026/09/cous-cous-festival-a57b83bb-...), 768x432, cropped to 16:9 strips clear of the TGR bug |
| geo SICILY / TUSCANY | Italy in gold, zoom to San Vito Lo Capo / Lucca + Arezzo, Italy's flag sticker | tools/geomap.py (Natural Earth, public domain) |
| q_tzeela.mp4 / q_shady.mp4 | quote cards: SA yellow, the real photo in a white print, name, the quote word by word on the voice | v1/make_cards.py (quotes: Hyphen 2024; The Ethicalist 2024) |
| p_end.jpg | "thesocialaccords.org" in SA gold over the hook's stage photo (a24 cc4) | v1/make_cards.py |
| paper.jpg + wcard:#FACC27 | yellow word cards ("This September", "Not everyone liked it", "and he grew up in the West Bank", the dish name) | kit |
Not used, on purpose: arezzo24 / La Nazione photos of Shady from 2022 (apron and plate read "PALESTINA" - a national label, and the wrong
year); ynet's photo of Tze'ela with her husband uncropped; RAI interview shots (TGR mics); every crowd shot on the "asked why" line.
Could not get: the festival website (couscousfest.it refuses automated clients), YouTube (bot check - not attempted around), TP24 /
local-TV video, any footage of the two cooking together on stage, Hyphen's 2024 photos (search rate-limited). The Instagram post's image
is the ynet photo (same moment, same credit).
Music: "Adeus Joao" (acoustic bossa guitar, titled no-copyright / royalty-free - licence not verified), Tal's Drive library Jazz/.
Gate (pre-render, 2026-12-12): engine 58.56 s, 47 shots = 48/min, shortest 0.36 s, 56 captions, longest pause 0.22 s, no WARNING;
inpoints.py flagged 0; jscheck parses; no HDR source (all bt709 / untagged SDR); 0 caption overlaps; musicshape voice-over-bed worst
11.2 dB (n4, the "and won" lift); read-back of voice.wav = the script. Queued in ai-story-kit/_renderqueue.txt.
