import json,subprocess,io,sys
from PIL import Image, ImageDraw, ImageFont
vid=sys.argv[1]; out=sys.argv[2]
sh=json.load(open('shots.json',encoding='utf8'))
ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [0.3,0.8]+[s['t1']-0.15 for s in sh]
ims=[]; F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",18)
for t in ts:
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',vid,'-frames:v','1','-vf','scale=270:480','-f','image2pipe','-vcodec','png','-'],capture_output=True)
    im=Image.open(io.BytesIO(r.stdout)).convert('RGB'); ImageDraw.Draw(im).text((4,4),f'{t:.2f}',fill='yellow',font=F,stroke_width=2,stroke_fill='black'); ims.append(im)
cols=7; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(270*cols,480*rows))
for i,im in enumerate(ims): S.paste(im,((i%cols)*270,(i//cols)*480))
S.save(out,quality=85)
