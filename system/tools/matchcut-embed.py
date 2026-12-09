"""CLIP image embedder used by matchcut-rank.py. Run with the sd-venv python (torch + transformers),
CPU only. Usage: python -I matchcut-embed.py <list.txt of image paths> <out.npy>
Writes an (N, 512) float32 array of L2-normalised CLIP ViT-B/32 image embeddings."""
import os, sys
os.environ["CUDA_VISIBLE_DEVICES"] = ""
import numpy as np, torch
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

paths = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
name = "openai/clip-vit-base-patch32"
model = CLIPModel.from_pretrained(name, use_safetensors=True).eval()
proc = CLIPProcessor.from_pretrained(name)
torch.set_num_threads(max(1, (os.cpu_count() or 4) - 2))
out = []
with torch.no_grad():
    for i in range(0, len(paths), 16):
        ims = [Image.open(p).convert("RGB") for p in paths[i:i + 16]]
        px = proc(images=ims, return_tensors="pt")["pixel_values"]
        f = model.get_image_features(pixel_values=px)
        if not torch.is_tensor(f):  # newer transformers may return an output object
            f = f.pooler_output  # projected 512-d CLIP embedding
        f = f / f.norm(dim=-1, keepdim=True)
        out.append(f.cpu().numpy())
np.save(sys.argv[2], np.concatenate(out).astype("float32"))
print("embedded", len(paths))
