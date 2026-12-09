# Nicholas Winton: "669 children. He didn't talk about it for 50 years." (V1, NOT RENDERED)

REAL-IMAGE STORY (format B): George narrator (`JBFqnCBsd6RMkjVDRZzb`, speed 1.1) + Winton's own voice (CBS 60 Minutes, 2014)
+ the real BBC *That's Life!* studio moment (1988) as the turn. `LOOK = "deploy"`. Series: HUMANITY WITHOUT BORDERS.
Built with `engine.py`: **71.6 s** (voice ends 71.20 + 0.4 s; the gold SA outro joins after render), 23 shots, 74 captions, jscheck passes.
Real voices: Winton 21.7 s + Esther Rantzen/studio 13.2 s = 35 s of 71 (49%). **No AI shots.**

Narration pauses over 0.3 s were cut to about 0.22 s (originals kept as `vo/orig_*.wav`; tool: `shortpause.py` in the session scratchpad).
If `vo/n*.wav` are deleted, voice.py makes fresh takes with the pauses (about 2.5 s longer).

## Sources of picture and sound
- **M** = "Saving the children from the Holocaust | 60 Minutes Archive", official CBS *60 Minutes* channel, YouTube `AKe0SMPzIVQ`
  (1920x1080, "60 MINUTES OVERTIME" bug bottom-left: every crop avoids it). `A:/CLAUDE WORK/nicholas-winton/AKe0SMPzIVQ.mp4`
- **T** = "BBC TV's That's Life - Nicholas Winton - 28/02/1988 and 03/07/1988", channel "That's Life!", YouTube `zcGKvkjlDME`
  (1280x720, 4:3 picture, BBC bug top-left: every crop avoids it). `A:/CLAUDE WORK/nicholas-winton/zcGKvkjlDME.mp4`
- Transcripts with word times (Groq whisper-large-v3): `A:/CLAUDE WORK/nicholas-winton/*.seg.txt`, `*.groq.json`. Frame sheets: `sheets/`.

## Script
| seg | who | line | source time | picture |
|---|---|---|---|---|
| h1 | narrator | Nicholas Winton saved 669 children from the Nazis. | | M archive film: young Winton (100.3), then the boy in his arms (103.4) + big **669** |
| h2 | narrator | Then he barely told anyone, for fifty years. | | T Feb 1988: Winton wipes his eyes (381.4) + big **50** on "fifty" |
| b0 | WINTON | "I didn't really keep it secret. I just didn't talk about it." | M 654.50-657.85 | his face, name tag |
| n1 | narrator | December 1938. A young London stockbroker skipped a ski trip, and went to Prague. Refugee parents there were desperate to get their children out. | | M Charles Bridge film; AP 1938 photo; `geo:PRAGUE` (Czechia lit gold); M archive families |
| b2 | WINTON | "I work on the motto that if something's not impossible, there must be a way of doing it." | M 135.30-141.70 | his face |
| n2 | narrator | With a few volunteers, he found a British family for every child. When the papers ran late, he had them forged. | | M children's photo sheets; M a child's travel document |
| n3 | narrator | From March 1939, the trains he organised carried them across Europe, to London. | | Prague station memorial (Commons); route map Prague to London over the Liverpool Street memorial |
| n4 | narrator | In 1988, his wife found his old scrapbook in the attic. The BBC show That's Life went looking for his children, and sat him in the audience. | | T scrapbook opened (116.0), page with his photo (118.4), the list (139.2), Winton in the audience (601.9) |
| t2 | ESTHER RANTZEN (TURN) | "Can I ask, is there anyone in our audience tonight who owes their life to Nicholas Winton? If so, could you stand up, please?" ... "Mr Winton, would you like to turn around?" | T 603.85-617.00 (July 1988) | the real studio: Winton close, then the audience standing around him |
| b3 | WINTON (END) | "I suppose it was the most emotional moment of my life, suddenly being confronted with all these children who weren't by any means children anymore." | M 720.25-732.15 | 1988 Winton (60M's own cutaway) into his 2014 face; on "children" the people he saved (T 625.6); back to his face |
| end | | 0.4 s: a man from the standing audience greets Winton, then the gold SA outro | | T 621.6 (`v_greet`, new shot: no repeated picture) |

Every bite starts on its first word and ends after its last (checked in `words.json`): b0 "I ... about it.", b2 "I work ... doing it.",
t2 "Can I ask ... turn around?" + 1.5 s of the audience standing, b3 "I suppose ... anymore." (cut before the interviewer's "No, they weren't").

## Fact ledger
| fact | source |
|---|---|
| 669 children | Wikipedia "Nicholas Winton" ("found homes in Britain for 669 children"); 60 Minutes (M 15-21). *That's Life!* in 1988 said 664 (T 105, 585): the film follows the later, standard figure |
| barely told anyone for ~50 years | Wikipedia ("unknown and unnoticed ... for nearly 50 years"; he did mention it in 1954 election material, hence "barely"); M 54-61, 648-656; his own bite b0 |
| December 1938, skipped a ski trip, went to Prague | Wikipedia ("Shortly before Christmas 1938 ... planning ... a skiing holiday ... decided instead to visit Prague") |
| young London stockbroker | Wikipedia (stockbroker, born 1909 = 29); M 99-107 ("a 29-year-old Londoner") |
| parents desperate to get children out | his own words M 108-120 and T 68-72 ("desperate parents kept begging me to save their children") |
| a few volunteers | Wikipedia (Chadwick, Warriner, Wellington, Rowntree, the Sharps; "a group effort"); M 284-287 ("the staff were all volunteers") |
| a British family for every child | Wikipedia (Britain required a place to stay and a GBP 50 warranty per child); M 318-327 |
| papers forged when they ran late | M 328-337 ("British authorities were slow in issuing travel documents. So Winton started having them forged"); T 79-82 ("Sometimes we had to make fake permits") |
| from March 1939, trains to London | M 355-360 (first 20 children left Prague 14 March 1939), M 469-485 (trains through Germany to Holland, ferry, train to London); Jewish News obituary (14 March 1939) |
| 1988, wife found the scrapbook in the attic | Wikipedia ("in 1988 his wife found a detailed scrapbook in their attic") |
| That's Life went looking for the children; he sat in the audience | T 0-14 ("joining them in a hunt for 600 children"), T 596-602; Wikipedia ("invited as a member of the audience") |
| the audience stood | T 603-620 (follow-up programme, 3 July 1988 per the upload's title); Wikipedia ("more than two dozen people surrounding Winton rose") |
| he was 105 in the 60 Minutes interview | M 124-128 ("he's 105 years old"); the bite credit says AGED 105 |

## Pictures
| shots | file | source / credit on screen |
|---|---|---|
| h1 | v_win, v_boy | archive film via CBS 60 Minutes (M 100.3-106.9). Date and place not stated by CBS; the AP photo of 1938 shows the same moment |
| h2 | v_hank | BBC That's Life!, Feb 1988 (T 381.4) |
| n1 | v_prague | archive film of Charles Bridge, Prague, via CBS (M 356.1) |
| n1 | winton-ap-1938.jpg | Associated Press 1938, public domain per Commons (`Nicholas Winton (1909-2015) in 1938 by the Associated Press.jpg`) |
| n1 | geo:PRAGUE | vector map, Natural Earth |
| n1 | v_parents | archive film via CBS (M 91.0); CBS shows it in the Prague 1938-39 passage but does not date or place it, so the credit says only ARCHIVE FILM |
| n2 | v_photos, v_doc | the children's photo sheets and a child's British travel document, via CBS (M 325.3, 333.4). The document is NOT claimed to be a forged one; the credit names it only |
| n3 | prague-memorial.jpg | Flor Kent's 2009 statue, Prague main station; Luděk Kovář, CC BY-SA 3.0 (credit says 2009) |
| n3 | fur-das-kind.jpg + route map | Kindertransport memorial, Liverpool Street; Loco Steve, CC BY-SA 2.0. The map line is straight; the real route ran via Germany, the Netherlands and a ferry |
| n4, t2, b3, end | v_book, v_page, v_list, v_seat, b_t2_0, v_faces | BBC That's Life!, 1988 |
| b0, b2, b3 | his bites | CBS 60 Minutes, 2014 |

## Unverified / honest notes
- **Two different episodes.** The scrapbook and the tears (h2) are from February 1988; the standing audience (t2) is the July 1988 follow-up.
  The narration never says it was one night. Whether Winton knew in July that the audience was full of "his" children is not established
  (60 Minutes says he had no idea; Wikipedia only says he was in the audience again), so the film does not claim surprise.
- "the trains **he organised**": Winton ran the London side; he spent about three weeks in Prague and Trevor Chadwick and others ran the
  Prague end (Wikipedia). "With a few volunteers" is there for that reason.
- 669 vs 664 (That's Life! in 1988). The film says 669.
- The archive film in the hook: undated by CBS; matched to the AP 1938 photo by eye only.
- Music: the engine's flat `sfx/music_lo.wav` bed. The guide wants it silent before the turn (t2) and under the last line (b3): not possible in
  `engine.py` today (see report).

## Rights
- CBS 60 Minutes footage (Winton's bites, archive film, documents) and BBC That's Life! footage are **copyrighted and not cleared**.
- The "That's Life!" YouTube channel's relation to the BBC is **not established** (uploaded 2025-11-28; it may be a fan archive).
- Commons photos: AP 1938 public domain per Commons; the two memorial photos are CC BY-SA (credited on screen, share-alike applies).
