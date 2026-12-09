"""open_clip wrapper: CLIP and SigLIP weights behind one interface."""
import os
import threading

import numpy as np

from . import config

os.environ.setdefault("HF_HOME", str(config.FAST / "hf"))
_models = {}
_lock = threading.Lock()

FRAMING = ["an extreme close-up of a face", "a close-up portrait of a person", "a medium shot of a person",
           "a wide shot of a person small in a landscape", "an aerial drone shot from above",
           "a first person point of view shot showing hands", "a selfie of a person holding the camera"]
EMOTION = ["a person laughing with joy", "a calm and peaceful moment", "an awe inspiring view",
           "a tense and dangerous moment", "a sad and lonely moment", "an exciting high energy moment",
           "a warm friendly moment between people"]
ACTIVITY = ["a person walking", "a person running", "a person jumping", "people dancing",
            "a person riding a motorbike", "people riding in a car", "a person on a train", "a person swimming",
            "a person hiking on a mountain", "a person skateboarding", "people eating food",
            "people talking together", "a crowd in a street", "an airplane", "a boat on the water",
            "a person riding a horse or camel", "an empty landscape"]
LABELS = {"framing": FRAMING, "emotion": EMOTION, "activity": ACTIVITY}


class Model:
    def __init__(self, name):
        import open_clip
        import torch
        arch, weights = config.MODELS[name]
        self.torch = torch
        self.name = name
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        m, _, pre = open_clip.create_model_and_transforms(arch, pretrained=weights)
        self.model = m.to(self.device).eval()
        self.tok = open_clip.get_tokenizer(arch)
        self.size = m.visual.image_size
        if isinstance(self.size, (tuple, list)):
            self.size = self.size[0]
        norm = next(t for t in pre.transforms if t.__class__.__name__ == "Normalize")
        self.mean = torch.tensor(norm.mean, device=self.device).view(1, 3, 1, 1)
        self.std = torch.tensor(norm.std, device=self.device).view(1, 3, 1, 1)
        self.dim = self.embed_text(["a"]).shape[1]
        self._labels = {}

    def embed_frames(self, frames, batch=32):
        """frames: uint8 NHWC, square at self.size. Returns float32 unit vectors."""
        torch = self.torch
        out = []
        with torch.no_grad():
            for i in range(0, len(frames), batch):
                x = torch.from_numpy(np.array(frames[i:i + batch])).to(self.device)
                x = (x.permute(0, 3, 1, 2).float() / 255 - self.mean) / self.std
                e = self.model.encode_image(x)
                out.append(torch.nn.functional.normalize(e, dim=-1).cpu().numpy())
        return np.vstack(out).astype("float32") if out else np.zeros((0, self.dim), "float32")

    def embed_text(self, texts):
        torch = self.torch
        with torch.no_grad():
            e = self.model.encode_text(self.tok(list(texts)).to(self.device))
            return torch.nn.functional.normalize(e, dim=-1).cpu().numpy().astype("float32")

    def label_vecs(self, kind):
        if kind not in self._labels:
            self._labels[kind] = self.embed_text(LABELS[kind])
        return self._labels[kind]

    def label_probs(self, vec, kind):
        """Softmax over a label set: a computed distribution, a hint rather than ground truth."""
        s = self.label_vecs(kind) @ np.asarray(vec, "float32").reshape(-1)
        e = np.exp((s - s.max()) * 40)
        return e / e.sum()


def get(name=None):
    name = name or config.ACTIVE_MODEL
    with _lock:
        if name not in _models:
            _models[name] = Model(name)
        return _models[name]
