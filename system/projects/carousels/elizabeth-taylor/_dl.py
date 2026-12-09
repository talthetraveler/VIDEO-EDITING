import json,sys,urllib.request,urllib.parse,time,pathlib
jobs=[("late-1950s.jpg","File:Elizabeth Taylor, late 1950s.jpg"),("posed-1955.jpg","File:Taylor, Elizabeth posed.jpg"),
("todd-belgrade.jpg","File:S.Kragujevic, Elizabeth Taylor and Mike Todd in Belgrade.JPG"),
("todd-frissell-1957.jpg","File:Liz Taylor, Liza Todd and Mike Todd by Toni Frissell, 1957.jpg"),
("fisher-butterfield8.jpg","File:Elizabeth Taylor and Eddie Fisher in 'Butterfield 8', 1960.jpg"),
("cleopatra-1963.jpg","File:Elizabeth Taylor Cleopatra 1963.JPG"),
("entebbe-hostages-1976.jpg","File:Flickr - Government Press Office (GPO) - Hostages Rescued from Entebbe Airport.jpg"),
("israel-1976-a.jpg","File:Famous American actress Elizabeth Taylor arrived in Israel (FL62468403).jpg"),
("israel-1976-b.jpg","File:Famous American actress Elizabeth Taylor arrived in Israel (FL62468384).jpg"),
("israel-1976-c.jpg","File:Famous American actress Elizabeth Taylor arrived in Israel (FL62468055).jpg"),
("navon-1982.jpg","File:Famous actress Elizabeth Taylor meeting with Ofira Navon, wife of President of Israel, Yitzhak Navon (FL45866188).jpg")]
UA={"User-Agent":"SocialAccordsCarousel/1.0 (research)"}
for fn,t in jobs:
    out=pathlib.Path("photos",fn)
    if out.exists(): continue
    q="https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url&iiurlwidth=1600&format=json&titles="+urllib.parse.quote(t)
    ii=list(json.load(urllib.request.urlopen(urllib.request.Request(q,headers=UA)))["query"]["pages"].values())[0]["imageinfo"][0]
    for attempt in range(4):
        try:
            out.write_bytes(urllib.request.urlopen(urllib.request.Request(ii["thumburl"],headers=UA)).read()); print("ok",fn); break
        except Exception as e:
            print("retry",fn,e); time.sleep(15)
    time.sleep(5)
