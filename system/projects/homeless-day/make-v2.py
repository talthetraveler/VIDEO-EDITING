# Writes edit.json beats for V2 (Tal's storyline). Re-run to regenerate.
import json, sys
I={l.split()[0][4:]:l.split()[1] for l in open("projects/homeless-day/clips.txt")}
B=[]
def own(n,a,e,why,**p):
    push={"manual":True,"z":[1,1],"x":0.5,"y":0.5}; push.update(p)
    B.append([I[n],a,e,0.5,why,None,push])
def cover(pic,pa,audio,aa,dur,why,**p):
    push={"manual":True,"z":[1,1],"x":0.5,"y":0.5,"audio":{"id":I[audio],"at":aa}}; push.update(p)
    B.append([I[pic],pa,round(pa+dur,2),0.5,why,None,push])

own("6475",1.72,6.06,"HOOK POV cash fan: 'For a thousand shekels, will you do an act of kindness with me right now?' 'I'm good bro, thank you'")
own("0557",1.06,4.35,"cyclist: 'Stop what you're doing right now' 'I don't have time'")
# >>> SLOT: Tal to camera - 'Today is World Kindness Day, so I need to find a stranger to do an act of kindness with' (not filmed yet)
own("0558",2.20,10.45,"'Excuse me. I'll give you a thousand shekels and we'll go do a good deed together' 'A good deed together?' 'Bro I'm a barber, I'm on my way to work' (held long, the watch look)")
own("0558",10.60,12.25,"'Bro, you live once. Let's go make someone happy.'")
own("0558",16.56,20.75,"'You're a barber?' 'Yeah' 'Let's go give a haircut to a homeless together' 'A haircut to a homeless?'")
own("0558",24.70,32.40,"THE TURN: 'Leave the money. We'll buy them food and clothes and give them a haircut' 'Are you serious?' 'Are you down? Let's do it right now'")
own("0559",4.20,9.60,"walk-up, wide: 'My friend and I want to give you a free haircut. What do you say?'")
own("0559",9.55,13.45,"PUNCH IN on Ron: 'You're a barber? Really? Come on, let's go'",z=[1.7,1.9],x=0.17,y=0.57)
own("0560",0.0,4.40,"the chair: Ben sets it down, 'Come, come', Ron sits")
own("0561",1.4,3.9,"the cape goes on",nocap=True,mute=True)
cover("0573",0.3,"0562",3.0,3.25,"'How many years have you been homeless?' 'Three years.' over the eye close-up")
cover("0568",0.5,"0562",10.5,2.9,"Q: 'What makes you happy, Ron?' over clipper behind his ear")
own("0562",13.4,18.55,"'Today? Nothing.' 'Why? Was today hard?' 'Every day is hard.'")
cover("0576",0.8,"0562",28.9,1.4,"Q: 'How did you end up like this?' over beard trim")
own("0562",30.3,33.15,"'Because of drugs.'")
own("0566",7.0,11.45,"close-up: 'Father, mother, brothers, sisters?' 'Nothing.'")
cover("0591",1.5,"0562",38.4,1.65,"Q: 'What's your dream, Ron?' over hand on his face")
own("0562",40.05,42.5,"'To be clean.' 'That's your dream?'")
cover("0570",1.0,"0566",44.3,1.45,"Q: 'What do you tell the young generation?' over the wide trim")
own("0566",57.85,63.05,"'Don't touch drugs. Not at all. Not even a little, with friends, nothing.'")
own("0577",0.4,2.6,"Tal fills the bucket",nocap=True,mute=True)
own("0589",7.4,10.4,"water poured over his head",nocap=True,mute=True)
own("0581",1.0,3.6,"shampoo lather",nocap=True,mute=True)
own("0579",9.2,12.95,"hair wash: 'Brother, you're going to be the most handsome man in the country'")
own("0592",15.95,27.7,"Tal washes his hands: 'Who do you miss most in your life?' 'My grandma.' 'She was a good person.'")
own("0594",9.80,13.05,"Ben: 'How does it make you feel when you make people happy?' 'The happiest in the world'")
#own("0596",8.0,14.05,"Ben: 'so much hate in social media, we need to bring more good things like this, more love'")
#own("0599",3.0,6.6,"new jacket goes on",nocap=True,mute=True)
own("0601",8.0,13.4,"Ben styles his hair: 'Yo, you look so handsome. Let's show him what he looks like now'")
own("0602",0.0,5.0,"REVEAL: Tal shows him his photo",nocap=True,mute=True)
own("0605",4.2,6.2,"Ben: 'Ron, this is my last gift, brother' (his own chain)")
own("0605",14.3,18.15,"'You know what this is? It's the light of the soul.'")
own("0616",14.65,20.0,"'How did what we did today make you feel?' 'It was just fun.' 'You enjoyed it?' 'Yes.'")
own("0603",0.0,7.57,"END on his smile: 'like you're the happiest man in the world'")

p="projects/homeless-day/edit.json"; cfg=json.load(open(p,encoding="utf-8"))
cfg["_v1"]="V1 = my own order (HOMELESS_DAY_V1.mp4), built before Tal sent his own edit."
cfg["_v2"]="V2 = Tal's storyline from his own edit (assets/references/homeless-day-tal-edit): Q&A intercut over haircut angles, water montage, his music (demucs no_vocals stem of his edit). Plus his notes 2026-11-13: barber holds 'I'm a barber, on my way to work' (watch), punch in on Ron, then the chair."
cfg["beats"]=B; cfg["out"]="HOMELESS_DAY_V3.mp4"
json.dump(cfg,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(B), round(sum(b[2]-b[1] for b in B),1))
