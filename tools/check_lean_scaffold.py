"""Check repository scaffolding and crosswalk metadata, never Lean proofs."""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import Any

REVISION = re.compile(r"[0-9a-f]{40}\Z")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def nonempty(value: Any, label: str) -> str:
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected nonempty text")
    return value


def revision(value: Any, label: str) -> None:
    require(isinstance(value, str) and REVISION.fullmatch(value) is not None, f"{label}: expected full Git SHA")


def local_file(root: Path, value: Any, label: str) -> Path:
    name = nonempty(value, label)
    path = Path(name)
    require(
        not path.is_absolute() and ".." not in path.parts and "\\" not in name,
        f"{label}: expected safe repository-relative path",
    )
    resolved = (root / path).resolve()
    require(resolved.is_relative_to(root.resolve()), f"{label}: path escapes repository")
    require(resolved.is_file(), f"{label}: file does not exist: {name}")
    return resolved


def check_receipt(root: Path, value: Any, label: str, reviewer: bool = False) -> None:
    if value is None:
        return
    require(isinstance(value, dict), f"{label}: expected object or null")
    revision(value.get("revision"), f"{label}.revision")
    local_file(root, value.get("receipt"), f"{label}.receipt")
    if reviewer:
        nonempty(value.get("reviewer"), f"{label}.reviewer")


def check_acceptance(entry: dict[str, Any], label: str) -> None:
    if entry["adoption_status"] != "accepted":
        return
    require(entry["module"].split(".")[0] == "Collatz", f"{label}: accepted module must belong to Collatz")
    require(entry["proof_status"] == "proved", f"{label}: accepted entry must be proved")
    require(entry["lean_revision"] is not None, f"{label}: accepted entry needs lean_revision")
    for key in ("semantic_review", "proof_check"):
        receipt = entry[key]
        require(receipt is not None, f"{label}: accepted entry needs {key}")
        require(receipt["revision"] == entry["lean_revision"], f"{label}: {key} revision mismatch")
    # A previously accepted entry may become stale. Preserve its adoption history.


def check_entry(root: Path, entry: Any, index: int) -> str:
    label = f"results[{index}]"
    require(isinstance(entry, dict), f"{label}: expected object")
    required = {
        "source",
        "declaration",
        "module",
        "lean_revision",
        "proof_status",
        "semantic_review",
        "proof_check",
        "adoption_status",
        "freshness",
        "unresolved_premises",
    }
    require(required <= entry.keys(), f"{label}: missing fields {sorted(required - entry.keys())}")
    source = entry["source"]
    require(isinstance(source, dict), f"{label}.source: expected object")
    local_file(root, source.get("path"), f"{label}.source.path")
    revision(source.get("revision"), f"{label}.source.revision")
    nonempty(source.get("result_id"), f"{label}.source.result_id")
    declaration = nonempty(entry["declaration"], f"{label}.declaration")
    if entry["lean_revision"] is not None:
        revision(entry["lean_revision"], f"{label}.lean_revision")
    enums = {
        "proof_status": ("unformalized", "in-progress", "proved"),
        "adoption_status": ("candidate", "accepted"),
        "freshness": ("current", "stale"),
    }
    for field, values in enums.items():
        require(entry[field] in values, f"{label}.{field}: expected one of {values}")
    # Application-level obligations may remain for a proved conditional theorem.
    # Proof completion itself is recorded separately by proof_status and proof_check.
    premises = entry["unresolved_premises"]
    require(isinstance(premises, list), f"{label}.unresolved_premises: expected list")
    for premise in premises:
        nonempty(premise, f"{label}.unresolved_premises")
    check_receipt(root, entry["semantic_review"], f"{label}.semantic_review", reviewer=True)
    check_receipt(root, entry["proof_check"], f"{label}.proof_check")
    module = nonempty(entry["module"], f"{label}.module")
    require(all(part.isidentifier() for part in module.split(".")), f"{label}.module: invalid name")
    require(module.split(".")[0] in ("Collatz", "CollatzCandidates"), f"{label}.module: unknown library")
    local_file(root, f"lean/{module.replace('.', '/')}.lean", f"{label}.module")
    check_acceptance(entry, label)
    return declaration


def check_scaffold(root: Path) -> int:
    """Return metadata entry count; no count here denotes verified formal coverage."""
    config_path = local_file(root, "lean/lakefile.toml", "Lake configuration")
    with config_path.open("rb") as handle:
        config = tomllib.load(handle)
    libraries = config.get("lean_lib", [])
    require(
        isinstance(libraries, list) and all(isinstance(item, dict) for item in libraries),
        "lean_lib must be an array of tables",
    )
    names = [item.get("name") for item in libraries]
    require(
        names.count("Collatz") == names.count("CollatzCandidates") == 1,
        "configure separate Collatz and CollatzCandidates libraries",
    )
    require(config.get("defaultTargets") == ["Collatz"], "defaultTargets must contain only Collatz")
    for name in ("Collatz", "CollatzCandidates"):
        local_file(root, f"lean/{name}.lean", f"{name} root")
    path = local_file(root, "lean/crosswalk.json", "crosswalk")
    crosswalk = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(crosswalk, dict), "crosswalk: expected object")
    require(
        type(crosswalk.get("schema_version")) is int and crosswalk["schema_version"] == 1,
        "crosswalk: expected schema_version 1",
    )
    entries = crosswalk.get("results")
    require(isinstance(entries, list), "crosswalk.results: expected list")
    declarations: set[str] = set()
    for index, entry in enumerate(entries):
        declaration = check_entry(root, entry, index)
        require(declaration not in declarations, f"duplicate declaration: {declaration}")
        declarations.add(declaration)
    return len(entries)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    try:
        count = check_scaffold(args.root)
    except (ValueError, OSError) as exc:
        print(f"Lean scaffold structural check failed: {exc}", file=sys.stderr)
        return 1
    print(f"Structural checks passed: {count} crosswalk entries (not verified formal coverage).")
    print("Formal checks not performed: Lean build, import closure, axiom audit, proof replay and semantic review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
