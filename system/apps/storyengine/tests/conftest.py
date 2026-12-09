import json
import subprocess

import pytest


@pytest.fixture
def env(tmp_path, monkeypatch):
    """A private data folder and made-up rules. No real rule or footage is used in tests."""
    from storyengine import config, vectors
    kit = tmp_path / "kit"
    (kit / "findings").mkdir(parents=True)
    (kit / "PRIVATE-RULES.md").write_text("# rules\n", encoding="utf-8")
    (kit / "findings" / "01.md").write_text("x\n# PRIVATE\n- Testland note\n", encoding="utf-8")
    (kit / "gates.json").write_text(json.dumps({
        "excluded_folders": ["secretland"],
        "block": [{"id": "forbidden", "pattern": r"\bforbidden\b"}],
        "ask_first": [{"id": "careful", "pattern": r"\bcareful\b"}]}), encoding="utf-8")
    monkeypatch.setattr(config, "DATA", tmp_path / "data")
    monkeypatch.setattr(config, "FAST", tmp_path / "fast")
    monkeypatch.setattr(config, "KIT", kit)
    vectors.reset_cache()
    yield tmp_path
    vectors.reset_cache()


def make_video(path, spec, size="320x240", fps=30):
    """spec: list of (lavfi colour or source, seconds). Hard cuts at each join."""
    parts = []
    args = ["ffmpeg", "-y", "-v", "error"]
    for i, (src, dur) in enumerate(spec):
        args += ["-f", "lavfi", "-t", str(dur), "-i", f"{src}=s={size}:r={fps}" if "=" not in src
                 else f"{src}:s={size}:r={fps}"]
        parts.append(f"[{i}:v]")
    args += ["-filter_complex", "".join(parts) + f"concat=n={len(spec)}:v=1[o]", "-map", "[o]",
             "-pix_fmt", "yuv420p", str(path)]
    subprocess.run(args, check=True, stdin=subprocess.DEVNULL)
    return path
