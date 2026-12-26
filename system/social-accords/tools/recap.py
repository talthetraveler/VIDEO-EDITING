# captions, title, logo, ending and sound again; the pictures and the mix are kept.  python recap.py PROJECT
import sys,os,subprocess,re
N=sys.argv[1]; V="A:/CLAUDE WORK/The_Social_Accords/"+N; EP=V+"/Edit_Project"; os.chdir(EP); sys.path.insert(0,EP); sys.argv=["build.py","--plan"]
src=open("build.py",encoding="utf8").read(); i=src.index("    import caps; caps.main("); ind=src[i:].split("\n"); body=[]
for l in ind:
    if l.startswith("    "): body.append(l[4:])
    else: break
head=src[:src.index("if __name__")] if "if __name__" in src else src[:src.rfind("\nif ",0,i)]
exec(compile(head+"\n"+"\n".join(body),"build.py","exec"),{"__name__":"recap","__file__":EP+"/build.py"})
