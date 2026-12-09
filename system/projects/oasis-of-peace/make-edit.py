# Oasis of Peace V1 - writes edit.json + phrases.json.  python projects/oasis-of-peace/make-edit.py
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
N={"nocap":True}
def b(cid,t0,t1,why,**k): return [cid,t0,t1,0.5,why,None,{**N,**k}]
C1048="4482bda5-1a0c-4019-b73d-8704605c4807";C1049="5018aeb3-2dcb-40a0-ada8-9b67ea894a1d";C1050="24d76620-5f46-4ad3-abfd-e003894fbbb1"
DOME="fa9c28a0-87b8-4525-9baf-97b5332580c3";C1105="25c85717-f698-48b4-a14a-7b469689216f";C1062="597bddfc-86cb-40a8-9530-c273451aa995"
C1111="ba6779f1-3ca0-4f00-80d9-3271c288d248";C1054="8da914ba-a50d-4a4b-a879-6398485405e2";C1057="438b9a40-01e2-4b62-9141-9f9f24634983"
C1059="a6ce926f-02dc-48e0-8ac0-ed9fb7cfea82";C1109="40f32600-ed4d-4f85-9256-e00380a4b979";HAF="a4452d0f-78b2-4c6d-b8b3-61d7c3926724"
PAL="12bcc51d-ce92-4260-b2be-65ad65285ba1";SIG="41490e2c-d83b-44bb-80de-e541ff0ca078";C1064="e593441e-f7b8-4ac7-ad7e-95cf90ba56f6";C1112="abdfd438-dfa9-41b6-8c82-0933dfd16a2c"
beats=[
 b(C1048,1.61,5.86,"HOOK: Here it is! This building is not a mosque!"),
 b(C1049,4.36,6.44,"This is not a church"),
 b(C1050,1.43,3.59,"and it is not a synagogue"),
 b(DOME,1.57,6.10,"inside the dome: a place where people of any religion can come to pray or meditate"),
 b(C1105,42.57,49.52,"But the craziest part: inside a village where Israelis and Palestinians chose to live together"),
 b(C1062,4.64,10.56,"the sign: Wahat al-Salam, Neve Shalom, the Oasis of Peace"),
 b(C1111,23.32,29.66,"Halfway between Jerusalem and Tel Aviv, 70 families, hundreds waiting"),
 b(C1054,0.14,3.05,"signs in Hebrew and Arabic"),
 b(C1057,0.52,3.44,"one house is owned by a Palestinian"),
 b(C1059,1.59,4.36,"another house is owned by an Israeli"),
 b(C1109,1.14,6.86,"They built homes, half Israeli and Jewish, half Palestinian and Muslim"),
 b(C1109,8.00,12.62,"They raised families and even built a school, two languages"),
 b(C1109,13.42,15.12,"Hebrew and Arabic",z=[1.12,1.12]),
 b(C1064,0.0,5.26,"BRIDGE: Imagine a world where people did not see each other as headlines. In this village it's happening"),
 b(HAF,39.10,43.97,"Haftam: I'm Jewish, I'm Israeli and I'm living here"),
 b(PAL,7.28,11.85,"Palestinian resident: we Palestinians love the whole world",z=[1.2,1.2],x=0.62,y=0.42),
 b(SIG,2.34,9.45,"Sigal: why live in this village? - no other way but living together"),
 b(SIG,83.68,90.30,"Sigal: hate doesn't take us anywhere, we need to find another way"),
 b(C1109,35.87,39.34,"Because here you do not have to agree on everything to live together"),
 b(C1109,47.15,50.72,"that right there is a lesson to the world. Love your neighbor."),
 b(C1112,38.52,46.56,"CLOSE: Imagine a world where social media was used to spread positivity - the Social Accords"),
]
cfg={"_brief":"Tal 2026-11-14: go through NEEDS TO BE EDITED, make a bunch of good edits. Oasis of Peace = host explainer, never cut before. Script order rebuilt from his takes; the '50 years ago' backstory lines were never recorded, so that hand-off is left out. Captions: his own look (captionStyle tal, phrase-captions.py). Preview from proxies.",
 "layout":"vertical","snap":False,"autoFrame":False,"grade":False,"denoise":10,"captionStyle":"tal","capY":0.68,"capSize":52,
 "captionFix":{"Neveh":"Neve","I'm a Jewish":"I'm Jewish","Haftam":"Haftam"},
 "out":"OASIS_OF_PEACE_V1_RAW.mp4","beats":beats}
json.dump(cfg,open("edit.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# Arabic line: my own translation, unverified by an Arabic speaker
# phrases.json is hand-written (2026-11-14) - do not regenerate it here
print(len(beats),"beats",round(sum(x[2]-x[1] for x in beats),1),"s")
