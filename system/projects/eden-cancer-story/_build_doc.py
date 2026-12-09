import json, re
T = 'system/projects/_frameio/cache/transcripts/'
P = 'system/projects/eden-cancer-story/'


def segs(i, path=None):
    t = json.load(open(path or (T + i + '.json'), encoding='utf-8'))
    return [s for s in t['segments'] if s['text'].strip()], t


def ts(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


FIX = [("Aiden", "Eden"), ("Edin", "Eden"), ("Erin", "Eden"),
       ("Ramshalom O'Callibach", "Reb Shlomo Carlebach [name as heard]")]


def fix(s):
    for a, b in FIX:
        s = s.replace(a, b)
    return s


out = ["# Eden in the hospital - every clip, with start and end times", "",
       "Transcribed with Groq (whisper-large-v3) from the Frame.io proxies, folder HOSPITAL KIDS TO TOYS.",
       "Each line shows the second it starts and the second it ends, inside that clip.",
       "Hebrew lines are the machine transcript, unedited, so some words are misspelled. The English under them is my translation.",
       "[unclear] = the Hebrew is garbled there and needs a listen. Who is speaking is inferred, not detected.", ""]
eden = []  # (clip, start, end, english)


def english_clip(name, i, note):
    s, t = segs(i)
    out.extend([f"## {name} ({round(t['duration'])} s) - {note}", ""])
    for x in s:
        out.append(f"- **{ts(x['start'])} to {ts(x['end'])}** {fix(x['text'].strip())}")
    out.append("")


def hebrew_clip(name, i, note, rows, fallback=None):
    s, t = segs(i)
    old = segs(i, fallback)[0] if fallback else []
    out.extend([f"## {name} ({round(t['duration'])} s) - {note}", ""])
    for k, (tm, who, en) in enumerate(rows):
        nxt = rows[k + 1][0] if k + 1 < len(rows) else 1e9
        hit = [x for x in s if tm - 0.75 <= x['start'] < nxt - 0.75]
        if not hit and old:
            hit = [x for x in old if tm - 0.75 <= x['start'] < nxt - 0.75]
        if hit:
            a, b = hit[0]['start'], min(hit[-1]['end'], nxt if nxt < 1e9 else hit[-1]['end'])
            stamp = f"{ts(a)} to {ts(b)}"
        else:
            a = b = None
            stamp = f"{ts(tm)}"
        out.append(f"**{stamp}{' · ' + who if who else ''}**  ")
        if hit:
            out.append(" ".join(x['text'].strip() for x in hit) + "  ")
        out.append(f"*{en}*")
        out.append("")
        if who.startswith("Eden") and a is not None:
            eden.append((name, a, b, en))


E, Tl = "Eden", "Tal"
out.extend(["# Visit 1 - with the volunteers who sing to her", ""])
english_clip("IMG_8798.mov", "6c7dc882-105c-4f7d-8e52-7280f1f68e97", "Tal meets the singing volunteers in the corridor")
english_clip("IMG_8799.mov", "3df36f0a-a1f4-455a-a4bd-fdb69811c244", "asking a volunteer about her")
english_clip("IMG_8800.mov", "552b7884-b145-4763-8479-fc4bc3f63166", "volunteer: we visit her each week")
english_clip("IMG_8801.mov", "12ef1512-a964-4b03-b64f-104048e124d5", "volunteer tells Tal about Eden")
english_clip("IMG_8802.mov", "8eab426f-b927-4470-895f-07af1b91f34b", "going in")
english_clip("IMG_8803.mov", "06315624-7c72-4016-918e-6e87b875df95", "walking in and meeting Eden")
english_clip("IMG_8804.mov", "a8aff98e-6f04-484f-aabe-482c7750f19a", "in her room")
out.extend(["**IMG_8806 to IMG_8813, IMG_8816, IMG_8822:** singing and short moments, no usable speech "
            "(\"This is so cute\", \"Thank you\", \"Okay, we're good\", \"Bye\").", ""])
hebrew_clip("IMG_8814.mov", "91e55f5f-6bbc-418d-badf-9744f3c2b896", "first interview with Eden", [
    (0, E, "That's it, I'm trying to beat it... [partly unclear]"),
    (6, Tl, "What makes you happy?"),
    (10, E, "I'm waiting for a new medicine that's coming to Israel. [partly unclear]"),
    (14, E, "[unclear - about it arriving in Israel]"),
    (17, E, "And it's supposed to help me beat the illness."),
    (21, Tl, "And what makes you happy?"),
    (24, E, "It makes me happy that I'm [unclear], and I really hold on to faith and hope"),
    (32.8, E, "that I'll get better. [partly unclear]"),
    (34.8, Tl, "And what's your message to the world? Do you have a message for the world?"),
    (41.4, E, "[unclear - her message; ends with:] to get up."),
    (55, Tl, "And how long have you been here?"),
    (59.5, E, "A long time. I can't tell you. Forever."),
    (63.2, Tl, "No, how long have you been here?"),
    (65.6, E, "A long time."),
    (67.2, Tl, "And how do you stay so strong?"),
    (71.4, "Eden, then Tal", "It's not easy, but I try. - (Tal) It's not easy, I know, but how? I want to understand. Every day you get up with a smile, you pray. What keeps you strong?"),
    (86.4, E, "[partly unclear - roughly: the belief that I'll manage to get out of this.]"),
    (90.7, Tl, "You believe in yourself?"),
    (92.6, E, "Yes."),
    (93.4, Tl, "And you know that a lot of people believe in you? You haven't forgotten that?"),
    (98.7, E, "No."),
    (99.8, Tl, "And what's your dream?"),
    (101.8, E, "To get healthy and work in a field I love, something with design. [partly unclear]"),
    (107.8, Tl, "Design? You love doing design?"),
    (111.8, E, "Yes."),
    (112.8, Tl, "What kind?"),
    (113.8, E, "I studied design. [partly unclear]"),
])
hebrew_clip("IMG_8815.mov", "2e4a067b-3b57-48f7-8963-e67bc3f1759f", "Tal's promise: Miami", [
    (0, "", "[unclear]"),
    (3.7, Tl, "It will be, it will be, God willing."),
    (8.1, Tl, "You'll get through this, with a family and with children."),
    (11.7, Tl, "And just, one day... that's how it started, but one day, just like that, it will pass."),
    (19.6, "", "Wow."),
    (22.4, Tl, "And is there a country you dream of visiting?"),
    (27.4, E, "I have a friend in the United States, I have family there."),
    (33.2, Tl, "Yes? I'm from the United States."),
    (35.2, Tl, "When you're okay, come visit me in the United States."),
    (39.4, E, "Where in the United States?"),
    (40.9, Tl, "In Miami."),
    (41.5, E, "I have family in [unclear - sounds like Los Angeles]."),
    (43.3, Tl, "So this is my promise to you: when you're healthy, we're inviting you to Miami."),
    (51.5, E, "Yes."),
    (53.6, Tl, "[unclear] ... how do I say it?"),
])
hebrew_clip("IMG_8817.mov", "a5e4165d-d420-43d0-ad94-c3f9edba38c8", "short", [(0, "", "Do you understand?")])
hebrew_clip("IMG_8818.mov", "ec44197a-2f71-4ff6-befb-1122e2fe427a", "short", [(0, Tl, "What do you miss the most?")])
hebrew_clip("IMG_8819.mov", "cfb26903-e776-4c75-a00a-50d69dda4bc3", "what she misses",
            [(0, Tl, "That's the one thing you miss?"), (3.9, "", "Your mom.")])
hebrew_clip("IMG_8820.mov", "c31acfe0-5086-4529-aeed-ad6715003dc9", "a volunteer about Eden",
            [(0, "Volunteer", "With Eden something [unclear] happens. You come to visit a person...")])
hebrew_clip("IMG_8821.mov", "abac71ba-70d0-4caa-98ff-7d3649b7bcc7", "a volunteer",
            [(0, "Volunteer", "It's a real mitzvah."), (4, "Volunteer", "It's wonderful."),
             (12, "", "I don't know if it's right to compare.")])
hebrew_clip("IMG_8823.mov", "0bd3612b-828a-47d3-85e3-1118ea583845", "Eden about her mom", [
    (0, E, "...and dealing with it while I'm sick myself."),
    (3.3, E, "It's not that simple, it's really hard."),
    (5.8, "Volunteer", "[to Tal] Dealing with the fact that her mom passed away."),
    (7.6, Tl, "Tell me, yes, talk about it, I want to hear."),
    (10.4, E, "It's really hard."),
    (13.7, E, "Dealing with the illness for 17 years."),
    (16.3, "Volunteer", "[to Tal] She had cancer for 17 years. Her mom, 17 years."),
    (22.6, Tl, "[partly unclear] ...listen."),
    (24.4, E, "Yes, and she went through a lot. [partly unclear]"),
    (31, E, "There were good periods too, but [unclear]."),
    (35.7, E, "[partly unclear - a lot of medical negligence that caused her...]"),
    (39.5, E, "[unclear] ...her condition."),
    (42.9, E, "And she really passed away."),
    (47.3, Tl, "How do you cope with that, with your mom and... how do you stay... how? I don't understand."),
    (56.1, Tl, "It's really an inspiration. How do you do it?"),
    (58.4, E, "It's hard. [partly unclear]"),
    (60.7, Tl, "Every day is hard?"),
    (63.1, E, "There are times when [unclear], yes, there are times."),
    (67.9, E, "There are times I fall apart and I can't do it."),
    (71.7, E, "I come back to myself, to smiling, because I..."),
    (75.6, E, "because I can't [unclear]."),
    (78.6, E, "Because it's not good, it's not... it's not healthy."),
    (83.1, E, "So... I come back to myself."),
    (88.3, E, "[unclear]"),
    (91.8, E, "I deal with it, as much as I can."),
    (96.3, E, "Doing what I can to deal with it."),
    (98.4, Tl, "Thank you so much."),
])
out.extend(["# Visit 2 - Tal comes back to talk with her", ""])
out.extend(["**IMG_9257.mov, IMG_9261.mov:** music only / one word, no usable speech.", ""])
english_clip("IMG_9258.mov", "a433d258-9426-437a-8c42-178a2d0bd555", "Tal to camera, first take")
english_clip("IMG_9259.mov", "11d4008a-ecb3-47a5-83ef-6a9235b39e84", "Tal to camera")
english_clip("IMG_9260.mov", "c93c918c-ae77-41ee-83e4-04405249f5d6", "Tal to camera, the ask")
hebrew_clip("IMG_9263.mov", "af001998-8ac2-4caf-9dab-fd22d07f5bec", "Tal walks in", [
    (0, "", "[unclear]"),
    (6, Tl, "Hi Eden, how are you?"),
    (7.6, E, "Thank God. How are you?"),
    (8.6, Tl, "I heard about your story, that you're sick with cancer,"),
    (11.3, Tl, "and I wanted to come talk with you and hear a bit about your story."),
    (15.3, E, "Yes."),
    (16.3, Tl, "Can I sit with you and hear your story?"),
    (19.5, E, "Sure, you can."),
    (21, Tl, "I'll come sit here."),
    (23, "", "Okay. [setting up the shot]"),
    (27, Tl, "[partly unclear - Tal says maybe he should film himself walking in, because he's going to sit there]"),
])
rows = []
for line in open(P + 'EDEN-INTERVIEW-ENGLISH.md', encoding='utf-8'):
    m = re.match(r'\|\s*(\d+):(\d\d)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$', line)
    if m:
        rows.append([int(m[1]) * 60 + int(m[2]), m[3], m[4]])
ov = {86: (E, "To be healthy, and to fulfil myself."), 90: (E, "And really to beat this illness and do what I love."), 94: None,
      98: (E, "I studied [unclear - in the first visit she says she studied design], and maybe that's what I want to work in."),
      104: (E, "Yes. And then, God willing, I'll get healthy and start living my life. [partly unclear]"), 109: None,
      182: (Tl, "Tell me the name. What name should people pray for?"), 186: (E, "[first name unclear] bat Meirav."),
      283: (E, "No gift... [unclear]"), 297: (E, "As you can see. Lots of Stitches."),
      331: ("Tal, then Eden", "It made you happy? - (Eden) Yes, very much."), 366: (Tl, "And you're not giving up."),
      390: (E, "I won't let it take my life. [partly unclear]"),
      396: (E, "I gave in to it a little... I had some moments here and there."),
      401: (Tl, "Why give it too much room?"), 408: ("Tal, then Eden", "You always need to...? - (Eden) Rise up."),
      462: (E, "[partly unclear - she compliments Tal:] You're amazing."), 471: (E, "Thank you. Thank you so much."),
      483: ("", "[partly unclear] - (Tal) Who do you want to meet? Who do you want to meet?")}
new = []
for t, w, e in rows:
    if t in ov:
        if ov[t] is None:
            continue
        w, e = ov[t]
    if t == 479:
        t = 476
    new.append((t, w, e))
hebrew_clip("IMG_9265.mov", "11daa6c3-3ea6-462e-a814-38184327e7e2", "the main interview", new,
            fallback=P + 'IMG_9265.turbo-pass.json')
open(P + 'EDEN-ALL-CLIPS-HEBREW-ENGLISH.md', 'w', encoding='utf-8').write("\n".join(out))

# Eden-only cut sheet: in and out second for every line she says
cs = ["# Eden - every line she says, with the in and out second", "",
      "In and out are seconds from the start of that clip (taken from the Groq transcript of the proxy). "
      "Add a little room before and after when cutting. English is my translation; [unclear] needs a listen.", "",
      "| Clip | In | Out | Length | What Eden says |", "|---|---|---|---|---|"]
for name, a, b, en in eden:
    cs.append(f"| {name.replace('.mov', '')} | {ts(a)} | {ts(b)} | {b - a:.1f} s | {en} |")
open(P + 'EDEN-LINES-IN-OUT.md', 'w', encoding='utf-8').write("\n".join(cs))
print(len(out), len(eden))
print("\n".join(cs[4:]))
