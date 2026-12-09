#!/usr/bin/env python
"""Build system/library/library.json + LIBRARY.md (+ thumbs).  PYTHONUTF8=1 python library/build.py

READ-ONLY on everything outside system/library/. The library INDEXES files where they are; nothing is copied
except <=256 px preview thumbnails into library/thumbs/.  Re-runnable: audio analysis is cached in cache/audio.json.
"""
import json, os, re, sys, glob, subprocess, hashlib, collections, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent                     # repo root
SYS = ROOT / "system"
SK = ROOT / "skills"
TV = SK / "tal-video-editor"
GHOST = Path("A:/tools/repos/ghost-editor")
AMUS = Path("A:/CLAUDE WORK/reels/shorts/music")
CACHE = HERE / "cache"; CACHE.mkdir(exist_ok=True)
THUMBS = HERE / "thumbs"; THUMBS.mkdir(exist_ok=True)
E = []
SEEN = set()


def rel(p):
    p = Path(p)
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except Exception:
        return str(p).replace("\\", "/")


def add(id, kind, title, tags, path, how, licence="own", approved=False, formats=None, source="", desc="", **extra):
    if id in SEEN:
        i = 2
        while f"{id}-{i}" in SEEN:
            i += 1
        id = f"{id}-{i}"
    SEEN.add(id)
    e = dict(id=id, kind=kind, title=title, tags=sorted({t.lower() for t in tags if t}), path=path if isinstance(path, str) else rel(path),
             how_to_use=how, licence=licence, approved=approved, formats=formats or [], source=source)
    if desc:
        e["desc"] = desc
    e.update({k: v for k, v in extra.items() if v is not None})
    E.append(e)
    return e


def thumb(src, name, maxpx=256):
    """<=256 px JPEG preview. Returns repo-relative path or None."""
    try:
        from PIL import Image
        src = Path(src)
        if not src.exists():
            return None
        out = THUMBS / (name + ".jpg")
        im = Image.open(src).convert("RGB")
        im.thumbnail((maxpx, maxpx))
        im.save(out, quality=78)
        return "system/library/thumbs/" + out.name
    except Exception as ex:
        print("thumb fail", src, ex)
        return None


def read(p):
    try:
        return Path(p).read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""


# ------------------------------------------------------------------ audio analysis (ffprobe + librosa), cached
AC = CACHE / "audio.json"
ACACHE = json.loads(AC.read_text(encoding="utf-8")) if AC.exists() else {}


def ffprobe_dur(p):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                           capture_output=True, text=True, timeout=30)
        return round(float(r.stdout.strip()), 3)
    except Exception:
        return None


def analyze_sfx(p):
    key = str(p) + ":" + str(os.path.getsize(p))
    if key in ACACHE:
        return ACACHE[key]
    import numpy as np, librosa
    out = {"duration": ffprobe_dur(p)}
    try:
        y, sr = librosa.load(str(p), sr=22050, mono=True)
        if len(y) < 256:
            raise ValueError("short")
        peak = float(np.max(np.abs(y)) + 1e-9)
        rms = float(np.sqrt(np.mean(y ** 2)) + 1e-9)
        out["peak_db"] = round(20 * np.log10(peak), 1)
        out["rms_db"] = round(20 * np.log10(rms), 1)           # loudness proxy (whole-file RMS, dBFS)
        env = np.abs(y)
        k = max(1, int(sr * 0.005))
        env = np.convolve(env, np.ones(k) / k, mode="same")
        e_pk = env.max()
        i10 = int(np.argmax(env > 0.1 * e_pk)); i90 = int(np.argmax(env > 0.9 * e_pk))
        out["attack_ms"] = round(max(0, i90 - i10) / sr * 1000)
        oe = librosa.onset.onset_strength(y=y, sr=sr)
        out["onset_sharpness"] = round(float(oe.max() / (oe.mean() + 1e-6)), 1) if len(oe) else 0   # peak/mean of onset env: high = a clean transient
        out["centroid_hz"] = int(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))
    except Exception as ex:
        out["analysis_error"] = str(ex)[:80]
    ACACHE[key] = out
    return out


CATS = [
    ("whoosh", r"whoosh|swoosh|swish|whip|zip|slide-whistle|tape-rewind|send"),
    ("pop", r"\bpop|bloop|bubble"),
    ("ding", r"ding|chime|kaching|tada|success|confirm|notification|bell|star"),
    ("riser", r"riser|swell|rise|build|rumble|drone"),
    ("impact", r"impact|boom|\bhit\b|gong|clang|thud|slap|stamp|punch|crack|drum|cine-hit|heartbeat"),
    ("typing", r"typing|keyboard|pencil|scribble|marker|write"),
    ("camera", r"shutter|camera|flash|film"),
    ("glitch", r"glitch|error|buzzer|static"),
    ("click", r"click|tick|switch|counter"),
    ("sting", r"sting|piano|violin|trombone|rimshot|dark"),
    ("voice-meme", r"voice|ooh|wow|oof|huh|gasp"),
    ("crowd", r"crowd|applause|laugh|boo|cricket"),
    ("foley", r"paper|wood|glass|door|boots|run|sand|saw|plane|riffle|flip|honk|horn|alarm|vinyl|scratch|boing|fill"),
]
SYN = {  # category -> extra search words
    "whoosh": ["swoosh", "transition", "zoom", "swish", "whip", "movement"],
    "pop": ["bubble", "card", "popup", "appear", "ui"],
    "ding": ["chime", "bell", "success", "notification", "reveal", "positive"],
    "riser": ["build", "tension", "swell", "rise", "drone", "buildup"],
    "impact": ["boom", "hit", "thud", "slam", "stinger", "punch", "title"],
    "typing": ["keyboard", "type", "writing", "text", "pencil"],
    "camera": ["shutter", "photo", "snap", "flash", "polaroid"],
    "glitch": ["digital", "error", "tech", "vhs", "distort"],
    "click": ["tick", "ui", "switch", "counter", "number"],
    "sting": ["dramatic", "piano", "comedy", "reaction"],
    "voice-meme": ["meme", "reaction", "funny", "oof", "wow"],
    "crowd": ["audience", "applause", "laugh", "reaction"],
    "foley": ["texture", "paper", "wood", "ambient"],
}


def categorize(name, role=None, tags=()):
    n = (name + " " + (role or "") + " " + " ".join(tags)).lower()
    for c, rx in CATS:
        if re.search(rx, n):
            return c
    return role if role else "other"


# ================================================================== 1. SOUND
def lic_class(s):
    s = (s or "").lower()
    if s.startswith("cc0"):
        return "CC0"
    if "mixkit" in s:
        return "Mixkit-Free"
    return s or "unknown"


sfx_n = 0
man = {}
mp = GHOST / "library/sfx/manifest.json"
if mp.exists():
    for k, v in json.loads(mp.read_text(encoding="utf-8")).items():
        man[v.get("file", k + ".wav")] = (k, v)
for wav in sorted((GHOST / "library/sfx").glob("*.wav")):
    k, m = man.get(wav.name, (wav.stem, {}))
    a = analyze_sfx(wav)
    cat = categorize(wav.stem, m.get("role"), m.get("tags", []))
    lic_raw = m.get("licence", "")
    lic = "CC0" if lic_raw.lower().startswith("cc0") else "Mixkit-Free (commercial OK, no redistribution as-is)" if "mixkit" in lic_raw.lower() else "unknown (NOT for commercial use until checked)"
    add(f"sfx-ghost-{wav.stem}", "sfx", wav.stem.replace("-", " "), [cat, "sfx", "sound"] + SYN.get(cat, []) + m.get("tags", []) + ([m["role"]] if m.get("role") else []),
        wav, f"Lay on the timeline ~10 dB under the voice; whooshes should PEAK on the cut frame (start 0.13-0.33 s before). ffmpeg: -i {wav.name} adelay=<ms>|<ms>,volume=<dB>dB then amix.",
        lic, False, [], "ghost-editor library/sfx" + (" | " + m.get("source", "") if m.get("source") else ""),
        category=cat, **{x: a.get(x) for x in ("duration", "peak_db", "rms_db", "attack_ms", "onset_sharpness", "centroid_hz")})
    sfx_n += 1

# in-house sets
inhouse = [
    (SYS / "projects/ai-story-kit/mg-sfx", "mg", "AI-story motion-graphic ticks and chimes (counter, pop, success). Used by ai-story-kit engine.py automatically on cards/counters.", "own-synth/generated in-house (no third-party source recorded; treat as own)"),
    (SYS / "projects/ai-story-rami-bassam/v4/sfx", "rami", "The set build-edit.mjs reads for trans:'glitch'/'flash'/'whip' (FX_SFXLIB); copy into a project's sfx/ to use in the AI-story engine.", "generated in-house (ElevenLabs-style originals per memory; no licence file) - treat as own"),
    (SYS / "projects/_pov_assets/sfx", "pov", "POV pop + whoosh used by phrase-captions.py pop-ups (make-sfx.py synthesises equivalents).", "own-synth (make-sfx.py)"),
]
seen_sfx = set()
for d, tag, how, lic in inhouse:
    for wav in sorted(Path(d).glob("*.wav")):
        sig = (wav.name, wav.stat().st_size)
        if sig in seen_sfx:
            continue
        seen_sfx.add(sig)
        a = analyze_sfx(wav)
        cat = categorize(wav.stem)
        if wav.stem.startswith("music"):
            cat = "music-bed"
        add(f"sfx-{tag}-{wav.stem}", "sfx", wav.stem.replace("_", " "), [cat, "sfx", "sound", "own"] + SYN.get(cat, []), wav, how, lic, True, [], f"{tag} sfx set",
            category=cat, **{x: a.get(x) for x in ("duration", "peak_db", "rms_db", "attack_ms", "onset_sharpness", "centroid_hz")})
        sfx_n += 1
add("sfx-script-make-sfx", "sfx", "pop + whoosh generator (synthesised, nothing to license)", ["pop", "whoosh", "synth", "generator", "sfx"], SYS / "scripts/make-sfx.py",
    "python system/scripts/make-sfx.py <outdir> -> pop.wav, whoosh.wav (48 kHz mono). phrase-captions.py lays them ~10 dB under the voice at each pop.", "own-synth", True, ["pov-walk-up"], "make-sfx.py")
add("sfx-script-polaroid-shutter", "sfx", "camera shutter + white flash (synthesised in polaroid-fx.py)", ["camera", "shutter", "flash", "polaroid", "snap", "sfx"], SYS / "scripts/polaroid-fx.py",
    "python scripts/polaroid-fx.py <slug> in.mp4 out.mp4: shutter sound is synthesised there, nothing to license.", "own-synth", True, [], "polaroid-fx.py")

# music: Mixkit set from ghost-editor
mm = GHOST / "library/music/manifest.json"
mman = json.loads(mm.read_text(encoding="utf-8")) if mm.exists() else {}
music_n = 0
for mp3 in sorted((GHOST / "library/music").glob("*.mp3")):
    m = mman.get(mp3.stem, {})
    add(f"music-ghost-{mp3.stem}", "music", mp3.stem.replace("-", " "), ["music", "bed", "background"] + m.get("mood", []) + m.get("styles", []), mp3,
        "Music bed: 9-17 dB under the voice, quietest under the hook; enters at the story turn. Tal usually adds his own music; ask before using.",
        "Mixkit-Free (commercial OK, no attribution)", False, [], "ghost-editor library/music | " + m.get("source", ""),
        duration=m.get("duration") or ffprobe_dur(mp3), lufs_i=m.get("lufs_i"))
    music_n += 1
# our generated beds
for mp3 in sorted(AMUS.glob("*.mp3")):
    txt = AMUS / (mp3.stem + ".txt")
    prompt = read(txt).strip()[:300] if txt.exists() else ""
    words = re.findall(r"[a-z]+", (mp3.stem + " " + prompt).lower())
    add(f"music-own-{mp3.stem}", "music", mp3.stem.replace("-", " "), ["music", "bed", "generated", "instrumental"] + [w for w in words if len(w) > 4][:14], mp3,
        "Generated instrumental bed (elmusic.py, ElevenLabs). Duck 9-17 dB under voice.", "AI-generated for Tal's account (ElevenLabs plan terms; not re-verified)", False, [], "A:/CLAUDE WORK/reels/shorts/music",
        desc=prompt, duration=ffprobe_dur(mp3))
    music_n += 1
# Drive Sound Design (A: copy of the Drive folder; remote id for re-fetch)
DSD = AMUS / "drive-sound-design" / "Background Music"
local_sd = {p.relative_to(ROOT / "assets/music-library/Sound Design/Background Music").as_posix() for p in (ROOT / "assets/music-library/Sound Design/Background Music").rglob("*.mp3")} if (ROOT / "assets/music-library/Sound Design/Background Music").exists() else set()
for f in sorted(DSD.rglob("*")):
    if f.suffix.lower() not in (".mp3", ".wav", ".m4a", ".flac"):
        continue
    r = f.relative_to(DSD).as_posix()
    parts = r.split("/")
    mood = parts[0]; sub = parts[1] if len(parts) > 2 else ""
    add(f"music-drive-{hashlib.md5(r.encode()).hexdigest()[:8]}", "music", f.stem, ["music", "bed", "drive-sound-design", mood.lower(), sub.lower()] + re.findall(r"[a-z]+", f.stem.lower())[:5], f,
        "Local copy on A: of Drive 'Sound Design > Background Music'. remote: rclone --config system/bin/rclone/rclone.conf copy gdrive: --drive-root-folder-id 1o7jEQ6wa9e1vLd-w_vNlQTKHo3ZtP4-v (Background Music/" + r + "). Pick ONE, delete the local copy after the render.",
        "unknown (shared by a stranger; many are commercial artists' instrumentals) - NOT for commercial use until Tal clears it", False, [], "Drive: Sound Design (owner jaxswbusiness@gmail.com)",
        mood=mood, duration=None, also_in_assets_music_library=(r in local_sd))
    music_n += 1
# Viral 100 (remote list only)
vl = AMUS / "viral-100-list.json"
if vl.exists():
    for name, fid, size in json.loads(vl.read_text(encoding="utf-8")):
        add(f"music-viral-{fid[:10]}", "music", re.sub(r"\.(mp3|m4a|wav)$", "", name), ["music", "viral", "trending", "song", "remote"] + re.findall(r"[a-z]+", name.lower())[:6],
            "remote:gdrive/Most Viral 100 Songs/" + name,
            f"remote: rclone --config system/bin/rclone/rclone.conf backend copyid gdrive: {fid} \"A:/CLAUDE WORK/reels/shorts/music/viral/\"  (do NOT use the Drive connector: base64 into chat). First used: Walking on a Dream, 2026-11-12.",
            "unknown (commercial songs; NOT for commercial use; platform audio may mute)", False, [], "Drive: Most Viral 100 Songs (Koussay - Ultimate Editors), id 1MgwCQyMbDBol01xxiE-v-pci4Xy4DXml",
            remote=True, size_bytes=int(size), drive_file_id=fid)
        music_n += 1

# ================================================================== 2. CAPTION STYLES
REF = ROOT / "assets/references"
CAP = [
    # key, title, description, formats, approved, basis, sample
    ("classic", "classic - Segoe UI Black sentence case", "Two short lines, Segoe UI Black ~108 px, WHITE, NO outline, soft drop shadow, sentence case WITH punctuation. Default for street/kindness cuts since 2026-11-16.", ["pov-kindness", "kindness-test", "street-interview"], True,
     "Tal's 2026-11-15 screenshot 'do this'; default 2026-11-16 (memory caption-classic-default)", REF / "caption-classic-what-makes-you-happy/frame.png", "captionStyle:classic"),
    ("tal", "tal - Homeless Day edit captions", "Small bold white sentence case WITH punctuation, thin outline, always ONE line (Arial Bold). Pair with capSize 50.", ["pov-kindness", "human-story"], True,
     "Tal's own Homeless Day edit 2026-11-13, LESSONS 215", None, "captionStyle:tal, capSize:50"),
    ("street", "street - Montserrat ExtraBold, one yellow word", "Montserrat ExtraBold, white, ONE bright-yellow word (255,232,40) per caption, heavy outline, 1-3 words. Pair with captionMaxWords 4.", ["pov-walk-up", "street-interview"], True,
     "Read off his own finished 'MEETING A ... IN ISRAEL' clips 2026-10-10, LESSONS 145", None, "captionStyle:street, captionMaxWords:4"),
    ("gothic", "gothic - Century Gothic Bold (caption option 5)", "Century Gothic Bold, white uppercase, dark outline, ~TWO words a line ('I ACTUALLY / BEAT CANCER'). Same height/timing as street.", ["human-story", "pov-kindness"], True,
     "Tal picked option 5 of six looks, 2026-10-05 (memory caption-style-5-gothic)", None, "captionStyle:gothic"),
    ("karaoke", "karaoke - ALL CAPS, spoken word yellow", "ONE line of 2-4 caps words, Montserrat ExtraBold, white, soft shadow, the word being spoken YELLOW; centre y 0.67. Options karaokeCase:'spoken' (lowercase as said), karaokeItalic, karaokeOutline, per-phrase 'sub' line (Arabic/Hebrew) under it.", ["pov-walk-up", "pov-meta-glasses"], True,
     "Tal 2026-11-20 'Make captions like this!!!' (reel Df8FR3ro9e5) + 2026-11-26 teachers reel DeXlBu5R0Tu", REF / "caption-yellow-Df8FR3ro9e5", "captionStyle:karaoke, karaokeWords:4"),
    ("povsub", "povsub - running subtitle with gold key words", "Sentence case Montserrat Bold ~46 px, white, soft shadow, max 2 short lines, centre y 0.69; key words GOLD (223,193,44) written *word* in phrases.json. Pairs with 'pops' keyword cards (gold serif italic lead-in over big white caps).", ["pov-walk-up"], True,
     "Measured off his 123K reel DewAic1INGP 2026-11-26", REF / "pov-DewAic1INGP/dewaic1ingp.sheet1.jpg", "captionStyle:povsub (+ pops)"),
    ("nas", "nas - Social Accords NAS look", "Sentence case, Bahnschrift SemiCondensed regular, NO outline, soft blurred shadow, white body; the KEY PHRASE in gold #FACC27 at ~1.4x on the line below. White line ~y 0.70, block centre 0.72.", ["nas-explainer", "voiceover-broll"], True,
     "Measured 2026-09-27 off his MATTHEW NO LIMITS / OUR BIG KITCHEN", None, "captionStyle:nas"),
    ("nissim", "nissim - Montserrat Bold 64, yellow translation line", "Montserrat Bold 64, sentence case with punctuation, white #FEFDFC, soft shadow, no outline, centre y 0.634. Optional translation line in yellow #EDE251 at y 0.683.", ["nas-explainer", "ai-story-reel"], True,
     "SA reel DfXceQEiWTw measured 2026-12-05", REF / "sa-nissim-ig-DfXceQEiWTw-2026-12-05/sheet1.jpg", "captionStyle:nissim, capWords:3"),
    ("fabian", "fabian - heavy serif + gold Anton key word", "Source Serif 4 Black, white, thin black outline + soft shadow, up to 2 lines, centre y 0.65; a *marked* key word is drawn UNDER it in gold #FACC27 Anton caps (1.39x). Translation line gold #C3A960.", ["nas-explainer", "ai-story-reel"], True,
     "SA reel DeDBrNIosDd (Fabian & Avi) measured 2026-12-05", REF / "sa-fabian-avi-ig-DeDBrNIosDd-2026-12-05/sheet1.jpg", "captionStyle:fabian, capWords:5"),
    ("nvidia", "nvidia - small white Arial regular", "Small white sans, Arial Regular 48, sentence case, faint soft shadow, no outline, centre y 0.633, up to 4 words.", ["nas-explainer"], True,
     "Tal x NVIDIA in ISRAEL measured 2026-12-05", None, "captionStyle:nvidia, capWords:4"),
    ("ghost-gold", "Ghost Editor - gold editorial captions (#FACC27)", "Ghost Editor editorial captions in HIS gold: brand.capColor '#FACC27' (our patch). Never a new yellow.", ["pov-walk-up", "street-interview"], True,
     "Tal liked 2026-12-01 (memory ghost-editor-yellow-captions)", None, "\"brand\": {\"capColor\": \"#FACC27\"} via ghost-editor (A:/tools/repos/ghost-editor, patch skills/toolbox/patches/ghost-editor.patch)"),
    ("pov-yellow", "POV Meta-glasses yellow ALL CAPS", "YELLOW ALL CAPS capColor [252,254,0] (NOT the measured mustard 205,170,70 which Tal called orange, LESSONS 286), heavy geometric bold, 1-2 words at y 0.75-0.78; the name as a big white caps card.", ["pov-meta-glasses"], True,
     "pov-meta-glasses.md; Tal rejected the mustard (LESSONS 286)", None, "capColor:[252,254,0]"),
    ("default-street-caps", "default - bold white CAPS, heavy stroke", "build-edit.mjs default: Arial Black, bold white ALL-CAPS, dark outline/shadow, lower-middle (y ~0.66). Gold key words are for a hook line only. The original Jamaica V14 look.", ["human-story", "emotional-montage"], True,
     "CLAUDE.md 0b rule 3, amended 2026-09-24", None, "(no captionStyle key)"),
    ("one-word", "one-word captions (captionWords:1)", "ONE word at a time on POV / stranger-story cuts. Needs aligned clips; check word timing.", ["pov-walk-up", "narrated-stranger-story"], True,
     "Tal asked for and liked them 2026-10-04 (memory one-word-captions)", None, "\"captionWords\": 1"),
    ("arno", "arno - white serif caps over a gold Anton word", "ai-story-kit CAPLOOK='arno': white Source Serif caps line over a gold Anton word, both fitted to ONE width, at the TOP (y ~290).", ["ai-story-reel"], True,
     "Tal's Arno & Mubin title block, 2026-12-05", REF / "arno-mubin-popin-2026-12-05", "story.py: CAPLOOK = 'arno'"),
    ("obsession", "obsession - small caption that IS the card text", "ai-story-kit CAPLOOK='obsession' (54 px).", ["ai-story-reel"], False, "ai-story-kit engine.py 2026-12-05", None, "story.py: CAPLOOK = 'obsession'"),
    ("twofont", "twofont - two-face caption", "ai-story-kit CAPLOOK='twofont' (+ TWOFONT_GOLD, TWOFONT_FS 46).", ["ai-story-reel"], False, "ai-story-kit engine.py", None, "story.py: CAPLOOK = 'twofont'"),
    ("rolefont", "rolefont - Founded look (blank light cards, phrases butt)", "ai-story-kit CAPLOOK='rolefont' (ROLEFONT_FS 51): no light leaks, risers, whooshes or counter ticks; phrases butt with no gap.", ["ai-story-reel"], False, "reviews 2026-12-06 (Tal: 'never Deploy orange')", None, "story.py: CAPLOOK = 'rolefont'"),
    ("deploy", "deploy - house look (Oasis + Yahunda)", "ai-story-kit LOOK='deploy': small white sentence line cut on, starred key word big; house transitions + texture; gold SA outro appended after render.", ["ai-story-reel", "ai-explainer"], True,
     "Tal's Oasis/Yahunda edits 2026-11-23 (memory house-look-oasis-yahunda)", None, "story.py: LOOK = 'deploy'"),
]
for g in ("cinematic", "clean", "editorial", "kinetic", "launch", "meme", "pop"):
    p = GHOST / "styles" / (g + ".json")
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        b = d.get("brand", {})
        CAP.append((f"ghost-{g}", f"Ghost Editor style: {g}", d.get("_about", "")[:300] + f" | accent {b.get('accent')} font {b.get('font')} capSize {b.get('capSize')}", ["street-interview"], False,
                    "ghost-editor upstream style (not yet judged by Tal)", None, f"ghost-editor styles/{g}.json"))
for key, title, desc, fmts, appr, basis, sample, call in CAP:
    th = None
    sp = sample
    if sp:
        sp = Path(sp)
        if sp.is_dir():
            c = sorted(list(sp.glob("*.jpg")) + list(sp.glob("*.png")))
            sp = c[0] if c else None
        th = thumb(sp, "cap-" + key) if sp else None
    add(f"caption-{key}", "caption", title, ["caption", "captions", "subtitle", "font", "style", key] + re.findall(r"[a-z]+", desc.lower())[:0] + [f for f in fmts] +
        (["gold", "yellow", "#facc27"] if "gold" in desc.lower() or "yellow" in desc.lower() or "FACC27" in desc else []) + (["uppercase", "caps"] if "caps" in desc.lower() else []) + (["sentence-case"] if "sentence case" in desc.lower() else []),
        ("A:/tools/repos/ghost-editor/styles/" + key[6:] + ".json" if key.startswith("ghost-") and key != "ghost-gold" else "A:/tools/repos/ghost-editor/styles" if key == "ghost-gold" else "system/projects/ai-story-kit/engine.py" if key in ("arno", "obsession", "twofont", "rolefont", "deploy") else "system/scripts/render-caption.py"),
        f"edit.json: {call}. Verify with node system/scripts/selfreview.mjs; read every caption as English.", "own", appr, fmts, basis, desc=desc, thumb=th, sample=rel(sp) if sp else None)

# ================================================================== 3. MOTION
# (a) Remotion effects
for key, title, desc, tags in [
    ("glass", "Liquid-glass graph + counter (Effect of the Day)", "Frosted glass card rises, a line draws while a counter counts startValue -> endValue ($, %, K). Props: title, startValue, endValue, prefix, suffix, decimals, lineColour, shape[], frost, bend, cardTop.", ["counter", "number", "graph", "stat", "glass", "chart"]),
    ("screen", "LCD screen push, word by word", "Words pushed onto an LCD-style screen in sync with speech (Groq word times, each held >= 3 frames). --when say | 2-5, --colour amber.", ["text", "word", "lcd", "kinetic", "screen"]),
    ("shoulder", "Over-the-shoulder zoom with two cards (before/after)", "Zoom pushes into a hand/face with two stat cards ('BEFORE | $3,200 | per month' -> 'AFTER | $32,000'). Face measured by face-eyes.py; LOOK at the check stills.", ["before-after", "number", "compare", "zoom", "cards"]),
]:
    add(f"motion-effect-{key}", "motion", title, ["motion", "remotion", "effect"] + tags, SYS / "src/effects/Root.tsx",
        f"node system/scripts/effect.mjs {key} <clip> [...flags] [--check] (header lists every flag; settings in system/src/effects/settings.ts). 1080x1920.", "own", False, ["talking-to-camera"], "system/scripts/effect.mjs, tal_video_toolkit.pdf 2026-10-21",
        desc=desc, aspect="9:16")
# (b) ai-story-kit fx generators
for key, file, specs, desc, ref, tags in [
    ("clipping", "clipping.py", "clipping.json | ledger.json", "Torn newspaper clipping over footage (red highlighter wipe, marker underline, hand-drawn ellipse, slow zoom out) / typewriter ledger on a desk with red-box wipes and an ellipse round the result.", "Deploy Dfo4Qn5Ce2t, DfFHYOJtB9y; Togi DeoY3BsSaH-", ["newspaper", "clipping", "ledger", "highlight", "document", "headline"]),
    ("socialcard", "socialcard.py", "comment.json | comments.json | profile.json", "Generic social UI on white: one comment, a stack of comments, or a profile header whose follower count rolls up in a red box; highlighter per word in sync.", "Gazi DgKb-8QySub, Grandma DfwmvCkydzn", ["comment", "social", "profile", "followers", "counter", "number", "ui"]),
    ("retroscreen", "retroscreen.py", "editor.json | browser.json", "90s text window typing each word on its onset then drag-selecting; period browser + encyclopedia page with a hard punch-in and selected phrase; CRT finish.", "USVC DgS9LxSiwSI", ["retro", "typing", "browser", "crt", "text", "encyclopedia"]),
    ("maphop", "maphop.py", "maphop-sat.json | maphop-house.json", "Pin, typed label, plane on a dashed trail between two lat/lons; follow or fit camera; satellite (teal Blue Marble + clouds) or house vector look.", "Togi DeoY3BsSaH-", ["map", "route", "plane", "pin", "travel", "location", "satellite"]),
]:
    kind = "map" if key == "maphop" else "motion"
    add(f"{'map' if kind == 'map' else 'motion'}-aikit-{key}", kind, f"ai-story-kit fx/{file}: {specs}", ["motion", "ai-story", "generator", "vertical"] + tags,
        SYS / f"projects/ai-story-kit/fx/{file}",
        f"cd system/projects/ai-story-kit && PYTHONUTF8=1 python fx/{file} fx/examples/<spec>.json A:/_work/<story>/<name>.mp4 [--accent '#FACC27' --dur 3.2]. Render to A:. Captions OFF over these clips. Look with fx/sheet.sh first.",
        "own", True, ["ai-story-reel", "ai-explainer"], "ai-story-kit/fx/README.md; refs " + ref, desc=desc, aspect="9:16", thumb=thumb(SYS / "projects/ai-story-kit/fx/fx-sheet.jpg", "aikit-fx-sheet") if key == "clipping" else None)
add("motion-aikit-engine", "motion", "ai-story-kit engine: cards, wcards, counters, pop-ins, LOOKs", ["motion", "ai-story", "card", "wcard", "counter", "number", "lower-third", "pop-in", "look", "deploy", "engine"],
    SYS / "projects/ai-story-kit/engine.py", "story.py declares CLIPS/shots/LOOK/CAPLOOK; build with build1.sh/new.sh. Counter cards fire mg_counter + mg_chime SFX; list cards fire mg_pop per item (+ mg_success on the last).",
    "own", True, ["ai-story-reel", "ai-explainer"], "ai-story-kit/engine.py", desc="HTML->video engine for AI stories: word cards (wcard), numbered/counter cards, list pop-ins, flags, cut-out pop-in hook, house transitions. Looks: deploy, arno, obsession, twofont, rolefont.", aspect="9:16")
add("motion-cutout-popin-hook", "motion", "cut-out pop-in hook ('THIS / MUSLIM MAN')", ["motion", "hook", "pop-in", "cutout", "this man", "identity", "gold"], TV / "formats/ai-story-reel.md",
    "When the narrator says 'this man/woman' the person is ON SCREEN on that word, popping in (matched-pair: white 'THIS', gold Anton identity). See ai-story-reel.md 2026-12-05 note and cutout-host-story.md hook pop-outs.", "own", True, ["ai-story-reel", "cutout-host-story"], "Tal 2026-12-05 (Thaha & Sarah V1)")
add("motion-polaroid-snap", "motion", "polaroid snap (flash + shutter + photo pop-up)", ["motion", "polaroid", "photo", "snap", "flash", "pop-up", "instant"], SYS / "scripts/polaroid-fx.py",
    "PYTHONUTF8=1 python scripts/polaroid-fx.py <slug> in.mp4 out.mp4 [--crf 20]; edit.json push.pop='photos/N.jpg', popX/popY/popZoom. Runs AFTER phrase-captions.py.", "own", True, ["pov-kindness"], "Tal 2026-11-15 (INST shoot)", desc="2-frame white flash + shutter + the printed photo pops in (0.6->1.04->1.0 in 0.25 s), holds <=2 s; picture dimmed behind.", aspect="9:16")

# (b2) INSERTS TRACK components (2026-12-09): vertical 1080x1920, brand-correct, rendered by scripts/inserts-lib.mjs and laid
#      on a film at its word by scripts/apply-inserts.mjs. Previews: system/inserts/previews/<kind>.jpg (from inserts-test.mjs).
for key, title, desc, tags, fmts in [
    ("map-flyto", "map fly-to: country -> city, gold country, flag + name, pin + gold city name", "Vector Natural Earth map, camera zooms in log space wide -> country (gold, flag sticker + name) -> city (pin drop, ring, gold name on a dark plate). Full frame, nocap. props: country, city | cityLonLat, countryLabel, cityLabel, flag.", ["map", "fly", "zoom", "country", "city", "pin", "place", "location", "israel", "nazareth", "geography", "flag"], ["nas-explainer", "ai-explainer", "voiceover-broll"]),
    ("big-number", "big number: counts up on the word, gold Anton, label under", "The number IS the shot: radial dim, gold Anton counts from 0 (count-up frame rows), lands with a pulse, white Montserrat label. props: value, prefix, suffix, lead, label, from, decimals. nocap.", ["number", "counter", "stat", "big number", "title word", "count up", "statistic", "figure"], ["nas-explainer", "ai-explainer", "voiceover-broll"]),
    ("counter", "counter card: compact dark card in the top half, ticks up", "Dark rounded card with gold border at y ~560: gold label, white Anton number counting; captions stay on. props: value, label, prefix, suffix.", ["counter", "number", "stat", "card", "count up", "ticker"], ["nas-explainer", "voiceover-broll", "ai-explainer"]),
    ("waffle", "waffle chart: 78.7% as 10x10 dots / 8 in 10 as 2x5", "Dots pop in, the share fills gold one by one (partial dot for decimals), the % counts up. props: value, total 100|10, display, label. nocap.", ["waffle", "chart", "percent", "share", "dots", "diagram", "number chart", "in ten", "statistic", "data"], ["nas-explainer", "ai-explainer"]),
    ("timeline", "vertical timeline: years down a gold line", "Up to 6 {year, label} rows; the gold line draws down, each year pops as it is reached, earlier rows dim. props: items, title. nocap.", ["timeline", "years", "history", "dates", "milestone", "chronology", "diagram"], ["nas-explainer", "ai-explainer", "voiceover-broll"]),
    ("kinetic-headline", "kinetic headline: 2-3 key words slam in, Anton, gold emphasis", "One word per line, each slams 1.7 -> 1 with a 3-frame shake (registry headline-slam), the key word gold. props: text, gold[]. nocap.", ["kinetic", "headline", "title", "title word", "key word", "slam", "typography", "gold word"], ["nas-explainer", "ai-explainer", "ai-story-reel"]),
    ("lower-third", "lower third: name + gold rule + role (+ flag)", "Name rises, gold rule draws, role fades (registry lt-accent-underline re-laid for 9:16) at y ~1440 under the captions. props: name, role, flag.", ["lower third", "name", "role", "title", "who", "introduce", "flag"], ["nas-explainer", "voiceover-broll", "pov-walk-up"]),
    ("flag-pop", "flag pop: the country's flag sticker on the word that names it", "Real flag (flag-icons, MIT) in a white rounded frame pops (back.out) with the country name; refuses the Palestinian flag (nas TOP LESSON 4). props: country, label, x, y, size.", ["flag", "country", "pop", "sticker", "nation", "flag pop"], ["nas-explainer", "ai-explainer", "voiceover-broll"]),
    ("quote-card", "quote card: white card, gold quote mark, highlighted words, over blurred footage", "The footage under it blurs and dims; words fade in, highlight phrase sweeps gold, attribution. props: quote, who, highlight. nocap.", ["quote", "card", "words", "statement", "testimony", "blur"], ["nas-explainer", "voiceover-broll", "ai-explainer"]),
    ("receipt-card", "receipt card: the source block over blurred A-roll", "White source card (publisher, date, headline, gold highlighter sweep, SOURCE tag + url) tilted over the blurred, dimmed speaker. props: publisher, date, headline, highlight, url. nocap.", ["receipt", "source", "article", "headline", "proof", "citation", "news", "blur", "card"], ["voiceover-broll", "nas-explainer", "ai-explainer"]),
    ("photo-pop", "photo pop: a real photo in a white frame with its credit", "Framed photo pops in with a slow push inside, caption under, credit line. layout overlay (780 px) or pip (470 px top-left). props: src, credit, caption, aspect.", ["photo", "picture", "archive", "image", "polaroid", "pop", "credit", "pip"], ["nas-explainer", "voiceover-broll", "ai-story-reel"]),
]:
    pv = SYS / f"inserts/previews/{key}.jpg"
    add(f"motion-insert-{key}", "motion", f"INSERT {key} - {title}", ["motion", "insert", "inserts", "vertical", "9:16", "hyperframes", key] + tags,
        SYS / "inserts/components.mjs",
        f'edit.json "inserts": [{{"at": {{"beat": N, "word": "..."}}, "kind": "{key}", "props": {{...}}}}] then node system/scripts/apply-inserts.mjs <slug> --stills (after build-edit, before phrase-captions). Docs: skills/tal-video-editor/MOTION.md.',
        "own (flags: flag-icons MIT; map: Natural Earth public domain)", False, fmts, "system/inserts/components.mjs (2026-12-09)", desc=desc, aspect="9:16",
        thumb=thumb(pv, f"insert-{key}") if pv.exists() else None)

# (c) HyperFrames registry (offline CLI catalog)
hf = CACHE / "hf-catalog.json"
hf_n = 0
if hf.exists():
    for it in json.loads(hf.read_text(encoding="utf-8")):
        dm = it.get("dimensions") or {}
        w, h = dm.get("width", 0), dm.get("height", 0)
        asp = "9:16" if h > w else "16:9" if w > h else "1:1"
        tg = [t.lower() for t in it.get("tags", [])]
        text = (it["name"] + " " + it.get("title", "") + " " + it.get("description", "")).lower()
        kind = "motion"
        extra = []
        if "transition" in tg or re.search(r"\btransition|crossfade|wipe|dissolve\b", it["name"]):
            kind = "transition"
        elif re.search(r"\b(map|globe|geo|route|location)\b", text) and it["type"] == "block":
            kind = "map"
        for rx, t in ((r"counter|count[- ]?up|odometer|ticker|number", "counter"), (r"\bstat|kpi|metric", "stat"), (r"lower.?third", "lower-third"), (r"caption|subtitle|karaoke", "caption"), (r"timeline|roadmap|milestone", "timeline"), (r"chart|graph|bar\b|pie", "chart"), (r"map|globe", "map"), (r"title|headline|kinetic", "title")):
            if re.search(rx, text):
                extra.append(t)
        add(f"hf-{it['name']}", kind, it.get("title") or it["name"], ["hyperframes", it["type"], asp] + tg + extra + (["vertical"] if asp == "9:16" else []), f"hyperframes registry: {it['name']}",
            f"cd <hyperframes project> && HYPERFRAMES_NO_TELEMETRY=1 hyperframes add {it['name']}   (CLI A:/tools/hyperframes-cli/node_modules/.bin/hyperframes; preview: hyperframes catalog {it['name']}). Load skills hyperframes + hyperframes-registry first.",
            "HyperFrames registry (check per-item licence before commercial use)", False, [], "hyperframes catalog --json (v0.9.106)",
            desc=(it.get("description") or "")[:400], aspect=asp, duration_s=it.get("duration"), hf_type=it["type"])
        hf_n += 1

# (d) herk-edit-kit style library (HTML cards, landscape)
reg = SK / "toolbox/herk-edit-kit/style-library/registry.json"
herk_n = 0
if reg.exists():
    r = json.loads(reg.read_text(encoding="utf-8"))
    for st in r["styles"]:
        for c in st["cards"]:
            slots = c.get("slots", [])
            tg = ["herk", "html-card", "landscape", st["id"], c["purpose"], c["tier"]] + slots
            if c["purpose"] == "stat":
                tg += ["number", "counter", "stat"]
            if c["purpose"] == "lower-third":
                tg += ["lower-third", "name"]
            add(f"herk-{c['id']}", "motion", c["id"], tg, SK / "toolbox/herk-edit-kit/style-library" / c["file"],
                f"HTML card (HyperFrames-style). Fill slots {slots}; duration {c['duration']['min']}-{c['duration']['max']} s. Style '{st['id']}' palette {st['palette'].get('accent')}. LANDSCAPE (16:9) - needs a 9:16 re-layout before use in a Reel; no previews rendered on disk.",
                "herk-edit-kit (see skills/toolbox/herk-edit-kit/LICENSE)", False, [], "herk-edit-kit style-library registry.json",
                desc=f"{st['name']} - {c['purpose']} card", aspect="16:9", duration_s=c["duration"]["max"])
            herk_n += 1

# ================================================================== 4. MAPS / DIAGRAMS / DATA
add("map-geomap", "map", "geomap.py - animated highlight map (country/state zoom)", ["map", "highlight", "zoom", "country", "israel", "state", "geojson", "region", "ring", "label", "news-map", "vector"], SYS / "tools/geomap.py",
    "geo_zoom(pid, st, dur, spec, out_prefix) -> (html, tl_lines, sfx). spec: box, view0 (lon,lat,width_deg), view1, hl [(geojson,prop,name)], lines, ring, labels. Data in system/tools/maps/geo/ (countries, us_states, nga). Natural Earth public domain; geoBoundaries NGA CC BY 4.0 (credit).",
    "Natural Earth public domain; geoBoundaries CC-BY-4.0", True, ["ai-explainer", "nas-explainer", "voiceover-broll"], "Tal 2026-11-23 ('when I go to Israel put a map of Israel, zoom in on Israel')", desc="Dark ocean, slate land, thin borders, named regions in gold fading in as the camera arrives.", aspect="9:16")
add("map-mapgen", "map", "mapgen.py - animated route map on NASA Blue Marble", ["map", "route", "satellite", "travel", "pin", "dotted", "nasa", "label", "pan"], SYS / "tools/mapgen.py",
    "route_map(pid, start, dur, points=[('BOSTON',lon,lat),('KABUL',lon,lat)], out_img, lon0, lon1, lat0, lat1) -> (html, tl_lines, sfx). Dotted red route draws, labels stamp in. Base: tools/maps/world-nasa-8192.jpg (NASA, public domain). Satellite mush past ~3.6x zoom: use geomap for tight zooms.",
    "NASA Blue Marble (public domain)", True, ["ai-explainer", "no-money-travel"], "mapgen.py", desc="Camera pans first point -> last while a dotted route draws.", aspect="9:16")
for nm, desc in [("countries.geojson", "world countries 50m (Natural Earth)"), ("us_states.geojson", "US states 110m (Natural Earth)"), ("nga_adm1.geojson", "Nigeria ADM1 (geoBoundaries)")]:
    add(f"map-data-{nm.split('.')[0]}", "map", "geo data: " + desc, ["map", "data", "geojson", nm.split('.')[0].replace("_", " ")], SYS / "tools/maps/geo" / nm, "Feed to geomap.py hl/lines/ring.", "public domain / CC-BY-4.0 (geoBoundaries)", False, [], "system/tools/maps/geo")
add("map-world-nasa", "map", "NASA Blue Marble world image 8192", ["map", "world", "satellite", "nasa", "basemap"], SYS / "tools/maps/world-nasa-8192.jpg", "mapgen.py base image; crop by lon/lat box.", "public domain", False, [], "system/tools/maps")
for tq, d in [("static-map", "Static map still"), ("mapbox", "Mapbox GL camera moves"), ("maplibre", "MapLibre GL (free) camera moves"), ("maptiler", "MapTiler tiles"), ("cesium", "Cesium 3D globe")]:
    add(f"map-remotion-{tq}", "map", f"remotion-maps technique: {tq}", ["map", "remotion", tq, "globe" if tq == "cesium" else "tiles", "technique"], SK / f"toolbox/remotion-maps/techniques/{tq}/TECHNIQUE.md",
        f"Load skills/toolbox/remotion-maps/SKILL.md then techniques/{tq}/TECHNIQUE.md. {d}. Token/key needed for mapbox/maptiler/cesium (none configured).", "see technique (provider terms)", False, [], "skills/toolbox/remotion-maps")
add("map-animation-skill", "map", "map-animation skill (Vox-style Earth Studio / GeoJSON route, pin, highlight)", ["map", "vox", "route", "pin", "highlight", "earth studio", "12fps", "stutter"], SK / "toolbox/map-animation/SKILL.md",
    "Load the skill: Earth Studio -> After Effects camera import, or GeoJSON/SVG vector map motion in Remotion/D3; snap to 12 fps stutter.", "see skill", False, [], "skills/toolbox/map-animation")
add("map-flags-aikit", "map", "country flag stickers (ae, bh, gb, il, in, it, pk, qa, us)", ["flag", "country", "israel", "usa", "sticker", "map"], SYS / "projects/ai-story-kit/flags", "Used by engine.py flag stickers under title blocks (e.g. arno look: flag goes under the gold word).", "unknown (check)", True, ["ai-story-reel"], "ai-story-kit/flags",
    thumb=thumb(SYS / "projects/ai-story-kit/flags/il.png", "flag-il"))
add("map-ig-place-explainer-hook", "map", "Place explainer with map / Google-Earth hook (G3, 3 reels)", ["map", "google earth", "hook", "place", "explainer", "zoom"], TV / "formats/ig-refs-2026-11-17.md",
    "Read section 'G3 PLACE EXPLAINER WITH MAP / GOOGLE-EARTH HOOK' for the measured structure.", "own", False, ["ai-explainer", "nas-explainer"], "ig-refs-2026-11-17.md")

# ================================================================== 6. TRANSITIONS / VFX
for key, title, desc, src in [
    ("glitch-flash", "glitch-flash (Nissim VHS tear + white + burn)", "trans:'glitch-flash': grey streaky static smeared sideways over the outgoing shot, whiter last frame; then one frame of the next shot with a hot blob eating the right edge, then a faint one. SFX: glitch @ -6 dB.", "Nissim reel DfXceQEiWTw"),
    ("glitch", "glitch (VHS tear)", "trans:'glitch'. SFX glitch @ -5 dB.", "Nissim"),
    ("flash", "flash (white flash cut)", "trans:'flash'. SFX whoosh @ -2.4 dB.", "kindness-test.md 'brief light/flash accent to mark a major hook or transition'"),
    ("leak", "leak (light-leak burn)", "trans:'leak': first frame after the cut near-white with a warm orange/red burn rising bottom-right, clears over ~5 frames (0.2 s). SFX whoosh @ -3 dB.", "Fabian & Avi DeDBrNIosDd, measured at 26.8 s"),
    ("whip", "whip (whip pan)", "trans:'whip'. SFX whoosh-short @ -1.5 dB. A whip can score as a cut in min-shot.mjs: LOOK, do not reject.", "build-edit.mjs"),
]:
    add(f"transition-{key}", "transition", title, ["transition", "cut", "fx", key, "whoosh" if key in ("flash", "leak", "whip") else "glitch"] + (["light leak", "burn"] if key == "leak" else []), SYS / "scripts/build-edit.mjs",
        f"In edit.json beat options: {{\"trans\": \"{key}\"}}. Stills built by scripts/make-transition-fx.py <outdir> (leak_0..5, glitch_0..4, burn_0..1). {desc}", "own", key in ("glitch-flash", "leak"), ["nas-explainer", "ai-story-reel", "pov-walk-up"], f"build-edit.mjs FX_DEFAULT_SFX; make-transition-fx.py; {src}", desc=desc)
add("transition-hit", "transition", "hit / punch-in (zoom emphasis)", ["transition", "zoom", "punch-in", "emphasis", "hit"], SYS / "scripts/build-edit.mjs",
    "beat option 'hit' and zoom in build-edit.mjs (it owns zoom: never add another zoompan on the same file). Subtle 1.3-1.5x punch on the name or key reveal.", "own", True, ["pov-meta-glasses", "pov-walk-up"], "SKILL.md; pov-meta-glasses.md")
add("transition-hard-cut", "transition", "hard cut (no flash, no whoosh)", ["transition", "hard cut", "cut", "hook", "approach"], TV / "formats/pov-walk-up.md",
    "The POV hook->walk-up cut is a HARD cut (no flash, no whoosh): pov-walk-up.md 0a.", "own", True, ["pov-walk-up"], "Tal 2026-11-26 own edit")
add("transition-musicdrop", "transition", "musicDrop (pull music out at the reveal)", ["transition", "music", "drop", "silence", "reveal"], SYS / "scripts/build-edit.mjs",
    "edit.json musicDrop: [...] pulls the bed for the reveal; kindness-test: dry open, bed enters at the story turn (16-19 s), swells 3-9 dB at the reveal.", "own", False, ["kindness-test"], "build-edit.mjs; kindness-test.md")
add("transition-xfade-ffmpeg", "transition", "ffmpeg xfade / fade (soft dissolve)", ["transition", "dissolve", "xfade", "fade", "ffmpeg", "crossfade"], SK / "toolbox/ffmpeg-skill",
    "Raw ffmpeg xfade via the ffmpeg-skill typed scripts (call with `python`). Not Tal's house look: his cuts are hard cuts + leak/glitch/flash.", "own", False, [], "ffmpeg-skill")

# ================================================================== 7. BRAND
for f, t, tg in [("social-accords-logo-full-gold.png", "Social Accords logo, full gold", ["logo", "gold", "social accords"]), ("social-accords-logo-gold3d.png", "Social Accords logo, gold 3D", ["logo", "gold", "3d"]),
                 ("social-accords-logo.png", "Social Accords logo", ["logo"]), ("social-accords-monogram-gold.png", "Social Accords monogram, gold", ["logo", "monogram", "gold"])]:
    add(f"brand-{Path(f).stem}", "brand", t, ["brand", "social accords"] + tg, ROOT / "assets/brand" / f, "Top-right on every POV video via stamp-logo.py (--width 170 --y 190, titleY 260).", "own", True, ["pov-walk-up"], "assets/brand",
        thumb=thumb(ROOT / "assets/brand" / f, "brand-" + Path(f).stem))
add("brand-outro", "brand", "Social Accords gold outro (1 second)", ["brand", "outro", "end card", "gold", "social accords", "ending"], ROOT / "assets/brand/social-accords-outro.mp4",
    "Cut to its FIRST SECOND in make-outro.mjs; appended to every video (Tal 2026-11-26). ai-story-kit: append-outro.sh.", "own", True, ["ai-story-reel", "nas-explainer"], "memory ending-screen-one-second")
for f, use, appr in [("Inter.ttf", "centred captions (house look)", True), ("Anton-Regular.ttf", "titles and gold key words (assets/brand/fonts + system/assets-fonts)", True), ("Montserrat.ttf", "street/karaoke/nissim/povsub captions (variable font)", True),
                     ("SourceSerif4.ttf", "fabian + arno serif line", True), ("ArchivoBlack-Regular.ttf", "heavy display", False), ("BebasNeue-Regular.ttf", "condensed display", False), ("Oswald.ttf", "condensed display", False), ("BarlowCondensed-BlackItalic.ttf", "condensed italic display", False)]:
    src = next((p for p in [SYS / "projects/ai-story-kit/tal/fonts" / f, SYS / "assets-fonts" / f, ROOT / "assets/brand/fonts" / f] if p.exists()), None)
    add(f"brand-font-{Path(f).stem.lower()}", "brand", "font: " + Path(f).stem, ["brand", "font", "typeface", Path(f).stem.lower()], src or f, f"Used for: {use}.", "OFL (open font licence)", appr, [], "fonts")
for nm, use, p in [("Segoe UI Black", "classic captions (Windows seguibl.ttf)", "C:/Windows/Fonts/seguibl.ttf"), ("Century Gothic Bold", "gothic captions (GOTHICB.TTF)", "C:/Windows/Fonts/GOTHICB.TTF"),
                   ("Arial Black / Arial Bold", "default + tal captions", "C:/Windows/Fonts/ariblk.ttf"), ("Bahnschrift SemiCondensed", "nas captions", "C:/Windows/Fonts/bahnschrift.ttf"), ("Georgia Bold Italic", "pop keyword lead-in", "C:/Windows/Fonts/georgiaz.ttf")]:
    add(f"brand-font-{re.sub('[^a-z]+', '-', nm.lower())}", "brand", "font: " + nm, ["brand", "font", "typeface", nm.lower(), "windows"], p, f"Used for: {use}. System font (Windows licence).", "Microsoft system font (render-only on this machine)", True, [], "system fonts")
for nm, val, use in [("Tal gold", "#FACC27", "THE house gold: NAS key phrase, fabian key word, hook line emphasis, ghost-editor capColor. Never invent another yellow (L5234)."),
                     ("POV caption yellow", "[252,254,0] / #FCFE00", "pov-meta-glasses caption (NOT mustard 205,170,70, rejected as orange, LESSONS 286)"),
                     ("Street yellow", "(255,232,40) / #FFE828", "captionStyle street key word"),
                     ("POV gold", "(223,193,44) / #DFC12C", "povsub key words"), ("Default gold", "(245,197,66) / #F5C542", "render-caption.py GOLD key colour"),
                     ("Translation yellow", "#EDE251", "nissim translation line"), ("Translation gold", "#C3A960", "fabian translation line"), ("NAS white", "#FEFDFC", "nissim caption body"),
                     ("Thaha gold", "#E0B056", "ai-story accent override for the Thaha story"), ("Anton title gold", "#D2A038", "nas-explainer Anton title (with white keyline)"),
                     ("Highlighter clipping", "#E59090", "fx/clipping.py"), ("Highlighter ledger", "#E5432B", "fx/clipping.py ledger"), ("Highlighter social", "#F8765E", "fx/socialcard.py"),
                     ("Geomap gold", "(250,204,39)", "geomap.py highlighted region; ocean (9,24,38), land (40,52,64)")]:
    add(f"brand-color-{re.sub('[^a-z0-9]+', '-', nm.lower())}", "brand", f"colour: {nm} {val}", ["brand", "color", "colour", "token", "hex", nm.lower(), val.lower()] + (["gold", "yellow"] if "gold" in nm.lower() or "yellow" in nm.lower() else []), "system/library (token)", use, "own", True, [], "LESSONS/ROUTING/formats/render-caption.py")

# ================================================================== 5. HOOKS
HOOKS = []
sw = read(SK / "toolbox/tal-scriptwriting/SKILL.md").splitlines()
try:
    s0 = next(i for i, l in enumerate(sw) if l.startswith("### 2. THE HOOK LIBRARY")) + 1
except StopIteration:
    s0 = None
if s0:
    for l in sw[s0:s0 + 80]:
        if l.startswith("### "):
            break
        m = re.match(r"- \*\*(.+?):\*\*\s*(.+)", l)
        if m:
            HOOKS.append((m.group(1), m.group(2), "tal-scriptwriting", "toolbox/tal-scriptwriting/SKILL.md section 2"))
nv = read(TV / "formats/no-money-voiceover.md").splitlines()
try:
    n0 = next(i for i, l in enumerate(nv) if l.startswith("## 5. Hook formulas"))
except StopIteration:
    n0 = None
if n0:
    for l in nv[n0 + 3:n0 + 30]:
        if not l.startswith("|"):
            break
        c = [x.strip() for x in l.strip("|").split("|")]
        if len(c) >= 3:
            HOOKS.append((c[0], c[1] + "  ->  " + c[2], "no-money-voiceover", "formats/no-money-voiceover.md section 5"))
HOOKS += [
    ("POV walk-up: surprising identity", "Hey, excuse me. Sorry. -> 'Are you a [A]?' -> 'Wait, so you're a [A + B]?' (second twist by 0:25). Title: POV: Meeting a [identity that sounds surprising].", "pov-walk-up", "formats/pov-walk-up.md 'Hook template'"),
    ("POV hook = Tal's own question, UNANSWERED", "'Wait, so you are a black Jew who's visiting Israel and you want to live here? Why?' over the stranger's face, 5 s, then HARD cut to the walk-up. End on the question mark; an answer in the hook is wrong.", "pov-walk-up", "formats/pov-walk-up.md 0a (Tal's own reference, 2026-11-26)"),
    ("POV cold open on the stranger's line", "'They're kidnapping and killing Christians in Nigeria, and you guys came to Israel to escape? Yeah.' then the walk-up (DfwzKzRRmaq, 20K likes).", "pov-walk-up", "formats/pov-walk-up.md 0b"),
    ("POV: question to a surprising job", "'You're a Christian? And you're a police officer in Israel?' over an armed, smiling Arab Christian cop (DagXcvrR7ib, 505K likes).", "pov-walk-up", "formats/pov-walk-up.md 0b"),
    ("Kind A - question to the viewer", "A direct question that the video answers (pov-kindness default).", "pov-kindness", "formats/pov-kindness.md"),
    ("Kind B - title + chronological", "Title card, then the story in order, no cold open.", "human-story", "formats/human-story.md"),
    ("Kind C - payoff-line cold open", "Lift the best later line (one person's own words, never a mission statement) to 0:00. The trial-variation hook.", "human-story", "formats/human-story.md, nonprofit-story.md, talking-head.md"),
    ("Kind D - premise + rejection montage", "State the stakes, show 'No' x3, then the Yes lands: tension = will anyone say yes.", "pov-kindness", "formats/pov-kindness.md (kindness hook)"),
    ("Kind F - peak emotional moment cold open", "Open on the peak emotional beat, then rewind (emotional-montage; or the rig/premise reveal).", "emotional-montage", "formats/emotional-montage.md"),
    ("Kindness test: first spoken line is the hook", "'Would you rather have a brand new Spider-Man or $1,000 cash?' captioned from frame 0, no title card; 7/10 open on a 3-4x punched-in face pulling out to the wide in ~0.25 s.", "kindness-test", "formats/kindness-test.md (MD Motivator, n=10)"),
    ("Kindness: the stereotype in the host's own mouth", "Hook = the stereotype said by the host + title (0-1.7 s) -> evidence wall (Nas Daily). 'Why does everyone in X love Y so much?'", "nas-explainer", "formats/nas-explainer.md"),
    ("NAS explainer: surprising fact with a number, in HIS shot", "'I have just arrived in a country where NVIDIA is putting ...' hook in <= 6 s in his own shot; the most surprising picture of the story goes in the hook and the body stops repeating it.", "nas-explainer", "formats/nas-explainer.md rule 1 / L5365"),
    ("AI story: one sentence holding the whole arc with a number or twist", "'He found a baby on the street. He saved it. 37 years later, she messaged him.' A hook that says 'this man' shows that man on the word (cut-out pop-in).", "ai-story-reel", "formats/ai-story-reel.md; tal-scriptwriting #13"),
    ("AI story hook formula: outcome + obstacle in one sentence", "Subject never named in the hook ('this guy', 'this Nigerian'); 0-6 s; name lands later; face in frame 1, flag by 0.8 s, number by 2 s, the problem asked as a question.", "ai-story-reel", "formats/ai-story-reel.md"),
    ("Open-loop reveal promise", "A hook that promises a reveal paid off later (442K-like reel); comic re-enactment cold open (Nauru).", "ai-story-reel", "formats/ai-story-reel.md 2026-12 reference table"),
    ("Hook on the action with its real sound", "Open on the ACTION with natural sound ('HEY!' + 'This little boy waved...'), then the sit-down.", "ai-story-reel", "formats/ai-story-reel.md line ~115"),
    ("Never open on an empty street or a walking shot", "CLAUDE.md rule 6: a hook in the first 1.5 s: a face, a reaction, a line, or a question.", "all", "CLAUDE.md section 2"),
]
def hook_path(src):
    p = src.split(" ")[0]
    if p.startswith("formats/"):
        return "skills/tal-video-editor/" + p
    if p.startswith("toolbox/"):
        return "skills/" + p
    return p if "/" in p else "skills/tal-video-editor/SKILL.md" if p.startswith("CLAUDE") else p


for i, (name, ex, fm, src) in enumerate(HOOKS):
    add(f"hook-{i:02d}-{re.sub('[^a-z0-9]+', '-', name.lower())[:36]}", "hook", name, ["hook", "opening", "first line", "script", fm] + re.findall(r"[a-z]{5,}", (name + " " + ex).lower())[:12], hook_path(src),
        "Write/pick this shape with tal-scriptwriting section 2; first 1.5 s must be a face, reaction, line or question.", "own", fm in ("pov-walk-up", "pov-kindness", "kindness-test") or "Tal's own" in src, [fm] if fm != "all" else [],
        src, desc=ex)

# ================================================================== 8. FEEDBACK + APPROVED
L = read(TV / "LESSONS.md").splitlines()
lc = 0
for i, l in enumerate(L):
    if l.startswith("## "):
        h = l[3:].strip()
        m = re.match(r"(\d+)\.\s+(.*)", h)
        num = int(m.group(1)) if m else None
        title = m.group(2) if m else h
        d = re.search(r"(20\d\d-\d\d-\d\d)", h)
        tags = ["feedback", "lesson", "tal-correction"] + re.findall(r"[a-z]{4,}", title.lower())[:10]
        fmt = []
        low = h.lower()
        for k, f in [("caption", "captions"), ("pov", "pov-walk-up"), ("nas", "nas-explainer"), ("ai-story", "ai-story-reel"), ("jamaica", "human-story"), ("kindness", "pov-kindness"), ("podcast", "podcast-clip"), ("map", "map"), ("music", "music"), ("hook", "hook")]:
            if k in low:
                fmt.append(f)
                tags.append(f)
        sec = "\n".join(L[i + 1:i + 5]).strip().replace("\n", " ")[:260]
        add(f"lesson-L{i + 1}", "feedback", (f"LESSON {num}: " if num else "") + title[:140], tags, f"skills/tal-video-editor/LESSONS.md#L{i + 1}",
            f"Read LESSONS.md line {i + 1} before a rebuild touching this.", "own", False, fmt, "LESSONS.md", desc=sec, line=i + 1, date=d.group(1) if d else None, number=num)
        lc += 1
core = read(TV / "LESSONS-CORE.md").splitlines()
for l in core:
    m = re.match(r"(\d+)\.\s+(.*?)(?:\s+-\s+(L[\d, L-]+|CLAUDE.*|DELIVERY.*))?$", l)
    if m:
        add(f"core-{m.group(1)}", "feedback", f"CORE RULE {m.group(1)}: {m.group(2)[:120]}", ["feedback", "core", "rule", "every-format"] + re.findall(r"[a-z]{4,}", m.group(2).lower())[:10], "skills/tal-video-editor/LESSONS-CORE.md",
            "Holds in EVERY format; read on every edit.", "own", True, [], "LESSONS-CORE.md", desc=l[:300])
for f in sorted((TV / "formats").glob("*.md")):
    t = read(f).splitlines()
    for i, l in enumerate(t):
        if l.startswith("## TOP LESSONS"):
            body = []
            for x in t[i + 1:i + 60]:
                if x.startswith("## "):
                    break
                if re.match(r"\s*\d+\.", x):
                    body.append(x.strip())
            for j, b in enumerate(body):
                add(f"toplesson-{f.stem}-{j + 1}", "feedback", f"[{f.stem}] {re.sub(r'^[0-9]+[.] *', '', b)[:110]}", ["feedback", "top-lesson", f.stem] + re.findall(r"[a-z]{4,}", b.lower())[:10], f"skills/tal-video-editor/formats/{f.name}",
                    "Read before building this format.", "own", True, [f.stem], f"formats/{f.name} TOP LESSONS", desc=b[:300])
            break
add("approved-jamaica-v14", "feedback", "APPROVED: Jamaica V14 - the standard (first cut Tal approved)", ["feedback", "approved", "jamaica", "standard", "story", "recipe", "human-story"], TV / "APPROVED-JAMAICA-V14.md",
    "Every story video should hit this shape on V1. Tal 2026-09-21: 'this is great, the V14'.", "own", True, ["human-story"], "APPROVED-JAMAICA-V14.md", desc="Recipe of the first approved cut; fourteen versions produced it.")
dj = SYS / "projects/_frameio/delivered.json"
fin_n = 0
if dj.exists():
    seen_t = set()
    for r in json.loads(dj.read_text(encoding="utf-8")):
        nm = r.get("name") or r.get("slug")
        if not nm or nm in seen_t:
            continue
        seen_t.add(nm)
        dt = (r.get("delivered_at") or "")[:10]
        add(f"final-{re.sub('[^a-z0-9]+', '-', nm.lower())[:44]}-{dt}", "feedback", f"APPROVED FINAL: {nm}", ["feedback", "approved", "final", "delivered", dt] + re.findall(r"[a-z]{4,}", nm.lower())[:6], "(titles and dates only; URLs deliberately not indexed)",
            "Reference for what shipped; Frame.io holds the file (SHOT IN ISRAEL / FINAL VIDEOS / EDITED BY CLAUDE).", "own", True, [], "projects/_frameio/delivered.json (private)", date=dt, duration_s=r.get("duration_s"))
        fin_n += 1

# ================================================================== FORMAT recipes (one entry per formats/*.md)
for f in sorted((TV / "formats").glob("*.md")):
    t = read(f).splitlines()
    head = next((x.lstrip("# ").strip() for x in t if x.startswith("# ")), f.stem)
    para = ""
    for x in t[1:40]:
        if x.strip() and not x.startswith(("#", "|", "---", ">")) and len(x) > 40:
            para = x.strip()[:380]
            break
    add(f"format-{f.stem}", "format", f"FORMAT: {f.stem} - {head[:80]}", ["format", "recipe", "preset", f.stem] + re.findall(r"[a-z]{4,}", head.lower())[:8], f"skills/tal-video-editor/formats/{f.name}",
        "Load its CURRENT RECIPE + TOP LESSONS (AUTOPILOT step 3). ROUTING.md picks the format from the footage.", "own", True, [f.stem], f"formats/{f.name}", desc=para)

# ================================================================== write
AC.write_text(json.dumps(ACACHE), encoding="utf-8")
(HERE / "library.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
kc = collections.Counter(e["kind"] for e in E)
print(len(E), dict(kc))

# LIBRARY.md
order = ["sfx", "music", "caption", "motion", "map", "transition", "hook", "brand", "format", "feedback"]
lines = ["# CREATIVE ASSET LIBRARY", "", f"Built {time.strftime('%Y-%m-%d')} by `python library/build.py`. {len(E)} entries. Search: `python library/search.py \"<query>\" [--kind K] [--format F] [-n 10]`. See RETRIEVAL.md.", "",
         "| kind | count |", "|---|---|"] + [f"| {k} | {kc.get(k, 0)} |" for k in order] + ["", ]
sfx = [e for e in E if e["kind"] == "sfx"]
lic = collections.Counter(e["licence"] for e in sfx)
lines += ["## Sound licence breakdown (sfx)", ""] + [f"- {n} x {l}" for l, n in lic.most_common()] + [""]
mlic = collections.Counter(e["licence"].split(" (")[0] for e in E if e["kind"] == "music")
lines += ["## Music licence breakdown", ""] + [f"- {n} x {l}" for l, n in mlic.most_common()] + [""]
for k in order:
    es = [e for e in E if e["kind"] == k]
    lines += [f"## {k.upper()} ({len(es)})", ""]
    if k in ("motion", "feedback", "music", "sfx", "hook") and len(es) > 80:
        # group big kinds
        grp = collections.defaultdict(list)
        for e in es:
            g = (e.get("category") if k == "sfx" else e.get("mood") if k == "music" else ("hyperframes " + e.get("hf_type", "") if e["id"].startswith("hf-") else "herk cards (landscape)" if e["id"].startswith("herk-") else "own tools") if k == "motion" else "approved finals (titles+dates)" if e["id"].startswith("final-") else "lessons (LESSONS.md headings)" if e["id"].startswith("lesson-") else "core / top lessons" if k == "feedback" else "other") or "other"
            grp[g].append(e)
        for g, items in sorted(grp.items(), key=lambda x: -len(x[1])):
            lines.append(f"### {g} ({len(items)})")
            for e in items[:25]:
                lines.append(f"- `{e['id']}` {e['title']}" + (f" ({e['duration']}s)" if e.get("duration") else "") + (f" [{e['licence'][:24]}]" if k in ("sfx", "music") else ""))
            if len(items) > 25:
                lines.append(f"- ... {len(items) - 25} more (use search.py)")
            lines.append("")
    else:
        for e in es:
            lines.append(f"- `{e['id']}` **{e['title']}**" + (" (approved)" if e["approved"] else "") + f" - {e.get('desc', e['how_to_use'])[:160]}")
        lines.append("")
(HERE / "LIBRARY.md").write_text("\n".join(lines), encoding="utf-8")
print("licences sfx:", dict(lic))
print("licences music:", dict(mlic))
