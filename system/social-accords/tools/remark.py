"""python remark.py PROJECT : after line breaks / speaker marks / punctuation changed in SAY, carry the word times over. Shots whose WORDS changed are listed: run align.py for them."""
import sys, os, json, re
EP = "A:/CLAUDE WORK/The_Social_Accords/" + sys.argv[1] + "/Edit_Project"; os.chdir(EP); sys.path.insert(0, EP); import shots
W = json.load(open("words.json")); n = lambda t: re.sub(r"[^\w%]", "", t).lower(); bad = []
for i, t in shots.SAY.items():
    toks = t.replace("|", " | ").split(); L = W.get(str(i), []); ws = [w for w in toks if w != "|"]
    if [n(w) for w in ws] != [n(w[0]) for w in L]: bad.append(i); continue
    line = j = 0
    for w in toks:
        if w == "|": line += 1
        else: L[j][0] = w; L[j][3] = line; j += 1
for k in [k for k in W if int(k) not in shots.SAY]: del W[k]
json.dump(W, open("words.json", "w"), indent=0); print("carried over; words changed in shots:", bad)
