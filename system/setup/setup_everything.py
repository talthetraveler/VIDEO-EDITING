#!/usr/bin/env python
"""SETUP EVERYTHING - one button that makes this repo work on a new computer.

Tal, 2026-10-16: "I think it should be one button for everything ... so if I
open this up on Codex or another AI, I can edit my videos."

  python system/setup/setup_everything.py           install anything missing, then test it all
  python system/setup/setup_everything.py --check   only test and report, install nothing
  python system/setup/setup_everything.py --all-repos   also clone the OPTIONAL third-party repos (default: only the useful ones)

Full guide: SETUP.md at the repo root (accounts, keys, programs, packages, repos, drives, first run).

Double-clicking SETUP EVERYTHING.cmd at the repo root runs the first form.

Every step is safe to re-run: what already works is detected and skipped.
Programs come from their makers (PyPI, npm, PyTorch, GitHub releases, Hugging
Face); none of them are stored in the repo. Keys are not installed here:
system/.env and the ShortSync config are gitignored - ask Tal for them.
"""
import json
import os
import re
import time
import platform
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # repo root
SYS = ROOT / "system"
BIN = SYS / "bin"
AUDIO_ENV = SYS / ".venv-audio"
WIN = platform.system() == "Windows"
CHECK_ONLY = "--check" in sys.argv
ALL_REPOS = "--all-repos" in sys.argv
RESULTS = []                                        # (name, ok, note)


def run(cmd, cwd=None, timeout=3600, quiet=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=quiet, text=True, timeout=timeout,
                       shell=isinstance(cmd, str))
    return r.returncode, ((r.stdout or "") + (r.stderr or "")) if quiet else ""


def have(exe):
    return shutil.which(exe) is not None


def step(name, test, install=None, note=""):
    """test() -> (ok, detail). If not ok and installing is allowed, install() then re-test."""
    ok, detail = test()
    if not ok and install and not CHECK_ONLY:
        print(f"  installing {name} ...", flush=True)
        try:
            install()
        except Exception as e:                      # keep going; the table reports it
            detail = f"install failed: {e}"
        ok, detail2 = test()
        detail = detail2 if ok else (detail2 or detail)
    RESULTS.append((name, ok, detail or note))
    print(f"  [{'OK ' if ok else '!! '}] {name}  {detail or ''}", flush=True)
    return ok


def audio_py():
    return str(AUDIO_ENV / ("Scripts/python.exe" if WIN else "bin/python"))


def download(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)


def github_asset(repo, tag, pick):
    api = f"https://api.github.com/repos/{repo}/releases/{'tags/' + tag if tag else 'latest'}"
    with urllib.request.urlopen(api) as r:
        rel = json.load(r)
    for a in rel["assets"]:
        if pick(a["name"]):
            return a["browser_download_url"]
    raise RuntimeError(f"no matching asset in {repo} {tag or 'latest'}")


# ---------------------------------------------------------------- the steps
def basics():
    step("Python 3.10+", lambda: (sys.version_info >= (3, 10), platform.python_version()))
    step("Node 20+", lambda: (have("node") and int(run(["node", "-v"])[1].strip().lstrip("v").split(".")[0]) >= 20,
                              run(["node", "-v"])[1].strip() if have("node") else "missing - install Node 24 from nodejs.org"))
    step("git + git-lfs", lambda: (have("git") and run(["git", "lfs", "version"])[0] == 0,
                                   "" if have("git") else "missing - install Git for Windows"))

    def ff_install():
        if WIN:
            run(["winget", "install", "-e", "--id", "Gyan.FFmpeg", "--accept-source-agreements", "--accept-package-agreements"])
        else:
            raise RuntimeError("install ffmpeg with your package manager (brew install ffmpeg / apt install ffmpeg)")
    step("ffmpeg (full build)", lambda: (have("ffmpeg") and "drawtext" in run(["ffmpeg", "-hide_banner", "-filters"])[1],
                                        "" if have("ffmpeg") else "missing"), ff_install,
         note="restart the terminal after a fresh winget install so it is on PATH")


def node_packages():
    step("Node packages (Remotion etc.)",
         lambda: ((SYS / "node_modules" / "remotion").exists(), ""),
         lambda: run("npm install", cwd=SYS, quiet=False))


def python_tools():
    req = SYS / "setup" / "requirements-tools.txt"

    def test():
        missing = []
        for mod in ("whisperx", "faster_whisper", "pyannote.audio", "cv2", "PIL", "soundfile", "scenedetect", "bidi"):
            if run([sys.executable, "-c", f"import {mod}"])[0] != 0:
                missing.append(mod)
        return (not missing, "missing: " + ", ".join(missing) if missing else "WhisperX, pyannote, OpenCV, PySceneDetect ...")
    step("Python tools (WhisperX, pyannote, ...)", test,
         lambda: run([sys.executable, "-m", "pip", "install", "--user", "-r", str(req)], quiet=False))


def binaries():
    ext = ".exe" if WIN else ""
    df = BIN / f"deep-filter{ext}"

    def df_install():
        key = {"Windows": "windows-msvc.exe", "Darwin": ("aarch64-apple-darwin" if platform.machine() == "arm64" else "x86_64-apple-darwin"),
               "Linux": "x86_64-unknown-linux-musl"}[platform.system()]
        download(github_asset("Rikorose/DeepFilterNet", "v0.5.6", lambda n: n.startswith("deep-filter-0.5.6") and n.endswith(key)), df)
        if not WIN:
            df.chmod(0o755)
    step("DeepFilterNet 0.5.6 (everyday denoise)",
         lambda: (df.exists() and run([str(df), "--version"])[0] == 0, run([str(df), "--version"])[1].strip() if df.exists() else ""),
         df_install)

    yd = BIN / f"yt-dlp{ext}"

    def yd_install():
        name = "yt-dlp.exe" if WIN else ("yt-dlp_macos" if platform.system() == "Darwin" else "yt-dlp")
        download(github_asset("yt-dlp/yt-dlp", None, lambda n: n == name), yd)
        if not WIN:
            yd.chmod(0o755)
    step("yt-dlp (reference downloads)", lambda: (yd.exists(), ""), yd_install)


def audio_ai():
    py = audio_py()

    def env_install():
        run([sys.executable, "-m", "venv", str(AUDIO_ENV)])
        run([py, "-m", "pip", "install", "--upgrade", "pip"])
        gpu = have("nvidia-smi") and run(["nvidia-smi", "-L"])[0] == 0
        idx = "https://download.pytorch.org/whl/cu124" if gpu else "https://download.pytorch.org/whl/cpu"
        run([py, "-m", "pip", "install", "torch", "torchaudio", "--index-url", idx], quiet=False)
    step("Audio-AI env + PyTorch (GPU if present)",
         lambda: (Path(py).exists() and run([py, "-c", "import torch"])[0] == 0,
                  run([py, "-c", "import torch;print('torch',torch.__version__,'GPU' if torch.cuda.is_available() else 'CPU')"])[1].strip()
                  if Path(py).exists() else ""),
         env_install)

    # resemble-enhance's own requirements pin deepspeed (training only, does not
    # build on Windows) - so it is installed without them and its runtime needs are listed here
    def resemble_install():
        run([py, "-m", "pip", "install", "resemble-enhance", "--no-deps"], quiet=False)
        run([py, "-m", "pip", "install", "librosa", "omegaconf", "rich", "resampy", "tabulate", "tqdm",
             "numpy<2.3", "pandas", "matplotlib", "celluloid", "ptflops", "scipy", "soundfile"], quiet=False)
    step("Resemble Enhance (Resemble AI) - clean + restore voice",
         # importing it directly needs audio-ai.py's deepspeed stand-in; the self-test is the real proof
         lambda: (run([py, "-c", "import importlib.util as u; assert u.find_spec('resemble_enhance')"])[0] == 0, ""), resemble_install)

    step("Demucs (Meta) - remove music under speech",
         lambda: (run([py, "-c", "import demucs"])[0] == 0, ""),
         lambda: run([py, "-m", "pip", "install", "demucs"], quiet=False))

    step("ClearerVoice-Studio (Alibaba) - split overlapping speakers",
         lambda: (run([py, "-c", "from clearvoice import ClearVoice"])[0] == 0, ""),
         lambda: run([py, "-m", "pip", "install", "clearvoice"], quiet=False))


def self_test():
    """Run every audio tool on a real 3-second clip of speech made on the spot."""
    py = audio_py()
    if not Path(py).exists():
        return
    tmp = SYS / "setup" / "_selftest"
    tmp.mkdir(exist_ok=True)
    src = tmp / "speech.wav"
    # a spoken sentence: Windows SAPI voice, macOS `say`, else a tone (still proves the tools run)
    if WIN:
        ps = ("Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
              f"$s.SetOutputToWaveFile('{src}'); $s.Speak('Testing the audio tools for Tal the traveler.'); $s.Dispose()")
        run(["powershell", "-NoProfile", "-Command", ps])
    elif have("say"):
        run(["say", "-o", str(src), "--data-format=LEI16@22050", "Testing the audio tools."])
    if not src.exists():
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=f=440:d=3", str(src)])
    noisy = tmp / "noisy.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-f", "lavfi", "-i", "anoisesrc=d=4:c=pink:a=0.05",
         "-filter_complex", "[0][1]amix=inputs=2:duration=first", "-ac", "1", "-ar", "44100", str(noisy)])
    tool = str(SYS / "tools" / "audio-ai.py")
    # enhance runs --denoise-only here: same model load, ~5 s. Full enhance took
    # 10 min on this 4 s clip in one measured run - too slow for a setup check.
    for name, args in [("enhance", ["enhance", "--denoise-only", str(noisy), str(tmp / "enhance.wav")]),
                       ("clean", ["clean", str(noisy), str(tmp / "clean.wav")]),
                       ("music", ["music", str(noisy), str(tmp / "music.wav")]),
                       ("separate", ["separate", str(noisy), str(tmp / "separate")])]:
        code, out = run([py, tool] + args, timeout=1800)
        lines = [l for l in out.strip().splitlines() if l.strip() and "%|" not in l and "warn" not in l.lower()]
        last = (lines or [""])[-1][:110]
        RESULTS.append((f"self-test: audio-ai {name}", code == 0, last))
        print(f"  [{'OK ' if code == 0 else '!! '}] self-test {name}  {last}", flush=True)
    shutil.rmtree(tmp, ignore_errors=True)          # nothing kept local


# ============================================================ 2026-12-09 additions (SETUP.md sections 2-6)
# Rule kept: every step tests first, installs only if missing, and --check installs nothing.
HARD_PATH = "C:/Users/taldo/Downloads/videos to edit"      # many scripts hard-code this (SETUP.md 1)
A_DRIVE = Path("A:/") if WIN and Path("A:/").exists() else None
A_TOOLS = (A_DRIVE / "tools") if A_DRIVE else SYS / "vendor" / "a-tools"
HF_CLI_DIR = A_TOOLS / "hyperframes-cli"
HF_CLI_VERSION = "0.9.106"
PINNED = SYS / "setup" / "pinned-repos.json"
REPO_ROOTS = {"vendor": SYS / "vendor", "tab": SYS / "vendor" / "tab-handoff", "toolbox": ROOT / "skills" / "toolbox",
              "atools": A_TOOLS / "repos", "awork": (A_DRIVE / "CLAUDE WORK" / "repos") if A_DRIVE else SYS / "vendor" / "a-work-repos"}

# key NAME -> (required?, what uses it). Values are never printed.
KEYS = {
    "GROQ_API_KEY": (True, "transcription (Groq whisper-large-v3-turbo)"),
    "HF_TOKEN": (True, "speaker diarization / gated models (pyannote); accept the model terms too"),
    "HUGGINGFACE_TOKEN": (False, "second name for the same Hugging Face token"),
    "ELEVENLABS_API_KEY": (True, "TAL VOICE voiceovers (voice id 3s5Mlp2AkrifV1ZooVYY)"),
    "GEMINI_API_KEY": (False, "reference analysis / Ghost Editor (free tier: public references only)"),
    "AGNES_API_KEY": (False, "AI still shots"),
    "SUPABASE_URL": (False, "trial-reel intake database"),
    "SUPABASE_ANON_KEY": (False, "trial-reel intake database"),
    "CLAUDE_CODE_OAUTH_TOKEN": (False, "Studio worker login (or log in with claude.exe auth login)"),
    "ANTHROPIC_API_KEY": (False, "alternative to the Claude login (pay per use)"),
    "OPENAI_API_KEY": (False, "off - future second-opinion transcription"),
}


def nvidia_gpu():
    return have("nvidia-smi") and run(["nvidia-smi", "-L"])[0] == 0


def pip_install(*args):
    return run([sys.executable, "-m", "pip", "install", "--user", *args], quiet=False)


def location_check():
    here = ROOT.as_posix().rstrip("/").lower()
    ok = here == HARD_PATH.lower()
    step("Repo is at the path the scripts expect", lambda: (ok, HARD_PATH if ok else
         f"repo is at {ROOT} but ~110 scripts hard-code {HARD_PATH}: clone there, or rewrite the path (SETUP.md 1)"))


def programs_extra():
    step("GitHub CLI (gh)", lambda: (have("gh"), run(["gh", "--version"])[1].splitlines()[0] if have("gh") else
                                    "missing - winget install GitHub.cli"),
         (lambda: run(["winget", "install", "-e", "--id", "GitHub.cli", "--accept-source-agreements", "--accept-package-agreements"])) if WIN else None)
    step("rclone (Google Drive)", lambda: ((BIN / "rclone" / "rclone.exe").exists() or have("rclone"),
                                            "system/bin/rclone/rclone.exe" if (BIN / "rclone" / "rclone.exe").exists() else
                                            "missing - download rclone from rclone.org into system/bin/rclone/"))
    def gdrive():
        exe = str(BIN / "rclone" / "rclone.exe") if (BIN / "rclone" / "rclone.exe").exists() else ("rclone" if have("rclone") else None)
        if not exe:
            return (False, "rclone missing")
        good = "gdrive:" in run([exe, "listremotes", "--config", str(BIN / "rclone" / "rclone.conf")])[1]
        return (good, "remote gdrive present" if good else "run: rclone config (new remote named gdrive, type drive) - SETUP.md 2")
    step("rclone remote 'gdrive' configured", gdrive)
    step("cloudflared (optional, future tunnel)", lambda: (have("cloudflared") or True,
                                                           "present" if have("cloudflared") else "not installed (optional): winget install Cloudflare.cloudflared"))
    step("Blender 5.3 portable (optional, 3D / map shots)", lambda: (True,
         "present" if any(A_TOOLS.glob("blender-*/blender.exe")) else f"not installed (optional): portable zip into {A_TOOLS}"))


def python_core():
    req = SYS / "setup" / "requirements-core.txt"
    mods = ("faster_whisper", "ctranslate2", "whisperx", "pyannote.audio", "transformers", "torch", "demucs", "librosa",
            "scenedetect", "cv2", "PIL", "soundfile", "scipy", "numpy", "openpyxl", "bidi", "arabic_reshaper", "edge_tts", "deface")

    def test():
        missing = [m for m in mods if run([sys.executable, "-c", f"import {m}"])[0] != 0]
        return (not missing, "missing: " + ", ".join(missing) if missing else f"{len(mods)} core packages import")
    step("Python core packages (requirements-core.txt)", test, lambda: pip_install("-r", str(req)))
    step("google-genai (Gemini client)", lambda: (run([sys.executable, "-c", "import google.genai"])[0] == 0, ""),
         lambda: pip_install("google-genai==2.23.0"))


def gpu_transcription():
    gp = SYS / "tools"
    nv = nvidia_gpu()

    def wheels_ok():
        code = ("import glob,os,site;b=glob.glob(os.path.join(site.getusersitepackages(),'nvidia','*','bin'));"
                "n=[os.path.basename(os.path.dirname(x)) for x in b];print(','.join(sorted(n)))")
        r = run([sys.executable, "-c", code])[1].strip()
        return ("cublas" in r and "cudnn" in r, r or "no nvidia wheels")
    if not nv:
        step("NVIDIA GPU transcription (cuBLAS/cuDNN wheels)", lambda: (True, "no NVIDIA GPU found: transcription runs on CPU (slower, fine)"))
        return
    step("nvidia-cublas-cu12 + nvidia-cudnn-cu12 9.x wheels", wheels_ok,
         lambda: pip_install("nvidia-cublas-cu12", "nvidia-cudnn-cu12==9.*"))

    def smoke():
        code = (f"import sys;sys.path.insert(0,r'{gp}');import gpu_paths,ctypes,ctranslate2;"
                "n=ctranslate2.get_cuda_device_count();"
                "ctypes.WinDLL('cublas64_12.dll');"
                "print('cuda devices',n)")
        c, out = run([sys.executable, "-c", code], timeout=120)
        m = re.search(r"cuda devices (\d+)", out)
        last = (out.strip().splitlines() or [""])[-1][:100]
        return (c == 0 and bool(m) and int(m.group(1)) > 0, last)
    step("CUDA transcription smoke test (gpu_paths + CTranslate2)", smoke)


def hyperframes_cli():
    exe = HF_CLI_DIR / "node_modules" / ".bin" / ("hyperframes.cmd" if WIN else "hyperframes")

    def test():
        if not exe.exists():
            return (False, f"missing at {HF_CLI_DIR}")
        c, out = run([str(exe), "--version"], timeout=120)
        return (c == 0, out.strip().splitlines()[-1][:60] if out.strip() else "no output")

    def install():
        HF_CLI_DIR.mkdir(parents=True, exist_ok=True)
        if not (HF_CLI_DIR / "package.json").exists():
            (HF_CLI_DIR / "package.json").write_text(json.dumps({"name": "hyperframes-cli", "version": "1.0.0", "private": True,
                                                                  "dependencies": {"hyperframes": "^" + HF_CLI_VERSION}}, indent=2))
        run("npm install", cwd=HF_CLI_DIR, quiet=False)
    step(f"HyperFrames CLI {HF_CLI_VERSION} (own folder, pinned)", test, install,
         note="set TEMP/TMP to a roomy drive when rendering: its frame cache is large")


def claude_login_report():
    """REPORT ONLY. Never logs in. Mirrors system/studio/worker.mjs findClaude()."""
    found = None
    base = Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData/Local"))) / "Claude-Data"
    cands = sorted(base.glob("*/claude-code/*/*/claude.exe")) if base.exists() else []
    if cands:
        found = str(cands[-1])
    elif have("claude"):
        found = shutil.which("claude")

    def test():
        if not found:
            return (False, "claude.exe not found: install the Claude desktop app (claude.ai/download), then in PowerShell: claude auth login")
        c, out = run([found, "auth", "status", "--json"], timeout=40)
        try:
            j = json.loads(out)
        except Exception:
            return (False, "could not read 'claude auth status': run `claude auth login` or `claude setup-token`")
        tok = bool(re.search(r"(?m)^\s*(CLAUDE_CODE_OAUTH_TOKEN|ANTHROPIC_API_KEY)\s*=\s*\S", (SYS / ".env").read_text(errors="ignore"))) if (SYS / ".env").exists() else False
        if j.get("loggedIn") or tok:
            return (True, "logged in" + (" (token in .env)" if tok else "") + (f", method {j.get('authMethod')}" if j.get("authMethod") else ""))
        return (False, "not logged in: `claude auth login`, or `claude setup-token` and paste CLAUDE_CODE_OAUTH_TOKEN into system/.env")
    step("Claude Code worker login (report only)", test)


def keys_report():
    env = SYS / ".env"
    vals = {}
    if env.exists():
        for line in env.read_text(encoding="utf8", errors="ignore").splitlines():
            m = re.match(r"\s*([A-Z0-9_]+)\s*=\s*(.*)$", line)
            if m and not line.lstrip().startswith("#"):
                vals[m.group(1)] = bool(m.group(2).strip().strip('"\''))
    if not env.exists():
        RESULTS.append(("system/.env exists", False, "copy system/.env.example to system/.env and fill it in"))
        print("  [!!] system/.env missing: copy system/.env.example to system/.env")
    for name, (required, use) in KEYS.items():
        isset = vals.get(name, False)
        ok = isset or not required
        detail = ("set" if isset else ("MISSING (required)" if required else "missing (optional)")) + " - " + use
        RESULTS.append((f"key {name}", ok, detail))
        print(f"  [{'OK ' if ok else '!! '}] key {name}  {detail[:90]}", flush=True)
    for fname, what in (("spa-config.json", "Frame.io app id (SPA, PKCE)"), ("token-state.json", "Frame.io login")):
        f = SYS / "projects" / "_frameio" / fname
        step(f"{what}", lambda f=f, fname=fname: (f.exists(), "present" if f.exists() else
             "missing - create spa-config.json (SETUP.md 2), then: node system/scripts/frameio-login-spa.mjs" if fname.startswith("spa")
             else "missing - run: node system/scripts/frameio-login-spa.mjs"))


def studio_smoke():
    import tempfile
    port = 4477
    data = tempfile.mkdtemp(prefix="studio-smoke-")
    envv = dict(os.environ, STUDIO_PORT=str(port), STUDIO_DATA=data)     # scratch state: never touches the real Studio's files

    def test():
        server = SYS / "studio" / "server.mjs"
        if not server.exists() or not have("node"):
            return (False, "studio/server.mjs or node missing")
        p = subprocess.Popen(["node", str(server)], cwd=str(SYS), env=envv, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for _ in range(40):
                time.sleep(0.5)
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/status", timeout=3) as r:
                        return (r.status == 200, f"answered /api/status on spare port {port}")
                except Exception:
                    if p.poll() is not None:
                        return (False, "server exited early")
            return (False, "no answer in 20 s")
        finally:
            p.terminate()
            try:
                p.wait(timeout=10)
            except Exception:
                p.kill()
            shutil.rmtree(data, ignore_errors=True)
    step("Tal Studio starts + answers /api/status (then stopped)", test)


def qa_gate_smoke():
    import tempfile
    gate = SYS / "scripts" / "qa-gate.mjs"

    def test():
        if not gate.exists() or not have("ffmpeg") or not have("node"):
            return (False, "qa-gate.mjs, ffmpeg or node missing")
        tmp = Path(tempfile.mkdtemp(prefix="qa-smoke-"))
        try:
            clip = tmp / "synthetic.mp4"
            c, out = run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=2",
                          "-f", "lavfi", "-i", "sine=f=440:d=2", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-color_range", "tv",
                          "-c:a", "aac", "-shortest", str(clip)])
            if c != 0:
                return (False, "could not make the 2 s test clip")
            c, out = run(["node", str(gate), str(clip), "--no-sheet", "--min-len", "1"], cwd=str(SYS), timeout=300)
            ran = (tmp / "synthetic.mp4.qa.json").exists() or (tmp / "synthetic.qa.json").exists() or any(tmp.glob("*.qa.json"))
            last = (out.strip().splitlines() or [""])[-1][:90]
            return (ran, ("gate ran, wrote its .qa.json: " if ran else "gate did not write a .qa.json: ") + last)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    step("QA gate on a 2 s synthetic clip (temp folder)", test)


def a_drive_layout():
    """FOOTAGE IN / VIDEOS OUT junctions to A:, and .claude/skills -> skills. SETUP.md 6."""
    if not WIN:
        return
    skills_link = ROOT / ".claude" / "skills"

    def sk_test():
        return (skills_link.exists(), "junction present" if skills_link.exists() else "missing: .claude/skills must point at skills/ (mklink /J)")

    def sk_install():
        skills_link.parent.mkdir(exist_ok=True)
        run(["cmd", "/c", "mklink", "/J", str(skills_link), str(ROOT / "skills")])
    step("Junction .claude/skills -> skills/", sk_test, sk_install)
    if not A_DRIVE:
        RESULTS.append(("A: drive (optional big-disk layout)", True, "no A: drive: everything stays on C: (needs ~60 GB free)"))
        print("  [OK ] A: drive: none found, everything stays on C:")
        return
    off = A_DRIVE / "videos-to-edit-offload"
    for name in ("FOOTAGE IN", "VIDEOS OUT"):
        loc = ROOT / name

        def t(loc=loc):
            if loc.is_symlink() or loc.exists():
                return (True, "present")
            return (False, f"missing: mklink /J \"{loc}\" \"{off / loc.name}\"")

        def i(loc=loc, name=name):
            (off / name).mkdir(parents=True, exist_ok=True)
            run(["cmd", "/c", "mklink", "/J", str(loc), str(off / name)])
        step(f"Junction {name} -> A:\\videos-to-edit-offload", t, i)


def pinned_repos():
    """Clone each documented third-party repo at its tested commit WHEN it is missing. Never pip/npm installs them."""
    if not PINNED.exists():
        RESULTS.append(("pinned repo list", False, "system/setup/pinned-repos.json missing"))
        print("  [!!] pinned-repos.json missing")
        return
    if not have("git"):
        RESULTS.append(("third-party repos", False, "git missing"))
        return
    repos = json.loads(PINNED.read_text(encoding="utf8"))
    patches = ROOT / "skills" / "toolbox" / "patches"
    for r in repos:
        if r["group"] == "never" or not r["commit"] or r["where"] not in REPO_ROOTS:
            continue
        if r["group"] == "optional" and not ALL_REPOS:
            continue
        dest = REPO_ROOTS[r["where"]] / r["name"]
        short = r["commit"][:7]

        def test(dest=dest, short=short):
            if (dest / ".git").exists():
                head = run(["git", "-C", str(dest), "rev-parse", "HEAD"])[1].strip()
                return (True, f"present @ {head[:7]}" + ("" if head.startswith(short) else f" (pinned {short})"))
            return (False, f"missing: {dest}")

        def install(dest=dest, r=r):
            dest.parent.mkdir(parents=True, exist_ok=True)
            run(["git", "-c", "core.hooksPath=NUL" if WIN else "core.hooksPath=/dev/null", "clone", r["url"], str(dest)], quiet=False)
            run(["git", "-C", str(dest), "checkout", "--quiet", r["commit"]])
            pf = patches / (r["name"] + ".patch")
            if not pf.exists() and r["name"] == "ai-youtube-shorts-generator":
                pf = patches / "ai-youtube-shorts-generator-opencv5.patch"
            if pf.exists():
                if run(["git", "-C", str(dest), "apply", "--check", str(pf)])[0] == 0:
                    run(["git", "-C", str(dest), "apply", str(pf)])
        step(f"repo {r['name']} ({r['where']})", test, install)


def never_install_note():
    names = [r["name"] for r in json.loads(PINNED.read_text(encoding="utf8")) if r["group"] == "never"] if PINNED.exists() else []
    print("\n  NOT cloned on purpose (security / licence), never install: " + ", ".join(names))


def main():
    print(f"SETUP EVERYTHING  ({'check only' if CHECK_ONLY else 'install + test'})  repo: {ROOT}\n", flush=True)
    for part in (basics, location_check, programs_extra, node_packages, python_tools, python_core, gpu_transcription,
                 binaries, hyperframes_cli, audio_ai):
        print(f"\n== {part.__name__}", flush=True)
        part()
    print("\n== keys + logins (names only, never values)", flush=True)
    keys_report()
    claude_login_report()
    print("\n== layout, junctions, third-party repos", flush=True)
    a_drive_layout()
    pinned_repos()
    never_install_note()
    print("\n== smoke tests", flush=True)
    studio_smoke()
    qa_gate_smoke()
    if not CHECK_ONLY:
        self_test()                      # audio-AI self-test makes files and runs slow models: skipped in --check
    print("\n" + "-" * 78)
    bad = [r for r in RESULTS if not r[1]]
    for name, ok, note in RESULTS:
        print(f"{'OK ' if ok else 'XX '} {name:<52} {note[:60] if note else ''}")
    print("-" * 78)
    print("Keys are not installed by this script: fill system/.env from system/.env.example (SETUP.md section 2).")
    print(f"{len(RESULTS) - len(bad)}/{len(RESULTS)} working." + ("" if not bad else "  Fix the XX lines above, then run this again."))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
