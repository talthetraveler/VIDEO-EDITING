"""Point this kit at your own folders.  python setpaths.py "<folder for your projects>" "<folder where this repo is>"
Rewrites the two fixed paths in every .py and .sh here. Run it once, right after cloning."""
import pathlib, sys
OLD_WORK, OLD_REPO = "A:/CLAUDE WORK/" + "The_Social_Accords", "C:/Users/taldo/Downloads/" + "videos to edit"
work, repo = [a.replace("\\", "/").rstrip("/") for a in sys.argv[1:3]]; n = 0
for p in pathlib.Path(__file__).resolve().parent.rglob("*"):
    if p.suffix in (".py", ".sh", ".json") and p.name != "setpaths.py":
        s = p.read_text(encoding="utf8"); t = s.replace(OLD_WORK, work).replace(OLD_REPO, repo)
        if s != t: p.write_text(t, encoding="utf8", newline="\n"); n += 1
print(n, "files now point at", work, "and", repo)
