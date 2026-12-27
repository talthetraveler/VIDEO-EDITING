"""python ear2.py <clip> <a-b> [a-b...] : closer listen of short windows (as English, and the language it hears), with word times inside the clip"""
import sys,os,json,glob,uuid,time,urllib.request,urllib.error,subprocess; from concurrent.futures import ThreadPoolExecutor; sys.stdout.reconfigure(encoding="utf8"); kk=[l.split("=",1)[1].strip().strip('"') for l in open("C:/Users/taldo/Downloads/videos to edit/system/.env",encoding="utf8") if l.startswith("GROQ_API_KEY")][0]; k=sys.argv[1]; m=glob.glob(f"aud/*_{k}.mp3")[0]
def go(f,F,url="transcriptions"):
    u=uuid.uuid4().hex; B=b"".join([f'--{u}\r\nContent-Disposition: form-data; name="{q}"\r\n\r\n{v}\r\n'.encode() for q,v in F])+f'--{u}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()+open(f,"rb").read()+f"\r\n--{u}--\r\n".encode()
    for _ in range(8):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://api.groq.com/openai/v1/audio/"+url,B,{"Authorization":"Bearer "+kk,"Content-Type":"multipart/form-data; boundary="+u,"User-Agent":"curl/8"}),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code not in(429,500,502,503): raise
            time.sleep(min(60,float(e.headers.get("retry-after") or 8)+1))
def one(w):
    a,b=map(float,w.split("-")); f=os.environ["TEMP"].replace("\\","/")+f"/claude/dek/e2_{k}_{a}.mp3"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",m,"-ac","1","-b:a","64k",f],check=True); q=[("model","whisper-large-v3"),("response_format","verbose_json"),("timestamp_granularities[]","word")]; e=go(f,q+[("language","en")]); h=go(f,q+[("language","he")]); o=f"[{w}] EN: "+" ".join(f"{x['word'].strip()}@{a+x['start']:.1f}" for x in e["words"])+f"\n    HE: {h['text'].strip()}"; os.remove(f); return o
with ThreadPoolExecutor(3) as e: print("\n".join(e.map(one,sys.argv[2:])))
