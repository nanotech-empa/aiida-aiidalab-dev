#!/usr/bin/env python3
"""Build canonical expectations and check source/installation identity, read-only.

Never imports application/AiiDA modules, fetches refs, installs, or controls jobs.
Only the explicitly requested manifest/receipt files are written.
"""
import argparse
import configparser
from collections import Counter
from datetime import datetime, timezone
import fnmatch
import hashlib
from importlib import metadata
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tomllib

from packaging.requirements import Requirement

DECISIONS = {"include", "held", "deferred", "frozen", "uncertain"}


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def git(repo, *args):
    result = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *args], capture_output=True, check=True)
    return result.stdout


def relative(value):
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Unsafe relative source path: {value}")
    return str(path)


def selected(path, patterns):
    return any(fnmatch.fnmatchcase(path, pattern) for pattern in patterns)


def normalized_requirements(values):
    return sorted(str(Requirement(value)) for value in values if value.strip())


def declared_requirements(text, filename):
    if filename.endswith(".toml"):
        return normalized_requirements(tomllib.loads(text)["project"].get("dependencies", []))
    config = configparser.ConfigParser(interpolation=None)
    config.read_string(text)
    return normalized_requirements(config.get("options", "install_requires").splitlines())


def validate_decisions(document):
    errors = []
    if not document.get("expected_items"):
        errors.append("Missing/empty expected release scope inventory")
    if not any(c.get("decision") == "include" and c.get("required") for c in document["components"]):
        errors.append("Release has no included required component")
    ids = [c["id"] for c in document["components"]]
    if not ids or len(ids) != len(set(ids)):
        errors.append("Components must have unique IDs and cannot be empty")
    items = [item for c in document["components"] for item in c.get("items", [])]
    counts = Counter(item["id"] for item in items)
    for item in items:
        if item.get("decision") not in DECISIONS or not item.get("evidence"):
            errors.append(f"Decision/evidence missing: {item['id']}")
    for item in document.get("expected_items", []):
        if counts[item] != 1:
            errors.append(f"Expected item {item} has {counts[item]} decision rows")
    for item, count in counts.items():
        if count != 1:
            errors.append(f"Duplicate decision item: {item}")
    for component in document["components"]:
        if component.get("decision") not in DECISIONS or not component.get("evidence"):
            errors.append(f"Component decision/evidence missing: {component['id']}")
        if component.get("required") and component.get("decision") != "include":
            errors.append(f"Required component is {component.get('decision')}: {component['id']}")
        if component.get("required") and component.get("content_status") != "verified":
            errors.append(f"Required component content is {component.get('content_status', 'unverified')}: {component['id']}")
        for item in component.get("items", []):
            if item.get("required") and item.get("decision") != "include":
                errors.append(f"Required item is {item.get('decision')}: {item['id']}")
            if item.get("required") and item.get("content_status") != "verified":
                errors.append(f"Required item content is {item.get('content_status', 'unverified')}: {item['id']}")
    return errors


def build(decisions):
    """Derive expected hashes/declarations from immutable canonical Git objects."""
    result = json.loads(json.dumps(decisions))
    if result.get("schema") != 1:
        raise ValueError("Expected decision schema 1")
    # Invalid/uncertain decisions remain visible and fail check; never bless them.
    result["decision_errors"] = validate_decisions(result)
    for component in result["components"]:
        if component["decision"] != "include":
            continue
        source = component["canonical"]
        commit = source["commit"]
        if not re.fullmatch(r"[0-9a-f]{40}", commit) or not source.get("evidence"):
            raise ValueError(f"Immutable canonical commit/evidence required: {component['id']}")
        resolved = git(source["repository"], "rev-parse", commit + "^{commit}").decode().strip()
        if resolved != commit:
            raise ValueError("Canonical commit resolution mismatch")
        patterns = component["source_patterns"]
        files = git(source["repository"], "ls-tree", "-r", "--name-only", commit).decode().splitlines()
        component["files"] = {}
        for filename in files:
            if selected(filename, patterns):
                relative(filename)
                data = git(source["repository"], "show", commit + ":" + filename)
                component["files"][filename] = hashlib.sha256(data).hexdigest()
        if not component["files"]:
            raise ValueError(f"Canonical selection empty: {component['id']}")
        declaration = component.get("declaration")
        if declaration:
            name = relative(declaration["file"])
            data = git(source["repository"], "show", commit + ":" + name).decode()
            deployment = declaration.get("deployment")
            if deployment not in {"checkout", "wheel"}:
                raise ValueError(f"Declaration deployment must be checkout or wheel: {component['id']}")
            component["expected_declaration_sha256"] = hashlib.sha256(data.encode()).hexdigest()
            if deployment == "checkout":
                component["files"][name] = component["expected_declaration_sha256"]
            component["expected_requirements"] = declared_requirements(data, name)
        for overlay in component.get("reviewed_overlays", []):
            name = relative(overlay["file"])
            if (not overlay.get("review") or overlay.get("canonical_base") != commit
                    or overlay.get("before_sha256") != component["files"].get(name)
                    or not re.fullmatch(r"[0-9a-f]{64}", overlay.get("sha256", ""))):
                raise ValueError(f"Overlay lacks current canonical base/review: {component['id']}:{name}")
            component["files"][name] = overlay["sha256"]
    result["kind"] = "canonical-release-manifest"
    return result


def module_origin(name):
    """Resolve nested packages without executing their __init__.py."""
    search = None
    spec = None
    for index, part in enumerate(name.split(".")):
        fullname = ".".join(name.split(".")[:index + 1])
        spec = None
        # PEP 660 editable packages may resolve through a MetaPathFinder rather
        # than sys.path. Ask the normal finders, but never execute the loader.
        for finder in sys.meta_path:
            find = getattr(finder, "find_spec", None)
            if find:
                spec = find(fullname, search)
                if spec is not None:
                    break
        if spec is None:
            return None
        if index < len(name.split(".")) - 1 and spec.submodule_search_locations is None:
            return None
        search = spec.submodule_search_locations
    return str(Path(spec.origin).resolve()) if spec and spec.origin else None


def observed_files(root, patterns):
    result = {}
    # Restrict scans to the static prefix of each selection; avoid site-packages-wide scans.
    starts = set()
    for pattern in patterns:
        prefix = pattern.split("*", 1)[0].split("?", 1)[0]
        path = root / prefix
        starts.add(path if path.is_dir() else path.parent)
    for start in starts:
        if not start.exists():
            continue
        for path in start.rglob("*"):
            if not path.is_file() or any(part in {".git", "__pycache__", ".ipynb_checkpoints"} for part in path.parts):
                continue
            name = path.relative_to(root).as_posix()
            if selected(name, patterns):
                result[name] = file_hash(path)
    return result


def check(manifest, baseline=None):
    errors = validate_decisions(manifest)
    if manifest.get("kind") != "canonical-release-manifest":
        errors.append("Not a manifest built from canonical Git objects")
    rebuilt = build(manifest)
    for original, canonical in zip(manifest["components"], rebuilt["components"]):
        if original["decision"] == "include" and (original.get("files") != canonical.get("files") or original.get("expected_requirements") != canonical.get("expected_requirements")):
            errors.append(f"Manifest expectations differ from canonical source: {original['id']}")
    try:
        expires = datetime.fromisoformat(manifest["expires_utc"])
        if expires.tzinfo is None or expires < datetime.now(timezone.utc):
            errors.append("Canonical decision/source evidence expired or has no timezone")
    except (KeyError, ValueError):
        errors.append("Canonical evidence expiry missing/invalid")
    observations = []
    for component in manifest["components"]:
        row = {"id": component["id"], "decision": component["decision"]}
        observations.append(row)
        if component["decision"] != "include":
            continue
        root = Path(component["runtime_root"]).resolve()
        row["runtime_root"] = str(root)
        row["files"] = observed_files(root, component["source_patterns"])
        expected = component.get("files", {})
        for name in expected:
            if name not in row["files"] and (root / name).is_file():
                row["files"][name] = file_hash(root / name)
        declaration = component.get("declaration")
        if declaration and declaration["deployment"] == "checkout":
            name = relative(declaration["file"])
            row["checkout_declaration"] = {"file": name, "sha256": file_hash(root / name)}
            if row["checkout_declaration"]["sha256"] != component["expected_declaration_sha256"]:
                errors.append(f"Checkout declaration differs from canonical: {component['id']}")
        if not expected:
            errors.append(f"Canonical file expectations missing: {component['id']}")
        differences = [name for name in sorted(set(expected) | set(row["files"])) if expected.get(name) != row["files"].get(name)]
        row["file_discrepancies"] = differences
        if differences:
            errors.append(f"Missing/partial/different/unreviewed source: {component['id']} ({len(differences)} files)")
        if component.get("expected_head"):
            try:
                row["git_head"] = git(root, "rev-parse", "HEAD").decode().strip()
            except subprocess.CalledProcessError:
                row["git_head"] = None
            if row["git_head"] != component["expected_head"]:
                errors.append(f"Wrong checkout head: {component['id']}")
        row["imports"] = {}
        for name, expected_origin in component.get("imports", {}).items():
            origin = module_origin(name)
            row["imports"][name] = origin
            if origin != str(Path(expected_origin).resolve()):
                errors.append(f"Wrong imported source: {component['id']}:{name}")
        distribution = component.get("distribution")
        if distribution:
            try:
                dist = metadata.distribution(distribution["name"])
                base_reqs = [r for r in dist.requires or [] if not (Requirement(r).marker and "extra" in str(Requirement(r).marker))]
                row["distribution"] = {"name": distribution["name"], "version": dist.version, "requirements": normalized_requirements(base_reqs), "direct_url": dist.read_text("direct_url.json")}
                if distribution.get("version") and dist.version != distribution["version"]:
                    errors.append(f"Wrong installed distribution version: {component['id']}")
                if "expected_requirements" in component and row["distribution"]["requirements"] != component["expected_requirements"]:
                    errors.append(f"Installed metadata differs from canonical declarations: {component['id']}")
                if distribution.get("direct_url_commit"):
                    direct = json.loads(row["distribution"]["direct_url"] or "{}")
                    if direct.get("vcs_info", {}).get("commit_id") != distribution["direct_url_commit"]:
                        errors.append(f"Wrong installed source pin: {component['id']}")
                if distribution.get("editable_root"):
                    direct = json.loads(row["distribution"]["direct_url"] or "{}")
                    if direct.get("url") != Path(distribution["editable_root"]).resolve().as_uri() or not direct.get("dir_info", {}).get("editable"):
                        errors.append(f"Wrong editable installation: {component['id']}")
            except metadata.PackageNotFoundError:
                errors.append(f"Missing installed distribution: {component['id']}")
    manifest_fp = fingerprint(manifest)
    source_fp = fingerprint({"python": str(Path(sys.executable).resolve()), "version": sys.version, "components": observations})
    previous_ok = not baseline or (baseline.get("status") == "PASS" and baseline.get("manifest_fingerprint") == manifest_fp and baseline.get("source_fingerprint") == source_fp)
    if not previous_ok:
        errors.append("Prior qualification invalidated: manifest/source/installation changed or prior receipt was not PASS")
    return {"schema": 1, "checked_utc": datetime.now(timezone.utc).isoformat(), "status": "FAIL" if errors else "PASS", "manifest_fingerprint": manifest_fp, "source_fingerprint": source_fp, "qualification_valid": not errors and previous_ok, "errors": errors, "components": observations, "scope": "Static source/metadata/import resolution only; no application imports, AiiDA state access, installations or service/native control"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["build", "check"])
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    try:
        document = json.loads(args.input.read_text())
        if args.operation == "build":
            result = build(document)
        else:
            baseline = json.loads(args.baseline.read_text()) if args.baseline else None
            result = check(document, baseline)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        result = {"status": "FAIL", "errors": [f"{type(exc).__name__}: {exc}"]}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "manifest_fingerprint", "source_fingerprint", "errors") if k in result}))
    return 1 if result.get("status") == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
