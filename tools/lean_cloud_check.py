"""Produce file-based compiler feedback for the bounded LWORD1 cloud trial."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

SOURCE = "lean/CollatzCandidates/Words.lean"
MAX_REPORT_BYTES = 128 * 1024
STREAM_BYTES = 20 * 1024
MAX_SOURCE_BYTES = 256 * 1024
MODES = ("words", "smoke-pass", "smoke-fail")


def timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True, text=True).stdout.strip()


def full_sha(value: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", value):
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
    infra: Path, source: Path, output: Path, workflow_commit: str, run_id: str, run_attempt: str, mode: str
) -> dict:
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


def execute(infra: Path, output: Path, report: dict, command: list[str]) -> int:
    wrapper = [
        sys.executable,
        str(infra / "tools/run_lean_command.py"),
        "--root",
        str(infra),
        "--workdir",
        str(infra / "lean"),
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
            env=dict(os.environ, LEAN_NUM_THREADS="1", MATHLIB_NO_CACHE_ON_UPDATE="1"),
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
        )
    elif args.stage == "run":
        run(args.infra.resolve(), args.source.resolve(), args.output.resolve())
    else:
        finalize(args.output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
