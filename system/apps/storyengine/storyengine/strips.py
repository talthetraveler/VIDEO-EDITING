"""Frame strips of candidate moments, for a person or Claude to judge action and emotion."""
import numpy as np
from PIL import Image, ImageDraw

from . import config, media


def strip(path, start, end, n=4, width=200):
    """n frames evenly across [start, end], side by side."""
    ims = []
    for i in range(n):
        t = start + (end - start) * i / max(n - 1, 1)
        f = media.frame_at(path, min(t, end - 0.04), width=width)
        if f is not None:
            ims.append(f)
    if not ims:
        return None
    h = min(x.shape[0] for x in ims)
    return np.hstack([x[:h] for x in ims])


def sheet(items, out, n=4, width=170, title=None):
    """items: dicts with path, source_start, source_end, label. One row per candidate."""
    rows = []
    for it in items:
        s = strip(it["path"], it["source_start"], it["source_end"], n, width)
        if s is None:
            continue
        im = Image.fromarray(s)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, im.width, 15], fill=(0, 0, 0))
        d.text((3, 2), str(it.get("label", ""))[:90], fill=(255, 255, 0))
        rows.append(np.array(im))
    if not rows:
        return None
    w = max(r.shape[1] for r in rows)
    pad = [np.pad(r, ((0, 4), (0, w - r.shape[1]), (0, 0))) for r in rows]
    canvas = np.vstack(pad)
    if title:
        head = Image.new("RGB", (w, 20))
        ImageDraw.Draw(head).text((3, 4), title[:110], fill=(255, 255, 255))
        canvas = np.vstack([np.array(head), canvas])
    config.Path(out).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(canvas.astype("uint8")).save(out, quality=82)
    return str(out)
