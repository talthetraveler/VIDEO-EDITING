import json
# vlog-pak-lahore-day: T101 day-with-strangers vlog (ref DY1gmQMs95b "solo date in Islamabad"; Tal never filmed a day in
# Islamabad, so it is his 13 Aug 2025 Lahore day). No VO. Left out: the 16-year-old dinner host (a minor), money lines.
G = "A:/COPY 12/a pakistan/gopro 1 vlog/DJI_20250813"
ids = ["012249_0107", "144350_0115", "145018_0116", "150020_0120", "151559_0124", "152254_0126", "165300_0127", "174815_0131",
       "175110_0134", "181811_0137", "182049_0139", "182210_0142", "222114_0156", "223816_0158"]
src = {i[-4:]: f"{G}{i}_D.MP4" for i in ids}
B = lambda c, a, b, x=.5, why="": dict(clip=c, **{"in": a, "out": b}, x=x, why=why)
beats = [
    B("0115", 0.2, 9.7, .45, "HOOK: feeling like a local, friends made by making content, on the back of Ali's motorbike"),
    B("0107", 0.6, 9.8, .5, "the frame: he never stays long, but 4-5 days in Lahore and he likes it"),
    B("0116", 0.0, 3.5, .6, "mission: a local hairdresser"),
    B("0116", 4.8, 6.8, .6, "full shave and styling"),
    B("0120", 13.0, 16.5, .6, "first time cutting a foreigner?"),
    B("0124", 0.0, 5.0, .6, "the result: very good"),
    B("0126", 0.0, 7.9, .5, "the twist: he's modeling for the apartment's booking photos"),
    B("0126", 10.8, 16.4, .5, "a taxi and new clothes for the shoot"),
    B("0127", 0.5, 5.6, .5, "styled up: photo shoot"),
    B("0131", 1.8, 12.4, .5, "arcade through Ali's connections"),
    B("0134", 0.8, 3.0, .5, "it's been a while since such games"),
    B("0137", 0.1, 6.9, .5, "go-karts, the whole squad of Pakistani friends"),
    B("0139", 1.2, 6.4, .5, "life is good, look where I am"),
    B("0142", 16.0, 23.8, .5, "driving go-karts with friends he made"),
    B("0156", 0.0, 3.9, .5, "PAYOFF: leftovers for people in need"),
    B("0158", 0.6, 8.5, .5, "dessert, local ice cream in Lahore"),
    B("0107", 10.8, 17.1, .5, "END: the locals know me"),
]
S = dict(name="vlog-pak-lahore-day", format="no-money short vlog, T101 day with strangers (ref DY1gmQMs95b)",
         why_this_one="A day that turns errands into a story: barber, modeling, arcade, friends he made by making content.",
         title_lines=["a day as a local", "in Lahore"], flag="pakistan", title_hold=3.0, cap_size=56, src=src, beats=beats)
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("beats", len(beats), "total", round(sum(b["out"] - b["in"] for b in beats), 1), "s")
