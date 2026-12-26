import cv2,sys,os,numpy as np
from shots import X
T=[]
for x in X:
    p=f"mezz/{x[0]}.mp4"
    if not os.path.exists(p+".key"): continue
    c=cv2.VideoCapture(p); n=int(c.get(7))
    for k in ((1,int(n*.5),n-2) if x[7].get("fx") else (1,n-2)):
        c.set(1,k); ok,im=c.read(); im=cv2.resize(im,(170,302),interpolation=cv2.INTER_AREA); cv2.line(im,(0,int(302*.585)),(169,int(302*.585)),(0,255,255),1); cv2.line(im,(0,int(302*.655)),(169,int(302*.655)),(0,255,255),1); cv2.putText(im,x[0],(4,18),0,.55,(0,0,255),2); T.append(im)
c=12; T+=[np.zeros((302,170,3),np.uint8)]*(-len(T)%c); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,85]); print(len(T))
