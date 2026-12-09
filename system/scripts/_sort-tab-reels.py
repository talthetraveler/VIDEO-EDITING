# Tal 2026-11-12: country-specific reels in "Travel Videos edited by Tab" go into that country's folder; general ones stay.
# Reads the Frame.io dump, writes a move plan (A:/CLAUDE WORK/guide/_reel-moves.json) and prints it. Moves nothing itself.
import json, re, collections
K = [  # (pattern on the reel name, Frame.io top-level folder)
 (r"\becuador|amazon|waorani|cotopaxi", "ECUADOR DONe"), (r"\bmongolia|eagle hunter", "a mongolia done"),
 (r"\bmauritania|iron ore|\bsahara|dakhla|morocco", "a. Mauritania"), (r"\bpakistan|lahore|hunza", "a pakistan"),
 (r"\bjordan\b|petra|wadi rum", "Jordan q"), (r"\btaiwan", "taiwan"), (r"\blaos|thakhek", "Laos"), (r"\bindia\b", "India"),
 (r"\bvietnam|ha giang|cao bang|hanoi|ninh binh", "Vietnam"), (r"\bchina\b", "china"), (r"\bdubai", "dubai"),
 (r"\brhodes", "RHODES GREECE"), (r"\bgreece|lefkada", "Greece"), (r"\bturkey|cappadocia|pamukkale", "Turkey"),
 (r"\bphilippines|palawan|siargao", "PHILLIPINES"), (r"\bcuba\b", "cuba"),
 (r"\bindonesia|\bbali\b|tumpak sewu|nusa penida|rinjani|bromo|jakarta", "indonesia"), (r"\bitaly", "ITALY"),
 (r"\boman\b", "oman"), (r"sri lanka", "sri lanka"), (r"\begypt|sinai", "Egypt"), (r"\bjamaica", "JAMAICA"),
 (r"\bgeorgia|vardzia", "Georgia"), (r"\bthailand", "Thailamd"), (r"\balbania", "albania"), (r"\bjapan", "japan"),
 (r"canary|\bspain\b|barcelona", "Spain. Canary islands"), (r"\bcyprus", "cyprus"), (r"\bportugal", "Portugal"),
 (r"\bfrance\b", "AFTER PORTUGAL= south of france"), (r"\bcalifornia", "california"), (r"\bmalaysia", "malasyia"),
 (r"\bbulgaria", "bulgaria sking"),
 (r"\bafrica|zambia|tanzania|zimbabwe|ethiopia|victoria falls|botswana", "Africa Tour - Ethiopia, tanz, vic falls"),
]
GENERAL = r"\bworld\b|around the world|this is tal|every country|no money|\$0|zero dollar|0 dollars|15 countries|countries"
ABOUT = r"how is|how was|so how was|welcome to|trip to|in \d+ seconds|one day vlog|photo reel|drone reel|cinematic loop|30 seconds of|enjoy "
plan, stay = [], collections.defaultdict(list)
for l in open("A:/CLAUDE WORK/guide/_frameio-files.jsonl", encoding="utf8"):
    j = json.loads(l); p = j["path"]
    if not p.startswith("Travel Videos edited by Tab/") or not j["name"].lower().endswith((".mp4", ".mov")): continue
    sub = p.split("/", 1)[1]; n = j["name"].lower()
    pre = n.split(" - ")[0] if " - " in n else ""
    pre = re.sub(r"^\d+\s*", "", pre)
    ph = sorted({dst for pat, dst in K if re.search(pat, pre)}) if pre else []
    if len(ph) == 1 and not re.search(r"world|around|template|recreation|cinematic|talking moment|voiceover|best 15", pre):
        hits = ph   # "Country - ..." names are decided by the prefix (2026-11-12 fix)
    else:
        hits = sorted({dst for pat, dst in K if re.search(pat, n)})
        if re.search(GENERAL, n): hits = []
    if len(hits) != 1:
        stay[sub].append(j["name"]); continue
    if sub in ("Template videos", "Side Quester - NOT POSTED (Metricool errors)") and not re.search(ABOUT, n):
        stay[sub].append(j["name"]); continue   # a template that only uses a country's footage stays (Tal: "unpopular opinion, Laos ... that's just a template")
    plan.append({"id": j["id"], "name": j["name"], "from": p, "to": hits[0] + "/EDITED BY TAB"})
json.dump(plan, open("A:/CLAUDE WORK/guide/_reel-moves.json", "w", encoding="utf8"), indent=1)
c = collections.Counter(m["to"] for m in plan)
print("MOVE", len(plan)); [print("  %3d -> %s" % (v, k)) for k, v in c.most_common()]
print("STAY", sum(map(len, stay.values())))
for s, ns in stay.items(): print("  ", s, len(ns), ns[:14])
