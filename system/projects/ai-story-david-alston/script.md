# DAVID ALSTON - "This is what a true hero looks like" - AI story V1 (2026-12-12)

Tal, 2026-12-12: *"David Alston I think that's the hero that saved all the people. So maybe we can make a video ...
implementing him and talking about how this is what true like a hero is. We need to fight against extremism on all forms."*

**What is and isn't confirmed (Tal believed he stopped the attacker):** police say an unnamed "armed individual who observed
the shooting" shot the gunman, and police chief Jeffrey Norman called THAT person's actions "heroic". No official has said
that was Alston. Only an AP photo caption says he shot the gunman; the AP article body, NBC and the Islamic Society's leaders
("did not know if he was the person who shot the suspect") do not. WISN even reports one victim may have been a worshipper.
=> The video NEVER says he stopped/shot the attacker or "saved everyone". It says what is sourced: he stood guard as a
volunteer, he was killed, the imam says he "courageously defended" the community, his friend calls him "my hero".
The attacker is never named or shown.

Format: `formats/ai-story-reel.md` (a person's story; ai-story-kit), 35-45 s, kit narrator (George, 1.1). Ends on Tal's line.

## SCRIPT
- h1: He was twenty-one. On Friday, he stood guard outside a mosque in Milwaukee, so others could pray.
- h2: His name was David Alston. At the mosque, they called him Dawud.
- n1: He studied Islam in Egypt for two years. He wanted to be a vet. He loved fishing and basketball.
- n2: He drove up on weekends to volunteer: feeding the needy, keeping people safe.
- n3: When a gunman wearing a swastika opened fire during prayers, David was killed.
- n4: The imam says he courageously defended his community. His friend puts it simply:  -> card/quote "He was a hero, my hero."
- n5: In one day, people raised more than 180,000 dollars for his family.
- n6: This is what a true hero looks like. We must fight extremism in all its forms.   (Tal's words)
- end: thesocialaccords.org (gold), 1 s outro.

## FACT LEDGER
| claim | source |
|---|---|
| 21; volunteer security guard; one of several guards | Milwaukee County ME via NBC; AP (Sun-Times/WBEZ) |
| "also went by Dawud, which is an Arabic version of David" | NBC (Islamic Society of Milwaukee leaders) |
| studied Islam in Egypt two years, aspiring veterinarian, loved fishing and basketball | AP (friend Amaru Mahdi) |
| drove up from Chicago on weekends to volunteer | NBC (aunt Rokiyyah Scarborough, WTMJ) |
| charity work, "feeding the needy" | AP (Salah Sarsour, Islamic Society of Milwaukee president) |
| swastika on the attacker's armor; opened fire during Friday prayers; targeted attack | NBC, AP, Wikipedia (police chief Norman) |
| imam's letter: Alston "courageously defended" the community | NBC (Imam Mohamed Camara) |
| "He was a hero, my hero." | AP (Amaru Mahdi) |
| fundraiser by the Da'wa Center: more than $180,000 as of late Friday | NBC |
| hometown: AP "of Aurora"; aunt "from Chicago" - script names neither | conflict, left out |
| stepson/son of an imam - unresolved | left out |

Rights: news footage/photos are third party, not cleared, credited on screen.

## V1 AS BUILT (2026-12-12) - v1/story.py, 49.0 s + 1 s outro (target 35-45: the narration alone is 41.8 s at George 1.1)
Narration exactly as the SCRIPT above, with two voicing changes only: n4 READS the quote ("His friend puts it simply: He was a hero,
my hero.") over the quote card; n5 types the number as "one hundred and eighty thousand dollars" (reads back "$180,000").
Inner pauses over 0.32 s tightened to 0.28 s (originals v1/vo/_orig). Real voices (on camera, in sync, edges measured in the RMS):
- bE1 after h2 - Elliot, worshipper (TMJ4 / Ben Jordan reel, assets/references/ig-Dg1BZDEB6FF, 4.19-5.95): "You know, I knew Dawood
  personally." (He says "Dawood"; the narration's "they called him Dawud" is NBC's - Elliot's bite is how the community said it.)
- bA after n2 - his aunt (TMJ4 News 11 Dec 2026, youtube pqst6UWjfEs 32.49-35.60): "He's a person that likes to help people and be
  there for people."
- bE2 after n4 - Elliot (13.37-14.53): "He meant a lot to this community." (cut in a 40 ms dip before "Everybody" - the tightest edge)
Read-back of voice.wav (v1/_readback.txt) matches the script.

### Pictures (nothing cleared; credited on screen)
| seg | picture | source | credit |
|---|---|---|---|
| h1, h2 (z1.6 on the name), n6 | DAVID ALSTON - the family photo ABC7 aired (keffiyeh, outside the center) | ABC7 12 Dec 2026, youtube 6qDKs9O5adY 62.70-66.10; ABC7's own credit "LEROY SCARBOROUGH" (his uncle, per FOX6) and narration "21-year-old security guard David Alston" | DAVID ALSTON · FAMILY PHOTO VIA ABC7 |
| h1, h2, n2 | drone onto the MILWAUKEE ISLAMIC DAWAH CENTER sign | FOX6 News Milwaukee, youtube ipu2hywXIt8 52-61 | MILWAUKEE · FOX6 NEWS |
| h1, n5 | the center's sign at night, police lights | WISN 12 News, youtube oyiTP843e_I | MILWAUKEE · WISN 12 NEWS |
| h1 | vector map, Wisconsin lit, MILWAUKEE + US flag | kit geomap | - |
| h1, n5 | men at prayer (a Wisconsin mosque, Oshkosh - NOT the Da'wa Center) | NBC 26, youtube CWYlsxrIhQE 48.60-53.78 | OSHKOSH, WIS. · NBC 26 |
| n1 | a Quran on its stand (Oshkosh) | NBC 26, 27.95-30.98 | OSHKOSH, WIS. · NBC 26 |
| n1 | vector map, Egypt lit + Egypt flag (flagcdn) | kit geomap | - |
| n1 | a vet examining a dog; a fisherman (silhouette); a basketball going into a hoop - ILLUSTRATIVE, not his | Wikimedia Commons: Shixart1985 CC BY 2.0 (x2), Nahid Hossain CC BY-SA 3.0 (C:/Users/taldo/claude-work/david-alston/raw/_credits.tsv) | ILLUSTRATIVE · AUTHOR / WIKIMEDIA COMMONS, licence |
| n2, n3 | the street, police line, police tape | FOX6 (ipu2hywXIt8, 7sEUnyYCfDk) | MILWAUKEE · FOX6 NEWS |
| n3, n4 | women embracing at the tape; people gathered near the center | FOX6 | MILWAUKEE · FOX6 NEWS |
| n4 | quote card (SA yellow) "He was a hero, my hero." | Amaru Mahdi via AP | AMARU MAHDI, HIS FRIEND · VIA AP |
| n5 | the mosque's donation box (Oshkosh) - illustrative of giving; the money was an online fundraiser | NBC 26, 62.70-66.10 | OSHKOSH, WIS. · NBC 26 |
| n5 | number card "more than $180,000" (SA yellow) | designed | - |
| n6 + end | thesocialaccords.org homepage + "thesocialaccords.org" in gold #FACC27 | headless Chrome screenshot 2026-12-12 (from the Milwaukee explainer) | THESOCIALACCORDS.ORG |
Not found: any photo of him studying, fishing, playing basketball or volunteering; any footage of the imam or of Amaru Mahdi.
Music: Jordy / Eternal Sunshine theme (Tal's Drive library, pickmusic.py from 0 s), gentle piano; low under n3 and the bites, 0.4 s
gap before n6, held at -2.5 dB there (the track swells by itself), dead stop on the last word. Voice over bed worst 10.9 dB (n6).
IMPACTS off; engine.py always adds one impact at the first non-hook segment (here 10.21 s, Elliot's first bite).
