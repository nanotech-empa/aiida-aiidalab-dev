#!/usr/bin/env python3
"""Validate every directory visible to the AiiDAlab home-page app loader."""

import argparse
from pathlib import Path

from aiidalab.app import AiidaLabApp
from aiidalab.config import AIIDALAB_APPS


def visible_app_directories(root):
    """Yield directories selected by aiidalab-home app discovery."""
    for path in sorted(root.iterdir()):
        if (
            not path.name.startswith(".")
            and path.name != "home"
            and not path.name.endswith("__pycache__")
            and path.is_dir()
        ):
            yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root",
        nargs="?",
        type=Path,
        default=Path(AIIDALAB_APPS),
        help="AiiDAlab app-discovery root (default: configured AIIDALAB_APPS)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    failures = []

    for path in visible_app_directories(root):
        if path.name.startswith("home-"):
            failures.append(
                (
                    path,
                    RuntimeError(
                        "duplicate versioned home alias is visible as an ordinary app"
                    ),
                )
            )
            continue
        try:
            AiidaLabApp(path.name, None, str(root), watch=False)
        except Exception as exception:  # Report every malformed visible app.
            failures.append((path, exception))
        else:
            print(f"PASS {path.name}")

    for path, exception in failures:
        print(f"FAIL {path}: {type(exception).__name__}: {exception}")

    if failures:
        raise SystemExit(1)
    print(f"AiiDAlab app-discovery audit: PASS ({root})")


if __name__ == "__main__":
    main()
