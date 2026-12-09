import json
# interaction-bulgaria-bet: the series-finale short (EP49-Bulgaria.md section 8 spin-off #2, plan 278; section J "the bet").
# Sofia airport, ~10 Feb 2026: no to a video-for-food, then the bet: "If the video gets 10,000 likes, I won't pay for the food.
# If it doesn't, I'll come back and pay you." Three sandwiches, a handshake.
# THE OUTCOME IS UNKNOWN (EP49 question 2, parent session 2026-11-20): nothing here says whether it hit 10k or whether he paid.
# Ends on the handshake, bet still open. No call to action added; Tal's call.
# Left out (EP49 section 1): "I have 55,000 followers" (6113 17.1-19.3, follower counts out), the restaurant's name line
# (6118 "I'm at Eri's ...", question 7), where he flew from/to. The man is an adult staff member (question 6: Tal to OK showing him).
B = "A:/COPY 12/bulgaria sking/iCloud Photos/"
src = {k: f"{B}IMG_{k}.MP4" for k in ["6124", "6126", "6113", "6116", "6129", "6136", "6140"]}
D = lambda c, a, b, why, **k: dict(clip=c, **{"in": a, "out": b}, x=.5, why=why, **k)
beats = [
    D("6124", 0.0, 3.6, "setup: free food at an airport by making a video (picture: walking into the hall, his phone was on the floor)",
      picture=dict(clip="6113", **{"in": 0.1, "out": 3.7}, x=.5)),
    D("6124", 3.6, 6.3, "his face: let's see if it's possible"),
    D("6126", 0.0, 4.2, "the price: this sandwich is 18 euros"),
    D("6113", 3.5, 10.05, "the ask: videos for restaurants, a video in exchange for food"),
    D("6113", 11.3, 16.75, "no. you're not interested? no."),
    D("6113", 19.5, 24.3, "you lose nothing, only a meal (the 55,000 followers line before it is cut)"),
    D("6113", 26.3, 38.75, "THE BET: 10,000 likes and I don't pay; if not I'll come back and pay. Are you serious? I guess. Let's do it", nosplit=True),
    D("6116", 0.0, 5.35, "what should I bring? surprise me, I eat everything"),
    D("6129", 0.0, 2.8, "three sandwiches"),
    D("6136", 0.0, 4.45, "so good, the onion's really good"),
    D("6140", 0.0, 2.45, "thank you so much, the food was so good (picture: the man at the counter)",
      picture=dict(clip="6116", **{"in": 5.4, "out": 7.85}, x=.5)),
    D("6140", 4.3, 7.1, "END: the handshake, thank you so much, bye. The bet still open"),
]
S = dict(name="interaction-bulgaria-bet", format="no-money-interaction, series finale short (EP49 spin-off 2)",
         why_this_one="The last deal of the series is a promise, not a trade: 10,000 likes or he comes back and pays.",
         title_lines=["I bet him 10,000 likes", "for 3 sandwiches"], flag="bulgaria", title_hold=3.0, cap_size=56,
         src=src, beats=beats)
json.dump(S, open(__file__.replace("mk.py", "edit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("beats", len(beats), "total", round(sum(b["out"] - b["in"] for b in beats), 1), "s")
