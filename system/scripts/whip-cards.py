def patch(E,bed=False):
    b=open(E+"build.py",encoding="utf8").read()
    if "def whip(" not in b:
        b=b.replace("def picture(x):",'''def whip(im, k, n, wi, wo):                         # the fast camera swipe from one face to the other: 4 frames out, 4 frames in
    if wo and k >= n - 4: q, d = min(k - n + 5, 4), wo; sh = [0, .05, .16, .36, .62][q]
    elif wi and k < 4: q, d = 4 - k, wi; sh = -[0, .05, .16, .36, .62][q]
    else: return im
    w = [0, 61, 161, 301, 461][q]; p = cv2.copyMakeBorder(im, 0, 0, W, W, cv2.BORDER_REFLECT_101); p = cv2.blur(p, (w, 1)); x = W + int(d * sh * W); return p[:, x:x + W].copy()
def picture(x):''',1)
        b=b.replace("GAM.get(pic[:4], GAM[\"\"]), FULLQ,","GAM.get(pic[:4], GAM[\"\"]), FULLQ, x[7].get(\"wi\", 0), x[7].get(\"wo\", 0),",1) if False else b.replace('kf = out + ".key"','key += f"|whip{x[7].get(\'wi\', 0)}{x[7].get(\'wo\', 0)}" if x[7].get("wi") or x[7].get("wo") else ""; kf = out + ".key"',1)
        b=b.replace("wr.stdin.write((fx.flags(","fin = whip(fin, k, n, x[7].get('wi', 0), x[7].get('wo', 0))\n        wr.stdin.write((fx.flags(",1)
        if bed: b=b.replace('"dur": round(T + 1, 2)}] + [','"dur": round(T + 1, 2)}, {"file": EP + "/fx/bed.wav", "gain": .045, "at": X[0][0], "offset": 0, "dur": round(T + 1, 2)}] + [',1); assert "bed.wav" in b
        assert b.count("whip(")==2 and "|whip" in b; open(E+"build.py","w",encoding="utf8").write(b)
    c=open(E+"caps.py",encoding="utf8").read()
    if "CARDS" not in c:
        c=c.replace('    pic = {}; blank','''    import shots; KC = []                        # the question cards, same white box as the title
    for q, (s0, s1, tx) in enumerate(getattr(shots, "CARDS", [])):
        r = subprocess.run([sys.executable, SYS + "/scripts/make-title.py", tx, f"{EP}/card{q}.png", "56"], capture_output=True, text=True, env=env); assert r.returncode == 0, r.stderr; KC.append((f"{EP}/card{q}.png", AT[f"S{s0:02d}"] + .1, AT[f"S{s1:02d}"] + LEN[f"S{s1:02d}"] - .05))
    pic = {}; blank''',1)
        c=c.replace(',format=yuv420p[v]")',',format=yuv420p[t0]" + "".join(f";[t{q}][{q + 3}:v]overlay=(W-w)/2:{TITLE_Y}-22:format=yuv420:enable=\'between(t,{a:.3f},{b:.3f})\'[t{q + 1}]" for q, (_, a, b) in enumerate(KC)) + f";[t{len(KC)}]format=yuv420p[v]")',1)
        c=c.replace('"-i", EP + "/title.png", "-filter_complex"','"-i", EP + "/title.png", *[z for k in KC for z in ("-i", k[0])], "-filter_complex"',1); assert c.count("KC")>=5,c.count("KC"); open(E+"caps.py","w",encoding="utf8").write(c)
