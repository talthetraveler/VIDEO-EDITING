import cv2,glob,sys,numpy as np
k=sys.argv[1]; c=cv2.VideoCapture(glob.glob(f"out/{k}/*_preview.mp4")[0]); n=int(c.get(7)); f=c.get(5); R=[]
for i in range(n):
    ok,I=c.read()
    if not ok: break
    if i%int(f)==int(f)//3 or i==n-2: R.append(cv2.resize(I,(180,320),interpolation=3))
while len(R)%14: R.append(R[0]*0)
cv2.imwrite(f"sh_{k}.jpg",np.vstack([np.hstack(R[a:a+14]) for a in range(0,len(R),14)]),[1,84]); print(k,n/f)
