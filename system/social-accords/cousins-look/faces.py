"""python faces.py <project folder> : where the faces are in every finished shot (mezz), 3 looks a second -> _faces.json (fractions of the frame) + a sheet with boxes"""
import sys,os,json,glob,cv2,numpy as np; cv2.setNumThreads(2); R="A:/CLAUDE WORK/The_Social_Accords/"; n=sys.argv[1]; E=R+n+"/Edit_Project"; O=os.path.dirname(os.path.abspath(__file__)).replace("\\","/")+"/faces"; os.makedirs(O,exist_ok=True)
sys.path.insert(0,E); from shots import X
D=cv2.FaceDetectorYN.create("A:/tools/repos/ghost-editor/library/models/face_detection_yunet_2023mar.onnx","",(360,640),.6,.3,50); J={}; T=[]
for x in X:
    f=f"{E}/mezz/{x[0]}.mp4"; c=cv2.VideoCapture(f); N=int(c.get(7)); S=[]; k=0; show={int(N*.15),int(N*.5),int(N*.85)}; near=[]
    while True:
        ok=c.grab()
        if not ok: break
        if k%10==0 or k in show:
            _,im=c.retrieve(); im=cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA); _,q=D.detect(im); q=[] if q is None else [[float(v) for v in (a[0]/360,a[1]/640,a[2]/360,a[3]/640,a[14])] for a in q if a[3]>28]
            if k%10==0: S.append([k,q])
            if k in show:
                for a in q: cv2.rectangle(im,(int(a[0]*360),int(a[1]*640)),(int((a[0]+a[2])*360),int((a[1]+a[3])*640)),(0,255,0),2)
                near.append(cv2.resize(im,(135,240),interpolation=cv2.INTER_AREA))
        k+=1
    J[x[0]]=S; near=(near+[np.zeros((240,135,3),np.uint8)]*3)[:3]; t=np.hstack(near); cv2.putText(t,f"{x[0]} {x[3]:.1f}s",(4,16),0,.5,(0,255,255),2); T.append(np.hstack([t,np.zeros((240,5,3),np.uint8)]))
json.dump(J,open(O+f"/{n}.json","w")); c=4; T+=[np.zeros_like(T[0])]*(-len(T)%c); cv2.imwrite(O+f"/{n}.jpg",np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,82]); print(n,len(X),"shots")
