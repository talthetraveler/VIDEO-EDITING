import json,sys
E='A:/COPY 12/a. Mauritania/'
G=E+'Iron train GoPro/DJI_20250316'
C=E+'Sd iron ore/'
D=[2.13,.74,.6,.66,.67,.67,.63,.7,.67,.7,.63,.63,.67,.6]
S=[
 (G+'102259_0535_D.MP4',1.0,1,.5,.5,'HOOK, moving: drone over the iron ore train in the Sahara'),
 (G+'104603_0564_D.mp4',2.7,1,.5,.5,'Tal smiling on the ore pile'),
 (C+'C0170.MP4',1.7,1,.5,.4,'rider in blue scarf and goggles'),
 (C+'C0179.MP4',1.2,1,.5,.5,'the train curving away'),
 (G+'102849_0542_D.MP4',2.7,1,.3,.5,'man on the wagon'),
 (G+'103551_0555_D.mp4',2.7,1,.5,.5,'men on the wagon ahead'),
 (G+'103811_0557_D.MP4',2.7,1,.5,.5,'wagon with riders'),
 (G+'110021_0569_D.mp4',5.7,1,.5,.5,'a single wagon in the desert'),
 (G+'103254_0551_D.mp4',3.0,1,.5,.5,'Tal crouching with a rider on the ore'),
 (G+'103240_0550_D.mp4',2.7,1,.45,.5,'Tal smiling on the wagon'),
 (C+'C0185.MP4',1.7,1,.5,.4,'goggles and hood'),
 (G+'103027_0548_D.mp4',2.7,1,.45,.5,'the train stretching ahead'),
 (G+'102605_0538_D.MP4',4.0,1,.5,.5,'the group on the wagon'),
 (G+'102518_0537_D.MP4',14.7,1,.5,.5,'men sitting on the wagon'),
]
segs=[{'clip':c,'ss':ss,'dur':d,'zoom':z,'x':x,'y':y,'why':w} for (c,ss,z,x,y,w),d in zip(S,D)]
segs[0]['overlay']='overlay.png'
spec={'out':'preview.mp4','w':540,'h':960,'audio':{'src':'C:/Users/taldo/Downloads/videos to edit/assets/references/ig-2026-11-17/De93WpLtWzO.mp4','ss':0},'segs':segs}
if len(sys.argv)>1: spec['stills']=True; spec['stills_out']='stills.jpg'
json.dump(spec,open('edit.json','w'),indent=1)
