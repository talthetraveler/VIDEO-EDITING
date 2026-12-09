"""Paths, model choices, weights and thresholds. Nothing personal lives here."""
import os
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
KIT = Path(os.environ.get("STORYENGINE_KIT", REPO / "assets/references/sidequester-kit"))
DATA = Path(os.environ.get("STORYENGINE_DATA", r"A:\CLAUDE WORK\storyengine\data"))
# The database, the faiss index and the model cache need fast small writes, and the drive is a busy
# USB disk, so these sit on C:. Keep under 8 GB. Frames, references and renders stay on the drive.
FAST = Path(os.environ.get("STORYENGINE_FAST", Path(os.environ.get("LOCALAPPDATA", ".")) / "storyengine"))
SRC_ROOT = Path(os.environ.get("STORYENGINE_SRC", r"A:\COPY 12"))
TRANSCRIBE_OUT = Path(os.environ.get("STORYENGINE_TRANSCRIPTS", r"A:\CLAUDE WORK\transcribe\out"))
ENV_FILE = REPO / "system/.env"
YTDLP = REPO / "system/bin/yt-dlp.exe"

MODELS = {
    "clip-b32": ("ViT-B-32-quickgelu", "openai"),
    "siglip-b16": ("ViT-B-16-SigLIP", "webli"),
}
ACTIVE_MODEL = os.environ.get("STORYENGINE_MODEL", "clip-b32")
MODEL_VERSION = "1"

FRAME_FPS = 2.0          # frames per second of source footage that get embedded
SEG_LEN = 4.0            # segment length in seconds, always between SEG_MIN and SEG_MAX
SEG_STRIDE = 2.0
SEG_MIN = 2.0
SEG_MAX = 5.0
SHOT_CHANGE_COS = 0.72   # adjacent frames below this are treated as a new shot

STAGE_A_K = 100
STAGE_B_K = 30
TOP_N = 5

# Stage B weights. Each sub-score is stored on its own; the final score is this sum.
WEIGHTS = {
    "semantic": 0.30,
    "action": 0.20,
    "framing": 0.12,
    "camera": 0.10,
    "emotion": 0.10,
    "narrative": 0.08,
    "color": 0.05,
    "quality": 0.05,
}
LOW_CONFIDENCE = 0.45    # below this a slot is reported as a gap, never filled
HIGH_CONFIDENCE = 0.62

FFMPEG_THREADS = "2"
MIN_FREE_C_GB = 15
PREVIEW_SIZE = (540, 960)
EXPORT_SIZE = (1080, 1920)
