# Wasi Mohamed: "Quite frankly, we did not have that money" (V1, NOT RENDERED)

AI-VOICE STORY, DeployTLV look (`LOOK = "deploy"`, `formats/ai-story-reel.md` 0c + RE-STUDIED box,
`ai-story-kit/AGENT-BRIEF-2026-11-23.md`). Narrator: ElevenLabs George (`JBFqnCBsd6RMkjVDRZzb`, speed 1.1).
Built with `engine.py`: **58.18 s** (voice ends 56.48 s + 1.7 s logo card), 22 shots, 67 captions, hard cuts only,
no AI images, every bite full-bleed (9:16 pre-crop, x = 50).

**The story:** the day after a gunman killed 11 worshippers at Pittsburgh's Tree of Life synagogue (27 Oct 2018),
Wasi Mohamed of the Islamic Center of Pittsburgh told the Jewish funeral home to send no bills, before the money
existed. Muslim groups raised $238,634. At the vigil he said "We'll be there" and called it "repaying the favor"
(the Jewish community had offered Muslims the same after 9/11). Five months later, after the Christchurch mosque
attacks, Pittsburgh's Jewish Federation raised about $966,000 for the victims and said it was because of that
Muslim support. Ending callback over the first picture: "He didn't have the money. He had neighbours."

## Sources of his voice and the footage (third-party, NOT cleared, credited on screen)

| file (A:/CLAUDE WORK/pittsburgh/) | what | used for |
|---|---|---|
| `A8eJaUahvnE.mp4` | "A Tree of Life: The Pittsburgh Synagogue Shooting - Wasi Mohamed on Fundraising [EXCLUSIVE CLIP]", ScreenRant Plus, 25 Oct 2022 (clip of the HBO documentary *A Tree of Life*, 2022) | b0, b1, funeral home exteriors, the LaunchGood page |
| `9IXFgTusi34.mp4` | "'We'll be there': Muslim community raises $70,000 for Pittsburgh synagogue attack victims", Guardian News, 30 Oct 2018 (NBC News feed of the 28 Oct 2018 vigil; lower third "Wasi Mohamed, Pittsburgh Islamic Center") | b2, b3, applause |
| `AzHbccRnlJw.mp4` | "Jewish Seniors Pay Visit To Islamic Center Of Pittsburgh", CBS Pittsburgh / KDKA, 28 Mar 2019 | silent B-roll (sen1) |

Crops (measured on stills with a 10% grid): HBO interview `crop=608:1080:598:0` (face at 45-50% of width);
vigil `crop=608:1080:618:0` (Wasi at 47-54%; NBC and Guardian logos outside); KDKA `crop=405:720:300:0`
(station bug at x>1090 outside).

## Bites (his own voice)

| seg | source | sound range (s) | words (re-transcribed from the cut) |
|---|---|---|---|
| b0 (cold open) | HBO clip | 28.45-35.30 (picture 28.53-35.50) | "We raised enough money to cover every single funeral, no matter what. Just don't send anybody a bill. Quite frankly, we did not have that money." |
| b1 | HBO clip | 36.60-39.16 | "I just was confident in our community." ("You know, like we," before it is cut) |
| b2 | vigil | 53.72-55.14 + 58.72-63.40 | "We just want to know what you need." + "If it's people outside your next service, you know, protecting you, let us know. We'll be there." ("You know, if it's more money, let us know" dropped) |
| b3 | vigil | 97.24-100.70 + 105.86-109.62 | "And I'd just like to note that that was the same offer made to me by this community." + "And then after 9-11, the same thing was made to our community. So we're just repaying the favor." |

Every edge was placed on a 20 ms RMS dip and the cut re-transcribed (Groq whisper-large-v3) to prove it starts and
ends on whole words. b3 originally ended at 109.78 and the transcript of the cut heard "So thank you"; moved to
109.62, re-checked: ends cleanly on "favor." The full-bite pass hears "for paying the favor"; the isolated pass
hears "repaying the favor", which is what he says; the caption says "repaying".
**Left out on purpose:** the clause between b3's two ranges ("when this election happened that was so negative and
so the spike in hate crimes against Muslims", politics), and everything about the US president's visit in the
CNN segment (CNN footage not used at all).

## Narration

| seg | text |
|---|---|
| n1 | That's Wasi Mohamed, of Pittsburgh's Islamic Center. A gunman had just killed eleven worshippers at the Tree of Life synagogue. |
| n2 | He said it to the funeral home. Before the money existed. |
| n3 | Muslim groups put a fundraiser online. It reached two hundred and thirty-eight thousand dollars. |
| n5 | Five months later, a gunman attacked two mosques in Christchurch, New Zealand. Fifty-one people were killed. |
| n6 | Pittsburgh's Jewish community raised almost a million dollars for the families. Repaying the favour. |
| n7 | He didn't have the money. He had neighbours. (over the first picture, b0) |

Order: b0, n1, n2, b1, n3, b2, b3, n5, n6, n7, logo card.

## Fact ledger

| claim | source (what I actually read) | on screen |
|---|---|---|
| 11 worshippers killed at Tree of Life, Squirrel Hill, Oct 2018 | Stuff (NZ), 1 Jul 2019, read via web.archive.org: "an attack at the Tree of Life synagogue in Squirrel Hill killed 11 worshippers"; Wikipedia "Pittsburgh synagogue shooting" | title "11 KILLED" + PC "11 KILLED, 27 OCT 2018: STUFF (NZ)" |
| Wasi Mohamed, Islamic Center of Pittsburgh | Guardian/NBC lower third "Wasi Mohamed, Pittsburgh Islamic Center"; CNN lower third "Executive Director, Islamic Center of Pittsburgh" (Kpi1WZIyb5c, 30 Oct 2018) | name tag |
| He told the funeral home to send no bills before the money existed | **his own account** in the HBO documentary clip (b0, b1). Not independently confirmed by an outlet | his voice only |
| Muslim fundraiser reached $238,634 (5,820 supporters, "SUCCESS!") | the LaunchGood page as shown in the HBO clip; Wikipedia (citing Post-Gazette / Forward / Haaretz): "more than $225,000" by 1 Nov 2018; CNN 30 Oct 2018 banner "RAISES $190,000+" | the page itself + PC "$238,634: THE LAUNCHGOOD PAGE" |
| "We'll be there" / "repaying the favor" at the vigil, 28 Oct 2018 | Guardian News video (his voice) | his voice, credit NBC NEWS VIA THE GUARDIAN |
| Christchurch, two mosques, 15 Mar 2019, 51 killed | Wikipedia "Christchurch mosque shootings" (cites NZ Herald, 13 Feb 2024). **I did not open the NZ Herald page.** | PC "51 KILLED, 15 MAR 2019: NZ HERALD" |
| Jewish Federation of Greater Pittsburgh raised about $966,000 for the victims, because of the Muslim support after Tree of Life | Stuff (NZ), 1 Jul 2019 ("A US Jewish federation donates close to $1m...", read via web.archive.org): "has raised $966,000 ... opened in solidarity ... after the Pittsburgh Muslim community was so helpful"; "We recall with love the immediate, overwhelming support Tree of Life received from our Muslim brothers and sisters in Pittsburgh." Middle East Eye video (19 Mar 2019) shows the fund launch | PC "$966,000 ... STUFF (NZ), 1 JUL 2019" |
| Jewish seniors visited the Islamic Center of Pittsburgh's prayer hall after Christchurch and sent cards | KDKA / CBS Pittsburgh report, 28 Mar 2019 (transcribed) | PC on the clip |

**Unverified / caveats**
- **Currency of the $966,000:** Stuff attributes it to Trib Live and Wikipedia calls it "almost NZ$1 million"; it
  may be US or NZ dollars. The narration says "almost a million dollars", true either way in the article's own
  words ("close to $1m"), but if it is NZ$ it is about US$650,000.
- **51 killed:** standard figure (Wikipedia, NZ court), but the cited NZ Herald article was not opened by me.
- The funeral-home promise is his own account (HBO doc), not reported by an outlet I read.
- Footage is third-party (HBO, NBC/Guardian, KDKA), downloaded from YouTube, NOT cleared.
- Photos: Wikimedia Commons, CC BY / CC BY-SA, credits in `../raw/CREDITS.json` and on screen.

## Picture plan (what covers what)

| time | picture |
|---|---|
| 0.00-6.93 | b0: Wasi, HBO interview (medium, then the doc's own cut to close-up) + name tag |
| 6.93-14.65 | Islamic Center of Pittsburgh photo; Tree of Life facade; Tree of Life memorial stars with title "11 KILLED" |
| 14.65-18.52 | Ralph Schugar funeral home (hearses, then the chapel awning), HBO |
| 18.52-21.08 | b1: Wasi close-up |
| 21.08-27.16 | the LaunchGood page counting up; lands on $238,634 as the narrator says the number |
| 27.16-33.56 | b2: Wasi at the vigil (jump-cut at the dropped line, masked by a punch-in) |
| 33.56-41.23 | b3: vigil, then 0.47 s of the room applauding |
| 41.23-48.07 | Al Noor Mosque (title "CHRISTCHURCH"), flowers on Rolleston Ave, the flower wall ("51 KILLED") |
| 48.07-53.81 | cards and flowers in Christchurch ($966,000 credit); Jewish seniors in the Islamic Center's prayer hall |
| 53.81-56.48 | callback over the first picture (b0) |
| 56.48-58.18 | gold THE SOCIAL ACCORDS card |

## Why this story

Candidates weighed: **Lassana Bathily** (Hyper Cacher, Paris 2015) and **Ahmed al-Ahmed** (Bondi, Dec 2025).
Bathily: Libération (7 Jun 2015) quotes three hostages disputing the cold-room account, and he later stood on a
party list (BFMTV), against "no politicians". Al-Ahmed: later charged with assault and stalking (YouTube titles from news.com.au and 10
News; articles not read). Also considered Youssef Ziadna (Nova rescue; Hebrew-only interviews, no major English outlet found, and a
name clash with the hostage Youssef Ziyadne). Wasi Mohamed wins: help that goes **both ways** between Muslims and
Jews, documented by The Guardian, CNN and Stuff, his own English voice for every key line, no politician, and a
built-in callback.
