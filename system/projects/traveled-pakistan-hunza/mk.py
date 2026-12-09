import json,sys
E='A:/COPY 12/a pakistan/'
DR=E+'drone shots/'
D=[2.13,.74,.6,.66,.67,.67,.63,.7,.67,.7,.63,.63,.67,.6]
S=[ # clip, ss, zoom,x,y, why
 (DR+'dji_fly_20240404_094012_0177_1754460159817_video.MP4',0.3,1,.5,.5,'HOOK, moving: Passu Cones from the drone'),
 (E+'iCloud Photos/copy_AFDEE707-E673-49A4-B6C9-7B7FCF8E5B7D.MP4',11.5,1,.5,.5,'Attabad lake: speedboat below the cliff'),
 (DR+'dji_fly_20240404_093906_0174_1754460138614_video.MP4',1.0,1,.5,.5,'drone: glacier river and peak'),
 (E+'iCloud Photos/IMG_4481.MOV',1.0,1,.5,.5,'the turquoise lake from the boat'),
 (DR+'dji_fly_20240404_094114_0180_1754460165564_video.MP4',1.0,1,.5,.5,'drone: river between the peaks'),
 (DR+'dji_fly_20240404_162114_0200_1754481967906_video.MP4',2.7,1,.5,.5,'drone: speedboat spray under the cliff'),
 (E+'gopro 1 vlog/DJI_20250804194753_0291_D.MP4',20.2,1,.3,.5,'valley road, poplars, peaks'),
 (E+'iCloud Photos/dji_mimo_20250806_165024_20250806165024_1754482189749_video.MOV',6.5,1,.5,.5,'Tal on the speedboat bow, arms out'),
 (DR+'dji_fly_20240404_162248_0204_1754481985102_video.MP4',2.0,1,.5,.5,'cliff wall above the lake'),
 (E+'gopro 1 vlog/DJI_20250806133502_0413_D.MP4',1.2,1,.5,.5,'plank bridge over the river'),
 (DR+'dji_fly_20240404_162134_0201_1754481972618_video.MP4',2.7,1,.5,.5,'drone: boat on the lake'),
 (DR+'dji_fly_20240404_111330_0185_1754472797268_video.MP4',2.7,1,.5,.5,'drone: road toward the cones'),
 (DR+'dji_fly_20240404_094012_0177_1754460159817_video.MP4',4.2,1,.5,.5,'the cones again'),
 (DR+'dji_fly_20240404_162354_0206_1754481991798_video.MP4',2.7,1,.5,.5,'drone: boat on the lake, last shot'),
]
segs=[{'clip':c,'ss':ss,'dur':d,'zoom':z,'x':x,'y':y,'why':w} for (c,ss,z,x,y,w),d in zip(S,D)]
segs[0]['overlay']='overlay.png'
spec={'out':'preview.mp4','w':540,'h':960,'audio':{'src':'C:/Users/taldo/Downloads/videos to edit/assets/references/ig-2026-11-17/De93WpLtWzO.mp4','ss':0},'segs':segs}
if len(sys.argv)>1: spec['stills']=True; spec['stills_out']='stills.jpg'
json.dump(spec,open('edit.json','w'),indent=1)
