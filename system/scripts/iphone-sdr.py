# IPHONE HDR -> SDR Rec.709, done once, before any editing.
#
#   python system/scripts/iphone-sdr.py <in.mov> <out.mp4> [--ss S --t T] [--force]
#   python system/scripts/iphone-sdr.py --probe <file>          -> prints the colour facts, exit 0 HDR / 3 SDR
#
# Tal, 2026-12-19: "The iPhone footage ... looks extremely overexposed, washed out ... compared to the original on my
# iPhone ... the originals look completely normal when previewed in Google Drive." Diagnosis (LESSONS 2026-12-19):
#   - every clip is Dolby Vision 8.4 (HLG base layer, BT.2020, limited range, display rotation -90)
#   - the files on disk are byte-identical to Drive (md5), so the download was never the problem
#   - read as-is (or with only a matrix change) HLG looks grey and flat: chroma 13.9 vs 23.7 in Drive's preview
#   - the old build-edit chain (zscale + hable, npl 100, desat 0) overshot the other way (electric-blue sky)
#   - scored against Drive's own preview frame on two clips (CIE Lab dE, frames found by image match), the best
#     conversion is libplacebo with the ST 2094-40 tone curve and the clip's own Dolby Vision metadata applied:
#     dE 8.4 / 14.8 vs untouched 20.0 / 14.6 and the old chain 16.5 / 13.6 (and by eye the closest on both).
# This is a real conversion: transfer (HLG -> BT.1886), primaries (BT.2020 -> BT.709 with gamut mapping) and matrix,
# tone-mapped on the GPU (Vulkan) - not a metadata retag, not an exposure change.
#
# Keeps: resolution (rotation applied, so a 1920x1080 rot -90 file becomes 1080x1920), every frame and its timestamp
# (-fps_mode passthrough: iPhone 60p is variable rate, so the audio stays in sync), the audio stream untouched (copied).
# Writes: H.264 High, yuv420p, crf 14, BT.709 tags, tv range, faststart. SDR input is left alone (exit 3) - so this is
# safe to run on everything; only HDR is converted.
import sys, os, json, subprocess

HDR_TRC = {"arib-std-b67", "smpte2084"}


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=codec_name,width,height,pix_fmt,color_range,color_space,color_transfer,color_primaries,"
                        "r_frame_rate:stream_side_data=side_data_type,dv_profile,rotation", "-of", "json", p],
                       capture_output=True, text=True)
    s = (json.loads(r.stdout or "{}").get("streams") or [{}])[0]
    sd = s.get("side_data_list") or []
    s["dolby_vision"] = next((f"profile {d.get('dv_profile')}" for d in sd if "DOVI" in d.get("side_data_type", "")), None)
    s["rotation"] = next((d.get("rotation") for d in sd if "rotation" in d), 0)
    s["hdr"] = s.get("color_transfer") in HDR_TRC or bool(s["dolby_vision"])
    return s


def main():
    a = sys.argv[1:]
    if a and a[0] == "--probe":
        s = probe(a[1]); print(json.dumps(s, indent=1)); sys.exit(0 if s["hdr"] else 3)
    src, out = a[0], a[1]
    ss = a[a.index("--ss") + 1] if "--ss" in a else None
    t = a[a.index("--t") + 1] if "--t" in a else None
    s = probe(src)
    if not s["hdr"]:
        print(f"SDR already ({s.get('color_transfer')}, {s.get('color_primaries')}): nothing to do - {src}")
        sys.exit(3)
    if os.path.exists(out) and "--force" not in a:
        print(f"exists: {out}"); return
    lp = ("libplacebo=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p:"
          "tonemapping=st2094-40:gamut_mode=perceptual:apply_dolbyvision=1:upscaler=ewa_lanczos:downscaler=ewa_lanczos")
    cmd = ["ffmpeg", "-v", "error", "-y", "-init_hw_device", "vulkan"]
    if ss: cmd += ["-ss", ss]
    cmd += ["-i", src]
    if t: cmd += ["-t", t]
    cmd += ["-map", "0:v:0", "-map", "0:a:0?", "-vf", lp, "-fps_mode", "passthrough",
            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "copy", "-movflags", "+faststart", "-metadata:s:v:0", "rotate=0", out + ".tmp.mp4"]
    r = subprocess.run(cmd)
    if r.returncode:
        sys.exit(f"FAILED ({r.returncode}): {src}")
    os.replace(out + ".tmp.mp4", out)
    o = probe(out)
    dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                         capture_output=True, text=True).stdout.strip() or 0)
    print(f"SDR {os.path.basename(out)}: {o['width']}x{o['height']} {o.get('color_transfer')}/{o.get('color_primaries')}"
          f"/{o.get('color_range')} {o.get('r_frame_rate')} fps, {dur(out):.3f}s (source {dur(src):.3f}s, "
          f"{s.get('dolby_vision') or s.get('color_transfer')})")


if __name__ == "__main__":
    main()
