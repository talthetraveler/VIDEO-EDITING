import av, cv2, numpy as np, json, sys, os
SRC = r'C:\Users\taldo\Downloads\videos to edit\FOOTAGE IN\2026-10-11 uganda couple'
OUT = r'C:\Users\taldo\Downloads\videos to edit\system\projects\st-uganda\blur'
RANGES = {
 'fe424c96': [(1.7,3.3),(24.5,26.0),(41.0,46.2),(60.2,68.3),(71.3,76.0),(83.2,106.0),(138.8,143.7),(168.7,171.3),(174.2,183.3),(199.6,208.5),(229.6,252.5),(274.1,282.6)],
 'b0f18f60': [(13.5,15.6),(18.4,21.9),(32.1,41.5)],
 '9307d374': [(0.2,4.8)],
}
M = 1.5
def merged(clip):
    out=[]
    for a,b in RANGES[clip]:
        a=max(0,a-M); b=b+M
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def inrange(clip,t):
    return any(a<=t<=b for a,b in merged(clip))
def frames(clip, path=None):
    """yield (idx, t, upright_bgr, frame) for all frames"""
    c=av.open(path or os.path.join(SRC,clip+'.mp4')); vs=c.streams.video[0]
    i=0
    for f in c.decode(vs):
        yield i, float(f.pts*vs.time_base), f
        i+=1
    c.close()
def upright(f):
    return np.ascontiguousarray(np.rot90(f.to_ndarray(format='bgr24'),3))
