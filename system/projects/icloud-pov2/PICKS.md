# iCloud POV picks — 2026-11-26 (prepared for the POV editing session)

Tal, 2026-11-26: "understand which clips you want to use and when, and cut them out, and then make sure you download them not in HDR."

## Where everything is
- `med/` — iCloud's low-res copies (selection only, never for the final).
- `tr/<IMG>.json` — Groq whisper-large-v3 transcripts, segments + WORD timings, of the med files (same timeline as the originals).
  Clips re-done with `language=en` after Groq mis-detected them as Malay/Tagalog (IMG_7586-7599, IMG_8225-8570): text is fine for picking;
  IMG_8225-8570 are spoken in ARABIC, so their English text is Groq's translation — re-transcribe in Arabic before captioning.
- `sdr/<IMG>.mp4` — the FULL-QUALITY originals, converted HDR (HLG) -> SDR BT.709, H.264 CRF 16, 1080 wide (portrait 1080x1920), AAC.
  Use these for the edit. The HDR originals are deleted after each conversion is checked (`sdr.log`).
- Library scan: iCloud web only holds clips up to **20 Nov 2026** (IMG_1930). NOT in iCloud yet: the Lebanese Christian, the man from
  Finland, the Yemenite woman (16 Aug: nothing that day mentions Yemen; 17 Aug is the hitchhike-to-a-wedding batch), IMG_2004.
  Tal has to open Photos on his phone to sync them.
- Tal stages retakes in the clips ("Okay, I'm going to say ... and I want you to say ..."): never show the setup, use the take.

## 1. Arno Michaelis — "POV: Meeting a former neo-Nazi in Israel" (IMG_1875, 1876, 1881, 1883; 19 Nov)
Times are seconds in each clip (segments from `tr/`; refine every in/out on word timings + energy).
- Walk-up: 1875 0.0-7.7 "Hey man, excuse me. Sorry. Where are you from? Milwaukee, Wisconsin. Nice to meet you bro, I love your jacket."
  (optional 8.6-11.6 "I'm all about gratitude. Nothing says it like Baruch Hashem.")
- The turn: 1875 32.4-37.8 "So what are you doing in Israel? I'm actually a former neo-Nazi. You're a former neo-Nazi?" (the staged
  retake; 28.0-30.0 is Tal setting it up — cut). Walk: 52.4-54.8 "Do you mind if I walk with you and hear your story? Yeah, absolutely."
- Story: 57.1-67.2 (16, rebellious, "nothing shocks people like a swastika"); ~84-100 (hated everyone, blamed Jews; "wait, so you hated
  Jews and now you're in Israel? Absolutely"); 100.5-110.0 "the light that Jewish people shine upon the world helped me get out";
  111.0-128.7 the Jewish boss who lost family in the Holocaust: "he's a good kid, he's just going through a phase ... his kindness blew my
  mind" (STOP before 128.8 "blew through all my bullshit"); 130.8-133.1 "kindness is so much more powerful than hate";
  136.1-142.8 "His kindness changed the course of my life. And today I help get other kids out of neo-Nazi groups."
- 1876: Parents for Peace hotline 0.0-23.1 (optional). LEAVE OUT 27.4-32.1 "I tried to kill myself twice" (nothing negative).
- 1881 0.0-25.7: "you have friends that are Jewish, Black, gay? Absolutely ... grateful and joyous ... because I followed the example Jewish people set for me."
- 1883 0.9-23.8: first time in Israel, "madly in love with Israel ... Yo, welcome home"; ending 43.8-51.2 "Hate is addictive, but it can
  be prevented, and kindness is much stronger. Love wins."

## 2. Mubin Shaikh — "POV: Meeting a former jihadi in Israel" (IMG_1884, 1885; 19 Nov)
- Walk-up: 1884 0.0-14.9 "Salamu alaikum ... Mubeen ... Canada ... visiting the Holy Land ... second time ... welcome home, brother."
- The turn: 1885 0.0-20.8 "What brought you to Israel? ... I used to be a terrorism supporter ... In 1995 I went to India and Pakistan.
  In Pakistan I met the Taliban ..."; 22.3-44.2 9/11 made him rethink, Syria, "the Sufis are like the Jedi of the Muslim world, the
  Salafi jihadis are like the Sith", de-radicalized.
- Twist: 1884 70.9-79.6 "Returned back to Canada, was recruited by the intelligence service, worked undercover ... I was an undercover operator."
- Heart: 1885 85.6-91.9 "most Muslim people are good, like most Jews are ... good and bad everywhere"; 158.0-161.6 "Muslims and Jews are
  cousins. You're my brother."; 204.6-215.3 surprised "how people get on quite well ... Muslims, Jews and Christians can live together";
  259.1-272.1 "Jews, Christians, Muslims ... like a model society ... you'll never see this on social media".
- End: 293.2-305.3 "Send a message to any Jewish person watching: Shema Yisrael, Adonai Eloheinu, Adonai Echad. Habibi ... Welcome home."
- LEAVE OUT: 103-157 (Hamas / October 7 / "they're not going to get victory": political) and 164.8-199.4 (the story quotes a slur).

## 3. Other walk-ups in this batch (transcripts in `tr/`, originals in `sdr/`)
- Black Christian, "I saw your cross" — IMG_1207, 1209, 1211 (164 s), 1214, 1216 (31 Oct).
- Black Jew from France — IMG_1485, 1488, 1489, 1492 (hid that he was Jewish; "now I'm a Black Jew and I'm proud"), 1495, 1497, 1498 (6 Nov).
- "Excuse me sir, are you Muslim? No, I'm Jewish." — a Jew from Indonesia: IMG_7578, 7586, 7590, 7597, 7599 (6 Nov, other phone).
- Russian Jew — IMG_4397, 4398 (198 s; antisemitism in the Netherlands, free to be Jewish in Moscow) (6 Nov).
- Maasai man from Tanzania — IMG_1477 (81 s). Palestinian working in Israel ("Salam alaikum ... I'm Jewish") — IMG_1501, 1503, 1504.
- "What makes you happy?" series for a fast compilation (Tal's TikTok reference) — IMG_9902-9919 (10 Oct), short answers.
- Not pulled in full quality (transcripts only): IMG_1834 Americans' first time in Israel; IMG_1481/1483 Brazilians; the Arabic
  "no money" asks IMG_8225-8570 (spoken Arabic); the AI-office / GTA 6 side quest IMG_1891-1913; the Gaza-border wall art IMG_1852-1854.
