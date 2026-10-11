"""Produce pinned, file-based compiler feedback for the bounded LEAN01 team."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCE = "lean/CollatzCandidates/Words.lean"
MAX_REPORT_BYTES = 128 * 1024
STREAM_BYTES = 20 * 1024
MAX_SOURCE_BYTES = 256 * 1024
MODES = ("words", "smoke-pass", "smoke-fail", "candidate")
MANIFEST = "lean/cloud-check.json"
PYTHON_TEST_PROGRAM = """import sys
import unittest
suite = unittest.defaultTestLoader.discover("tests", pattern="test_check_acceptance.py")
count = suite.countTestCases()
if count == 0:
    print("Candidate Python test discovery found zero tests; check is incomplete.", file=sys.stderr)
    sys.exit(1)
print(f"Discovered {count} candidate Python tests.", flush=True)
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
"""
OWNERS = {
    "LWORD1": (SOURCE,),
    "LCYCLE1": ("lean/CollatzCandidates/Cycles.lean", "lean/CollatzCandidates/Rooting.lean"),
    "LARCH1": tuple(f"lean/CollatzCandidates/{name}.lean" for name in ("Profiles", "Quotient", "Endpoint")),
    "LREUSE1": tuple(
        f"lean/CollatzCandidates/{name}.lean" for name in ("Incoming", "IncomingAudit", "IncomingFixtures")
    ),
    "LCHECK1": (
        "lean/CollatzCandidates/Validation/WordsFixtures.lean",
        "lean/CollatzCandidates/Validation/ProfileFixtures.lean",
        "tools/check_acceptance.py",
        "tests/test_check_acceptance.py",
    ),
}
REQUIRED_PEERS = {
    "LWORD1": (),
    "LCYCLE1": ("LWORD1",),
    "LARCH1": ("LWORD1",),
    "LREUSE1": ("LWORD1",),
    "LCHECK1": ("LWORD1", "LARCH1"),
}
ALLOWED_PEERS = {agent: required for agent, required in REQUIRED_PEERS.items()}
ALLOWED_PEERS["LARCH1"] = ("LWORD1", "LCYCLE1")
ALLOWED_PEERS["LCHECK1"] = ("LWORD1", "LCYCLE1", "LARCH1", "LREUSE1")


class NotReadyError(ValueError):
    """A valid candidate request has not supplied enough inputs to build."""


def module_name(path: str) -> str:
    return path.removeprefix("lean/").removesuffix(".lean").replace("/", ".")


def validate_list(values: object, allowed: set[str], maximum: int, label: str) -> list[str]:
    if not isinstance(values, list) or not all(isinstance(value, str) for value in values):
        raise ValueError(f"{label} must be a string list")
    if len(values) > maximum or len(set(values)) != len(values) or not set(values) <= allowed:
        raise ValueError(f"{label} contains duplicate, excessive or unowned entries")
    return values


def validate_dependencies(dependencies: object, agent: str, files: list[str]) -> tuple[set[str], set[str]]:
    if not isinstance(dependencies, list):
        raise ValueError("dependencies must be a list")
    providers, paths = set(), set(files)
    for dependency in dependencies:
        if not isinstance(dependency, dict) or set(dependency) != {"agent", "commit", "files"}:
            raise ValueError("each dependency requires agent, commit and files")
        provider = dependency["agent"]
        if not isinstance(provider, str) or provider not in ALLOWED_PEERS[agent] or provider in providers:
            raise ValueError("dependency provider is duplicate, self, unknown or not planned")
        providers.add(provider)
        full_sha(dependency["commit"])
        peer_files = validate_list(dependency["files"], set(OWNERS[provider]), 12, "dependency files")
        if not peer_files or paths.intersection(peer_files):
            raise ValueError("dependency source paths are empty or overlap")
        paths.update(peer_files)
    if len(paths) > 12:
        raise ValueError("candidate plan exceeds twelve total source files")
    return providers, paths


def validate_plan(plan: dict, agent: str) -> dict:
    """Validate branch data using fixed trusted ownership, never branch configuration."""
    if not isinstance(plan, dict) or set(plan) != {"schema_version", "agent", "files", "targets", "dependencies"}:
        raise ValueError("manifest requires exactly schema_version, agent, files, targets, dependencies")
    if (
        type(plan["schema_version"]) is not int
        or plan["schema_version"] != 1
        or plan["agent"] != agent
        or agent not in OWNERS
    ):
        raise ValueError("manifest version or agent mismatch")
    files = validate_list(plan["files"], set(OWNERS[agent]), 12, "manifest files")
    owned_targets = {module_name(path) for path in files if path.endswith(".lean")}
    if agent == "LCHECK1" and {"tools/check_acceptance.py", "tests/test_check_acceptance.py"} <= set(files):
        owned_targets.add("python-tests")
    targets = validate_list(plan["targets"], owned_targets, 8, "manifest targets")
    providers, paths = validate_dependencies(plan["dependencies"], agent, files)
    if not files or not targets:
        raise NotReadyError("owner files and explicit targets are required")
    needs_lean = any(path.endswith(".lean") for path in files)
    if needs_lean:
        validate_required_peers(agent, providers, paths)
    return plan


def validate_required_peers(agent: str, providers: set[str], paths: set[str]) -> None:
    if not set(REQUIRED_PEERS[agent]) <= providers:
        raise NotReadyError("required peer dependencies are missing")
    if agent != "LWORD1" and SOURCE not in paths:
        raise NotReadyError("required Words source is missing")
    if agent == "LCHECK1" and "lean/CollatzCandidates/Profiles.lean" not in paths:
        raise NotReadyError("required Profiles source is missing")


def source_bytes(root: Path, path: str) -> bytes:
    root = root.resolve(strict=True)
    candidate = root / path
    for component in (candidate, *candidate.parents):
        if component == root:
            break
        if component.is_symlink():
            raise ValueError("candidate path and parents must not be symlinks")
    candidate.resolve(strict=True).relative_to(root)
    if candidate.stat().st_size > MAX_SOURCE_BYTES:
        raise ValueError("candidate exceeds 256 KiB source limit")
    return candidate.read_bytes()


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def fetch_peer(repository: str, commit: str, path: str) -> tuple[bytes, str]:
    """Only init fetches bounded pinned Contents API bytes; credentials never enter reports."""
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("invalid GitHub repository identity")
    token = os.environ.get("GH_TOKEN")
    if not token:
        raise ValueError("init needs the read-only GH_TOKEN for pinned peer fetches")
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repository}/contents/{path}?ref={full_sha(commit)}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read(MAX_SOURCE_BYTES * 2 + 1)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise NotReadyError(f"pinned peer file unavailable: {path} at {commit}") from None
        raise ValueError(f"pinned peer Contents fetch failed (HTTP {exc.code})") from None
    except urllib.error.URLError:
        raise ValueError("pinned peer Contents fetch failed (network error)") from None
    if len(raw) > MAX_SOURCE_BYTES * 2:
        raise ValueError("peer Contents response exceeds size limit")
    item = json.loads(raw)
    if item.get("type") != "file" or item.get("path") != path or item.get("encoding") != "base64":
        raise ValueError("peer Contents response is not the requested ordinary file")
    data = base64.b64decode(item["content"].replace("\n", ""), validate=True)
    if len(data) > MAX_SOURCE_BYTES or blob_sha(data) != full_sha(item["sha"]):
        raise ValueError("peer Contents size or blob identity mismatch")
    return data, item["sha"]


def source_receipt(path: str, data: bytes, blob: str) -> dict:
    return {"path": path, "blob": full_sha(blob), "sha256": hashlib.sha256(data).hexdigest()}


def strip_lean_comments(text: str) -> str:
    """Retain newlines while stripping nested block comments and line comments."""
    clean, index, depth = [], 0, 0
    while index < len(text):
        pair = text[index : index + 2]
        if pair == "/-":
            depth += 1
            index += 2
        elif pair == "-/" and depth:
            depth -= 1
            index += 2
        elif depth:
            if text[index] == "\n":
                clean.append("\n")
            index += 1
        elif pair == "--":
            newline = text.find("\n", index)
            index = len(text) if newline == -1 else newline
        else:
            clean.append(text[index])
            index += 1
    return "".join(clean)


def lean_imports(data: bytes) -> list[str]:
    imports = []
    for line in strip_lean_comments(data.decode("utf-8")).splitlines():
        words = line.split()
        while words and words[0] in {"public", "private", "meta"}:
            words = words[1:]
        if not words or words[0] != "import":
            continue
        for imported in words[1:]:
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]*", imported):
                raise ValueError("unsupported import syntax in candidate source")
            imports.append(imported)
    return imports


def cache_roots(sources: list[tuple[str, bytes]]) -> list[str]:
    roots = set()
    for path, data in sources:
        if not path.endswith(".lean"):
            continue
        for imported in lean_imports(data):
            if imported in {"Mathlib", "Mathlib.Tactic"}:
                raise ValueError("bare Mathlib/Mathlib.Tactic imports exceed narrow cache policy")
            if imported.startswith("Mathlib."):
                roots.add(imported)
    if len(roots) > 32:
        raise ValueError("too many Mathlib cache roots")
    return sorted(roots)


def validate_import_dependencies(sources: list[tuple[str, bytes]]) -> None:
    available = {module_name(path) for path, _data in sources if path.endswith(".lean")}
    for path, data in sources:
        if not path.endswith(".lean"):
            continue
        for imported in lean_imports(data):
            if imported.startswith("CollatzCandidates.") and imported not in available:
                raise NotReadyError(f"missing explicit candidate dependency: {imported}")


def timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True, text=True).stdout.strip()


def full_sha(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("expected a full lowercase 40-character Git SHA")
    return value


def candidate_bytes(source: Path) -> bytes:
    source = source.resolve(strict=True)
    candidate = source / SOURCE
    for component in (candidate, *candidate.parents):
        if component == source:
            break
        if component.is_symlink():
            raise ValueError("candidate path and parents must not be symlinks")
    candidate.resolve(strict=True).relative_to(source)
    if candidate.stat().st_size > MAX_SOURCE_BYTES:
        raise ValueError("candidate exceeds 256 KiB pilot source limit")
    return candidate.read_bytes()


def pins(infra: Path) -> dict:
    manifest = json.loads((infra / "lean/lake-manifest.json").read_text())
    mathlib = next(package for package in manifest["packages"] if package["name"] == "mathlib")
    return {"lean": (infra / "lean/lean-toolchain").read_text().strip(), "mathlib": full_sha(mathlib["rev"])}


def save(output: Path, report: dict) -> None:
    encoded = (json.dumps(report, indent=2, ensure_ascii=True) + "\n").encode()
    if len(encoded) > MAX_REPORT_BYTES:
        report["diagnostic_truncated"] = True
        for command in report["commands"]:
            for stream in ("stdout", "stderr"):
                command[stream] = command.get(stream, "")[:2000] + "\n[report size truncation; see full log]"
        encoded = (json.dumps(report, indent=2, ensure_ascii=True) + "\n").encode()
    if len(encoded) > MAX_REPORT_BYTES:
        raise ValueError("metadata exceeds report size limit")
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")
    temporary.write_bytes(encoded)
    temporary.replace(output)


def initialize(
    infra: Path,
    source: Path,
    output: Path,
    workflow_commit: str,
    run_id: str,
    run_attempt: str,
    mode: str,
    agent: str | None = None,
) -> dict:
    requested_agent = agent.lower().removeprefix("lean01/").upper() if agent else None
    if mode != "candidate" and requested_agent not in {None, "LWORD1"}:
        raise ValueError("legacy words/smoke modes belong to LWORD1")
    if mode == "candidate" or (mode == "words" and (source / MANIFEST).exists()):
        return initialize_candidate(infra, source, output, workflow_commit, run_id, run_attempt, agent)
    workflow_commit = full_sha(workflow_commit)
    source_commit = full_sha(git(source, "rev-parse", "HEAD"))
    report = {
        "schema_version": 1,
        "agent": "LWORD1",
        "source_branch": "lean01/lword1",
        "source_commit": source_commit,
        "source_blob": None,
        "source_sha256": None,
        "workflow_commit": workflow_commit,
        "infrastructure_commit": full_sha(git(infra, "rev-parse", "HEAD")),
        "evidence_kind": "candidate-compiler-feedback",
        "run_id": run_id,
        "run_attempt": run_attempt,
        "mode": mode,
        "target": "CollatzCandidates.Words" if mode == "words" else "CloudCheckSmoke",
        "started_at": timestamp(),
        "finished_at": None,
        "status": "setup_pending",
        "commands": [],
        "pins": {},
        "diagnostic_truncated": False,
        "full_log": str(output.with_suffix(".log")),
        "limits": {"seconds_per_command": 600, "rss_mib": 4096, "lean_threads": 1},
    }
    save(output, report)
    try:
        report["pins"] = pins(infra)
        report["source_blob"] = full_sha(git(source, "rev-parse", f"HEAD:{SOURCE}"))
        data = candidate_bytes(source)
        committed = subprocess.run(
            ["git", "-C", str(source), "show", f"HEAD:{SOURCE}"], capture_output=True, check=True
        ).stdout
        if data != committed:
            raise ValueError("candidate working file differs from its committed blob")
        report["source_sha256"] = hashlib.sha256(data).hexdigest()
    except (OSError, ValueError, KeyError, StopIteration, subprocess.SubprocessError) as exc:
        report.update(status="setup_failed", error=str(exc)[:2000], finished_at=timestamp())
    save(output, report)
    return report


def parse_json(data: bytes) -> dict:
    def unique(pairs: list[tuple[str, object]]) -> dict:
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result

    return json.loads(data, object_pairs_hook=unique)


def committed_bytes(source: Path, path: str) -> tuple[bytes, str]:
    try:
        data = source_bytes(source, path)
        blob = full_sha(git(source, "rev-parse", f"HEAD:{path}"))
        committed = subprocess.run(
            ["git", "-C", str(source), "show", f"HEAD:{path}"], capture_output=True, check=True
        ).stdout
    except FileNotFoundError:
        raise NotReadyError(f"required owner file missing: {path}") from None
    if data != committed or blob_sha(data) != blob:
        raise ValueError("candidate working file differs from its committed blob")
    return data, blob


def stage_bytes(root: Path, path: str, data: bytes) -> None:
    root.mkdir(parents=True, exist_ok=True)
    root = root.resolve(strict=True)
    destination = root / path
    for component in (destination, *destination.parents):
        if component == root:
            break
        if component.is_symlink():
            raise ValueError("staging destination and parents must not be symlinks")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.resolve().relative_to(root)
    destination.write_bytes(data)


def initialize_candidate(
    infra: Path,
    source: Path,
    output: Path,
    workflow_commit: str,
    run_id: str,
    run_attempt: str,
    agent: str | None,
) -> dict:
    agent = (agent or git(source, "branch", "--show-current")).lower().removeprefix("lean01/").upper()
    if agent not in OWNERS:
        raise ValueError("candidate init requires a known agent or lean01/agent branch")
    report = {
        "schema_version": 2,
        "agent": agent,
        "source_branch": f"lean01/{agent.lower()}",
        "source_commit": full_sha(git(source, "rev-parse", "HEAD")),
        "workflow_commit": full_sha(workflow_commit),
        "infrastructure_commit": full_sha(git(infra, "rev-parse", "HEAD")),
        "evidence_kind": "candidate-compiler-feedback",
        "run_id": run_id,
        "run_attempt": run_attempt,
        "mode": "candidate",
        "targets": [],
        "source_files": [],
        "dependencies": [],
        "manifest_blob": None,
        "manifest_sha256": None,
        "cache_roots": [],
        "started_at": timestamp(),
        "finished_at": None,
        "status": "setup_pending",
        "commands": [],
        "pins": {},
        "diagnostic_truncated": False,
        "full_log": str(output.with_suffix(".log")),
        "limits": {"seconds_per_command": 600, "rss_mib": 4096, "lean_threads": 1},
    }
    save(output, report)
    try:
        report["pins"] = pins(infra)
        manifest, blob = committed_bytes(source, MANIFEST)
        report.update(manifest_blob=blob, manifest_sha256=hashlib.sha256(manifest).hexdigest())
        plan = parse_json(manifest)
        report["plan"] = plan
        validate_plan(plan, agent)
        report["targets"] = plan["targets"]
        sources = []
        for path in plan["files"]:
            data, blob = committed_bytes(source, path)
            report["source_files"].append(source_receipt(path, data, blob))
            sources.append((path, data))
        repository = os.environ.get("GITHUB_REPOSITORY", "")
        for dependency in plan["dependencies"]:
            receipt = {"agent": dependency["agent"], "commit": dependency["commit"], "files": []}
            report["dependencies"].append(receipt)
            for path in dependency["files"]:
                data, blob = fetch_peer(repository, dependency["commit"], path)
                receipt["files"].append(source_receipt(path, data, blob))
                sources.append((path, data))
                stage_bytes(output.with_suffix(".inputs"), path, data)
        report["cache_roots"] = cache_roots(sources)
        validate_import_dependencies(sources)
    except NotReadyError as exc:
        report.update(status="not_ready", error=str(exc)[:2000], finished_at=timestamp())
    except (OSError, ValueError, KeyError, TypeError, StopIteration, subprocess.SubprocessError) as exc:
        report.update(status="setup_failed", error=str(exc)[:2000], finished_at=timestamp())
    save(output, report)
    return report


def classify_failure(report: dict, stage: str, code: int) -> None:
    report.update(failed_stage=stage, failed_exit_code=code)
    infrastructure_errors = {
        75: "command slots busy",
        125: "command supervisor failed",
        137: "RSS resource limit exceeded",
    }
    if code in infrastructure_errors:
        report.update(status="setup_failed", error=infrastructure_errors[code])
    elif code == 124:
        report["status"] = "timeout"
    elif stage == "dependency-build":
        report["status"] = "dependency_failed"
    elif stage in {"compile", "python-tests"}:
        report["status"] = "failed"
    else:
        report["status"] = "setup_failed"


def candidate_build_commands(report: dict) -> list[tuple[str, list[str]]]:
    if report["targets"] == ["python-tests"] and not any(
        item["path"].endswith(".lean") for item in report.get("source_files", [])
    ):
        return []
    stages = [("runtime-version", ["lake", "env", "lean", "--version"])]
    if report["cache_roots"]:
        stages.append(("cache", ["lake", "exe", "cache", "get", *report["cache_roots"]]))
    for provider in ("LWORD1", "LCYCLE1", "LARCH1", "LREUSE1"):
        for dependency in report["dependencies"]:
            if dependency["agent"] == provider:
                modules = [
                    "+" + module_name(item["path"]) for item in dependency["files"] if item["path"].endswith(".lean")
                ]
                if modules:
                    stages.append(("dependency-build", ["lake", "build", *modules]))
    targets = ["+" + target for target in report["targets"] if target != "python-tests"]
    if targets:
        stages.append(("compile", ["lake", "build", *targets]))
    return stages


def candidate_stages(infra: Path, output: Path, report: dict) -> None:
    python_code = 0
    if "python-tests" in report["targets"]:
        report["active_stage"] = "python-tests"
        python_code = execute(
            infra,
            output,
            report,
            [sys.executable, "-c", PYTHON_TEST_PROGRAM],
            workdir=infra / "CandidateTools",
        )
        report["python_tests"] = {"status": "passed" if python_code == 0 else "failed", "exit_code": python_code}
        if python_code in {75, 125, 137, 124}:
            classify_failure(report, "python-tests", python_code)
            return
    stages = candidate_build_commands(report)
    for stage, command in stages:
        report["active_stage"] = stage
        save(output, report)
        code = execute(infra, output, report, command)
        if code:
            classify_failure(report, stage, code)
            return
    if python_code:
        classify_failure(report, "python-tests", python_code)
    else:
        report["status"] = "passed"


def verify_peer_inputs(output: Path, report: dict, plan: dict) -> list[tuple[str, bytes]]:
    sources = []
    if len(report["dependencies"]) != len(plan["dependencies"]):
        raise ValueError("report dependency providers differ from the manifest")
    for dependency, planned in zip(report["dependencies"], plan["dependencies"], strict=True):
        if {key: dependency[key] for key in ("agent", "commit")} != {key: planned[key] for key in ("agent", "commit")}:
            raise ValueError("report dependency pin changed")
        if [item["path"] for item in dependency["files"]] != planned["files"]:
            raise ValueError("report dependency files changed")
        for item in dependency["files"]:
            data = source_bytes(output.with_suffix(".inputs"), item["path"])
            if source_receipt(item["path"], data, blob_sha(data)) != item:
                raise ValueError("pinned peer bytes changed after initialization")
            sources.append((item["path"], data))
    return sources


def copy_candidate_inputs(infra: Path, source: Path, output: Path, report: dict, plan: dict) -> None:
    sources = []
    for item in report["source_files"]:
        data, blob = committed_bytes(source, item["path"])
        if source_receipt(item["path"], data, blob) != item:
            raise ValueError("owner source identity changed after initialization")
        sources.append((item["path"], data))
    if [item["path"] for item in report["source_files"]] != plan["files"]:
        raise ValueError("report owner files differ from the manifest")
    sources.extend(verify_peer_inputs(output, report, plan))
    if cache_roots(sources) != report["cache_roots"]:
        raise ValueError("cache roots changed after initialization")
    for path, data in sources:
        if path.endswith(".lean"):
            stage_bytes(infra, path, data)
        else:
            stage_bytes(infra / "CandidateTools", path, data)


def run_candidate(infra: Path, source: Path, output: Path, report: dict) -> dict:
    if report["status"] != "setup_pending":
        return report
    try:
        if git(infra, "rev-parse", "HEAD") != report["infrastructure_commit"] or pins(infra) != report["pins"]:
            raise ValueError("infrastructure identity or pins changed after initialization")
        if git(source, "rev-parse", "HEAD") != report["source_commit"]:
            raise ValueError("source revision changed after initialization")
        manifest, blob = committed_bytes(source, MANIFEST)
        if blob != report["manifest_blob"] or hashlib.sha256(manifest).hexdigest() != report["manifest_sha256"]:
            raise ValueError("manifest changed after initialization")
        plan = validate_plan(parse_json(manifest), report["agent"])
        if plan != report["plan"] or plan["targets"] != report["targets"]:
            raise ValueError("report plan changed after initialization")
        copy_candidate_inputs(infra, source, output, report, plan)
        candidate_stages(infra, output, report)
        if pins(infra) != report["pins"]:
            raise ValueError("dependency pins changed during compile")
    except NotReadyError as exc:
        report.update(status="not_ready", error=str(exc)[:2000])
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        report.update(status="setup_failed", error=str(exc)[:2000])
    report["finished_at"] = timestamp()
    save(output, report)
    return report


def excerpt(path: Path) -> tuple[str, bool]:
    size = path.stat().st_size
    with path.open("rb") as stream:
        if size <= STREAM_BYTES:
            data = stream.read()
        else:
            head = stream.read(STREAM_BYTES // 2)
            stream.seek(-STREAM_BYTES // 2, os.SEEK_END)
            data = head + b"\n[truncated; complete output in full log]\n" + stream.read()
    return data.decode("utf-8", errors="replace"), size > STREAM_BYTES


def execute(infra: Path, output: Path, report: dict, command: list[str], *, workdir: Path | None = None) -> int:
    wrapper = [
        sys.executable,
        str(infra / "tools/run_lean_command.py"),
        "--root",
        str(infra),
        "--workdir",
        str(workdir or infra / "lean"),
        "--role",
        "researcher",
        "--",
        *command,
    ]
    index = len(report["commands"])
    stdout = output.with_suffix(f".command{index}.stdout.log")
    stderr = output.with_suffix(f".command{index}.stderr.log")
    started = time.monotonic()
    with stdout.open("wb") as out, stderr.open("wb") as err:
        result = subprocess.run(
            wrapper,
            stdout=out,
            stderr=err,
            env={
                **{key: value for key, value in os.environ.items() if "TOKEN" not in key and "SECRET" not in key},
                "LEAN_NUM_THREADS": "1",
                "MATHLIB_NO_CACHE_ON_UPDATE": "1",
            },
            check=False,
        )
    out_text, out_truncated = excerpt(stdout)
    err_text, err_truncated = excerpt(stderr)
    report["commands"].append(
        {
            "argv": wrapper,
            "stage": report.get("active_stage", "unspecified"),
            "exit_code": result.returncode,
            "duration_seconds": time.monotonic() - started,
            "stdout": out_text,
            "stderr": err_text,
        }
    )
    report["diagnostic_truncated"] |= out_truncated or err_truncated
    with Path(report["full_log"]).open("ab") as full:
        full.write((json.dumps({"argv": wrapper, "exit_code": result.returncode}) + "\nSTDOUT\n").encode())
        with stdout.open("rb") as stream:
            shutil.copyfileobj(stream, full)
        full.write(b"\nSTDERR\n")
        with stderr.open("rb") as stream:
            shutil.copyfileobj(stream, full)
        full.write(b"\n")
    save(output, report)
    return result.returncode


def compile_stages(infra: Path, output: Path, report: dict) -> None:
    target_file = "CollatzCandidates/Words.lean" if report["mode"] == "words" else "CloudCheckSmoke.lean"
    stages = (
        ("runtime-version", ["lake", "env", "lean", "--version"]),
        ("cache", ["lake", "exe", "cache", "get", "Mathlib.Data.Nat.Basic"]),
        ("compile", ["lake", "env", "lean", target_file]),
    )
    for stage, command in stages:
        report["active_stage"] = stage
        save(output, report)
        code = execute(infra, output, report, command)
        if code:
            report["failed_stage"] = stage
            report["failed_exit_code"] = code
            infrastructure_errors = {
                75: "command slots busy",
                125: "command supervisor failed",
                137: "RSS resource limit exceeded",
            }
            if code in infrastructure_errors:
                report.update(status="setup_failed", error=infrastructure_errors[code])
            else:
                report["status"] = "timeout" if code == 124 else "failed" if stage == "compile" else "setup_failed"
            break
    else:
        report["status"] = "passed"


def run(infra: Path, source: Path, output: Path) -> dict:
    report = json.loads(output.read_text())
    if report.get("schema_version") == 2:
        return run_candidate(infra, source, output, report)
    if report["status"] != "setup_pending":
        return report
    try:
        if git(infra, "rev-parse", "HEAD") != report["infrastructure_commit"] or pins(infra) != report["pins"]:
            raise ValueError("infrastructure identity or pins changed after initialization")
        if git(source, "rev-parse", "HEAD") != report["source_commit"]:
            raise ValueError("source revision changed after initialization")
        candidate = candidate_bytes(source)
        if hashlib.sha256(candidate).hexdigest() != report["source_sha256"]:
            raise ValueError("candidate bytes changed after initialization")
        if report["mode"] == "words":
            destination = infra / SOURCE
            if destination.is_symlink():
                raise ValueError("candidate destination must not be a symlink")
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(candidate)
        else:
            expression = "rfl" if report["mode"] == "smoke-pass" else "by rfl"
            proposition = "(0 : Nat) = 0" if report["mode"] == "smoke-pass" else "(0 : Nat) = 1"
            (infra / "lean/CloudCheckSmoke.lean").write_text(
                f"import Mathlib.Data.Nat.Basic\nexample : {proposition} := {expression}\n"
            )
        compile_stages(infra, output, report)
        if pins(infra) != report["pins"]:
            raise ValueError("dependency pins changed during compile")
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        report.update(status="setup_failed", error=str(exc)[:2000])
    report["finished_at"] = timestamp()
    save(output, report)
    return report


def finalize(output: Path) -> dict:
    report = json.loads(output.read_text())
    if report["status"] == "setup_pending":
        report.update(
            status="setup_failed", error="Lean setup or compiler step did not complete", finished_at=timestamp()
        )
    save(output, report)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("init", "run", "finalize"))
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--infra", type=Path)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--workflow-commit")
    parser.add_argument("--run-id")
    parser.add_argument("--run-attempt")
    parser.add_argument("--mode", choices=MODES, default="words")
    parser.add_argument("--agent", help="agent ID (case-insensitive) or lean01/agent branch")
    args = parser.parse_args(argv)
    if args.stage in ("init", "run") and (args.infra is None or args.source is None):
        parser.error("init/run require --infra and --source")
    if args.stage == "init":
        if not all((args.workflow_commit, args.run_id, args.run_attempt)):
            parser.error("init requires --workflow-commit, --run-id, --run-attempt")
        initialize(
            args.infra.resolve(),
            args.source.resolve(),
            args.output.resolve(),
            args.workflow_commit,
            args.run_id,
            args.run_attempt,
            args.mode,
            args.agent,
        )
    elif args.stage == "run":
        run(args.infra.resolve(), args.source.resolve(), args.output.resolve())
    else:
        finalize(args.output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
