"""Candidate LEAN01 acceptance-evidence planner/checker; it never launches Lean.

LCR1 must review and reproduce this tool before integration.  A successful
evidence check is not semantic review, adoption, source freshness, a clean-build
receipt, or effective dependency verification.  Those dispositions stay separate.
Generated probes target Lean v4.34.1 and the schema-v1 repository crosswalk.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path
from typing import Any

MARKER = "LCHECK1-AUDIT-V1 "
ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
TOOLCHAIN = "leanprover/lean4:v4.34.1"
MATHLIB_REVISION = "d13f23b723b8a846827a245b89c10fc7d3f11612"
REVISION = re.compile(r"[0-9a-f]{40}\Z")
LIMITS = {"researcher": (600, 4096), "integrator": (1800, 6144)}
PENDING_GATES = [
    "effective toolchain/dependency/cache identity: LCR1 environment receipt",
    "clean project rebuild provenance: LCR1 preserved-output rebuild receipt",
    "independent semantic review of this exact declaration/dependency revision",
    "historical Lean/review revision compatibility and source freshness",
    "independent acceptance-tool review and explicit LCR1 adoption",
]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def finite_number(value: Any) -> bool:
    return type(value) in (int, float) and math.isfinite(value)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_new_json(path: Path, value: Any) -> None:
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def name(value: Any) -> str:
    """Schema-compatible simple dotted names; quoted/numeric names need review."""
    require(isinstance(value, str) and bool(value), "expected a nonempty Lean name")
    require(
        all(part.rstrip("'").isidentifier() for part in value.split(".")),
        f"unsupported simple dotted Lean name: {value!r}",
    )
    return value


def belongs(module: str, root: str) -> bool:
    return module == root or module.startswith(root + ".")


def lean_name(value: str) -> str:
    result = "Lean.Name.anonymous"
    for part in name(value).split("."):
        result = f"(Lean.Name.str {result} {json.dumps(part, ensure_ascii=False)})"
    return result


def safe_file(root: Path, relative: str) -> Path:
    path = Path(relative)
    require(not path.is_absolute() and ".." not in path.parts and "\\" not in relative,
            f"unsafe repository path: {relative}")
    resolved = (root / path).resolve(strict=True)
    require(resolved.is_relative_to(root.resolve()) and resolved.is_file(),
            f"path escapes repository or is not a file: {relative}")
    return resolved


def git(root: Path, *arguments: str) -> bytes:
    result = subprocess.run(["git", "-C", str(root), *arguments], capture_output=True, timeout=15)
    require(result.returncode == 0, f"git {' '.join(arguments)} failed: {result.stderr.decode(errors='replace')}")
    return result.stdout


def select_entries(crosswalk: Any, proposed: list[str]) -> list[dict[str, Any]]:
    require(isinstance(crosswalk, dict) and type(crosswalk.get("schema_version")) is int
            and crosswalk["schema_version"] == 1, "expected crosswalk schema_version 1")
    results = crosswalk.get("results")
    require(isinstance(results, list), "crosswalk results must be a list")
    by_name: dict[str, dict[str, Any]] = {}
    for entry in results:
        require(isinstance(entry, dict), "crosswalk result must be an object")
        declaration = name(entry.get("declaration"))
        require(declaration not in by_name, f"duplicate crosswalk declaration: {declaration}")
        require(entry.get("adoption_status") in ("candidate", "accepted"), "invalid adoption status")
        by_name[declaration] = entry
    require(len(set(proposed)) == len(proposed), "duplicate proposed declaration")
    require(set(proposed) <= by_name.keys(), "proposed declaration missing from crosswalk")
    selected = [entry for declaration, entry in by_name.items()
                if entry["adoption_status"] == "accepted" or declaration in proposed]
    require(bool(selected), "zero research coverage: no adopted or explicitly proposed declarations")
    for entry in selected:
        require(belongs(name(entry.get("module")), "Collatz"),
                "stage promoted Collatz bytes before an accepted-root check; candidates retain their status")
        require(entry.get("proof_status") == "proved", "selected declaration must have a completed proof candidate")
        require(isinstance(entry.get("lean_revision"), str)
                and REVISION.fullmatch(entry["lean_revision"]) is not None,
                "selected declaration needs a full recorded Lean revision")
    return sorted(selected, key=lambda entry: entry["declaration"])


def source_snapshot(root: Path, entries: list[dict[str, Any]]) -> dict[str, str]:
    """Require clean, tracked project inputs; leave unrelated dirty work alone."""
    paths = {"lean/Collatz.lean", "lean/crosswalk.json", "lean/lean-toolchain",
             "lean/lake-manifest.json", "lean/lakefile.toml", "tools/check_lean_scaffold.py"}
    directory = root / "lean/Collatz"
    if directory.exists():
        paths.update(str(path.relative_to(root)) for path in directory.rglob("*.lean"))
    for entry in entries:
        paths.add(f"lean/{entry['module'].replace('.', '/')}.lean")
        source = entry.get("source")
        require(isinstance(source, dict), "selected entry has no source record")
        paths.add(source["path"])
        for field in ("semantic_review", "proof_check"):
            if entry.get(field) is not None:
                paths.add(entry[field]["receipt"])
    snapshot = {}
    for relative in sorted(paths):
        path = safe_file(root, relative)
        data = path.read_bytes()
        require(data == git(root, "show", f"HEAD:{relative}"), f"uncommitted acceptance input: {relative}")
        snapshot[relative] = hashlib.sha256(data).hexdigest()
    return snapshot


def render_probe(entries: list[dict[str, Any]], request_id: str) -> str:
    expected = ",\n    ".join(f"({lean_name(e['declaration'])}, {lean_name(e['module'])})" for e in entries)
    template = r'''-- Generated LCHECK1 candidate.  Deliberately no `module` header.
-- Do not add per-result imports: that would hide omissions from the accepted root.
import Lean
import Collatz

open Lean Elab Command
namespace CollatzCandidates.Validation

run_cmd do
  let env ← getEnv
  let imports := env.allImportedModuleNames
  unless imports.contains `Collatz do
    throwError "accepted Collatz root absent"
  for mod in imports do
    if (`CollatzCandidates).isPrefixOf mod then
      throwError "candidate module in accepted import closure: {mod}"
  let expected : Array (Name × Name) := #[
    __EXPECTED__]
  let origin (decl : Name) : CommandElabM Name := do
    unless (env.find? decl).isSome do
      throwError "missing declaration: {decl}"
    let some idx := env.getModuleIdxFor? decl
      | throwError "declaration has no imported origin: {decl}"
    let some mod := imports[idx]?
      | throwError "invalid origin index: {decl}"
    return mod
  for (decl, wanted) in expected do
    let actual ← origin decl
    unless actual == wanted do
      throwError "wrong module for {decl}: got {actual}, expected {wanted}"
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  let mut modules : Array Json := #[]
  let mut declarations : Array Json := #[]
  for idx in [:imports.size] do
    let mod := imports[idx]!
    if (`Collatz).isPrefixOf mod then
      let some data := env.header.moduleData[idx]?
        | throwError "missing module data: {mod}"
      let olean ← liftIO <| findOLean mod
      modules := modules.push <| Json.mkObj [
        ("name", toJson mod.toString),
        ("is_module", toJson data.isModule),
        ("olean", toJson olean.toString),
        ("declaration_count", toJson data.constNames.size)]
      for decl in data.constNames do
        let actual ← origin decl
        unless actual == mod do
          throwError "ambiguous project declaration origin: {decl} in {mod}, first origin {actual}"
        let axioms ← collectAxioms decl
        for axiomName in axioms do
          unless allowed.contains axiomName do
            throwError "unapproved transitive axiom for {decl}: {axiomName}"
        declarations := declarations.push <| Json.mkObj [
          ("name", toJson decl.toString), ("module", toJson mod.toString),
          ("axioms", toJson (axioms.map Name.toString))]
  let report := Json.mkObj [
    ("schema_version", toJson (1 : Nat)), ("request_id", toJson "__REQUEST_ID__"),
    ("imported_modules", toJson (imports.map Name.toString)),
    ("project_modules", Json.arr modules), ("declarations", Json.arr declarations)]
  liftIO <| IO.println ("LCHECK1-AUDIT-V1 " ++ report.compress)

end CollatzCandidates.Validation
'''
    require(re.fullmatch(r"[0-9a-f]{32}", request_id) is not None, "invalid request id")
    return template.replace("__EXPECTED__", expected).replace("__REQUEST_ID__", request_id)


def validate_declared_pins(root: Path) -> None:
    """Recheck the actual committed pin files at every evidence boundary."""
    require((root / "lean/lean-toolchain").read_text(encoding="utf-8").strip() == TOOLCHAIN,
            "toolchain pin changed; review tool delta")
    manifest = load_json(root / "lean/lake-manifest.json")
    require(isinstance(manifest, dict) and isinstance(manifest.get("packages"), list),
            "malformed dependency manifest")
    packages = manifest["packages"]
    require(all(isinstance(item, dict) for item in packages), "malformed dependency package")
    mathlib = [item for item in packages if item.get("name") == "mathlib"]
    require(len(mathlib) == 1 and mathlib[0].get("rev") == MATHLIB_REVISION,
            "Mathlib pin changed; review tool delta")


def command_plan(root: Path, coordinator: Path, probe: Path, lake: Path,
                 python: Path, role: str) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    """The fixed build/audit/replay commands; request data cannot supply their tails."""
    inner = {
        "build": [str(lake), "build", "Collatz"],
        "audit": [str(lake), "env", "lean", str(probe)],
        "replay": [str(lake), "env", "leanchecker", "-v", "Collatz"],
    }
    prefix = [str(python), str(coordinator / "tools/run_lean_command.py"),
              "--root", str(coordinator), "--workdir", str(root / "lean"),
              "--role", role, "--"]
    return inner, {stage: prefix + command for stage, command in inner.items()}


def request_path(value: Any, field: str) -> Path:
    require(isinstance(value, str) and bool(value) and "\0" not in value,
            f"{field}: expected an absolute path string")
    path = Path(value)
    require(path.is_absolute(), f"{field}: explicit absolute path required")
    return path


def validate_request_plan(request: Any) -> Path:
    """Validate canonical structure, not just agreement with a mutable request.

    Absolute executable locations are LCR1-selected inputs. This validates their
    consistent use and fixed command shapes, not executable provenance or log
    authenticity; the effective-environment and evidence gates remain external.
    """
    require(isinstance(request, dict), "request must be a JSON object")
    require(type(request.get("schema_version")) is int and request["schema_version"] == 1,
            "expected request schema_version 1")
    request_id = request.get("request_id")
    require(isinstance(request_id, str) and re.fullmatch(r"[0-9a-f]{32}", request_id) is not None,
            "invalid request id")
    role = request.get("role")
    require(isinstance(role, str) and role in LIMITS, "invalid request role")
    require(finite_number(request.get("created_unix")) and request["created_unix"] >= 0,
            "invalid request creation time")
    require(request.get("declared_toolchain") == TOOLCHAIN, "request toolchain pin changed")
    require(request.get("declared_mathlib_revision") == MATHLIB_REVISION,
            "request Mathlib pin changed")
    root = request_path(request.get("repository"), "repository")
    coordinator = request_path(request.get("coordinator_root"), "coordinator_root")
    probe = request_path(request.get("probe"), "probe")
    inner, bounded = request.get("inner_commands"), request.get("bounded_commands")
    require(isinstance(inner, dict) and isinstance(bounded, dict), "missing command plan")
    build, bounded_build = inner.get("build"), bounded.get("build")
    require(isinstance(build, list) and bool(build), "invalid build command")
    require(isinstance(bounded_build, list) and bool(bounded_build), "invalid bounded build command")
    lake = request_path(build[0], "Lake executable")
    python = request_path(bounded_build[0], "Python executable")
    expected_inner, expected_bounded = command_plan(root, coordinator, probe, lake, python, role)
    require(inner == expected_inner, "inner commands differ from the canonical acceptance plan")
    require(bounded == expected_bounded, "bounded commands differ from the canonical runner plan")
    validate_declared_pins(root)
    return root


def prepare(args: argparse.Namespace) -> None:
    root, out, coordinator = args.repo.resolve(strict=True), args.out.resolve(), args.coordinator_root.resolve(strict=True)
    require(not out.exists(), "use a new evidence directory; existing evidence is preserved")
    require(args.lake.is_absolute() and args.python.is_absolute(), "explicit absolute Lake/Python paths required")
    structural = subprocess.run([str(args.python), str(root / "tools/check_lean_scaffold.py"), "--root", str(root)],
                                capture_output=True, text=True, timeout=30)
    require(structural.returncode == 0, f"scaffold metadata check failed: {structural.stdout}{structural.stderr}")
    entries = select_entries(load_json(root / "lean/crosswalk.json"), args.proposed)
    snapshot = source_snapshot(root, entries)
    validate_declared_pins(root)
    runner = coordinator / "tools/run_lean_command.py"
    require(runner.is_file(), "canonical bounded runner unavailable")
    request_id = uuid.uuid4().hex
    probe = out / "CollatzCandidates/Validation/AcceptedAudit.lean"
    probe.parent.mkdir(parents=True)
    probe.write_text(render_probe(entries, request_id), encoding="utf-8")
    inner, bounded = command_plan(root, coordinator, probe, args.lake, args.python, args.role)
    request = {
        "schema_version": 1, "request_id": request_id, "created_unix": time.time(),
        "repository": str(root), "run_revision": git(root, "rev-parse", "HEAD").decode().strip(),
        "coordinator_root": str(coordinator), "role": args.role, "runner_sha256": digest(runner),
        "tool_sha256": digest(Path(__file__).resolve()),
        "probe": str(probe), "probe_sha256": digest(probe), "inputs": snapshot, "entries": entries,
        "proposed": args.proposed, "inner_commands": inner,
        "bounded_commands": bounded,
        "declared_toolchain": TOOLCHAIN, "declared_mathlib_revision": MATHLIB_REVISION,
        "pending_external_gates": PENDING_GATES,
    }
    write_new_json(out / "request.json", request)
    print(f"Prepared {len(entries)} declarations; no Lean command executed: {out / 'request.json'}")


def stable_inputs(request: dict[str, Any]) -> Path:
    root = validate_request_plan(request)
    require(digest(Path(__file__).resolve()) == request["tool_sha256"], "acceptance tool changed")
    require(git(root, "rev-parse", "HEAD").decode().strip() == request["run_revision"], "worktree revision changed")
    entries = select_entries(load_json(root / "lean/crosswalk.json"), request["proposed"])
    require(entries == request["entries"], "selected declarations differ from the current crosswalk")
    require(source_snapshot(root, entries) == request["inputs"], "acceptance inputs changed")
    require(digest(Path(request["probe"])) == request["probe_sha256"], "generated probe changed")
    require(Path(request["probe"]).read_text(encoding="utf-8") == render_probe(entries, request["request_id"]),
            "probe differs from the acceptance tool's generated audit")
    runner = Path(request["coordinator_root"]) / "tools/run_lean_command.py"
    require(digest(runner) == request["runner_sha256"], "bounded runner changed")
    return root


def parse_report(log: str, request: dict[str, Any]) -> dict[str, Any]:
    lines = [line[len(MARKER):] for line in log.splitlines() if line.startswith(MARKER)]
    require(len(lines) == 1, "expected exactly one complete audit report marker")
    report = json.loads(lines[0])
    require(isinstance(report, dict), "audit report must be a JSON object")
    require(type(report.get("schema_version")) is int and report["schema_version"] == 1
            and report.get("request_id") == request["request_id"],
            "wrong audit schema/request; old evidence is not reusable")
    imports = report.get("imported_modules")
    require(isinstance(imports, list) and all(isinstance(mod, str) for mod in imports), "invalid imported-module list")
    require(len(set(imports)) == len(imports) and "Collatz" in imports, "invalid accepted root closure")
    require(not any(belongs(mod, "CollatzCandidates") for mod in imports), "candidate dependency in accepted closure")
    modules = report.get("project_modules")
    require(isinstance(modules, list) and all(isinstance(mod, dict) for mod in modules), "invalid project modules")
    module_names = [mod.get("name") for mod in modules]
    require(len(set(module_names)) == len(modules)
            and set(module_names) == {mod for mod in imports if belongs(mod, "Collatz")}, "project closure mismatch")
    declarations = report.get("declarations")
    require(isinstance(declarations, list), "invalid declaration audit")
    by_name: dict[str, dict[str, Any]] = {}
    for row in declarations:
        require(isinstance(row, dict) and isinstance(row.get("name"), str) and row["name"], "invalid audited name")
        require(row["name"] not in by_name, "duplicate/ambiguous audited declaration")
        require(row.get("module") in module_names, "declaration lies outside project closure")
        axioms = row.get("axioms")
        require(isinstance(axioms, list) and all(isinstance(ax, str) for ax in axioms), "invalid axiom list")
        require(set(axioms) <= ALLOWED_AXIOMS, f"unapproved transitive axiom for {row['name']}: {axioms}")
        by_name[row["name"]] = row
    for mod in modules:
        require(type(mod.get("is_module")) is bool and type(mod.get("declaration_count")) is int,
                "missing module-system/coverage metadata")
        require(mod["declaration_count"] == sum(row["module"] == mod["name"] for row in declarations),
                "module declaration coverage mismatch")
    for entry in request["entries"]:
        require(entry["declaration"] in by_name, f"missing adopted/proposed declaration: {entry['declaration']}")
        require(by_name[entry["declaration"]]["module"] == entry["module"], "wrong declaring module")
    return report


def receipt(request: dict[str, Any], path: Path, stage: str) -> dict[str, Any]:
    record = load_json(path)
    require(isinstance(record, dict), f"{stage}: receipt must be a JSON object")
    seconds, mib = LIMITS[request["role"]]
    require(record.get("command") == request["inner_commands"][stage], f"{stage}: wrong command")
    require(record.get("root") == request["coordinator_root"] and record.get("workdir") == str(Path(request["repository"]) / "lean"),
            f"{stage}: wrong execution root/worktree")
    require(record.get("role") == request["role"] and record.get("timeout_seconds") == seconds
            and record.get("rss_limit_mib") == mib, f"{stage}: different resource allowance")
    require(type(record.get("exit_code")) is int and record["exit_code"] == 0
            and record.get("reason") == "completed" and type(record.get("slot")) is int and record["slot"] in (0, 1),
            f"{stage}: command did not complete successfully in a monitored slot")
    require(finite_number(record.get("started_unix")) and record["started_unix"] >= request["created_unix"],
            f"{stage}: stale runner receipt")
    require(finite_number(record.get("elapsed_seconds")) and record["elapsed_seconds"] >= 0,
            f"{stage}: invalid duration")
    return record


def build_directory(root: Path) -> Path:
    root = root.resolve(strict=True)
    expected = root / "lean/.lake/build/lib/lean"
    build = expected.resolve(strict=True)
    require(build == expected and build.is_relative_to(root) and build.is_dir(),
            "project build directory must be local to the worktree without symlink aliases")
    return build


def proof_part(path: Path, build: Path) -> Path:
    actual = path.resolve(strict=True)
    require(actual == path and actual.is_relative_to(build) and actual.is_file(),
            f"proof artifact must be an unaliased file within the project build directory: {path}")
    return actual


def compiled_project_snapshot(root: Path) -> dict[str, str]:
    """Record every compiled Collatz proof part before loading any for the audit."""
    build = build_directory(root)
    project = build / "Collatz"
    require(not project.is_symlink(), "project artifact directory is a symlink")
    paths = list(build.glob("Collatz.olean*"))
    if project.exists():
        require(project.is_dir(), "Collatz artifact prefix is not a directory")
        require(not any(path.is_symlink() for path in project.rglob("*")),
                "project artifact tree contains a symlink")
        paths.extend(project.rglob("*.olean*"))
    require(build / "Collatz.olean" in paths, "accepted root olean is missing")
    files = {}
    for path in sorted(paths):
        # Lake writes output hashes alongside ordinary and module-system oleans.
        # They are build metadata, not serialized logical declarations.
        if path.name.endswith((".olean.hash", ".olean.server.hash", ".olean.private.hash")):
            continue
        require(path.name.endswith((".olean", ".olean.server", ".olean.private")),
                f"unexpected project proof-artifact part: {path}")
        actual = proof_part(path, build)
        files[str(actual)] = digest(actual)
    return files


def artifact_snapshot(report: dict[str, Any], root: Path) -> dict[str, str]:
    files = {}
    build = build_directory(root)
    for mod in report["project_modules"]:
        expected = build / (mod["name"].replace(".", "/") + ".olean")
        reported = Path(mod["olean"])
        actual = (reported if reported.is_absolute() else root / "lean" / reported).resolve(strict=True)
        require(actual == proof_part(expected, build),
                "project olean resolved outside this worktree's build directory")
        if not mod["is_module"]:
            require(not any(Path(str(actual) + suffix).exists() for suffix in (".server", ".private")),
                    "non-module olean has stale module-system proof parts")
        for suffix in (["", ".server", ".private"] if mod["is_module"] else [""]):
            path = proof_part(Path(str(actual) + suffix), build)
            files[str(path)] = digest(path)
    return files


def validate_replay(log: str, report: dict[str, Any]) -> list[str]:
    replayed = set(re.findall(r"^replaying ([^\r\n]+)$", log, re.MULTILINE))
    expected = {mod["name"] for mod in report["project_modules"]}
    require(expected == replayed, f"replay module coverage differs from accepted closure: "
            f"missing={sorted(expected - replayed)}, extra={sorted(replayed - expected)}")
    require(all(belongs(mod, "Collatz") for mod in replayed), "unexpected replay scope/format")
    require(not any(" " in mod or "\t" in mod for mod in replayed), "unexpected replay option/format")
    return sorted(replayed)


def capture(args: argparse.Namespace) -> None:
    request = load_json(args.request)
    root = stable_inputs(request)
    build = receipt(request, args.build_receipt, "build")
    artifacts = compiled_project_snapshot(root)
    captured = time.time()
    require(build["started_unix"] + build["elapsed_seconds"] <= captured,
            "artifact capture predates completed build")
    record = {"request_id": request["request_id"], "captured_unix": time.time(),
              "request_sha256": digest(args.request), "tool_sha256": request["tool_sha256"],
              "build_receipt_sha256": digest(args.build_receipt), "artifacts": artifacts}
    write_new_json(args.snapshot, record)
    print(f"Captured {len(record['artifacts'])} proof artifacts BEFORE audit; audit, replay, and external gates remain pending.")


def check(args: argparse.Namespace) -> None:
    request = load_json(args.request)
    root = stable_inputs(request)
    snapshot = load_json(args.snapshot)
    require(isinstance(snapshot, dict), "artifact snapshot must be a JSON object")
    require(snapshot.get("request_id") == request["request_id"] and snapshot.get("request_sha256") == digest(args.request),
            "artifact snapshot belongs to a different request")
    require(snapshot.get("tool_sha256") == request["tool_sha256"], "snapshot used a different acceptance tool")
    require(snapshot.get("build_receipt_sha256") == digest(args.build_receipt), "captured build receipt changed")
    require(finite_number(snapshot.get("captured_unix")), "invalid artifact capture time")
    build = receipt(request, args.build_receipt, "build")
    audit = receipt(request, args.audit_receipt, "audit")
    replay = receipt(request, args.replay_receipt, "replay")
    require(build["started_unix"] + build["elapsed_seconds"] <= snapshot["captured_unix"],
            "artifact capture predates completed build")
    require(audit["started_unix"] >= snapshot["captured_unix"], "audit predates artifact capture")
    require(replay["started_unix"] >= audit["started_unix"] + audit["elapsed_seconds"],
            "replay predates completed audit")
    report = parse_report(args.audit_log.read_text(encoding="utf-8"), request)
    require(compiled_project_snapshot(root) == snapshot["artifacts"],
            "project proof-artifact inventory changed after pre-audit capture")
    require(artifact_snapshot(report, root) == snapshot["artifacts"],
            "audited proof-artifact coverage differs from pre-audit inventory")
    replayed = validate_replay(args.replay_log.read_text(encoding="utf-8"), report)
    evidence = {field: {"path": str(getattr(args, field).resolve()), "sha256": digest(getattr(args, field))}
                for field in ("request", "snapshot", "build_receipt", "audit_receipt", "audit_log",
                              "replay_receipt", "replay_log")}
    result = {"status": "mechanical evidence matches plan; acceptance pending", "run_revision": request["run_revision"],
              "request_id": request["request_id"], "selected_declarations": len(request["entries"]),
              "audited_project_declarations": len(report["declarations"]), "replayed_modules": sorted(replayed),
              "axiom_allowlist": sorted(ALLOWED_AXIOMS), "entries": request["entries"],
              "tool_sha256": request["tool_sha256"], "evidence_sha256": evidence,
              "pending_external_gates": PENDING_GATES}
    write_new_json(args.result, result)
    print(json.dumps({key: value for key, value in result.items() if key != "entries"}, indent=2))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    prep = sub.add_parser("prepare", help="write a probe and exact bounded command plan; execute nothing")
    prep.add_argument("--repo", required=True, type=Path)
    prep.add_argument("--coordinator-root", required=True, type=Path)
    prep.add_argument("--out", required=True, type=Path)
    prep.add_argument("--lake", required=True, type=Path)
    prep.add_argument("--python", required=True, type=Path)
    prep.add_argument("--role", choices=tuple(LIMITS), default="integrator")
    prep.add_argument("--proposed", action="append", default=[], help="explicit candidate declaration staged under Collatz")
    for action in ("capture", "check"):
        command = sub.add_parser(action)
        for field in ("request", "build-receipt", "snapshot"):
            command.add_argument("--" + field, required=True, type=Path)
        if action == "check":
            for field in ("audit-receipt", "audit-log", "replay-receipt", "replay-log", "result"):
                command.add_argument("--" + field, required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        {"prepare": prepare, "capture": capture, "check": check}[args.action](args)
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"LCHECK1 evidence check failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
