"""python sheet.py out.jpg <frames per clip> <clip...> : small pictures over the length of each preview clip"""
import sys,cv2,numpy as np,glob
o=sys.argv[1]; n=int(sys.argv[2]); R=[]
for k in sys.argv[3:]:
    f=glob.glob(f"prox/*_{k}.mp4")
    if not f: print(k,"no preview yet"); continue
    c=cv2.VideoCapture(f[0]); N=int(c.get(7)); r=[]
    for i in range(n):
        c.set(1,int(N*(i+.5)/n)); ok,im=c.read()
        if not ok: im=np.zeros((540,960,3),np.uint8)
        h=200; im=cv2.resize(im,(int(im.shape[1]*h/im.shape[0]),h),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{k} {N*(i+.5)/n/30:.0f}s",(4,16),0,.5,(0,255,255),1,cv2.LINE_AA); r.append(im)
    R.append(np.hstack(r))
W=max(r.shape[1] for r in R); cv2.imwrite(o,np.vstack([np.pad(r,((0,3),(0,W-r.shape[1]),(0,0))) for r in R]),[1,82])
