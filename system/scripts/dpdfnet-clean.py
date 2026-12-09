#!/usr/bin/env python
"""CLEAN SPEECH WITH DPDFNet: wind, traffic and street noise down, voices kept.

Tal, 2026-11-23: "find the best free software that reduces background sound and fixes your voice".
Five research agents, then a measured test on a Risky Regg roadside clip (DJI_..._0562_D, 49 s):

                     speech   between words   words a transcriber still heard (of 173)
    untouched        -19.0      -30.8 dB         171
    DeepFilterNet -a10 -19.7    -35.3 dB         169
    DPDFNet att 12   -20.1      -40.6 dB         170      <- this script's default
    DPDFNet att 20   -20.3      -45.7 dB         168

So DPDFNet at 12 dB removes twice the background DeepFilterNet did at the old house setting, with no
words lost. It is a successor to DeepFilterNet (same family, dual-path blocks), Apache-2.0, CPU-only.

    <venv-dpdfnet>/Scripts/python.exe scripts/dpdfnet-clean.py <in.wav> <out.wav> <att> [<in> <out> <att> ...]

<att> is the most it may take away, in dB (house 12; 6-20). Several files in one call share one model
load. The packaged CLI re-optimises the ONNX graph on every start (about 11 s per beat); this script
saves the optimised graph once and reuses it, which is what makes per-beat use affordable.
In and out may be the same path. Output: 48 kHz mono PCM16, same length as the input.
"""
import sys
from pathlib import Path

import onnxruntime as ort
from dpdfnet import onnx_backend
from dpdfnet.api import enhance, resolve_model, _read_audio

MODEL = "dpdfnet8_48khz_hr"
_orig = onnx_backend.create_cpu_session


def _cached_session(onnx_path):
    onnx_path = Path(onnx_path)
    opt = onnx_path.with_suffix(".optimized.onnx")
    o = ort.SessionOptions()
    o.intra_op_num_threads = 1
    if opt.exists():
        o.graph_optimization_level = ort.GraphOptimizationLevel.ORT_DISABLE_ALL
        return ort.InferenceSession(str(opt), sess_options=o, providers=["CPUExecutionProvider"])
    o.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    o.optimized_model_filepath = str(opt)
    return ort.InferenceSession(str(onnx_path), sess_options=o, providers=["CPUExecutionProvider"])


onnx_backend.create_cpu_session = _cached_session
_runtime_cache = {}
_build = onnx_backend.build_runtime_model


def _build_once(path):
    if path not in _runtime_cache:
        _runtime_cache[path] = _build(path)
    return _runtime_cache[path]


onnx_backend.build_runtime_model = _build_once


def main(argv):
    if len(argv) < 3 or len(argv) % 3:
        sys.exit(__doc__)
    import soundfile as sf
    for i in range(0, len(argv), 3):
        src, dst, att = argv[i], argv[i + 1], float(argv[i + 2])
        audio, sr = _read_audio(Path(src))
        out = enhance(audio, sr, model=MODEL, attn_limit_db=att)
        sf.write(dst, out, sr, subtype="PCM_16")
        print(f"cleaned {Path(src).name} att {att:g}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
