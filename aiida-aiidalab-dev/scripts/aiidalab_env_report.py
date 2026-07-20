#!/usr/bin/env python3
"""Print a compact report for the active AiiDAlab/AiiDA Python environment."""

from __future__ import annotations

import importlib.metadata as metadata
import importlib.util
import platform
import subprocess
import sys

PACKAGE_MODULES = [
    ("aiida-core", "aiida"),
    ("aiidalab", "aiidalab"),
    ("ipywidgets", "ipywidgets"),
    ("aiidalab-widgets-base", "aiidalab_widgets_base"),
    ("aiida-nanotech-empa", "aiida_nanotech_empa"),
    ("aiidalab-qe", "aiidalab_qe"),
    ("aiidalab-qe-pp", "aiidalab_qe_pp"),
    ("cp2k-spm-tools", "cp2k_spm_tools"),
]


def dist_version(name: str) -> str:
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return "not installed"


def module_path(name: str) -> str:
    spec = importlib.util.find_spec(name)
    if spec is None:
        return "not importable"
    return str(spec.origin or spec.submodule_search_locations or "unknown")


def main() -> int:
    print(f"Python executable: {sys.executable}")
    print(f"Python version: {platform.python_version()}")
    print("\nDistributions:")
    for package, _ in PACKAGE_MODULES:
        print(f"  {package}: {dist_version(package)}")
    print("\nModule paths:")
    for _, module in PACKAGE_MODULES:
        print(f"  {module}: {module_path(module)}")
    print("\npip check:")
    result = subprocess.run([sys.executable, "-m", "pip", "check"], text=True, capture_output=True)
    output = (result.stdout + result.stderr).strip()
    print(output or "No output")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
