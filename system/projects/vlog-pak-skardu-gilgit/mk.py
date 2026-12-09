import json
# vlog-pak-skardu-gilgit: T100 teaser -> day-log vlog (ref DcG-xd6MZk5, Hana's Kyrgyzstan trek). Tal's own day:
# 2-3 Aug 2025, Lahore -> flight to Skardu -> hitchhiking north to find his friend Ryan in Gilgit. No VO: every word is
# his sync sound. Teaser = the payoff line + two flashes, then "that morning" and the day in order.
# Left out on purpose ($0 honesty / PRIVATE-RULES): "he's covered my driver, my hotel" (0030), "spent zero dollars"
# (0136, the flight was arranged by the tour guy), the swear (0136 5.7), "traveling with no money" brag (0130).
# Note: clip numbers repeat across days in this folder, so every source is keyed by its full timestamp.
G = "A:/COPY 12/a pakistan/gopro 1 vlog/DJI_2025"
ids = ["0802120712_0030", "0802123816_0035", "0802141601_0038", "0802142009_0042", "0802171932_0052",
       "0802172118_0054", "0802172249_0055", "0802172752_0057", "0802175244_0061", "0802192807_0082",
       "0802195210_0089", "0802233728_0115", "0802234923_0120", "0802235817_0123", "0803000903_0125", "0803001025_0126",
       "0803005719_0130", "0803015149_0135", "0803033053_0136"]
src = {i[-4:]: f"{G}{i}_D.MP4" for i in ids}
B = lambda c, a, b, x=.5, why="", **k: dict(clip=c, **{"in": a, "out": b}, x=x, why=why, **k)
beats = [
    # TEASER
    B("0136", 0.0, 5.3, .5, "HOOK: this is Ryan, the man I hitchhiked 15 hours to meet"),
    B("0054", 48.4, 50.6, .5, "flash: skating holding the back of a truck"),
    # THAT MORNING
    B("0030", 0.0, 4.7, .5, "that morning: scared he'll miss the flight, 20 minutes"),
    B("0035", 1.9, 5.15, .5, "made it, flight leaving in five minutes, running"),
    B("0042", 0.0, 4.3, .5, "about to land in the world's most dangerous airport"),
    B("0042", 8.8, 12.6, .5, "flying between mountains (window)"),
    B("0038", 6.4, 9.2, .5, "welcome to Skardu"),
    B("0052", 0.0, 9.0, .5, "the crazy idea: hitchhike to meet my friend Ryan, three, four hours away"),
    B("0052", 11.6, 14.9, .5, "no cash, so the skateboard"),
    B("0054", 4.7, 11.7, .5, "everyone waving, now I feel like I'm traveling"),
    B("0055", 23.0, 27.0, .5, "first hitchhike (stored sideways: rotate 90, fixed after the first render)", rotate=90),
    B("0057", 0.0, 6.0, .5, "jumped on the back of a truck"),
    B("0061", 0.0, 5.1, .5, "invited for chai: Pakistani hospitality"),
    B("0082", 0.0, 7.6, .5, "eight people squeezed in, they moved around for me"),
    B("0089", 17.0, 23.7, .5, "about the journey... that sounds cringy, I know"),
    B("0115", 0.3, 1.9, .5, "good news and bad news"),
    B("0115", 10.5, 17.75, .5, "Ryan's in another town, another hour in the dark"),
    B("0120", 2.0, 5.5, .5, "back of a motorbike in the middle of the night (0120 picture is black: 0123, the same ride lit by headlights)",
      picture=dict(clip="0123", **{"in": 2.0, "out": 5.5}, x=.5)),
    B("0125", 0.0, 4.1, .5, "the police stop, maybe they can help"),
    B("0125", 12.0, 18.1, .5, "I need a car, go Gilgit (its own picture is near black here: the lit frames of the officer, same clip)",
      picture=dict(clip="0125", **{"in": 28.0, "out": 34.1}, x=.6)),
    B("0126", 0.0, 5.4, .5, "this car go to Gilgit? okay, shukriya"),
    B("0130", 0.0, 8.45, .5, "a stranger from the car buys him dinner, won't let him pay"),
    B("0135", 5.8, 11.3, .5, "after a super long day, finally meeting Ryan"),
    B("0135", 62.9, 64.7, .5, "what a journey, bro"),
    B("0136", 35.4, 41.2, .5, "END: where are we sleeping tonight? let's keep it a surprise"),
]
S = dict(name="vlog-pak-skardu-gilgit", format="no-money short vlog, T100 teaser -> day-log (ref DcG-xd6MZk5)",
         why_this_one="One day, one goal (find Ryan), real rides with strangers, a night twist, a kindness payoff and an open end.",
         title_lines=["hitchhiking across", "northern Pakistan"], flag="pakistan", title_hold=3.0, cap_size=56,
         src=src, beats=beats)
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("beats", len(beats), "total", round(sum(b["out"] - b["in"] for b in beats), 1), "s")
