#!/usr/bin/env python3
"""Clean the host cut-out's mask (Tal 2026-11-30: "her masking is like going over").

remove-background gave, on some frames: bits of the stool she sits on, specks near a fast-moving hand, holes in her
sweater, and an outline that wobbles from frame to frame. Per frame:
  1. keep only the largest shape (her) - every other blob goes;
  2. fill holes inside her;
  3. tighten the faint fringe (alpha below ~0.3 goes, above ~0.8 is solid) so half-transparent chair/background
     bits disappear while hair keeps a soft edge;
  4. temporal median over 3 frames, so a speck or hole that lives for one frame never shows.
Colour comes from aroll_cut.mp4 (the same frames), alpha from host_cut.webm; output host_clean.webm.

  python clean_matte.py            -> A:/_work/cutout-sach/hf/assets/host_clean.webm
"""
import subprocess, sys
import numpy as np
import cv2
from scipy import ndimage

A = "A:/_work/cutout-sach/hf/assets"
W, H = 1080, 1920
SW, SH = 270, 480
LO, HI = 75, 205

dec = subprocess.Popen(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", f"{A}/host_cut.webm",
                        "-vf", "format=rgba,alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/aroll_cut.mp4",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-filter_complex", "[0:v]format=yuv420p[c];[1:v]format=gray[a];[c][a]alphamerge,format=yuva420p[v]",
                        "-map", "[v]", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "26",
                        "-row-mt", "1", "-deadline", "realtime", "-cpu-used", "8", "-an", f"{A}/host_clean.webm"],
                       stdin=subprocess.PIPE)


def clean(a):
    small = cv2.resize(a, (SW, SH), interpolation=cv2.INTER_AREA)
    m = small > 110
    lab, k = ndimage.label(m)
    if k == 0:
        return np.zeros_like(a)
    sizes = np.bincount(lab.ravel())[1:]
    body = lab == (int(np.argmax(sizes)) + 1)
    filled = ndimage.binary_fill_holes(body)
    keep = cv2.dilate(filled.astype(np.uint8), np.ones((5, 5), np.uint8))
    keep = cv2.GaussianBlur(cv2.resize(keep * 255, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 3)
    holes = (filled & ~body).astype(np.uint8) * 255
    holes = cv2.GaussianBlur(cv2.resize(holes, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 2)
    out = a.astype(np.float32) * (keep.astype(np.float32) / 255.0)
    out = np.maximum(out, holes.astype(np.float32))
    out = np.clip((out - LO) * 255.0 / (HI - LO), 0, 255)
    return out.astype(np.uint8)


buf, n = [], 0
size = W * H
while True:
    raw = dec.stdout.read(size)
    if len(raw) < size:
        break
    buf.append(clean(np.frombuffer(raw, np.uint8).reshape(H, W)))
    if len(buf) == 3:
        enc.stdin.write(np.median(np.stack(buf), axis=0).astype(np.uint8).tobytes() if n else buf[0].tobytes())
        if n == 0:          # first frame has no previous: write it plain, then the median of 0,1,2 for frame 1
            enc.stdin.write(np.median(np.stack(buf), axis=0).astype(np.uint8).tobytes())
            n += 1
        buf.pop(0)
        n += 1
        if n % 300 == 0:
            print(f"{n} frames", flush=True)
for b in buf[1:]:            # the last frame has no next: write it plain
    enc.stdin.write(b.tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print(f"done {n} frames")
