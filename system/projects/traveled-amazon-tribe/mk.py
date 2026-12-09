import json,sys
E='A:/COPY 12/Ecuador/'
D=[2.13,.74,.6,.66,.67,.67,.63,.7,.67,.7,.63,.63,.67,.6]
S=[ # clip, ss(start so midpoint = wanted), zoom,x,y, why
 (E+'iphone clips/IMG_6316.MP4',1.0,1,.5,.5,'HOOK, moving: motorboat on the jungle river'),
 (E+'iphone clips/IMG_6434.MP4',10.0,1.4,.9,.5,'canoe, smiling man'),
 (E+'drone/DJI_20240617063249_0126_D.MP4',3.0,1,.5,.5,'drone: the village'),
 (E+'sony videos/00091 (1).MTS',1.0,1,.6,.5,'Minigua prepares a dart'),
 (E+'iphone clips/IMG_6283.MP4',50.0,1.5,.3,.3,'man smiling'),
 (E+'iphone clips/IMG_6230.MP4',38.0,1,.5,.5,'village hut'),
 (E+'sony videos/00320.MTS',45.0,1,.4,.5,'the son of the Waorani leader'),
 (E+'iphone clips/IMG_6434.MP4',16.0,1.4,.9,.5,'canoe, smiling man 2'),
 (E+'drone/DJI_20240617063356_0127_D.MP4',5.0,1,.5,.5,'drone: river and village'),
 (E+'sony videos/00090 (1).MTS',20.0,1,.8,.5,'Minigua smiling'),
 (E+'iphone clips/IMG_6316.MP4',3.5,1,.5,.5,'river driver'),
 (E+'iphone clips/IMG_6241.MP4',3.0,1,.5,.5,'palm tree, villager far away'),
 (E+'iphone clips/IMG_6283.MP4',100.0,1.4,.5,.4,'two men smiling'),
 (E+'iphone clips/IMG_6425.MP4',9.0,1.3,0,.5,'canoe loaded with supplies'),
]
segs=[]
for (c,ss,z,x,y,w),d in zip(S,D):
    s={'clip':c,'ss':round(max(0,ss-d/2),2) if False else ss,'dur':d,'zoom':z,'x':x,'y':y,'why':w}
    segs.append(s)
segs[0]['overlay']='overlay.png'
spec={'out':'preview.mp4','w':540,'h':960,'audio':{'src':'C:/Users/taldo/Downloads/videos to edit/assets/references/ig-2026-11-17/De93WpLtWzO.mp4','ss':0},'segs':segs}
if len(sys.argv)>1: spec['stills']=True; spec['stills_out']='stills.jpg'
json.dump(spec,open('edit.json','w'),indent=1)
