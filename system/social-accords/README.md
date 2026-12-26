# Street videos and explainers: 15 finished recipes (December 2026)

Every video here was cut by an AI agent from raw phone or glasses clips. Each folder has the exact recipe, so another agent can
learn the style or repeat it on new footage. **The footage, music and finished videos are not here** (people's faces and licensed
songs stay off GitHub), so these recipes show how a cut was made; they do not render by themselves.

| video | in one line |
|---|---|
| [Pakistan_Ex_Jihadist_V2](videos/Pakistan_Ex_Jihadist_V2/RECIPE.md) | A man who was trained to hate Jews in Pakistan calls a Jew his brother. |
| [Former_Neo_Nazi_V3](videos/Former_Neo_Nazi_V3/RECIPE.md) | A former neo-Nazi explains how kindness changed him. |
| [Lebanese_Christian_V2](videos/Lebanese_Christian_V2/RECIPE.md) | A shawarma cook turns out to be a Christian from Lebanon. |
| [Rabbi_Lost_Wallet_V2](videos/Rabbi_Lost_Wallet_V2/RECIPE.md) | I ask a rabbi for bus money, then give him money back. |
| [Trumpet_Player_V2](videos/Trumpet_Player_V2/RECIPE.md) | A street musician from Uzbekistan tells his life. |
| [Druze_Peace_Leader_V2](videos/Druze_Peace_Leader_V2/RECIPE.md) | A Druze leader with a Lebanese wife who cannot visit her family. |
| [Hava_Shabbat_Food_V3](videos/Hava_Shabbat_Food_V3/RECIPE.md) | A 78-year-old woman rides a scooter to bring food to families for Shabbat. |
| [Holocaust_Survivor_V5](videos/Holocaust_Survivor_V5/RECIPE.md) | A Holocaust survivor who is alone gets flowers and passes them on. |
| [Muslim_From_Jaffa_V2](videos/Muslim_From_Jaffa_V2/RECIPE.md) | Are Jews and Muslims really similar? A quick question and answer walk. |
| [Religious_Jew_and_Muslim_V2](videos/Religious_Jew_and_Muslim_V2/RECIPE.md) | A religious Jew and a religious Muslim answer the same questions. |
| [Top3_Crises_V1](videos/Top3_Crises_V1/RECIPE.md) | The three biggest humanitarian crises right now, on one map. |
| [Series_Jewish_Communities_E1](videos/Series_Jewish_Communities_E1/RECIPE.md) | Series: Jewish communities you did not know about. |
| [Series_Righteous_E1_Albania](videos/Series_Righteous_E1_Albania/RECIPE.md) | Series: people who saved Jews. Episode 1, Albania. |
| [Series_Kindness_No_Religion_E1](videos/Series_Kindness_No_Religion_E1/RECIPE.md) | Series: kindness has no religion. |
| [Series_Good_News_E1](videos/Series_Good_News_E1/RECIPE.md) | Series: good news you did not hear. |

## What is in a video folder
- `RECIPE.md`: the story shape, every shot with its time, the music plan, what we learned. **Read this first.**
- `shots.py`: the recipe as data. `CUT` = (clip, in, out). `SAY` = captions: `|` is a breath, `||` is a new speaker, `.` ends a thought.
  `ZOOM`, `PUSH` = framing. `MUSIC` = (song, first shot, dB, second inside the song). `LIFT` = where the music rises.
- `caps.py`: the title box. Map films have `spec.json` (the whole film) and `facts.md` (the source of every number) instead.

## Make a new one
1. `python setpaths.py "<your projects folder>" "<this repo>"` once.
2. Make `<projects>/<NAME>/Footage/` and `<projects>/<NAME>/Edit_Project/`. Copy `engine/*` and one `shots.py` + `caps.py` into it, and
   `tools/` to `<projects>/_tools/`. Put your own songs in `<projects>/_music/` and set their names in `tools/musiclib.py`.
3. Watch all the footage, get word times (`tools/groq_tx.py`), then write `CUT` and `SAY`. Look 10 seconds past every in and out point.
4. `python align.py` (word times), `python caps.py` (prints every caption: READ them), `python build.py` (the film).
5. Check it: `sync.py` (sound matches picture), `check_final.py` (words heard in the finished file), `tools/looksheet.py` (stills),
   `tools/musiccheck.py` (the music is really there), then `tools/chk.sh` for a small preview.
6. Captions only: `python tools/recap.py <NAME>` keeps the pictures and the mix.

Speech in another language: never run `align.py` with English captions on it, it invents times. Use the real word times of the
spoken language (see `videos/Trumpet_Player_V2/shots.py`, `HEB`).

## Where the style is explained
- `skills/tal-video-editor/formats/social-accords-house-guide.md`: the whole look on one page, with a check list
- `skills/tal-video-editor/SKILL.md` (the standard) and `LESSONS.md` (every mistake and its fix; 306 is this batch)
- `skills/tal-video-editor/formats/`: `pov-walk-up.md` (street), `two-faiths-qa.md`, `two-faiths-walk-talk.md` (build kit in `two-faiths-walk-talk/`), `map-explainer.md`, `sa-story-style.md`
- `skills/toolbox/tal-reference-library/`: `references.md` (every reference measured) and `studies/` (long studies of public reels)
