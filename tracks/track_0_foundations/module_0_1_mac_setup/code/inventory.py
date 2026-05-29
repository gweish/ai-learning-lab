#!/usr/bin/env python3
"""
inventory.py — a self-audit of this Mac's ML development environment.

WHAT THIS SCRIPT DOES
    Prints a snapshot of the machine and the key tools this project depends on,
    so you can answer at any moment: "what is on my Mac, and is it healthy?"

WHY IT EXISTS
    Project rule (Conventions §1, reproducibility): you should be able to
    re-verify your whole setup by running ONE script. This is that script's
    Python half (the shell half is checks/verify_tools.sh).

HOW TO RUN
    1. Activate the module environment:
           conda activate ai-learning-lab-module-0-1
    2. Run it:
           python code/inventory.py

DESIGN NOTES
    - Every probe is wrapped so that a missing/broken tool prints a clear status
      line instead of crashing the whole script. An audit tool that dies on the
      first problem is useless.
    - Nothing here hardcodes a device string like "cuda" or "cpu". GPU
      availability on a Mac is checked through PyTorch's MPS backend
      (Project Instructions §12.2).
"""

import os
import platform
import shutil
import subprocess
import sys


# ---------------------------------------------------------------------------
# Small helper: print one labeled line of the report.
# ---------------------------------------------------------------------------
def report(label: str, value: str) -> None:
    """Print a left-aligned label and its value, so the output reads as a table."""
    print(f"  {label:<28} {value}")


def section(title: str) -> None:
    """Print a section header to group related checks."""
    print(f"\n{title}")
    print("  " + "-" * 50)


# ---------------------------------------------------------------------------
# 1. Operating system + CPU architecture
# ---------------------------------------------------------------------------
def check_system() -> None:
    section("System")
    report("OS / platform", platform.platform())
    # machine() returns the CPU architecture: 'arm64' on Apple Silicon,
    # 'x86_64' on Intel. This project expects arm64.
    arch = platform.machine()
    report("CPU architecture", arch)
    if arch != "arm64":
        report("  ^ WARNING", "expected arm64 on Apple Silicon; investigate.")


# ---------------------------------------------------------------------------
# 2. Python: which interpreter, what version, is it the arm64 build?
# ---------------------------------------------------------------------------
def check_python() -> None:
    section("Python")
    report("Python version", sys.version.split()[0])
    report("Python executable", sys.executable)
    # The active conda environment name shows up as an env var. If it's empty,
    # you may be running in the base env or a plain venv.
    report("CONDA_DEFAULT_ENV", os.environ.get("CONDA_DEFAULT_ENV", "(none set)"))


# ---------------------------------------------------------------------------
# 3. Key package versions
# ---------------------------------------------------------------------------
def check_packages() -> None:
    section("Key packages")
    # Import each lazily so one missing package doesn't sink the others.
    for module_name in ("numpy", "pandas", "torch", "mlx", "requests"):
        try:
            mod = __import__(module_name)
            version = getattr(mod, "__version__", "(no __version__ attr)")
            report(module_name, version)
        except ImportError:
            report(module_name, "NOT INSTALLED")


# ---------------------------------------------------------------------------
# 4. GPU availability via Apple's MPS backend (NOT CUDA — this is a Mac)
# ---------------------------------------------------------------------------
def check_mps() -> None:
    section("GPU (Apple MPS backend)")
    try:
        import torch
        available = torch.backends.mps.is_available()
        report("torch MPS available", str(available))
    except ImportError:
        report("torch MPS available", "torch NOT INSTALLED")


# ---------------------------------------------------------------------------
# 5. MLX import (Apple's native ML framework)
# ---------------------------------------------------------------------------
def check_mlx() -> None:
    section("MLX (Apple native ML framework)")
    try:
        import mlx.core as mx  # noqa: F401
        report("mlx import", "OK")
    except ImportError:
        report("mlx import", "NOT INSTALLED")


# ---------------------------------------------------------------------------
# 6. Is the local Ollama inference server reachable?
# ---------------------------------------------------------------------------
def check_ollama() -> None:
    section("Ollama (local Layer-2 inference engine)")
    # Ollama runs a background HTTP server on localhost:11434. We do a quick GET
    # to /api/version. If it answers, the service is up. We keep the timeout
    # short so a stopped service fails fast instead of hanging.
    try:
        import requests
        resp = requests.get("http://localhost:11434/api/version", timeout=3)
        if resp.status_code == 200:
            report("Ollama service", f"reachable — {resp.json().get('version', '?')}")
        else:
            report("Ollama service", f"unexpected status {resp.status_code}")
    except Exception:
        report("Ollama service", "not reachable (is the menu-bar app running?)")


# ---------------------------------------------------------------------------
# 7. Disk free + working directory
# ---------------------------------------------------------------------------
def check_disk() -> None:
    section("Disk & location")
    total, used, free = shutil.disk_usage(os.path.expanduser("~"))
    report("Free space (home)", f"{free / (1024 ** 3):.1f} GB")
    report("Working directory", os.getcwd())


# ===========================================================================
# 8. TODO (operator) — YOUR EXPERIMENT, Part A
# ---------------------------------------------------------------------------
# Add AT LEAST ONE check of your own below, then call it from main().
# It must include a comment saying WHY you chose this check.
#
# Ideas (pick one or invent your own):
#   - Is conda-forge the first channel?  (hint: run `conda config --show channels`
#     via subprocess and inspect the output)
#   - What version of the Xcode command-line tools is installed?
#     (hint: `xcode-select -p` and `pkgutil --pkg-info=com.apple.pkg.CLTools_Executables`)
#   - How much swap is configured?  (hint: `sysctl vm.swapusage`)
#   - Is Homebrew's prefix the Apple-Silicon path /opt/homebrew?
#
# Example skeleton to adapt (delete this and write your own):
#
# def check_my_thing() -> None:
#     section("My custom check")
#     # WHY I chose this: <one sentence — what would break if this were wrong?>
#     result = subprocess.run([...], capture_output=True, text=True)
#     report("my check", result.stdout.strip() or "no output")
#
# ===========================================================================


def main() -> None:
    print("=" * 56)
    print("  AI Learning Lab — Mac Environment Inventory")
    print("=" * 56)
    check_system()
    check_python()
    check_packages()
    check_mps()
    check_mlx()
    check_ollama()
    check_disk()
    # TODO (operator): call your custom check here, e.g.  check_my_thing()
    print("\nDone.\n")


if __name__ == "__main__":
    main()
