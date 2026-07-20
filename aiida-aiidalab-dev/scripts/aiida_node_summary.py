#!/usr/bin/env python3
"""Summarize AiiDA nodes without modifying the database."""

from __future__ import annotations

import argparse

from aiida import load_profile
from aiida.orm import load_node


def summarize(identifier: str) -> None:
    node_identifier = int(identifier) if identifier.isdecimal() else identifier
    node = load_node(node_identifier)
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nodes", nargs="+", help="AiiDA PKs or UUIDs")
    args = parser.parse_args()
    load_profile()
    for identifier in args.nodes:
        summarize(identifier)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
