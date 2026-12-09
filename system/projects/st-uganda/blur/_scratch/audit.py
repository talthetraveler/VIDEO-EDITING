import json,sys
for clip in ['9307d374','b0f18f60','fe424c96']:
    det=json.load(open(f'det_{clip}.json')); trk={r['frame']:r for r in json.load(open(f'trk_{clip}.json'))}
    bad=[]
    for k,v in det.items():
        d=[x for x in v['d'] if 18<=x[2]-x[0]<=110]
        big=[x for x in v['d'] if x[2]-x[0]>=18 and x[2]-x[0]<=200]
        for b in d:
            bw=b[2]-b[0]; bx=(b[0]+b[2])/2; by=(b[1]+b[3])/2
            q=False
            for w in big:
                if w is b: continue
                ww=w[2]-w[0]; wh=w[3]-w[1]; wx=(w[0]+w[2])/2; wy=(w[1]+w[3])/2
                if bw<1.1*ww and by-wy>0.6*wh and abs(bx-wx)<1.6*ww and by-wy<3.0*wh: q=True
            if not q: continue
            r=trk.get(int(k))
            inside = r and ((bx-r['ux'])/r['urx'])**2+((by-r['uy'])/r['ury'])**2<0.5
            if not inside: bad.append((v['t'],[round(bx),round(by),round(bw)],b[4], (round(r['ux']),round(r['uy'])) if r else None))
    print(clip,len(bad))
    for x in bad: print('  ',x)
