"""Apply only the hash-guarded CR-02 index/ledger appends.

Python 3.12+, standard library only. No network, Git mutation, or mathematics.
Default: check and report; --apply writes the four explicitly listed files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from typing import Any


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def inside(root: Path, relative: str) -> Path:
    candidate = root / relative
    if candidate.is_symlink():
        raise ValueError(f"Refusing symlink: {relative}")
    resolved = candidate.resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError(f"Path outside repository: {relative}")
    return resolved


def prepare(root: Path, plan: dict[str, Any]) -> list[dict[str, Any]]:
    for relative, expected in plan["required_result_blobs"].items():
        if blob_sha(inside(root, relative).read_bytes()) != expected:
            raise ValueError(f"Result bytes differ from reviewed integration: {relative}")
    changes: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in plan["appends"]:
        relative, expected = item["path"], item["before_blob"]
        if relative in seen:
            raise ValueError(f"Duplicate target: {relative}")
        seen.add(relative)
        path = inside(root, relative)
        current = path.read_bytes()
        suffix = item["append_text"].encode("utf-8")
        if not suffix or not suffix.startswith(b"\n"):
            raise ValueError(f"Invalid append payload: {relative}")
        if blob_sha(current) == expected:
            state, desired = "pending", current + suffix
        elif current.endswith(suffix) and blob_sha(current[:-len(suffix)]) == expected:
            state, desired = "applied", current
        else:
            raise ValueError(f"Concurrent or local changes: {relative}; reconcile before applying")
        changes.append({"path": path, "relative": relative, "state": state,
                        "before": current, "after": desired})
    return changes


def replace_atomically(path: Path, data: bytes) -> None:
    mode = path.stat().st_mode & 0o777
    fd, temporary = tempfile.mkstemp(prefix=".cr02-metadata-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def apply(changes: list[dict[str, Any]]) -> None:
    # Validate the complete plan before writing, then recheck each path immediately.
    for change in changes:
        if change["path"].read_bytes() != change["before"]:
            raise ValueError(f"Changed after preflight: {change['relative']}")
    for change in changes:
        if change["state"] == "applied":
            continue
        if change["path"].read_bytes() != change["before"]:
            raise ValueError(f"Changed during apply: {change['relative']}; rerun to inspect partial state")
        replace_atomically(change["path"], change["after"])
        print(f"applied {change['relative']} {blob_sha(change['after'])}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--plan", type=Path,
                        default=Path(__file__).resolve().parents[1] / "metadata-plan.json")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        root = args.repo or Path(subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True).strip())
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        changes = prepare(root.resolve(), plan)
        for change in changes:
            print(f"{change['state']} {change['relative']}", flush=True)
        if args.apply:
            apply(changes)
            verified = prepare(root.resolve(), plan)
            if any(change["state"] != "applied" for change in verified):
                raise RuntimeError("Post-write verification failed")
            return 0
        return 2 if any(change["state"] == "pending" for change in changes) else 0
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, RuntimeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
