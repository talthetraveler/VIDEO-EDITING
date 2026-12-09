# commons-get.py <dest dir> "File:..."... : downloads each Commons file (<=1600 px wide) + licence/author into CREDITS.json
import json, os, sys, time, urllib.parse, urllib.request, re
UA = {"User-Agent": "VideoResearch/1.0 (personal project)"}
dest = sys.argv[1]; os.makedirs(dest, exist_ok=True)
cred_p = os.path.join(dest, "CREDITS.json")
cred = json.load(open(cred_p, encoding="utf-8")) if os.path.exists(cred_p) else {}
for title in sys.argv[2:]:
    q = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "titles": title, "prop": "imageinfo",
        "iiprop": "url|extmetadata|size", "iiurlwidth": 1600, "format": "json"})
    page = list(json.load(urllib.request.urlopen(urllib.request.Request(q, headers=UA)))["query"]["pages"].values())[0]
    ii = page["imageinfo"][0]; md = ii.get("extmetadata", {})
    url = ii.get("thumburl") or ii["url"]
    name = re.sub(r"[^\w.-]+", "_", title[5:])
    if url.lower().endswith(".svg") or ".svg/" in url and not url.endswith(".png"): pass
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or ".jpg"
    out = os.path.join(dest, os.path.splitext(name)[0] + ext)
    for k in range(4):
        try:
            open(out, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read()); break
        except Exception as e:
            print("  retry", e); time.sleep(5 * (k + 1))
    strip = lambda s: re.sub("<[^>]+>", "", s or "").strip()
    cred[os.path.basename(out)] = {"source": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
        "licence": strip(md.get("LicenseShortName", {}).get("value")), "author": strip(md.get("Artist", {}).get("value"))[:120],
        "credit": strip(md.get("Credit", {}).get("value"))[:120]}
    print(os.path.basename(out), "|", cred[os.path.basename(out)]["licence"], "|", cred[os.path.basename(out)]["author"][:60])
    time.sleep(1.5)
json.dump(cred, open(cred_p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
