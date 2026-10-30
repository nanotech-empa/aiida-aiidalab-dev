#!/usr/bin/env python3
"""Summarize AiiDA nodes by UUID or local PK without modifying the database."""

from __future__ import annotations

import argparse
import sys

from aiida import load_profile
from aiida.common.exceptions import NotExistent
from aiida.orm import ProcessNode, QueryBuilder, load_node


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
    if isinstance(node, ProcessNode):
        print(f"Paused: {bool(node.base.attributes.get('paused', False))}")
        print(f"Process status: {node.process_status}")
        print(f"Checkpoint present: {bool(node.base.attributes.get('checkpoints', ''))}")
        caller = node.caller
        print(f"Caller UUID: {caller.uuid if caller is not None else 'none'}")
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
        nargs="*",
        help="AiiDA UUIDs (preferred) or local PKs from the active profile",
    )
    parser.add_argument(
        "--unfinished",
        action="store_true",
        help="Read all created/running/waiting processes, including intentional pauses",
    )
    args = parser.parse_args()
    if bool(args.nodes) == args.unfinished:
        parser.error("provide node identifiers or --unfinished")
    load_profile()
    identifiers = args.nodes
    if args.unfinished:
        identifiers = QueryBuilder().append(
            ProcessNode,
            filters={"attributes.process_state": {"in": ["created", "running", "waiting"]}},
            project="uuid",
        ).all(flat=True)
        print(f"Unfinished processes: {len(identifiers)} (read-only; no recovery requested)")
    success = True
    for identifier in identifiers:
        success = summarize(identifier) and success
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
