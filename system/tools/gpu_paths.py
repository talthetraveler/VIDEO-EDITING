"""Make NVIDIA's pip-installed cuBLAS/cuDNN DLLs visible before faster-whisper/ctranslate2 loads (Windows).
2026-12-09: `pip install --user nvidia-cublas-cu12 nvidia-cudnn-cu12==9.*`; without this, CUDA dies with
"cublas64_12.dll is not found" and everything falls back to the CPU (5-10x slower). Import it first: `import gpu_paths`."""
import glob, os, site
_paths = glob.glob(os.path.join(site.getusersitepackages(), "nvidia", "*", "bin"))
if _paths:
    os.environ["PATH"] = os.pathsep.join(_paths) + os.pathsep + os.environ.get("PATH", "")
    for _p in _paths:
        try:
            os.add_dll_directory(_p)
        except OSError:
            pass
