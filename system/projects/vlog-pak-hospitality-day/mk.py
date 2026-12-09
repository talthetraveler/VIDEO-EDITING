import json
# vlog-pak-hospitality-day: T101 stakes-line street vlog (ref DZwxDDnMilN, Talia's last day in Pakistan). Tal's own last
# day in Pakistan = Independence Day, 14 Aug 2025, flight to Oman at 4 am. No VO: every word is his sync sound.
# Left out on purpose: lines about being paid / flights covered ($0 honesty), the crowd crush and crude lines,
# "Mexicans" line (0252), close kids.
G = "A:/COPY 12/a pakistan/gopro 1 vlog/DJI_2025"
ids = ["0814121542_0160", "0814121949_0163", "0814123102_0171", "0814123412_0173", "0814182056_0175", "0814185050_0177",
       "0814190618_0189", "0814201101_0238", "0814191324_0193", "0814194356_0222", "0814202047_0247", "0814202203_0249",
       "0814224535_0292", "0815001901_0299", "0815014428_0307", "0815042653_0312"]
src = {i[-4:]: f"{G}{i}_D.MP4" for i in ids}
B = lambda c, a, b, x=.5, why="": dict(clip=c, **{"in": a, "out": b}, x=x, why=why)
beats = [
    B("0160", 5.6, 12.08, .5, "HOOK, the deadline: booked a flight, leaving for Oman at four in the morning"),
    B("0163", 7.6, 14.0, .62, "the stakes: he stayed in Pakistan the whole time for this day"),
    B("0171", 1.4, 3.1, .45, "mission one: a very local stall"),
    B("0171", 12.5, 13.8, .5, "mango shake"),
    B("0173", 0.0, 5.9, .5, "PRICE LINE: 200 rupees, less than a dollar"),
    B("0175", 0.0, 7.9, .45, "the clock again: flight in 8 hours, a $1 taxi"),
    B("0177", 5.2, 10.3, .45, "78 years, happy birthday Pakistan, with the driver"),
    B("0189", 10.2, 17.9, .6, "the driver won't take his money"),
    B("0189", 32.9, 35.9, .6, "why? because we are welcome people"),
    B("0189", 38.0, 46.4, .6, "just remember me in your prayer"),
    B("0238", 0.2, 6.6, .4, "skateboard holding a horse carriage"),
    B("0193", 17.7, 21.95, .5, "holding the back of a donkey"),
    B("0222", 1.1, 3.5, .45, "crossing the road in Pakistan"),
    B("0222", 16.9, 18.8, .45, "I almost just died"),
    B("0247", 0.0, 4.45, .45, "free food everywhere"),
    B("0249", 0.0, 5.25, .45, "the craziest day of my life, so happy I stayed"),
    B("0292", 0.2, 7.05, .5, "last meal in Pakistan"),
    B("0292", 9.8, 14.3, .5, "surprising them with paintball"),
    B("0299", 2.5, 9.0, .5, "flight in two hours: paintball first"),
    B("0307", 0.0, 4.12, .5, "sad to leave because of the people"),
    B("0312", 4.8, 6.6, .5, "on to the next adventure"),
    B("0312", 9.2, 10.5, .5, "END: goodbye Pakistan"),
]
S = dict(name="vlog-pak-hospitality-day", format="no-money short vlog, T101 stakes-line (ref DZwxDDnMilN)",
         why_this_one="His real last day in Pakistan was Independence Day: a deadline, small missions, price lines and a kindness payoff (the driver).",
         title_lines=["my last day", "in Pakistan"], flag="pakistan", title_hold=3.0, cap_size=56,
         src=src, beats=beats)
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("beats", len(beats), "total", round(sum(b["out"] - b["in"] for b in beats), 1), "s")
