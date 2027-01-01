#!/usr/bin/env python
"""Claude asks Codex (OpenAI) for help, on this Windows computer, on Tal's ChatGPT plan. No API key, no API credits.

Tal, 2027-01-02: Claude is the producer and responsible for everything, Codex is the assistant. It does ONE task, Claude judges the answer.

  python codex-ask.py --check                                                signed in? plan, model, how much of the plan is used
  python codex-ask.py --project <slug> --role script|ideas|review|animation|fix --task "..." [--file P ...] [--image P ...]
      goes on with that video's own talk for that role (each video + role has its own, so stories never mix). --new starts a fresh one.
  python codex-ask.py --project <slug> --role animation --work <name> --task "..."   Codex may write, ONLY in <project>/codex/work/<name>/
Answers: system/projects/<slug>/codex/<role>/. Pictures: ai-image.py --out system/projects/<slug>/codex/images/x.png

Guards: stops at 80% of the 5-hour window or 90% of the week, and after 3 rounds on one talk (--more when a 4th is really worth it)."""
import argparse, base64, glob, json, os, re, shutil, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; PROJ = ROOT / "system/projects"; HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"); ROUNDS, H5, WEEK = 3, 80, 90
ROLE = {
 "script": "Script help. Rewrite or write lines the way Tal talks. Give the lines, then one short reason for each change.",
 "ideas": "Ideas. A few strong, different ones, best first, each with the real shot or sound that makes it work.",
 "review": "Be a stranger on Instagram with no reason to stay. Where would you leave and why, what is confusing, repeated, slow or fake, which single change helps most. Blunt, concrete, name shot numbers. Say what you cannot judge.",
 "animation": "Animation code or design. Real footage beats animation: say so if this one is not needed.",
 "fix": "Technical problem. Find the cause first, show the evidence, then the smallest fix.",
}


def exe():
    c = shutil.which("codex.cmd") or shutil.which("codex")
    if not c: sys.exit("Codex is not installed. Run: npm install -g @openai/codex")
    return c
def env():
    e = dict(os.environ); [e.pop(k, None) for k in ("OPENAI_API_KEY", "CODEX_API_KEY", "OPENAI_BASE_URL")]; return e      # the plan only
def signed_in():
    r = subprocess.run([exe(), "login", "status"], capture_output=True, text=True, encoding="utf8", errors="replace", env=env()); t = (r.stdout + r.stderr).strip()
    if "ChatGPT" not in t: sys.exit("TAL MUST SIGN IN on this computer: run  codex login  and choose 'Sign in with ChatGPT' in the browser.")
    return t
def plan():
    try: p = json.loads((HOME / "auth.json").read_text("utf8"))["tokens"]["id_token"].split(".")[1]; return json.loads(base64.urlsafe_b64decode(p + "=" * (-len(p) % 4)))["https://api.openai.com/auth"]["chatgpt_plan_type"]
    except Exception: return "unknown"
def model():
    """The best model his plan lists today. The one saved in the Codex app may be retired (2027-01-02: gpt-5.6-terra was refused)."""
    try: return min((m for m in json.loads((HOME / "models_cache.json").read_text("utf8"))["models"] if m.get("visibility") == "list"), key=lambda m: m.get("priority", 99))["slug"]
    except Exception: return None
def limits():
    """(5-hour %, week %, paid credits?) as Codex itself reported them last; a window that has passed counts as 0."""
    for f in sorted(glob.glob(str(HOME / "sessions/*/*/*/*.jsonl")), key=os.path.getmtime, reverse=True)[:8]:
        for l in reversed(Path(f).read_text("utf8", "replace").splitlines()):
            if '"rate_limits":{' not in l: continue
            try: r = json.loads(l)["payload"]["rate_limits"]
            except Exception: continue
            g = lambda w: 0 if not w or w["resets_at"] < time.time() else w["used_percent"]
            return g(r.get("primary")), g(r.get("secondary")), bool((r.get("credits") or {}).get("has_credits"))
    return 0, 0, False


def main():
    a = argparse.ArgumentParser(); a.add_argument("--check", action="store_true"); a.add_argument("--project"); a.add_argument("--role", choices=ROLE, default="review"); a.add_argument("--task"); a.add_argument("--file", nargs="*", default=[]); a.add_argument("--image", nargs="*", default=[])
    a.add_argument("--new", action="store_true"); a.add_argument("--more", action="store_true"); a.add_argument("--work"); a.add_argument("--model"); a.add_argument("--effort", default="medium"); a.add_argument("--timeout", type=int, default=540); a = a.parse_args()
    how = signed_in(); h, w, cr = limits()
    if a.check:
        v = subprocess.run([exe(), "--version"], capture_output=True, text=True, env=env()).stdout.strip(); print(f"{v} | {how} | plan: {plan()} | model: {model()}\nused: {h:.0f}% of the 5 hours, {w:.0f}% of the week | paid credits on the account: {'YES, tell Tal' if cr else 'none'} | API key used: no"); return
    if h >= H5 or w >= WEEK: sys.exit(f"PLAN NEARLY USED ({h:.0f}% of 5 hours, {w:.0f}% of the week). Carry on without Codex and tell Tal. Never a paid key.")
    if not a.task or not a.project: sys.exit("needs --project and --task")
    P = PROJ / a.project
    if not P.is_dir(): sys.exit(f"no such project: {P}")
    for f in a.file + a.image:
        if not Path(f).exists(): sys.exit(f"no such file: {f}")
    D = P / "codex"; (D / a.role).mkdir(parents=True, exist_ok=True); sf = D / f"session-{a.role}.json"; S = {} if a.new or a.work or not sf.exists() else json.loads(sf.read_text())
    if S.get("rounds", 0) >= ROUNDS and not a.more: sys.exit(f"{S['rounds']} rounds already on this talk. Decide yourself, or --new for a new question, or --more if one more round is really worth it.")
    cwd = ROOT
    if a.work:
        cwd = (D / "work" / a.work).resolve()
        if D.resolve() not in cwd.parents: sys.exit("--work is a folder name inside the project")
        if cwd.exists() and any(cwd.iterdir()): sys.exit("that work folder has files already: pick a new name, so nothing is overwritten")
        cwd.mkdir(parents=True, exist_ok=True)
    files = "".join(f"\nRead: {Path(f).resolve()}" for f in a.file)
    first = [f"Read first: {ROOT / 'system/codex/GUIDE.md'}"] + [f"Then: {q}" for q in (D / "BRIEF.md", P / "storyboard.json") if q.exists()]
    prompt = a.task + files if S.get("id") else "\n".join(first) + f"\n\nVIDEO: {a.project} (the only project open to you)\nROLE: {ROLE[a.role]}\n{'Write your files in the current folder and nowhere else.' if a.work else 'You are read-only: answer in text.'}\n\nTASK: {a.task}{files}"
    stamp = time.strftime("%Y%m%d-%H%M%S"); out = D / a.role / f"{stamp}.md"; c = [exe(), "exec", "-c", 'forced_login_method="chatgpt"', "-c", f'model_reasoning_effort="{a.effort}"', "-s", "workspace-write" if a.work else "read-only", "-C", str(cwd), "--skip-git-repo-check", "--json", "-o", str(out)]
    if a.model or model(): c += ["-m", a.model or model()]
    for i in a.image: c += ["-i", str(Path(i).resolve())]
    if S.get("id"): c += ["resume", S["id"]]
    t0 = time.time()
    try: r = subprocess.run(c + ["-"], input=prompt, capture_output=True, text=True, encoding="utf8", errors="replace", env=env(), timeout=a.timeout)
    except subprocess.TimeoutExpired: sys.exit(f"CODEX TOOK LONGER THAN {a.timeout} s, no answer")
    if not out.exists() or not out.read_text("utf8").strip():
        err = [x for x in (r.stdout + "\n" + r.stderr).splitlines() if re.search("error|limit|failed", x, re.I)]; print("NO ANSWER FROM CODEX:", (err or ["nothing came back"])[-1][:500], "\nIf this is a plan limit: carry on without Codex and tell Tal. Never a paid key."); sys.exit(3)
    ans = out.read_text("utf8").strip(); out.write_text(f"# Asked\n{a.task}\n\n# Codex\n{ans}\n\n# What Claude did with it\n(fill in)\n", "utf8")
    m = re.search(r'"thread_id"\s*:\s*"([0-9a-f-]{20,})"', r.stdout)
    if not a.work and (m or S.get("id")): sf.write_text(json.dumps({"id": m[1] if m else S["id"], "rounds": S.get("rounds", 0) + 1, "last": stamp}))
    h, w, _ = limits(); print(ans); print(f"\n[codex {time.time() - t0:.0f} s | round {S.get('rounds', 0) + 1} | plan used: {h:.0f}% of 5 h, {w:.0f}% of week | {out.relative_to(ROOT)}]")
if __name__ == "__main__": main()
