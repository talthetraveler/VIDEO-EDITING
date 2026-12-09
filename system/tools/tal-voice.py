"""TAL-VOICE - one line of Tal's cloned voice (ElevenLabs "TAL VOICE"), official API only, cached, gated, costed.

  python tools/tal-voice.py --slug <slug> --line-id <id> --text "<text>" [--preset take-e|fast-1.2] [--dry-run]
  python tools/tal-voice.py --check-account          # free endpoints only: does TAL VOICE exist, characters left

Why it exists (2026-12-09): Nas-style explainers and VO reels sometimes need a BRIDGE line Tal did not record.
This tool makes that one line in his professional voice clone, and refuses everything else.

HARD GUARDS (every one is checked before any network call, also on --dry-run):
  (a) consent    projects/<slug>/consent-voice.json must say {"tal_voice": true}. Tal authorises per project
                 (the Studio writes the file when he ticks the box). A script never writes it.
  (b) speaker    projects/<slug>/plan.json must hold a row whose "id" is --line-id, whose "speaker" is "tal" or
                 "narrator", and whose "line" is the same words as --text. Never a subject's words: a line
                 attributed to anyone else is refused (we never fabricate what an interviewee said).
  (c) budget     characters generated for this project (from system/studio/costs.jsonl) + this line must stay under
                 the project's budget: consent-voice.json "char_budget", else plan.json voice.char_budget,
                 else DEFAULT_BUDGET.
  (d) key        ELEVENLABS_API_KEY from system/.env (or the environment). Never printed, never logged.

CACHE: system/projects/_voice-cache/<sha256>.mp3 + .json, keyed by sha256(spoken text + voice id + model + settings).
An unchanged line is never generated twice. The project gets a pointer: projects/<slug>/vo/tal-voice/<line-id>.json
(cache path, word timings, settings) that the builder reads.

PRONUNCIATION: skills/tal-video-editor/pronunciation.json. eleven_multilingual_v2 does not honour SSML <phoneme> tags,
so names are RESPELLED in the spoken text only. Every respelling keeps the word count, so the alignment maps back 1:1
onto the written words (the vo_build4.py method, proven on "Ha Giang" 2026-11-18). Captions always use the written words.

COSTS: one JSON line per call appended to system/studio/costs.jsonl (the Studio's ledger, same row shape):
provider "elevenlabs", kind "tts", chars, credits_est, cached. USD is only filled when TAL_VOICE_USD_PER_1K_CHARS is
set (the plan's per-character price is not known on this machine); otherwise usd 0 and usd_note says so.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SYSTEM = Path(__file__).resolve().parents[1]          # .../system
REPO = SYSTEM.parent
CACHE = SYSTEM / "projects" / "_voice-cache"
COSTS = SYSTEM / "studio" / "costs.jsonl"
LEXICON = REPO / "skills" / "tal-video-editor" / "pronunciation.json"
API = "https://api.elevenlabs.io/v1"

# "TAL VOICE " professional (fine-tuned) clone. Source: A:/CLAUDE WORK/reels/shorts/tools/vo_build4.py L31
# (the build BRIEF-vo5.md points at). Never the ep31 instant clone.
TAL_VOICE_ID = "3s5Mlp2AkrifV1ZooVYY"
DEFAULT_MODEL = "eleven_multilingual_v2"
DEFAULT_BUDGET = 3000          # characters per project unless consent/plan says otherwise (~3 min of VO)
ALLOWED_SPEAKERS = {"tal", "narrator"}
# ElevenLabs bills multilingual v2 at 1 credit per character; flash / turbo models at 0.5 (their pricing page).
CREDITS_PER_CHAR = {"eleven_multilingual_v2": 1.0, "eleven_flash_v2_5": 0.5, "eleven_turbo_v2_5": 0.5}

# Settings come from memory vo-voice-take-e.md and BRIEF-vo5.md "FINAL VOICE" (picked by measurement 2026-11-11).
# The pause caps are applied by the builder after generation (this tool never trims audio); they ride along in meta.
PRESETS = {
    "take-e": {
        "settings": {"stability": 0.22, "similarity_boost": 0.80, "style": 0.60, "use_speaker_boost": True, "speed": 1.12},
        "pause_caps": {"gap_max": 0.42, "gap_in": 0.24},   # BRIEF-vo5 PAUSE CAP 2026-11-12
        "target_wps": [3.9, 4.3],
        "note": "TAKE E, measured against 6 viral references (vo3/VOICE-PICK.md): 4.05 w/s, pause CV 0.35",
    },
    "fast-1.2": {
        "settings": {"stability": 0.22, "similarity_boost": 0.80, "style": 0.60, "use_speaker_boost": True, "speed": 1.2},
        "pause_caps": {"gap_max": 0.10, "gap_in": 0.04},   # Tal 2026-11-18: "There shouldn't be any pauses"
        "target_wps": [3.9, 4.3],
        "note": "Tal 2026-11-18 survive-series intro: speed 1.2 (ElevenLabs max), no mid-sentence pauses",
    },
}


class Refused(SystemExit):
    pass


def refuse(msg):
    print(f"REFUSED: {msg}")
    raise Refused(2)


# ------------------------------------------------------------------ helpers

def load_key():
    """ELEVENLABS_API_KEY from the environment or system/.env. Returns the key or None. Never prints it."""
    k = os.environ.get("ELEVENLABS_API_KEY")
    if k:
        return k.strip()
    env = SYSTEM / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf8", errors="ignore").splitlines():
            if line.strip().startswith("ELEVENLABS_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'") or None
    return None


def read_json(p, default=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf8"))
    except Exception:
        return default


def norm_words(s):
    return re.sub(r"[^\w']+", " ", (s or "").lower(), flags=re.UNICODE).split()


def api(method, path, key, body=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, method=method,
                                 headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf8") or "{}")
    except urllib.error.HTTPError as e:
        try:
            detail = json.loads(e.read().decode("utf8"))
        except Exception:
            detail = {}
        return e.code, detail


# ------------------------------------------------------------------ pronunciation

def load_lexicon():
    lx = read_json(LEXICON, {}) or {}
    return [e for e in lx.get("entries", []) if e.get("written") and e.get("say") and e.get("active", True)]


def respell(text, entries):
    """Apply respellings to the SPOKEN text only. Every entry must keep the word count. Returns (spoken, applied)."""
    spoken, applied = text, []
    for e in sorted(entries, key=lambda x: -len(x["written"])):
        w, s = e["written"], e["say"]
        if len(w.split()) != len(s.split()):
            print(f"  lexicon: skipped '{w}' -> '{s}' (would change the word count)")
            continue
        pat = r"(?<![\w])" + re.escape(w) + r"(?![\w])"
        if re.search(pat, spoken, flags=re.IGNORECASE):
            spoken = re.sub(pat, s, spoken, flags=re.IGNORECASE)
            applied.append({"written": w, "say": s})
    return spoken, applied


# ------------------------------------------------------------------ gates

def gate_consent(slug):
    p = SYSTEM / "projects" / slug / "consent-voice.json"
    if not p.exists():
        return False, f"no consent file at projects/{slug}/consent-voice.json (Tal authorises per project)", {}
    c = read_json(p)
    if not isinstance(c, dict):
        return False, "consent-voice.json is unreadable", {}
    if c.get("tal_voice") is not True:
        return False, 'consent-voice.json does not say {"tal_voice": true}', c
    return True, "consent ok", c


def gate_speaker(slug, line_id, text):
    plan = read_json(SYSTEM / "projects" / slug / "plan.json")
    if not isinstance(plan, dict):
        return False, f"no readable projects/{slug}/plan.json: a TAL VOICE line must exist in the plan first", None, None
    rows = plan.get("rows") or []
    row = next((r for r in rows if str(r.get("id")) == str(line_id)), None)
    if row is None:
        return False, f"plan.json has no row with id '{line_id}'", plan, None
    spk = str(row.get("speaker", "")).strip().lower()
    if spk not in ALLOWED_SPEAKERS:
        return False, (f"row {line_id} is spoken by '{row.get('speaker')}'. TAL VOICE only speaks lines attributed to "
                       f"Tal or the narrator; an interview subject's words are never generated"), plan, row
    src = ((row.get("hear") or {}).get("source") or "").lower()
    if src and src not in ("tal_voice",):
        return False, f"row {line_id} hear.source is '{src}', not 'tal_voice': change the plan first if Tal agreed", plan, row
    if norm_words(row.get("line")) != norm_words(text):
        return False, (f"--text does not match row {line_id}'s line in plan.json. Update the plan first "
                       f"(the plan is the record of what Tal approved)"), plan, row
    return True, f"speaker '{spk}' ok", plan, row


def spent_chars(slug):
    n = 0
    if COSTS.exists():
        for line in COSTS.read_text(encoding="utf8", errors="ignore").splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("slug") == slug and r.get("provider") == "elevenlabs" and not r.get("cached") and not r.get("dry_run"):
                n += int(r.get("chars") or 0)
    return n


def gate_budget(slug, consent, plan, n_chars):
    budget = consent.get("char_budget") or ((plan or {}).get("voice") or {}).get("char_budget") or DEFAULT_BUDGET
    spent = spent_chars(slug)
    ok = spent + n_chars <= int(budget)
    return ok, f"budget {spent} used + {n_chars} this line = {spent + n_chars} of {budget} chars", int(budget), spent


# ------------------------------------------------------------------ words from the alignment

def words_from_alignment(al, written_text, respelled):
    ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, c0, last = [], "", None, None
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if cur:
                words.append({"word": cur, "start": round(c0, 3), "end": round(last, 3)})
            cur, c0 = "", None
        else:
            c0 = a if c0 is None else c0
            cur += c
            last = b
    if cur:
        words.append({"word": cur, "start": round(c0, 3), "end": round(last, 3)})
    real = written_text.split()
    if respelled and len(real) == len(words):
        for w, r in zip(words, real):
            w["word"] = r
    elif respelled:
        print(f"  WARNING: {len(words)} spoken words vs {len(real)} written; captions must re-align (WhisperX)")
    return words


def log_cost(row):
    COSTS.parent.mkdir(parents=True, exist_ok=True)
    at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    with open(COSTS, "a", encoding="utf8") as f:   # append only
        f.write(json.dumps({"at": at, "month": at[:7], **row}, ensure_ascii=False) + "\n")


# ------------------------------------------------------------------ account check (free endpoints)

def check_account():
    key = load_key()
    if not key:
        print("ELEVENLABS_API_KEY: missing (system/.env)")
        return 1
    print("ELEVENLABS_API_KEY: present (not shown)")
    code, v = api("GET", f"/voices/{TAL_VOICE_ID}", key)
    if code == 200:
        print(f"TAL VOICE {TAL_VOICE_ID}: FOUND, name '{v.get('name')}', category {v.get('category')}, "
              f"fine-tuning {((v.get('fine_tuning') or {}).get('state') or {})}")
    else:
        print(f"TAL VOICE {TAL_VOICE_ID}: NOT confirmed (HTTP {code}: {(v.get('detail') or {}) if isinstance(v, dict) else v})")
    code, s = api("GET", "/user/subscription", key)
    if code == 200:
        used, lim = s.get("character_count"), s.get("character_limit")
        left = (lim - used) if isinstance(used, int) and isinstance(lim, int) else None
        reset = s.get("next_character_count_reset_unix")
        reset_s = datetime.fromtimestamp(reset, timezone.utc).strftime("%Y-%m-%d") if reset else "?"
        print(f"subscription: tier {s.get('tier')}, characters used {used} of {lim}, LEFT {left}, resets {reset_s}")
    else:
        print(f"subscription: not readable (HTTP {code}: {(s.get('detail') or {}) if isinstance(s, dict) else s})")
    return 0


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser(description="one line of TAL VOICE, gated and cached")
    ap.add_argument("--slug")
    ap.add_argument("--line-id")
    ap.add_argument("--text")
    ap.add_argument("--preset", default="take-e", choices=sorted(PRESETS))
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--previous-text", default="", help="context only, not spoken (ElevenLabs previous_text)")
    ap.add_argument("--next-text", default="", help="context only, not spoken (ElevenLabs next_text)")
    ap.add_argument("--dry-run", action="store_true", help="run every gate and the cache lookup; never call the TTS endpoint")
    ap.add_argument("--check-account", action="store_true", help="free endpoints only: voice exists? characters left?")
    a = ap.parse_args()

    if a.check_account:
        return check_account()
    if not (a.slug and a.line_id and a.text):
        ap.error("--slug, --line-id and --text are required (or --check-account)")
    text = re.sub(r"\s+", " ", a.text).strip()
    preset = PRESETS[a.preset]
    settings = preset["settings"]
    print(f"TAL VOICE line {a.slug}/{a.line_id} | preset {a.preset} | model {a.model} | {len(text)} chars"
          + (" | DRY RUN" if a.dry_run else ""))

    # gates, all of them, before anything else
    failures = []
    ok_c, msg_c, consent = gate_consent(a.slug)
    print(f"  gate consent : {'ok ' if ok_c else 'NO '} {msg_c}")
    if not ok_c:
        failures.append(msg_c)
    ok_s, msg_s, plan, row = gate_speaker(a.slug, a.line_id, text)
    print(f"  gate speaker : {'ok ' if ok_s else 'NO '} {msg_s}")
    if not ok_s:
        failures.append(msg_s)

    entries = load_lexicon()
    spoken, applied = respell(text, entries)
    for x in applied:
        print(f"  lexicon      : '{x['written']}' spoken as '{x['say']}'")
    n_chars = len(spoken)
    ok_b, msg_b, budget, spent = gate_budget(a.slug, consent or {}, plan, n_chars)
    key_ok = bool(load_key())

    voice_id = TAL_VOICE_ID
    h = hashlib.sha256(json.dumps({"text": spoken, "voice": voice_id, "model": a.model, "settings": settings},
                                  sort_keys=True, ensure_ascii=False).encode("utf8")).hexdigest()
    mp3, meta_p = CACHE / f"{h}.mp3", CACHE / f"{h}.json"
    cached = mp3.exists() and meta_p.exists()
    print(f"  cache        : {'HIT ' if cached else 'miss'} {h[:16]}... ({CACHE.relative_to(SYSTEM)})")
    if not cached:
        print(f"  gate budget  : {'ok ' if ok_b else 'NO '} {msg_b}")
        if not ok_b:
            failures.append(msg_b)
        print(f"  gate key     : {'ok ' if key_ok else 'NO '} ELEVENLABS_API_KEY {'present (not shown)' if key_ok else 'missing'}")
        if not key_ok:
            failures.append("ELEVENLABS_API_KEY missing")
    est = round(n_chars * CREDITS_PER_CHAR.get(a.model, 1.0), 1)
    rate = os.environ.get("TAL_VOICE_USD_PER_1K_CHARS")
    usd = round(n_chars / 1000 * float(rate), 4) if (rate and not cached) else 0

    if failures:
        refuse("; ".join(failures))

    if a.dry_run:
        print(f"  would {'reuse the cached take' if cached else f'generate {n_chars} chars (~{est} credits)'}; "
              f"nothing sent, nothing written. Settings {json.dumps(settings)}")
        return 0

    if not cached:
        CACHE.mkdir(parents=True, exist_ok=True)
        body = {"text": spoken, "model_id": a.model, "voice_settings": settings}
        if a.previous_text:
            body["previous_text"] = a.previous_text
        if a.next_text:
            body["next_text"] = a.next_text
        t0 = time.time()
        code, j = api("POST", f"/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128",
                      load_key(), body, timeout=180)
        if code != 200 or "audio_base64" not in j:
            print(f"ERROR: ElevenLabs HTTP {code}: {(j.get('detail') if isinstance(j, dict) else j)}")
            return 3
        mp3.write_bytes(base64.b64decode(j["audio_base64"]))
        al = j.get("alignment") or j.get("normalized_alignment")
        words = words_from_alignment(al, text, bool(applied)) if al else []
        meta = {"hash": h, "text": text, "spoken": spoken, "respelled": applied, "voice_id": voice_id,
                "voice_name": "TAL VOICE", "model": a.model, "preset": a.preset, "settings": settings,
                "pause_caps": preset["pause_caps"], "target_wps": preset["target_wps"], "alignment": al,
                "words": words, "chars": n_chars, "made_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "made_for": f"{a.slug}/{a.line_id}", "sec": round(time.time() - t0, 1)}
        meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf8")
    meta = read_json(meta_p, {})
    words = meta.get("words") or []
    dur = (words[-1]["end"] - words[0]["start"]) if len(words) > 1 else 0
    wps = round(len(words) / dur, 2) if dur else None

    ptr_dir = SYSTEM / "projects" / a.slug / "vo" / "tal-voice"
    ptr_dir.mkdir(parents=True, exist_ok=True)
    (ptr_dir / f"{a.line_id}.json").write_text(json.dumps({
        "line_id": a.line_id, "text": text, "speaker": (row or {}).get("speaker"), "audio": str(mp3),
        "cache_hash": h, "preset": a.preset, "settings": settings, "pause_caps": preset["pause_caps"],
        "words": words, "wps_raw": wps, "cached": cached}, ensure_ascii=False, indent=1), encoding="utf8")

    log_cost({"slug": a.slug, "jobId": os.environ.get("STUDIO_JOB_ID"), "step": "voice", "provider": "elevenlabs",
              "kind": "tts", "model": a.model, "voice": "TAL VOICE", "line_id": a.line_id,
              "chars": 0 if cached else n_chars, "credits_est": 0 if cached else est, "cached": cached,
              "usd": usd, **({} if rate else {"usd_note": "plan price per character unknown; set TAL_VOICE_USD_PER_1K_CHARS"}),
              "hash": h[:16]})
    tgt = preset["target_wps"]
    flag = "" if (wps is None or tgt[0] <= wps <= tgt[1] + 0.6) else f"  (raw pace outside {tgt}: check after pause caps)"
    print(f"  {'reused' if cached else 'generated'}: {mp3.name} | {len(words)} words | raw {wps} w/s{flag}")
    print(f"  pointer: projects/{a.slug}/vo/tal-voice/{a.line_id}.json  | apply pause caps {preset['pause_caps']} in the builder")
    print("  NEXT: transcribe the finished line (WhisperX) and read it back against the plan before it goes in a cut.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refused as e:
        sys.exit(e.code)
