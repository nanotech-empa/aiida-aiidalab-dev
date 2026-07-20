#!/usr/bin/env python3
"""Summarize AiiDA nodes by UUID or local PK without modifying the database."""

from __future__ import annotations

import argparse
import sys

from aiida import load_profile
from aiida.common.exceptions import NotExistent
from aiida.orm import load_node


def parse_identifier(identifier: str) -> int | str:
    """Convert a CLI identifier to a local PK or preserve it as a UUID string."""
    return int(identifier) if identifier.isdecimal() else identifier


def summarize(identifier: str) -> bool:
    try:
        node = load_node(parse_identifier(identifier))
    except NotExistent:
        print(
            f"Node {identifier!r} does not exist in the active AiiDA profile.",
            file=sys.stderr,
        )
        return False
    print(f"Node: PK={node.pk} UUID={node.uuid}")
    print(f"Type: {node.__class__.__name__}")
    print(f"Label: {node.label!r}")
    if hasattr(node, "process_label"):
        print(f"Process label: {node.process_label}")
    if hasattr(node, "process_state"):
        print(f"State: {node.process_state}")
    if hasattr(node, "exit_status"):
        print(f"Exit status: {node.exit_status}")
    computer = getattr(node, "computer", None)
    if computer is not None:
        print(f"Computer: {computer.label}")
    print("Inputs:", ", ".join(sorted(node.base.links.get_incoming().all_link_labels())) or "none")
    print("Outputs:", ", ".join(sorted(node.base.links.get_outgoing().all_link_labels())) or "none")
    print()
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "nodes",
        nargs="+",
        help="AiiDA UUIDs (preferred) or local PKs from the active profile",
    )
    args = parser.parse_args()
    load_profile()
    success = True
    for identifier in args.nodes:
        success = summarize(identifier) and success
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
