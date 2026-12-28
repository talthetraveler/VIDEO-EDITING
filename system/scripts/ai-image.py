"""Make or edit a picture with OpenAI through the Codex app that is signed in with Tal's ChatGPT plan. No API key, no extra cost per picture.

  PYTHONUTF8=1 python system/scripts/ai-image.py --out system/projects/<slug>/assets/desk.png --prompt "..." [--kind broll|thumb|edit|cutout|plain] [--ref a.jpg b.jpg] [--shape 16:9|9:16|1:1]
  PYTHONUTF8=1 python system/scripts/ai-image.py --check        is Codex here, signed in with ChatGPT, and can it make pictures

Codex runs in a new empty folder and read-only, so it sees the prompt and the --ref pictures and nothing else of the project.
This script (not Codex) copies the picture to --out. It never overwrites: a second one becomes name-v2.png.
Exit codes: 0 saved | 2 not installed or not signed in | 3 no picture came back (a limit, a refusal) | 4 the picture is not what was asked (no transparency).
If it exits 2 or 3: TELL TAL. Never move on to a paid API by yourself."""
import argparse,glob,os,pathlib,re,shutil,subprocess,sys,tempfile
HOME=pathlib.Path(os.environ.get("CODEX_HOME") or pathlib.Path.home()/".codex"); MADE=HOME/"generated_images"
KIND={
"plain":"",
"broll":"A photorealistic documentary still, as if from a real camera: natural light, real texture, true colours, slight imperfection. No text, no logos, no watermark. No recognisable real person.",
"thumb":"A YouTube thumbnail picture: ONE clear subject, big in the frame, strong contrast between subject and background, readable at 120 pixels wide. Keep the lower right corner free (the video length sits there). No text unless the request gives exact words.",
"edit":"Edit the attached picture. Change ONLY what the request says; keep every face, body, pose, the framing and everything else exactly as it is.",
"cutout":"A clean cutout of the subject on a genuinely transparent background (real alpha channel). No shadow, no backdrop, no checkerboard pattern."}
def exe():
    c=shutil.which("codex"); L=glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\OpenAI\Codex\bin\*\codex.exe"))
    return max(L,key=os.path.getmtime) if L else c
def env():
    e=dict(os.environ); [e.pop(k,None) for k in("OPENAI_API_KEY","CODEX_API_KEY","OPENAI_BASE_URL")]; return e   # the plan only, never a key
def check():
    x=exe()
    if not x: print("Codex is not installed on this computer."); return 2
    s=subprocess.run([x,"login","status"],capture_output=True,text=True,env=env(),timeout=60); t=(s.stdout+s.stderr).strip().splitlines(); t=t[-1] if t else "no answer"
    if "ChatGPT" not in t: print("Codex is not signed in with ChatGPT:",t,"\nTal signs in himself in the Codex app."); return 2
    f=subprocess.run([x,"features","list"],capture_output=True,text=True,env=env(),timeout=60).stdout
    if not re.search(r"^image_generation\s.*true",f,re.M): print("Codex is signed in, but picture making is switched off for this account."); return 2
    print("OK:",t,"| picture making is on |",x); return 0
def main():
    a=argparse.ArgumentParser(); a.add_argument("--prompt"); a.add_argument("--prompt-file"); a.add_argument("--out"); a.add_argument("--kind",default="plain",choices=KIND); a.add_argument("--ref",nargs="*",default=[]); a.add_argument("--shape",default="16:9"); a.add_argument("--timeout",type=int,default=420); a.add_argument("--check",action="store_true"); a=a.parse_args()
    c=check()
    if a.check or c: return c
    p=a.prompt or (open(a.prompt_file,encoding="utf8").read() if a.prompt_file else None)
    if not p or not a.out: print("need --prompt (or --prompt-file) and --out"); return 1
    R=[str(pathlib.Path(r).resolve()) for r in a.ref]; miss=[r for r in R if not os.path.isfile(r)]
    if miss: print("missing reference:",miss); return 1
    if a.kind=="edit" and not R: print("--kind edit needs the picture to edit in --ref"); return 1
    ask=("$imagegen Use ONLY the built-in image_gen tool. Never use the command-line fallback, any API key or any other generator. If the built-in tool is unavailable or refuses, reply with one line that starts with NO_IMAGE and the reason, and stop. "
         "Make exactly ONE picture, then reply DONE. Do not try to save, move or copy it.\n\n"+f"Shape: {a.shape}.\n"+(KIND[a.kind]+"\n" if KIND[a.kind] else "")+(f"Attached pictures: {len(R)}, "+("the first one is the picture to edit.\n" if a.kind=="edit" else "reference only.\n") if R else "")+"\nRequest: "+p.strip())
    old={f for f in MADE.rglob("*") if f.is_file()} if MADE.exists() else set()
    with tempfile.TemporaryDirectory(prefix="ai-image-") as d:
        cmd=[exe(),"exec","--ignore-user-config","--skip-git-repo-check","--ephemeral","-s","read-only","-C",d,"--color","never"]+[f"--image={r}" for r in R]+["-"]
        try: q=subprocess.run(cmd,input=ask,capture_output=True,text=True,encoding="utf8",errors="replace",env=env(),timeout=a.timeout)
        except subprocess.TimeoutExpired: print(f"no picture after {a.timeout} s"); return 3
    # another Codex window may be making pictures too: take the one from OUR session
    m=re.search(r"session id: ([0-9a-f-]{36})",q.stdout+q.stderr); new=[f for f in MADE.rglob("*") if f.is_file() and f not in old and f.suffix.lower() in(".png",".jpg",".jpeg",".webp")] if MADE.exists() else []
    new=[f for f in new if m and m[1] in str(f)]
    if not new: print("NO PICTURE. Codex said:",((q.stdout or q.stderr).strip().splitlines() or ["nothing"])[-1][:400]); return 3
    from PIL import Image
    f=max(new,key=lambda x:x.stat().st_mtime); im=Image.open(f); im.load(); o=pathlib.Path(a.out).with_suffix(f.suffix.lower()); o.parent.mkdir(parents=True,exist_ok=True); b=o; n=2
    while o.exists(): o=b.with_name(f"{b.stem}-v{n}{b.suffix}"); n+=1
    shutil.copy2(f,o); print("SAVED",o,im.size,im.mode)
    if a.kind=="cutout":
        lo=im.getchannel("A").getextrema()[0] if im.mode in("RGBA","LA") else 255
        if lo>5: print("WARNING: asked for a transparent background, this picture has none"); return 4
    return 0
if __name__=="__main__": sys.exit(main())
