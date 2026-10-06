#!/usr/bin/env python3
"""Preflight (default) or apply the five-file CR04 proposal; never commit or push."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile


class Conflict(RuntimeError):
    """A reviewed precondition no longer holds; reconcile rather than overwrite."""


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def safe_path(root: Path, name: str) -> Path:
    rel = PurePosixPath(name)
    if rel.is_absolute() or not rel.parts or any(p in (".", "..") for p in rel.parts):
        raise Conflict(f"Unsafe relative path: {name}")
    target = root.joinpath(*rel.parts)
    current = root
    for part in rel.parts:
        current /= part
        if current.is_symlink():
            raise Conflict(f"Symlink not allowed in target/source: {current}")
    if not target.resolve().is_relative_to(root.resolve()):
        raise Conflict(f"Path escapes root: {name}")
    return target


def git(repo: Path, *args: str, optional: bool = False) -> bytes | None:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if result.returncode:
        if optional:
            return None
        raise Conflict(result.stderr.decode(errors="replace").strip() or "Git command failed")
    return result.stdout


@dataclass(frozen=True)
class Edit:
    path: Path
    before: bytes | None
    after: bytes

    @property
    def changed(self) -> bool:
        return self.before != self.after


def prepare(repo: Path, package: Path) -> list[Edit]:
    manifest = json.loads((package / "evidence/integration-manifest.json").read_text())
    if manifest["schema"] != 1 or len(manifest["targets"]) != 5:
        raise Conflict("Expected schema 1 and exactly five targets")
    for relative, expected in manifest["assets_sha256"].items():
        data = safe_path(package, relative).read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise Conflict(f"Changed package asset: {relative}")
    for relative, expected in manifest["source_blobs"].items():
        source = safe_path(repo, relative)
        if not source.is_file() or blob_sha(source.read_bytes()) != expected:
            raise Conflict(f"Source version changed or missing: {relative}")

    edits: list[Edit] = []
    original: dict[str, bytes] = {}
    for item in manifest["targets"]:
        path = safe_path(repo, item["path"])
        before = path.read_bytes() if path.exists() else None
        payload = safe_path(package, item["payload"]).read_bytes()
        if item["mode"] == "create":
            if before is not None and before != payload:
                raise Conflict(f"New target already has different content: {item['path']}")
            after = payload
            original[item["path"]] = b""
        elif item["mode"] == "append":
            if before is None:
                raise Conflict(f"Missing append target: {item['path']}")
            if blob_sha(before) == item["before_blob"]:
                base, after = before, before + payload
            elif before.endswith(payload) and blob_sha(before[:-len(payload)]) == item["before_blob"]:
                base, after = before[:-len(payload)], before
            else:
                raise Conflict(f"Append target diverged from reviewed bytes: {item['path']}")
            original[item["path"]] = base
        else:
            raise Conflict("Unknown edit mode")
        staged = git(repo, "show", f":{item['path']}", optional=True)
        if staged is not None and staged not in (before, after, original[item["path"]]):
            raise Conflict(f"Conflicting staged content: {item['path']}")
        if git(repo, "ls-files", "--unmerged", "--", item["path"]):
            raise Conflict(f"Unresolved merge: {item['path']}")
        edits.append(Edit(path, before, after))
    if len({e.path for e in edits}) != len(edits):
        raise Conflict("Duplicate target")

    new_paths = {e.path for e, item in zip(edits, manifest["targets"]) if item["mode"] == "create"}
    pattern = re.compile(rb"\b(?:" + b"|".join(x.encode() for x in manifest["proposed_ids"]) + rb")\b")
    scan_root = safe_path(repo, manifest["result_directory"])
    for path in scan_root.glob("*.md"):
        if path not in new_paths and pattern.search(path.read_bytes()):
            raise Conflict(f"Proposed result ID already used: {path.name}")
    if pattern.search(original[manifest["index_path"]]):
        raise Conflict("Proposed result ID already used in original index")
    return edits


def replace_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".cr04-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, (path.stat().st_mode & 0o777) if path.exists() else 0o644)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def apply(edits: list[Edit]) -> None:
    # Recheck every preimage before the first write; no merge or overwrite guessing.
    for edit in edits:
        current = edit.path.read_bytes() if edit.path.exists() else None
        if current != edit.before:
            raise Conflict(f"Target changed after preflight: {edit.path}")
    completed: list[Edit] = []
    try:
        for edit in edits:
            if edit.changed:
                replace_bytes(edit.path, edit.after)
                completed.append(edit)
    except Exception:
        for edit in reversed(completed):
            if edit.before is None:
                edit.path.unlink()
            else:
                replace_bytes(edit.path, edit.before)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Read-only preflight (default)")
    mode.add_argument("--apply", action="store_true", help="Apply only the five reviewed edits")
    args = parser.parse_args()
    try:
        repo = args.repo.resolve()
        root = git(repo, "rev-parse", "--show-toplevel")
        if Path(root.decode().strip()).resolve() != repo:
            raise Conflict("--repo must name the checkout root")
        package = Path(__file__).resolve().parent.parent
        edits = prepare(repo, package)
        for edit in edits:
            print(("WRITE " if edit.changed else "SAME  ") + str(edit.path.relative_to(repo)))
        if args.apply:
            apply(edits)
        print(json.dumps({"mode": "apply" if args.apply else "check",
                          "changed_paths": sum(e.changed for e in edits),
                          "commit_or_push_performed": False}))
        return 0
    except (Conflict, OSError, ValueError, KeyError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
