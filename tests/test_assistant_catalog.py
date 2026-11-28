"""Check that a consumer can resolve and install complete skill packages."""

import json
import re
from graphlib import TopologicalSorter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "catalog.json").read_text())
ENTRIES = {entry["id"]: entry for entry in CATALOG["skills"]}


def test_catalog_sources_and_dependencies():
    assert CATALOG["schema_version"] == 1
    assert len(ENTRIES) == len(CATALOG["skills"])
    assert CATALOG["sources"]["empa"]["revision"] == "catalog-commit"
    assert re.fullmatch("[0-9a-f]{40}", CATALOG["sources"]["qiskit"]["revision"])
    graph = {}
    for name, entry in ENTRIES.items():
        assert entry["source"] in CATALOG["sources"]
        assert entry["path"] == f"skills/{name}"
        assert entry["recommend_when"] and all(entry["recommend_when"])
        assert entry["families"] and set(entry["families"]) <= {
            "AiiDA", "AiiDAlab", "openBIS", "QPU"
        }
        required = set(entry["requires_skills"])
        optional = set(entry.get("optional_skills", []))
        assert required.isdisjoint(optional)
        assert (required | optional) <= ENTRIES.keys() - {name}
        graph[name] = required
    assert set(TopologicalSorter(graph).static_order()) == set(ENTRIES)


def test_local_packages_install_independently():
    local = {name for name, entry in ENTRIES.items() if entry["source"] == "empa"}
    assert local == {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
    for name in local:
        package = ROOT / ENTRIES[name]["path"]
        entrypoint = (package / "SKILL.md").read_text()
        assert f"\nname: {name}\n" in entrypoint.split("\n---\n", 1)[0] + "\n"
        for document in package.rglob("*.md"):
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", document.read_text()):
                if target.startswith(("https://", "#")):
                    continue
                path = (document.parent / target.split("#", 1)[0]).resolve()
                assert path.is_relative_to(package) and path.is_file(), (document, target)


def test_transfer_and_quantum_handoffs():
    for capability in ("openbis.import-aiida", "openbis.export-aiida"):
        transfer = ENTRIES["aiida-openbis-transfer"]
        assert [capability] in transfer["recommend_when"]
        assert {"aiida-process-results", "aiidalab-app-workflows", "openbis-records"} <= set(
            transfer["requires_skills"]
        )
    bridge = ENTRIES["aiidalab-quantum-workflows"]
    assert {"aiida-process-results", "aiidalab-app-workflows"} <= set(bridge["requires_skills"])
    assert "select-sqd-eigensolver" in bridge["optional_skills"]
    assert all(ENTRIES[skill]["source"] == "qiskit" for skill in bridge["optional_skills"])
