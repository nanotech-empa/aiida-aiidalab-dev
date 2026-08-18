#!/usr/bin/env python3
"""Collect a read-only AiiDAlab baseline without reading secrets."""

from __future__ import annotations

import argparse
import platform
import shutil
import stat
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def run(command: list[str], timeout: int = 20) -> None:
    print(f"\n$ {' '.join(command)}")
    try:
        result = subprocess.run(
            command, check=False, capture_output=True, text=True, timeout=timeout
        )
    except (FileNotFoundError, subprocess.TimeoutExpired) as exception:
        print(f"Unavailable: {exception}")
        return
    output = (result.stdout + result.stderr).strip()
    print(output.replace(str(Path.home()), "$HOME") or "(no output)")
    print(f"exit={result.returncode}")


def key_metadata() -> None:
    key = Path.home() / ".ssh" / "cscs-key"
    print("\nSSH key metadata (contents are never read)")
    if not key.exists():
        print("cscs-key: missing")
        return
    info = key.stat()
    print(f"cscs-key: present, mode={stat.filemode(info.st_mode)}, size={info.st_size}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--process", help="Optional process UUID or local PK for transient inspection."
    )
    args = parser.parse_args()
    usage = shutil.disk_usage(Path.home())
    print(f"timestamp_utc={datetime.now(timezone.utc).isoformat()}")
    print(f"python={sys.executable} {platform.python_version()}")
    print(f"platform={platform.platform()}")
    print(
        f"home_storage_gib=total:{usage.total / 2**30:.1f} "
        f"used:{usage.used / 2**30:.1f} free:{usage.free / 2**30:.1f}"
    )
    key_metadata()
    run(["verdi", "--version"])
    run(["verdi", "status"])
    run(["verdi", "daemon", "status"])
    run(["verdi", "process", "list", "--all", "--limit", "20"])
    if args.process:
        run(["verdi", "process", "status", args.process])
        run(["verdi", "process", "report", args.process])


if __name__ == "__main__":
    main()
