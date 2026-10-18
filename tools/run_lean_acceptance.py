"""Run the LEAN01 accepted-root mechanical check with an external snapshot anchor."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import check_acceptance as acceptance


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def forbidden_imports(config: dict, imports: list[str]) -> list[str]:
    """Classify every configured local library outside the accepted root."""
    libraries = config.get("lean_lib", [])
    if not isinstance(libraries, list) or not all(isinstance(item, dict) for item in libraries):
        raise ValueError("invalid Lake local-library configuration")
    names = [item.get("name") for item in libraries]
    if "Collatz" not in names or not all(isinstance(name, str) for name in names):
        raise ValueError("accepted Collatz library missing from Lake configuration")
    return [module for module in imports
            if any(acceptance.belongs(module, name) for name in names if name != "Collatz")]


def run(log: Path, command: list[str]) -> Path:
    if log.exists():
        raise ValueError(f"preserve existing command log: {log}")
    with log.open("w", encoding="utf-8") as output:
        result = subprocess.run(command, stdout=output, stderr=subprocess.STDOUT, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"command failed ({result.returncode}): {command}; see {log}")
    matches = re.findall(r"; receipt (.+)$", log.read_text(encoding="utf-8"), re.MULTILINE)
    if len(matches) != 1:
        raise ValueError(f"missing unique bounded-runner receipt in {log}")
    return Path(matches[0])


def prepare(args: argparse.Namespace) -> None:
    repo = args.repo.resolve(strict=True)
    out = args.out.resolve()
    if out.exists():
        raise ValueError(f"preserve existing evidence: {out}")
    out.parent.mkdir(parents=True, exist_ok=True)
    root = repo / "lean"
    crosswalk = json.loads((root / "crosswalk.json").read_text(encoding="utf-8"))
    proposed = [entry["declaration"] for entry in crosswalk["results"]
                if entry["adoption_status"] == "candidate"
                and acceptance.belongs(entry["module"], "Collatz")]
    command = [str(args.python), str(repo / "tools/check_acceptance.py"),
               "prepare", "--repo", str(repo), "--coordinator-root", str(repo),
               "--out", str(out), "--lake", str(args.lake),
               "--python", str(args.python)]
    for declaration in proposed:
        command += ["--proposed", declaration]
    result = subprocess.run(command, check=False)
    if result.returncode:
        raise RuntimeError("acceptance preparation failed")
    request = acceptance.load_json(out / "request.json")
    build_receipt = run(out / "build.log", request["bounded_commands"]["build"])
    (out / "build-receipt.json").write_bytes(build_receipt.read_bytes())
    snapshot = out / "snapshot.json"
    result = subprocess.run([str(args.python), str(repo / "tools/check_acceptance.py"),
                             "capture", "--request", str(out / "request.json"),
                             "--build-receipt", str(out / "build-receipt.json"),
                             "--snapshot", str(snapshot)], check=False)
    if result.returncode:
        raise RuntimeError("pre-audit capture failed")
    digest = sha256(snapshot)
    print(f"PRE_AUDIT_SHA256={digest}", flush=True)
    if args.github_output:
        with args.github_output.open("a", encoding="utf-8") as output:
            output.write(f"snapshot_sha256={digest}\n")


def audit(args: argparse.Namespace) -> None:
    repo = args.repo.resolve(strict=True)
    out = args.out.resolve(strict=True)
    snapshot = out / "snapshot.json"
    if sha256(snapshot) != args.expected_snapshot_sha256:
        raise ValueError("pre-audit snapshot differs from independently held digest")
    request = acceptance.load_json(out / "request.json")
    audit_receipt = run(out / "audit.log", request["bounded_commands"]["audit"])
    (out / "audit-receipt.json").write_bytes(audit_receipt.read_bytes())
    report = acceptance.parse_report((out / "audit.log").read_text(encoding="utf-8"), request)
    with (repo / "lean/lakefile.toml").open("rb") as source:
        config = tomllib.load(source)
    violations = forbidden_imports(config, report["imported_modules"])
    if violations:
        raise ValueError(f"unapproved local library in accepted closure: {violations}")
    replay_receipt = run(out / "replay.log", request["bounded_commands"]["replay"])
    (out / "replay-receipt.json").write_bytes(replay_receipt.read_bytes())
    if sha256(snapshot) != args.expected_snapshot_sha256:
        raise ValueError("pre-audit snapshot changed during audit/replay")
    command = [str(args.python), str(repo / "tools/check_acceptance.py"), "check",
               "--request", str(out / "request.json"),
               "--build-receipt", str(out / "build-receipt.json"),
               "--snapshot", str(snapshot),
               "--audit-receipt", str(out / "audit-receipt.json"),
               "--audit-log", str(out / "audit.log"),
               "--replay-receipt", str(out / "replay-receipt.json"),
               "--replay-log", str(out / "replay.log"),
               "--result", str(out / "result.json")]
    result = subprocess.run(command, check=False)
    if result.returncode:
        raise RuntimeError("mechanical acceptance check failed")
    print(f"Accepted-root mechanical check passed: {out / 'result.json'}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="stage", required=True)
    for name in ("prepare", "audit"):
        stage = sub.add_parser(name)
        stage.add_argument("--repo", type=Path, required=True)
        stage.add_argument("--out", type=Path, required=True)
        stage.add_argument("--python", type=Path, default=Path(sys.executable).resolve())
        if name == "prepare":
            stage.add_argument("--lake", type=Path, required=True)
            stage.add_argument("--github-output", type=Path)
        else:
            stage.add_argument("--expected-snapshot-sha256", required=True)
    args = parser.parse_args()
    try:
        (prepare if args.stage == "prepare" else audit)(args)
    except (ValueError, RuntimeError, OSError, KeyError) as exc:
        print(f"Lean acceptance failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
