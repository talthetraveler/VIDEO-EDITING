"""python strip.py out.jpg <clip> <from> <to> <step> [cols] : close pictures of one clip"""
import sys,cv2,numpy as np,glob
o,k,a,b,s=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]); C=int(sys.argv[6]) if len(sys.argv)>6 else 7; c=cv2.VideoCapture(glob.glob(f"prox/*_{k}.mp4")[0]); I=[]
for t in np.arange(a,b,s):
    c.set(1,int(t*30)); ok,im=c.read()
    if not ok: break
    im=cv2.resize(im,(int(im.shape[1]*200/im.shape[0]),200),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{t:.1f}",(4,16),0,.5,(0,255,255),1,cv2.LINE_AA)
    for g in range(1,10): cv2.line(im,(int(im.shape[1]*g/10),194),(int(im.shape[1]*g/10),200),(0,255,0),1)
    I.append(im)
while len(I)%C: I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+C]) for i in range(0,len(I),C)]),[1,80])
