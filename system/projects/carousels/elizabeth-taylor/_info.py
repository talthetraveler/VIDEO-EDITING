import json,sys,urllib.request,urllib.parse
titles=sys.argv[1:]
q="https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=1600&format=json&titles="+urllib.parse.quote("|".join(titles))
r=json.load(urllib.request.urlopen(urllib.request.Request(q,headers={"User-Agent":"SocialAccordsCarousel/1.0 (research)"})))
for p in r["query"]["pages"].values():
    ii=p["imageinfo"][0];m=ii["extmetadata"]
    g=lambda k:(m.get(k,{}).get("value","") or "")[:160].replace("\n"," ")
    print(p["title"],ii["width"],"x",ii["height"],"|",g("LicenseShortName"),"|",g("Artist"),"|",g("DateTimeOriginal"),"|",g("ImageDescription"))
    print("  ",ii["thumburl"])
