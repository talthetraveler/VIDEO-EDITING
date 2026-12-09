"""GEMINI_VIDEO - STUB. Scene descriptions from Gemini on a small proxy.

Status: STUB ONLY (written 2026-12-09). There is NO network code in this file.
`describe()` runs the two gates, can build the proxy it WOULD send, and then
raises NotImplementedError. Wiring the real request is a deliberate, separate
decision (Tal's: it is a paid, remote call that sends his footage to Google).

What it would send: a 360p, 1 fps, AUDIO-LESS proxy of one clip
(`ffmpeg -an -vf fps=1,scale=-2:360`), never the original, never the sound.
What it would get back: per-second scene descriptions ("who is on screen,
what happens", signs/OCR, reactions) - the thing CLIP cannot do on blurry POV.

Two gates, BOTH required, checked on every call:
  1. GEMINI_API_KEY exists in the environment (or system/.env). Never printed.
  2. system/projects/<slug>/consent-external.json exists and says {"gemini": true}.
     Consent is per project, written by a person, never by a script.
Free-tier Gemini data is used to improve Google products; a paid key only.
"""
import json
import os
import subprocess
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[2]  # .../system


class ExternalCallRefused(RuntimeError):
    """A gate said no. The message says which gate, never the key."""


def _load_env():
    p = SYSTEM / ".env"
    if not p.exists():
        return
    for line in p.read_text(encoding="utf8", errors="ignore").splitlines():
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            k = k.strip()
            if k and k not in os.environ:
                os.environ[k] = v.strip().strip('"').strip("'")


def check_allowed(slug):
    """Return None when both gates pass; raise ExternalCallRefused otherwise."""
    _load_env()
    if not os.environ.get("GEMINI_API_KEY"):
        raise ExternalCallRefused("gemini: GEMINI_API_KEY is not set - refusing")
    consent = SYSTEM / "projects" / slug / "consent-external.json"
    if not consent.exists():
        raise ExternalCallRefused(f"gemini: no consent file at projects/{slug}/consent-external.json - refusing")
    try:
        ok = json.loads(consent.read_text(encoding="utf8")).get("gemini") is True
    except Exception as e:
        raise ExternalCallRefused(f"gemini: consent file unreadable ({type(e).__name__}) - refusing")
    if not ok:
        raise ExternalCallRefused('gemini: consent file does not say {"gemini": true} - refusing')


def build_proxy(src, out_path):
    """The exact file that would be uploaded: 360p, 1 fps, no audio. Local only."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-an", "-vf", "fps=1,scale=-2:360",
                    "-c:v", "libx264", "-crf", "32", "-preset", "veryfast", str(out_path)], check=True)
    return out_path


def describe(src, slug, **_):
    """Gate, then stop. Returns nothing until the real call is written and approved."""
    check_allowed(slug)
    raise NotImplementedError(
        "gemini_video is a stub: both gates passed, but the upload/request code has not been written. "
        "Nothing was sent.")
