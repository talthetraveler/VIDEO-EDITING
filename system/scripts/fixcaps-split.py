import glob,re
V="A:/CLAUDE WORK/The_Social_Accords/"
for p in ("Rabbi_Lost_Wallet_V1","Hava_Shabbat_Food_V2","Religious_Jew_and_Muslim_V1","Pakistan_Ex_Jihadist_V1","Lebanese_Christian_V1","Druze_Peace_Leader_V1","Former_Neo_Nazi_V2","Trumpet_Player_V1"):
    f=V+p+"/Edit_Project/caps.py"; s=open(f,encoding="utf8").read()
    if "def fit(" in s: continue
    s=s.replace("def cues(AT, LEN):",'''from PIL import ImageFont
_F = ImageFont.truetype(SYS + "/assets-fonts/Montserrat.ttf", SIZE); _F.set_variation_by_axes([800])
def fit(L):                                       # every caption the same size: a line too wide for the frame becomes two captions, cut where the halves are most even
    g = {}
    for w in L: g.setdefault(w[3], []).append(w)
    out = []; W = lambda ws: _F.getlength(" ".join(w[0] for w in ws).upper())
    def cut(ws):
        if W(ws) <= MAXW - 40 or len(ws) < 2: return [ws]
        q = min(range(1, len(ws)), key=lambda q: max(W(ws[:q]), W(ws[q:]))); return cut(ws[:q]) + cut(ws[q:])
    for l in sorted(g): out += cut(g[l])
    for n, ws in enumerate(out):
        for w in ws: w[3] = n
def cues(AT, LEN):''').replace("        lines = {}\n","        fit(L); lines = {}\n")
    open(f,"w",encoding="utf8").write(s); print("caps fixed",p)
f=V+"Religious_Jew_and_Muslim_V1/Edit_Project/shots.py"; s=open(f,encoding="utf8").read(); s=s.replace("8: (1.9, 0.71, 0.545)","8: (1.9, 0.75, 0.53)"); open(f,"w",encoding="utf8").write(s); print("8: (1.9, 0.75" in s)
