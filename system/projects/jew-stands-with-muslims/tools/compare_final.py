# compare_final.py - proof the FINAL master is the V4 cut: SSIM + PSNR at 1 fps vs JSWM_V4_REVIEW.mp4, the seconds under
# SSIM 0.85 listed, and side-by-side crops (V4 | FINAL) of a snap-zoom frame and a news frame.
import subprocess, re, os, io, json
from PIL import Image, ImageDraw
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B = os.path.join(P, "JSWM_V4_REVIEW.mp4"), os.path.join(P, "JSWM_V4_FINAL.mp4")
st = os.path.join(P, "_review", "ssim_final.txt").replace("\\", "/").replace("C:", "C\:")
ps = os.path.join(P, "_review", "psnr_final.txt").replace("\\", "/").replace("C:", "C\:")
subprocess.run(["ffmpeg", "-v", "error", "-i", B, "-i", A, "-lavfi", f"[0:v]fps=1,split[a1][a2];[1:v]fps=1,split[b1][b2];[a1][b1]ssim=stats_file='{st}';[a2][b2]psnr=stats_file='{ps}'",
                "-f", "null", "-"], check=True)
ss = [float(re.search(r"All:([\d.]+)", l).group(1)) for l in open(os.path.join(P, "_review", "ssim_final.txt"))]
pp = [l for l in open(os.path.join(P, "_review", "psnr_final.txt"))]
pv = [float(re.search(r"psnr_avg:([\d.inf]+)", l).group(1)) if "inf" not in re.search(r"psnr_avg:(\S+)", l).group(1) else 99.0 for l in pp]
low = [(i, round(v, 3)) for i, v in enumerate(ss) if v < 0.85]
res = {"samples": len(ss), "ssim_mean": round(sum(ss) / len(ss), 4), "ssim_min": round(min(ss), 4), "psnr_mean": round(sum(pv) / len(pv), 2),
       "under_0.85": low}
json.dump(res, open(os.path.join(P, "_review", "compare_final.json"), "w"), indent=1); print(res)


def grab(f, t, box):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert("RGB").crop(box)


for name, t, box in (("snapzoom_25.95", 25.95, (270, 300, 810, 840)), ("news_bondi_43.0", 43.0, (270, 500, 810, 1040)), ("snapzoom_68.9", 68.9, (270, 300, 810, 840))):
    a, b = grab(A, t, box), grab(B, t, box)
    o = Image.new("RGB", (a.width * 2 + 10, a.height + 40), (20, 20, 20)); o.paste(a, (0, 40)); o.paste(b, (a.width + 10, 40))
    d = ImageDraw.Draw(o); d.text((10, 12), f"V4 REVIEW  t={t}", fill=(255, 255, 0)); d.text((a.width + 20, 12), "V4 FINAL (4K-sourced, one encode)", fill=(255, 255, 0))
    o.save(os.path.join(P, "_review", f"JSWM_V4_FINAL_vs_V4_{name}.png"))
print("crops saved")
