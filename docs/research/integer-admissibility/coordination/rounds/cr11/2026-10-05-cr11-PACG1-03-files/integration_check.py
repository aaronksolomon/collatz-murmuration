#!/usr/bin/env python3
"""Read-only PACG1/03 provenance and integration-plan validation; no math execution."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import Any

SHA = re.compile(r"[0-9a-f]{40}\Z")
STATES = {"reviewed", "reviewed_with_corrections", "partial", "hold"}


def safe_path(value: str) -> str:
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts or "\x00" in value:
        raise ValueError(f"Unsafe repository-relative path: {value!r}")
    return value


def blob_hash(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def git(repo: Path, *args: str) -> bytes:
    run = subprocess.run(["git", "-C", str(repo), *args], check=True,
                         capture_output=True, timeout=30)
    return run.stdout


def tree(repo: Path, commit: str, scope: str) -> dict[str, str]:
    result = {}
    for record in git(repo, "ls-tree", "-r", "-z", f"{commit}:{scope}").split(b"\0"):
        if not record:
            continue
        meta, name = record.split(b"\t", 1)
        _, kind, sha = meta.split()
        if kind != b"blob":
            raise ValueError("Non-blob entry in the scoped tree requires explicit handling")
        result[name.decode("utf-8")] = sha.decode("ascii")
    return result


def changes(before: dict[str, str], after: dict[str, str]) -> dict[str, dict[str, Any]]:
    result = {}
    for path in sorted(before.keys() | after.keys()):
        if before.get(path) != after.get(path):
            status = "added" if path not in before else "deleted" if path not in after else "modified"
            result[path] = {"change": status, "before": before.get(path), "after": after.get(path)}
    return result


def validate_schema(manifest: dict, inventory: list[dict], parent: dict) -> list[str]:
    if manifest.get("schema_version") != 2:
        raise ValueError("Expected delta-manifest schema version 2")
    for key in ("baseline", "cutoff", "cutoff_tree"):
        if not SHA.fullmatch(manifest[key]):
            raise ValueError(f"Invalid {key}")
    safe_path(manifest["scope"])
    ids = [row["id"] for row in inventory]
    paths = [safe_path(row["path"]) for row in inventory]
    if len(set(ids)) != len(ids) or len(set(paths)) != len(paths):
        raise ValueError("Duplicate inventory ID or path")
    packets = manifest["packets"]
    by_id = {packet["id"]: packet for packet in packets}
    if len(by_id) != len(packets):
        raise ValueError("Duplicate packet ID")
    inherited = {claim["id"] for claim in parent["claims"]}
    for row in inventory:
        if not SHA.fullmatch(row["blob"]) or row["change"] not in {"added", "modified"}:
            raise ValueError(f"Invalid inventory row: {row['id']}")
        if not row["coverage"] or not row["packets"]:
            raise ValueError("Every changed file must have coverage and routing")
        if set(row["packets"].split(";")) - by_id.keys():
            raise ValueError(f"Unknown route for {row['id']}")
    for packet in packets:
        if packet["state"] not in STATES:
            raise ValueError(f"Unknown disposition: {packet['id']}")
        if set(packet["sources"]) - set(ids):
            raise ValueError(f"Unknown source in {packet['id']}")
        if set(packet["depends_on"]) - (by_id.keys() | inherited):
            raise ValueError(f"Unknown dependency in {packet['id']}")
        if not packet["basis"] or not packet["scope"]:
            raise ValueError("Every packet must state evidence basis and claim scope")
        if packet["state"] in {"hold", "partial"} and not packet["holds"]:
            raise ValueError("Held/partial packets must name their remaining gates")
    for update in manifest["claim_updates"]:
        if update["id"] not in inherited or update["review_source"] not in ids:
            raise ValueError("Unresolved inherited-claim update")
        if update["state"] not in STATES:
            raise ValueError("Invalid inherited-claim disposition")
        if not SHA.fullmatch(update["reviewed_blob"]):
            raise ValueError("Invalid reviewed claim blob")
    order, active, finished = [], set(), set()
    def visit(ident: str) -> None:
        if ident in inherited or ident in finished:
            return
        if ident in active:
            raise ValueError("Cyclic packet dependencies")
        active.add(ident)
        for dependency in by_id[ident]["depends_on"]:
            visit(dependency)
        active.remove(ident)
        finished.add(ident)
        order.append(ident)
    for ident in by_id:
        visit(ident)
    return order


def check(repo: Path, manifest_path: Path) -> dict:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    inventory_path = manifest_path.parent / safe_path(manifest["inventory"]["file"])
    data = inventory_path.read_bytes()
    if blob_hash(data) != manifest["inventory"]["blob"]:
        raise ValueError("Local inventory hash mismatch")
    inventory = list(csv.DictReader(data.decode("utf-8").splitlines(), delimiter="\t"))
    base, cutoff, scope = manifest["baseline"], manifest["cutoff"], safe_path(manifest["scope"])
    # Validate immutable commit names before passing them to Git.
    if not all(SHA.fullmatch(value) for value in (base, cutoff, manifest["cutoff_tree"])):
        raise ValueError("Immutable 40-digit commit/tree IDs required")
    parent_spec = manifest["parent"]
    parent_path = safe_path(parent_spec["path"])
    parent_bytes = git(repo, "show", f"{cutoff}:{parent_path}")
    if blob_hash(parent_bytes) != parent_spec["blob"]:
        raise ValueError("Frozen parent manifest mismatch")
    parent = json.loads(parent_bytes)
    if parent["baseline"] != base:
        raise ValueError("Parent/delta baseline mismatch")
    order = validate_schema(manifest, inventory, parent)
    actual_tree = git(repo, "rev-parse", f"{cutoff}:{scope}").decode().strip()
    if actual_tree != manifest["cutoff_tree"]:
        raise ValueError("Frozen scope tree mismatch")
    git(repo, "merge-base", "--is-ancestor", base, cutoff)
    git(repo, "merge-base", "--is-ancestor", cutoff, "HEAD")
    old, frozen, live = tree(repo, base, scope), tree(repo, cutoff, scope), tree(repo, "HEAD", scope)
    historic = changes(old, frozen)
    exclusions = {safe_path(path) for path in manifest["already_delivered_paths"]}
    if exclusions - historic.keys():
        raise ValueError("Delivered-path exclusions must name actual historical changes")
    expected = {path: value for path, value in historic.items() if path not in exclusions}
    declared = {row["path"]: row for row in inventory}
    if set(declared) != set(expected):
        raise ValueError(json.dumps({"unmapped_delta": sorted(set(expected)-set(declared)),
                                     "extraneous_inventory": sorted(set(declared)-set(expected))}))
    for path, row in declared.items():
        if row["blob"] != expected[path]["after"] or row["change"] != expected[path]["change"]:
            raise ValueError(f"Frozen delta mismatch: {path}")
    # Preserve the old source pins at their OLD baseline, not at the new cutoff.
    for source in parent["sources"]:
        path = safe_path(source["path"])
        actual = git(repo, "rev-parse", f"{base}:{path}").decode().strip()
        if actual != source["blob"]:
            raise ValueError(f"Inherited source mismatch: {source['id']}")
    for record in manifest.get("extra_pins", []):
        path = safe_path(record["path"])
        actual = git(repo, "rev-parse", f"{cutoff}:{path}").decode().strip()
        if actual != record["blob"]:
            raise ValueError(f"Extra pin mismatch: {path}")
    for update in manifest["claim_updates"]:
        git(repo, "cat-file", "-e", f"{update['reviewed_blob']}^{{blob}}")
    for receipt in manifest.get("review_versions", []):
        if not SHA.fullmatch(receipt["blob"]):
            raise ValueError("Invalid historical review blob")
        git(repo, "cat-file", "-e", f"{receipt['blob']}^{{blob}}")
    allowed = {safe_path(path) for path in manifest["publication_paths"]}
    if allowed & frozen.keys():
        raise ValueError("Publication exemptions cannot mask a frozen source file")
    drift = {path: value for path, value in changes(frozen, live).items() if path not in allowed}
    # Include staged changes, unstaged changes, deletions and untracked files.
    dirty = git(repo, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--", scope)
    dirty_entries = [part.decode("utf-8", errors="replace") for part in dirty.split(b"\0") if part]
    by_id = {packet["id"]: packet for packet in manifest["packets"]}
    operations = {"reviewed": "stage_named_claims_only", "reviewed_with_corrections": "repair_then_stage_named_claims", "partial": "stage_reviewed_subset_and_hold_remainder", "hold": "hold"}
    work_orders = [dict(by_id[ident], operation=operations[by_id[ident]["state"]]) for ident in order]
    inherited_actions = {claim["id"]: claim["action"] for claim in parent["claims"]}
    for update in manifest["claim_updates"]:
        inherited_actions[update["id"]] = update["state"]
    return {
        "schema_version": 2, "cutoff": cutoff, "live_head": git(repo,"rev-parse","HEAD").decode().strip(),
        "provenance_ok": True, "inventory_files": len(inventory),
        "inherited_source_pins_checked": len(parent["sources"]),
        "inherited_claim_actions": inherited_actions,
        "delta_counts": {kind: sum(r["change"]==kind for r in inventory) for kind in ("added","modified")},
        "post_cutoff_changes": drift, "working_tree_records": dirty_entries,
        "requires_delta_intake": bool(drift or dirty_entries),
        "metadata_only_files": [r["path"] for r in inventory if r["coverage"]=="metadata_only"],
        "ordered_work_packets": work_orders,
        "canonical_promotion_performed": False, "research_code_executed": False,
        "warning": "Hashes validate provenance, not mathematics. Only named reviewed claims may be staged; holds and repairs remain operative."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("delta-manifest.json"))
    args = parser.parse_args()
    try:
        result = check(args.repo.resolve(), args.manifest.resolve())
        print(json.dumps(result, indent=2, sort_keys=True))
        return 2 if result["requires_delta_intake"] else 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(json.dumps({"validation_error": str(exc), "canonical_promotion_performed": False}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
