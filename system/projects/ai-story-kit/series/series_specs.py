"""Map plans of the first four series explainers. python series_specs.py [name part]  -> writes each src/spec.json"""
import json,re,sys,math,shutil
from PIL import Image,ImageDraw,ImageFont
V="A:/CLAUDE WORK/The_Social_Accords/"; F=ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf",420)
GLUE={'semei kakungulu','muslim country','good news',"children's hospital",'help her','seven women','forty thousand','muslim and','play iowa','named semei'}
WEAK=set("a an the in on at of to for and or but so it its is are was were be i we you they he she his her their our my with by from as than more about who what where that this can even most one two still up not no has have had now local named nineteen twenty hundred".split())
Y,R,B,G,O="#F9E43D","#CC0003","#0B5EC1","#0C7A0C","#E07A00"
class S:
    def __init__(s,n,dur,script): s.n,s.dur,s.script,s.el,s.cam,s.looks,s.d=n,dur,script,[],[],[],V+n+"/src/"
    def e(s,**k): s.el.append(k)
    def c(s,t,at,w,rot=0,dur=None,cut=False):
        k=dict(t=t,at=at,w=w,rot=rot)
        if dur: k["dur"]=dur
        if cut: k["cut"]=True
        s.cam.append(k)
    def fill(s,t,end,sh,col,how="rough",dur=.55,**k): s.e(type="fill",t=t,end=end,shape=sh,color=col,**{"in":how},dur=dur,glow=8,**k)
    def strip(s,t,end,txt,size=112,y=.23,**k): s.e(type="strip",t=t,end=end,text=txt,xy=[.5,y],size=size,**k)
    def title(s,t,end,txt,g,size=180,y=.255,**k): s.e(type="text",t=t,end=end,text=txt,size=size,glow=g,xy=[.5,y],rot=-4,**{"in":"scatter"},**k)
    def two(s,t,end,a,b,g,sa=110,sb=140,y=.27): s.e(type="text",t=t,end=end,lines=[dict(text=a,size=sa),dict(text=b,size=sb,glow=g)],xy=[.5,y],rot=-4,**{"in":"land"},outro="fly" if end-t>2.2 else "cut")
    def emo(s,t,end,ch,h=280,at=None,ref=None,xy=None):
        ch=ch.replace("\ufe0f","")
        f="e_"+"_".join(f"{ord(c):x}" for c in ch)+".png"; im=Image.new("RGBA",(620,620),(0,0,0,0)); ImageDraw.Draw(im).text((310,310),ch,font=F,embedded_color=True,anchor="mm"); im=im.crop(im.getbbox()); im.save(s.d+f)
        s.e(type="cutout",t=t,end=end,image=f,h=h,**(dict(at=at,ref=ref) if at else dict(xy=xy)))
    def pins(s,t,end,at,ref,size=76): s.e(type="pins",t=t,end=end,at=at,size=size,ref=ref)
    def arrow(s,t,end,path,ref,col="#E1AF06",dur=1.0,style="dash",px=(12,30),head=84): s.e(type="arrow",t=t,end=end,path=path,ref=ref,style=style,color=col,px=list(px),head=head,dur=dur)
    def chap(s,n,t,end,col): s.e(type="chapter",n=n,t=t,end=end,color=col)
    def label(s,t,end,txt,at,ref,g,size=150): s.e(type="text",t=t,end=end,text=txt,font="label",size=size,glow=g,at=at,ref=ref,map_wipe=True,rot=-3,outro="cut")
    def save(s):
        W=json.load(open(s.d+"words.json")); cap=[]
        for part in re.split(r"(?<=[.,?!])\s+",s.script.replace("\n"," ").strip()):
            ws=[w.strip(".,?!") for w in part.split()]; best=[(0,[])]+[None]*len(ws)      # best places to break a line
            for j in range(1,len(ws)+1):
                for i in range(max(0,j-6),j):
                    if best[i] is None: continue
                    L=" ".join(ws[i:j])
                    if len(L)>29: continue
                    k=best[i][0]+1.0+abs(len(L)-18)/14+(1.2 if j-i==1 and len(ws)>1 else 0)
                    if j<len(ws): k+=1.6*(ws[j-1].lower() in WEAK)+3*((ws[j-1]+' '+ws[j]).lower() in GLUE)
                    if best[j] is None or k<best[j][0]: best[j]=(k,best[i][1]+[L])
            cap+=best[-1][1]
        shutil.copy(V+"Top3_Crises_V1/src/bed.wav",s.d+"bed.wav")
        json.dump(dict(words="words.json",vo="vo.wav",music="bed.wav",music_db=-7.8,dur=s.dur,looks=s.looks,camera=sorted(s.cam,key=lambda k:k["t"]),elements=s.el,captions=[c for c in cap if c]),open(s.d+"spec.json","w",encoding="utf8"),ensure_ascii=False,indent=1); print(s.n,len(s.el),len(cap))
src=open(sys.path[0]+"/series_text.json",encoding="utf8"); T=json.load(src)

def jewish():
    s=S("Series_Jewish_Communities_E1",54.4,T["Series_Jewish_Communities_E1"]); UG,IN,ID,SU=[32.4,1.3],[79.5,21.5],[118,-2.2],[121.3,-1.8]
    s.looks=[[0,"dark"],[5.05,"sat"],[48.75,"dark"]]
    s.c(0,UG,3,3); s.c(.65,UG,15,0,.62); s.c(1.63,IN,10,-3,cut=True); s.c(2.25,IN,46,0,.6); s.c(2.74,ID,14,3,cut=True); s.c(3.7,ID,54,0,.8)
    for t,e,sh,c,n,at,ref,z in ((0,1.63,"UGA",Y,"Uganda",[32.4,1.5],.65,150),(1.63,2.74,"IND",O,"India",[79.5,22],2.25,165),(2.74,5.05,"IDN",R,"Indonesia",[117,-1.5],3.7,140)): s.fill(t,e,sh,c,"grow",.45); s.label(t,e,n,at,ref,c,z)
    s.c(5.05,[74,16],104,0,cut=True); s.c(10.2,[76,16],112,-2,5.0)
    for i,(sh,c,at) in enumerate((("UGA",Y,UG),("IND",O,IN),("IDN",R,[113.9,0]))): s.fill(5.3+i*.15,10.55,sh,c,"flash",.3); s.e(type="icon",name="magen",t=5.9+i*.18,end=10.55,at=at,glow="#4EA8FF",ref=5.1)
    s.two(6.6,10.4,"Jewish Communities","Around the World","#FFD21E",100,112); s.el[-1]["outro"]="scatter"   # the zoom-out landed on the letter C, which looks like a crescent
    s.chap(1,10.57,26.8,"#E0A800"); s.fill(10.8,26.8,"UGA",Y); s.c(11.4,UG,14,-3,.9); s.c(14.6,[33.2,1.3],10,3,1.2); s.c(19.4,UG,13,-2,1.2); s.c(23.6,[33.4,1.2],10,2,1.6)
    s.title(11.02,12.1,"Uganda","#FFD21E"); s.strip(12.32,14.1,"1919",150); s.strip(14.16,15.95,"SEMEI KAKUNGULU",88); s.emo(15.5,17.85,"📖",270,[32.5,.4],14.6); s.e(type="icon",name="magen",t=17.05,end=19.1,at=[33.9,2.3],glow="#4EA8FF",ref=14.6)
    s.strip(20.0,21.45,"ABOUT 2,000 JEWS",92); s.pins(20.2,21.45,[[34.18,1.08],[34.0,1.2],[34.05,.9],[33.8,1.05]],19.4); s.emo(21.95,26.75,"☕",250,[32.6,-.75],23.6)
    for t,n,at in ((22.7,"magen",[30.9,2.9]),(23.05,"crescent",[32.9,3.0]),(23.55,"cross",[34.6,2.8])): s.e(type="icon",name=n,t=t,end=26.75,at=at,glow="#4EA8FF",ref=23.6)
    s.strip(25.4,26.75,"DELICIOUS PEACE",92)
    s.chap(2,26.82,39.15,"#D06A00"); s.fill(27.0,39.15,"IND",O); s.c(27.7,IN,40,-3,.95); s.c(30.0,[73.2,18.3],13,3,1.5); s.c(35.6,[75.5,19.5],24,-2,1.4); s.c(38.6,IN,38,1,2.0)
    s.title(27.28,28.15,"India","#FF9A2E"); s.emo(29.0,31.3,"⛵",250,[70.6,18.6],30.0); s.pins(29.7,34.05,[[72.88,19.08]],30.0,84); s.strip(29.7,31.4,"NEAR MUMBAI",104); s.strip(31.65,34.0,"7 MEN + 7 WOMEN",92); s.arrow(32.9,34.1,[[69.6,17.3],[71.2,17.8],[72.7,18.55]],30.0,"#0B5EC1",.8)
    s.strip(34.72,36.0,"BENE ISRAEL",112); s.strip(36.4,39.05,"ABOUT 5,000 JEWS",92)
    s.chap(3,39.22,48.7,"#C2181C"); s.fill(39.4,48.7,"IDN",R); s.c(40.1,ID,50,-3,.95); s.c(44.6,SU,17,3,1.4); s.c(48.2,[123.2,0],12,-2,3.0)
    s.title(39.8,41.0,"Indonesia","#FF4A4A",160); s.strip(41.4,43.4,"200+ MILLION MUSLIMS",72); s.strip(44.25,46.6,"SULAWESI",120); s.pins(44.9,48.6,[[124.91,1.3]],48.2,84); s.emo(45.8,48.6,"🕍",250,[123.0,-.9],48.2); s.strip(47.55,48.62,"GATE OF HEAVEN",96)
    s.c(48.75,[74,16],96,0,cut=True); s.c(53.8,[76,16],112,2,5.0)
    for i,(sh,c,at) in enumerate((("UGA",Y,UG),("IND",O,IN),("IDN",R,[113.9,0]))): s.fill(48.75+i*.14,60,sh,c,"flash",.3); s.e(type="icon",name="magen",t=49.0+i*.14,end=51.1,at=at,glow="#4EA8FF",ref=48.8)
    s.two(49.75,51.15,"One big","family","#FFD21E",110,170); s.two(51.25,52.5,"Where","next?","#FFD21E",120,170); s.save()

def kindness():
    s=S("Series_Kindness_No_Religion_E1",48.05,T["Series_Kindness_No_Religion_E1"]); US,VI,PI,NZ,CH=[-96,38.5],[-97.0,28.81],[-80.0,40.44],[173,-41.2],[172.64,-43.53]
    s.looks=[[0,"dark"],[3.55,"sat"],[37.6,"dark"]]; s.fill(0,3.55,"USA",B,"grow",.5); s.c(0,[-90,37],26,3); s.c(.8,[-90,36],64,0,.8); s.c(3.3,[-90,36],72,-2,2.4)
    s.two(.2,1.75,"One small act of","kindness","#FF1E46",92,170); s.emo(.9,3.5,"❤️",260,[-97,35.0],.8); s.strip(1.92,3.5,"3 PLACES THAT NEEDED IT",68); s.pins(2.2,3.5,[VI,PI],.8)
    s.fill(3.55,14.3,"USA",B,"cut",.1); s.c(3.55,US,58,-2,cut=True); s.c(5.6,VI,20,2,1.7); s.c(10.2,VI,14,-2,3.5); s.c(13.9,VI,18,2,3)
    s.strip(3.6,5.3,"JANUARY 2017",112); s.pins(5.3,14.25,[VI],5.6,90); s.title(5.36,6.62,"Victoria, Texas","#4EA8FF",128)
    s.emo(6.75,10.0,"🕌",270,[-100.6,27.7],5.6); s.emo(7.12,10.0,"🔥",180,[-98.4,27.6],5.6); s.strip(7.1,8.75,"BURNED DOWN",108); s.strip(8.82,10.0,"NOWHERE TO PRAY",92)
    s.emo(10.35,14.25,"🕍",260,[-99.9,27.7],10.2); s.emo(12.95,14.25,"🔑",190,[-97.3,27.3],10.2); s.strip(12.48,14.25,"THEY GAVE THEIR KEY",78)
    s.fill(14.3,24.45,"USA",B,"cut",.1); s.c(14.3,US,52,2,cut=True); s.c(16.1,PI,18,-2,1.6); s.c(20.2,PI,13,2,3); s.c(24.0,PI,18,-2,3.4)
    s.strip(14.36,15.72,"OCTOBER 2018",112); s.pins(15.8,24.4,[PI],16.1,90); s.title(15.78,16.9,"Pittsburgh","#4EA8FF",160); s.strip(16.95,19.25,"11 PEOPLE KILLED",92); s.emo(17.7,19.3,"🕯️",250,[-83.6,39.2],16.1)
    s.title(20.24,21.4,"“Muslims”","#1FD05A",165,quote_color="#FFF000"); s.strip(22.1,24.4,"$200,000+",140); s.emo(23.4,24.4,"❤️",210,[-83.2,39.0],24.0)
    s.fill(24.45,31.3,"NZL",G,"rough"); s.c(24.45,[172,-41],44,-2,cut=True); s.c(26.2,CH,16,2,1.5); s.c(30.8,CH,12,-2,4)
    s.strip(24.52,25.76,"MARCH 2019",118); s.pins(25.8,31.25,[CH],26.2,90); s.title(25.8,27.75,"Christchurch","#2EE06A",140); s.strip(27.83,30.0,"51 PEOPLE KILLED",92); s.emo(28.6,30.1,"🕯️",250,[176.4,-45.4],26.2)
    s.fill(31.3,36.1,"USA",B,"cut",.1); s.c(31.3,PI,34,2,cut=True); s.c(32.9,PI,14,-2,1.5); s.c(35.8,PI,19,2,2.5); s.pins(31.5,36.05,[PI],32.9,90); s.strip(31.85,33.5,"PITTSBURGH",112); s.emo(33.1,36.05,"🕍",250,[-83.3,39.2],32.9); s.strip(35.0,36.05,"$40,000+",140)
    s.fill(36.1,37.6,"NZL",G,"cut",.1); s.c(36.1,CH,22,-2,cut=True); s.c(37.5,CH,13,2,1.3); s.strip(36.12,37.55,"$40,000+",140); s.pins(36.15,37.55,[CH],36.2,90); s.emo(36.3,37.55,"❤️",240,[176.6,-46.0],36.2)
    s.c(37.6,VI,10,3,cut=True); s.c(38.2,VI,34,0,.6); s.c(38.3,PI,10,-3,cut=True); s.c(38.95,PI,34,0,.6); s.c(39.03,NZ,8,3,cut=True); s.c(39.7,NZ,34,0,.6)
    for t,e,sh,c,n,at,ref,z in ((37.6,38.3,"USA",B,"Texas",[-98,31],38.2,165),(38.3,39.03,"USA",B,"Pittsburgh",[-80,41],38.95,140),(39.03,40.4,"NZL",G,"New Zealand",[173,-41],39.7,125)): s.fill(t,e,sh,c,"cut",.1); s.label(t,e,n,at,ref,"#4EA8FF",z)
    s.fill(40.4,60,"USA",B,"flash",.3); s.c(40.4,[-88,34],70,0,cut=True); s.c(47.6,[-85,32],92,2,7); s.pins(40.5,60,[VI,PI],40.5)
    s.two(40.46,41.68,"Jews helped","Muslims","#1FD05A",105,160); s.two(41.72,43.0,"Muslims helped","Jews","#4EA8FF",105,170); s.two(43.38,46.1,"Kindness has","no religion","#FF1E46",110,142)
    for t,n,x in ((43.5,"magen",-112),(43.75,"crescent",-88),(44.0,"cross",-64)): s.e(type="icon",name=n,t=t,end=46.1,at=[x,24],glow="#4EA8FF",ref=40.5)
    s.save()

def good():
    s=S("Series_Good_News_E1",50.4,T["Series_Good_News_E1"]); VN,DN,CN,NB,US,TN,IA=[106.3,16.3],[108.2,16.05],[104,35.5],[121.54,29.87],[-96,38.5],[-86.3,35.8],[-91.53,41.66]
    s.looks=[[0,"dark"],[3.0,"sat"],[42.1,"dark"]]; s.c(0,[106,24],20,3); s.c(.9,[106,27],72,0,.8); s.c(2.9,[106,27],80,-2,2); s.fill(0,3.0,"VNM",R,"grow",.45); s.fill(.45,3.0,"CHN",Y,"grow",.45)
    s.two(.0,1.4,"3 good","things","#FFD21E",130,180); s.strip(1.56,2.95,"YOU MISSED THEM",96)
    s.c(3.0,[106,27],96,0,cut=True); s.c(7.3,[106,24],80,2,4.2); s.fill(3.1,7.5,"VNM",R,"flash",.3); s.fill(3.25,7.5,"CHN",Y,"flash",.3); s.two(3.48,7.4,"Good News","on Purpose","#FFD21E",140,140)
    s.chap(1,7.54,19.75,"#C2181C"); s.fill(7.7,19.75,"VNM",R); s.c(8.5,VN,24,-3,.95); s.c(10.6,DN,9,3,1.6); s.c(16.4,DN,6.5,-2,4.5); s.c(18.6,VN,20,2,1.4)
    s.title(7.92,8.98,"Vietnam","#FF4A4A",175); s.strip(9.15,11.7,"DA NANG",120); s.pins(9.3,17.5,[DN],10.6,90); s.emo(12.0,17.5,"🚆",250,[106.2,14.2],10.6); s.strip(12.0,13.3,"A TRAIN IS COMING",82); s.strip(13.95,15.1,"62 YEARS OLD",104); s.strip(15.66,17.55,"HE PULLED HIM OUT",82); s.emo(18.5,19.7,"🏅",270,[104.4,13.6],18.6); s.strip(18.1,19.7,"MEDAL FOR BRAVERY",82)
    s.chap(2,19.81,31.42,"#C79A00"); s.fill(20.0,31.42,"CHN",Y); s.c(20.7,CN,66,-3,.95); s.c(23.2,NB,20,3,1.6); s.c(28.3,NB,13,-2,4.5); s.c(31.2,NB,17,2,2.4)
    s.title(20.26,21.08,"China","#FFD21E"); s.strip(21.2,23.4,"NINGBO",130); s.pins(21.6,31.4,[NB],23.2,90); s.emo(23.8,26.3,"🛵",260,[117.4,30.2],23.2); s.strip(24.98,26.3,"40+ DAYS",140); s.strip(26.4,27.4,"THEY CLEANED",104); s.emo(26.5,27.42,"🧹",250,[118.2,31.6],28.3); s.strip(27.48,28.5,"THEY WASHED",104); s.emo(27.6,28.52,"👕",250,[118.2,31.6],28.3); s.strip(28.6,29.8,"A WHEELCHAIR",104); s.emo(29.0,31.35,"🦽",280,[118.2,31.5],28.3); s.strip(30.3,31.38,"AND A RAMP",112)
    s.chap(3,31.48,42.05,"#1478BE"); s.fill(31.7,42.05,"USA",B); s.c(32.4,US,60,-3,.95); s.c(34.6,[-89,38.6],24,2,1.6); s.c(39.0,[-90.5,40.4],16,-2,3.4); s.c(41.6,[-90,39.5],24,2,2)
    s.title(32.0,33.2,"America","#4EA8FF",175); s.strip(33.35,35.5,"TENNESSEE vs IOWA",82); s.pins(33.5,42.0,[TN,IA],34.6,84); s.arrow(36.0,37.7,[TN,[-90.0,38.2],[-91.5,41.2]],34.6,dur=1.2); s.emo(37.35,42.0,"🏥",230,[-94.4,42.5],39.0); s.strip(38.52,40.6,"$21,000 IN GIFTS",92); s.emo(39.75,42.0,"🎁",190,[-88.8,42.6],39.0); s.strip(40.72,42.0,"FOR THE OTHER TEAM",80)
    s.c(42.1,VN,9,3,cut=True); s.c(42.65,VN,34,0,.5); s.c(42.75,CN,24,-3,cut=True); s.c(43.35,CN,80,0,.55); s.c(43.48,US,20,3,cut=True); s.c(44.1,US,74,0,.6)
    for t,e,sh,c,n,at,ref,z in ((42.1,42.75,"VNM",R,"A friend",VN,42.65,130),(42.75,43.48,"CHN",Y,"Strangers",CN,43.35,130),(43.48,44.8,"USA",B,"A rival",[-98,40],44.1,150)): s.fill(t,e,sh,c,"cut",.1); s.label(t,e,n,at,ref,c,z)
    s.c(44.8,[106,24],84,0,cut=True); s.c(49.9,[106,24],104,2,5); s.fill(44.8,60,"VNM",R,"flash",.3); s.fill(44.9,60,"CHN",Y,"flash",.3); s.two(44.85,46.6,"Good people are","everywhere","#FFD21E",105,150); s.two(46.68,48.55,"Tell me your","good news","#1FD05A",110,150); s.save()

def albania():
    s=S("Series_Righteous_E1_Albania",55.1,T["Series_Righteous_E1_Albania"]); AL,TI,KR=[20.1,41.1],[19.82,41.33],[19.79,41.51]
    s.looks=[[0,"dark"],[7.95,"sat"],[49.45,"dark"]]; s.fill(0,7.95,"ALB",R,"grow",.5); s.c(0,AL,3,3); s.c(.8,AL,10,0,.8); s.c(3.6,AL,8,-2,2.6); s.c(5.6,AL,16,2,1.7); s.c(7.8,AL,20,-1,2)
    s.label(.05,1.45,"Albania",[20.1,41.2],.8,"#FF3A3A",150); s.strip(1.55,3.7,"BEFORE: 200 JEWS",92); s.strip(3.85,5.7,"AFTER: MORE",124); s.title(6.05,7.9,"“How?”","#FFD21E",190,quote_color="#FFF000")
    s.fill(7.95,17.35,"ALB",R,"cut",.1); s.c(7.95,AL,12,0,cut=True); s.c(11.4,AL,7.5,2,3); s.c(14.8,AL,9,-2,3); s.c(16.4,[19.6,43.2],22,1,1.4)
    s.title(9.8,11.2,"“Besa”","#FFD21E",200,quote_color="#FFF000"); s.emo(11.9,14.9,"🚪",330,[20.1,40.6],11.4); s.strip(12.36,14.9,"I PROTECT YOU",100)
    s.strip(15.5,17.3,"1943",150); s.arrow(16.2,17.35,[[15.8,48.6],[17.6,45.6],[19.7,42.4]],16.4,"#1A1A1A",.8,"solid",(14,46),100)
    s.fill(17.35,49.45,"ALB",R,"cut",.1); s.c(17.35,TI,9,-2,cut=True); s.c(18.7,TI,5.2,1,1.2); s.c(24.6,TI,4.2,-2,5); s.c(29.0,TI,5,2,4); s.c(33.4,[19.8,41.42],2.6,-2,1.6); s.c(37.6,[19.8,41.45],2.2,2,3.6); s.c(40.6,AL,8,-2,1.7); s.c(48.8,AL,11,2,7.5)
    s.strip(18.1,19.25,"TIRANA",130); s.pins(17.9,38.6,[TI],33.4,84); s.emo(19.35,21.65,"📷",250,[20.9,40.7],18.7); s.strip(20.2,21.65,"MOSHE MANDIL",100)
    for t,ch,x in ((21.75,"👨",.2),(22.0,"👩",.4),(22.45,"👦",.6),(22.6,"👧",.8)): s.emo(t,23.6,ch,190,xy=[x,.30])
    s.strip(24.45,25.85,"A MUSLIM TEENAGER",82); s.strip(25.9,28.3,"REFIK VESELI, 17",92); s.title(30.45,31.45,"“Can we hide them?”","#FFD21E",104,quote_color="#FFF000"); s.title(31.52,32.6,"“Yes”","#1FD05A",220,quote_color="#FFF000")
    s.arrow(33.2,35.4,[TI,[19.98,41.42],[19.81,41.49]],33.4,dur=1.4); s.emo(33.95,36.0,"⛰️",230,[20.3,41.55],33.4); s.pins(35.1,38.65,[KR],33.4,84); s.strip(35.12,36.9,"KRUJA",130); s.emo(36.35,40.2,"🏠",260,[20.25,41.52],37.6); s.strip(38.75,40.2,"THE WHOLE FAMILY LIVED",70)
    s.strip(40.75,42.5,"1987",150); s.two(42.8,46.35,"Righteous","Among the Nations","#FFD21E",130,96); s.strip(47.1,49.4,"70+ ALBANIANS",100); s.pins(47.3,49.4,[[19.82,41.33],[19.79,41.51],[19.45,41.32],[20.08,41.11],[19.49,40.47],[19.95,40.7],[20.78,40.62],[19.51,42.07],[20.42,42.08],[20.14,40.08]],48.8,60)
    s.fill(49.45,60,"ALB",R,"flash",.3); s.c(49.45,AL,8,0,cut=True); s.c(54.8,AL,12,-2,5.2); s.two(50.3,51.8,"“What religion","are you?”","#FFD21E",112,150); s.emo(52.25,55.1,"🚪",330,[20.1,40.6],50); s.strip(52.1,53.2,"THEY OPENED THE DOOR",74); s.save()
for f in (jewish,kindness,good,albania):
    if len(sys.argv)<2 or sys.argv[1] in f.__name__: f()
