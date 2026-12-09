import hashlib,subprocess,time,sys,os,urllib.parse
B="C:/Users/taldo/Downloads/videos to edit/system/projects/carousels/"
jobs=[("nathan-straus","three-brothers.jpg","The_Three_Straus_Brothers.jpg",960),
("nathan-straus","half-length.jpg","Nathan_Straus,_half-length_portrait,_facing_left_LCCN96503939.jpg",1280),
("nicholas-winton","winton-ap-1938.jpg","Nicholas_Winton_(1909-2015)_in_1938_by_the_Associated_Press.jpg",960),
("nicholas-winton","winton-2007-a.jpg","Winton_Nicholas_4637.jpg",1280),
("nicholas-winton","winton-students.jpg","Winton_students_4657.JPG",1280),
("nicholas-winton","fur-das-kind.jpg","Für_das_Kind,_Liverpool_Street_station,_Nov._2015.jpg",1280),
("nicholas-winton","prague-memorial.jpg","Wintons_Prague_memorial_by_Flor_Kent_-_1.jpg",1280),
("nicholas-winton","winton-prague-castle.jpg","Nicholas_Winton_close-up_(cropped).jpg",1280),
("nicholas-winton","winton-2007-b.jpg","Winton_Nicholas_4647.jpg",1280),
("nathan-straus","mar-1922.jpg","Nathan_Straus_on_March_7,_1922.jpg",1280)]
def isimg(p):
    try: return open(p,'rb').read(3)==b'\xff\xd8\xff'
    except: return False
for slug,out,name,w in jobs:
    p=B+slug+"/photos/"+out
    if isimg(p): continue
    h=hashlib.md5(name.encode()).hexdigest()
    q=urllib.parse.quote(name,safe="()_-.,")
    url=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
    for a in range(8):
        subprocess.run(["curl","-s","-A","SocialAccordsCarousel/1.0 (research)","-o",p,url])
        if isimg(p): print("OK",out,flush=True); break
        print("retry",out,a,flush=True); time.sleep(75)
    else: print("FAILED",out,flush=True)
    time.sleep(20)
print("DONE")
