"""Durable, bounded MCC row probes shared by notebooks and the CLI.

Preparation writes a reviewable preregistration and launch script. Execution
is explicit; importing this module and preparing a run never launch a job.
"""

from __future__ import annotations

import csv
import hashlib
import importlib
import json
import shlex
import subprocess
import sys
import time
from collections.abc import Callable
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path
from threading import Event, Lock, Thread
from typing import Any

from collatz.mcc import Claim, Ideal, Removal, Row, contained, iter_ideals, standard_claims


@dataclass(frozen=True)
class ProbeConfig:
    n: int = 8
    u: int = 5
    max_ideals: int = 1024
    max_comparisons: int = 2_000_000
    seconds: float = 60.0
    corner_limit: int = 2
    claims_module: str | None = None

    def validate(self) -> Row:
        row = Row(self.n, self.u)
        if type(self.max_ideals) is not int or type(self.max_comparisons) is not int:
            raise ValueError("Resource ceilings must be integers")
        if row.u > 200 or row.ideal_count > self.max_ideals:
            raise ValueError(f"Row has {row.ideal_count:,} ideals; max_ideals={self.max_ideals:,}, u <= 200")
        if row.ideal_count**2 > self.max_comparisons:
            raise ValueError(f"Complete comparison count {row.ideal_count**2:,} exceeds max_comparisons")
        if not 0 < self.seconds <= 86400:
            raise ValueError("seconds must lie in (0, 86400]")
        standard_claims(self.corner_limit)
        return row


def _hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _load_claims(config: ProbeConfig) -> tuple[tuple[Claim, ...], dict[str, str]]:
    claims = standard_claims(config.corner_limit)
    hashes = {
        str(Path(__file__).resolve()): _hash(Path(__file__)),
        str(Path(__file__).with_name("mcc.py").resolve()): _hash(Path(__file__).with_name("mcc.py")),
    }
    if config.claims_module:
        module = importlib.import_module(config.claims_module)
        extra = tuple(module.CLAIMS)
        if not all(isinstance(claim, Claim) for claim in extra):
            raise ValueError("Custom module CLAIMS must contain collatz.mcc.Claim objects")
        claims += extra
        hashes[str(Path(module.__file__).resolve())] = _hash(Path(module.__file__))
    if len({claim.name for claim in claims}) != len(claims):
        raise ValueError("Claim names must be unique, including the standard claims")
    return claims, hashes


def prepare_probe(repo: Path, config: ProbeConfig, *, name: str | None = None) -> Path:
    """Create a single-row preregistration and detached launch package; do not execute."""
    row = config.validate()
    claims, hashes = _load_claims(config)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    run_name = name or f"mcc-{row.n}-{row.u}-{stamp}"
    if not run_name or len(run_name) > 70 or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in run_name):
        raise ValueError("Run name must use lowercase ASCII letters, digits, and hyphens")
    repo = repo.resolve()
    output = repo / "working_data/descent-completion/mcc" / run_name
    prereg = repo / "docs/research/integer-admissibility/descent-completion/preregistrations" / f"{run_name}.md"
    if output.exists() or prereg.exists():
        raise FileExistsError("Use a fresh run name; existing evidence is never overwritten")
    output.mkdir(parents=True)
    prereg.parent.mkdir(parents=True, exist_ok=True)
    config_path = output / "config.json"
    command = [sys.executable, "-u", "-m", "tools.probe_mcc_row", "--config", str(config_path)]
    session = run_name
    package = {
        "config": asdict(config),
        "repo": str(repo),
        "output": str(output),
        "preregistration": str(prereg),
        "session": session,
        "command": shlex.join(command),
        "code_sha256": hashes,
        "claims": [claim.name for claim in claims],
    }
    package["config_sha256"] = hashlib.sha256(json.dumps(asdict(config), sort_keys=True).encode()).hexdigest()
    prereg.write_text(
        f"# MCC row laboratory preregistration\n\nPrepared, not launched. Row (n,u,z)=({row.n},{row.u},{row.z}); "
        f"full D={row.D}. All {row.ideal_count} legal ideals, including the empty ideal.\n\n"
        "## Question and exact predicates\n\n"
        "Test each named premise against all nonempty proper retained ideals J contained in I. "
        "A successful move has S(I\\J)>0 divisible by full D. Residues are rho modulo D. "
        "Retained-bottom means J is contained in Min(I) (OAC-R21); removed-bottom is a separate control. "
        "Corner count is the number of minimal elements of the removed upper filter.\n\n"
        "MCC's premise is exposed AND rho=0 modulo D; its allowed class is all legal removals. "
        "All other built-in premises are exposure alone. Their allowed classes are respectively all "
        "removals, one cell, one minimal generator, retained-bottom or removed-bottom cells only, "
        "or at most the configured "
        "number of minimal generators. All successful witnesses must additionally be neutral.\n\n"
        f"Claims: {', '.join(package['claims'])}. Custom predicates, when present, are pinned by module hash.\n\n"
        "## Branch dispositions\n\n"
        "| Discriminator | Preserved payload | Disposition |\n|---|---|---|\n"
        "| Exposed zero without a neutral descendant | Full parent and every tested child/removal | "
        "D1 adverse: exact finite MCC counterexample candidate; independently audit before any promotion |\n"
        "| Exposed nonzero phase without a neutral descendant | Parent, phase, complete removal spectrum | "
        "D3: counterexample to exposure-only completion; no MCC falsification |\n"
        "| Restricted rule fails but unrestricted neutrality succeeds | Failed rule and omitted neutral child | "
        "D-REFINE: scoped mechanism failure; omitted move is the next object to inspect |\n"
        "| Every applicable parent has a witness | Witness per parent, exact domain | "
        "Terminal finite-domain check only, no uniform theorem |\n"
        "| No applicable parents | Exact premise counts | Terminal vacuous check, not evidence for MCC |\n"
        "| Time/resource/interruption limit | Streamed rows and checkpoint counters | "
        "Terminal partial scope; no uncompleted parent is declared a counterexample |\n\n"
        "## Controls, ceilings, and provenance\n\n"
        "Empty and singleton ideals are controls. Check rho(mechanical)-rho(I)=4S(I), "
        "the core-polynomial zero test, positivity, child containment, and exact root differences. "
        "Integers and rational roots are exact; no randomness or sampling.\n\n"
        f"Configuration: `{json.dumps(asdict(config), sort_keys=True)}`.\n\n"
        f"Output: `{output}`. Configuration and code hashes: `{config_path}`.\n\n"
        "CSV rows flush as accepted. Checkpoint and progress log update at most two seconds apart "
        "between elementary comparisons. Early termination leaves interpretable rows.\n\n"
        f"Session: `{session}`. Command: `{package['command']}`.\n\n"
        f"Launch: `screen -dmS {session} /bin/zsh {shlex.quote(str(output / 'launch.zsh'))}`.\n\n"
        f"Status: `cat {shlex.quote(str(output / 'checkpoint.json'))}`; "
        f"log: `{output / 'run.log'}`.\n\n"
        "Source scope: DC-directions-01 D0–D3; OAC-R2/R4/R6 and TRA-S120–S123. "
        "No cycle-size floor is imposed on this geometry laboratory.\n"
    )
    package["preregistration_sha256"] = _hash(prereg)
    _write_json(config_path, package)
    (output / "launch.zsh").write_text(
        f"#!/bin/zsh\nset -eu\ncd {shlex.quote(str(repo))}\n"
        f"exec {shlex.join(command)} >> {shlex.quote(str(output / 'run.log'))} 2>&1\n"
    )
    (output / "manifest.md").write_text(
        f"# MCC row probe\n\nStatus: prepared, not launched.\n\n"
        f"Domain: all {row.ideal_count} ideals on ({row.n},{row.u}); D={row.D}.\n\n"
        f"[Configuration](config.json), [preregistration]({prereg}), [launch script](launch.zsh).\n\n"
        f"Session: `{session}`. Command: `{package['command']}`. Log: `run.log`.\n"
    )
    return config_path


def launch_probe(config_path: Path) -> str:
    """Explicitly launch a prepared probe using screen; no attached job fallback."""
    package = json.loads(config_path.read_text())
    output = Path(package["output"])
    if (output / "checkpoint.json").exists():
        raise FileExistsError("This run already started; prepare a new run")
    subprocess.run(["screen", "-dmS", package["session"], "/bin/zsh", str(output / "launch.zsh")], check=True)
    return package["session"]


class ProbeWriter:
    """Append-only CSV streams plus a small atomic progress checkpoint."""

    def __init__(self, output: Path, config: ProbeConfig, package: dict[str, Any]) -> None:
        self.output, self.config, self.package = output, config, package
        self.started = time.monotonic()
        self.last_tick = self.started
        self.state: dict[str, Any] = {
            "status": "running",
            "phase": "enumeration",
            "ideals": 0,
            "parents_complete": 0,
            "comparisons": 0,
            "removals": 0,
            "full_zero_parents": 0,
            "mcc_violations": 0,
            "elapsed_seconds": 0,
            "config": asdict(config),
        }
        self.state["claim_counts"] = {
            name: {"applicable": 0, "witnessed": 0, "counterexamples": 0} for name in package["claims"]
        }
        self.handles: dict[str, Any] = {}
        self.writers: dict[str, Any] = {}
        self._stop = Event()
        self._checkpoint_lock = Lock()
        self._heartbeat = Thread(target=self._heartbeat_loop, daemon=True)
        self._heartbeat.start()

    def _heartbeat_loop(self) -> None:
        while not self._stop.wait(1.0):
            self._report()

    def _report(self) -> None:
        with self._checkpoint_lock:
            elapsed = time.monotonic() - self.started
            self.state["elapsed_seconds"] = round(elapsed, 3)
            _write_json(self.output / "checkpoint.json", self.state)
            print(
                f"[progress] {self.state['phase']} ideals={self.state['ideals']} "
                f"parents={self.state['parents_complete']} comparisons={self.state['comparisons']} "
                f"removals={self.state['removals']} elapsed={elapsed:.1f}s",
                flush=True,
            )

    def append(self, stream: str, record: dict[str, object]) -> None:
        if stream not in self.writers:
            handle = (self.output / f"{stream}.csv").open("x", newline="")
            self.handles[stream] = handle
            self.writers[stream] = csv.DictWriter(handle, fieldnames=list(record))
            self.writers[stream].writeheader()
        self.writers[stream].writerow(record)
        self.handles[stream].flush()

    def tick(self, *, force: bool = False) -> None:
        elapsed = time.monotonic() - self.started
        if elapsed > self.config.seconds:
            raise TimeoutError("Configured wall-time ceiling reached")
        if force:
            self._report()

    def finish(self, status: str, error: str = "") -> dict[str, Any]:
        self._stop.set()
        self._heartbeat.join()
        for handle in self.handles.values():
            handle.close()
        self.state.update(status=status, error=error, elapsed_seconds=round(time.monotonic() - self.started, 3))
        _write_json(self.output / "checkpoint.json", self.state)
        links = ", ".join(f"[{name}.csv]({name}.csv)" for name in self.handles)
        (self.output / "manifest.md").write_text(
            f"# MCC row probe\n\nStatus: {status}. {error}\n\n"
            f"Exact domain/configuration: `{json.dumps(asdict(self.config), sort_keys=True)}`.\n\n"
            f"Artifacts: {links}; [checkpoint](checkpoint.json), [configuration and hashes](config.json), "
            "[log](run.log), [launch script](launch.zsh).\n\n"
            f"Preregistration: [{Path(self.package['preregistration']).name}]({self.package['preregistration']}).\n\n"
            f"Session: `{self.package['session']}`. Command: `{self.package['command']}`.\n\n"
            f"Status check: `cat {self.output / 'checkpoint.json'}`.\n\n"
            f"Counters: `{json.dumps(self.state, sort_keys=True)}`.\n\n"
            "Only claims.csv rows marked counterexample follow a completed all-child comparison. "
            "No applicable MCC parents means a vacuous test. Nonzero phases are geometric controls. "
            "On completion of a research round, record one compact factual entry in the DC work ledger; "
            "these raw probe outcomes are not promoted results.\n"
        )
        print(f"[status] {status}: {error}", flush=True)
        return self.state


def _ideal_record(index: int, ideal: Ideal) -> dict[str, object]:
    return {
        "id": index,
        "word": ideal.word,
        "L": json.dumps(ideal.L),
        "H": json.dumps(ideal.H),
        "gaps": json.dumps(sorted(ideal.gaps)),
        "rho": ideal.rho,
        "D": ideal.row.D,
        "phase": ideal.phase,
        "root": str(ideal.root),
        "mass": ideal.mass,
        "E": ideal.exposure,
        "exposed": ideal.exposed,
        "full_zero": ideal.phase == 0,
        "core_residue": ideal.core_residue,
    }


def _audit_parent(
    index: int, parent: Ideal, ideals: list[Ideal], claims: tuple[Claim, ...], writer: ProbeWriter
) -> None:
    applicable = [claim for claim in claims if claim.premise(parent)]
    witnesses: dict[str, int] = {}
    neutral_count = 0
    same_phase_children = 0
    for child_index, child in enumerate(ideals):
        writer.state["comparisons"] += 1
        writer.tick()
        if child == parent or not contained(child, parent):
            continue
        same_phase_children += child.phase == parent.phase
        if not child.cells:
            continue
        move = Removal(parent, child)
        if child.rho - parent.rho != 4 * move.mass:
            raise ArithmeticError("Root difference identity failed")
        writer.append(
            "removals",
            {
                "parent_id": index,
                "child_id": child_index,
                "gaps": json.dumps(sorted(move.gaps)),
                "mass": move.mass,
                "mass_mod_D": move.mass % parent.row.D,
                "neutral": move.neutral,
                "carry": str(Fraction(move.mass, parent.row.D)),
                "corners": move.corners,
                "removed_bottom_only": move.bottom_only,
                "retained_bottom_only": move.retained_bottom_only,
                "first_crossing": move.first_crossing,
            },
        )
        writer.state["removals"] += 1
        neutral_count += move.neutral
        if move.neutral:
            for claim in applicable:
                if claim.name not in witnesses and claim.allowed(move):
                    witnesses[claim.name] = child_index
    for claim in applicable:
        witnessed = claim.name in witnesses
        writer.append(
            "claims",
            {
                "parent_id": index,
                "claim": claim.name,
                "phase": parent.phase,
                "full_zero": parent.phase == 0,
                "status": "witnessed" if witnessed else "counterexample",
                "witness_child_id": witnesses.get(claim.name, ""),
                "unrestricted_neutral_children": neutral_count,
            },
        )
        writer.state["mcc_violations"] += claim.name == "MCC" and not witnessed
        counts = writer.state["claim_counts"][claim.name]
        counts["applicable"] += 1
        counts["witnessed" if witnessed else "counterexamples"] += 1
    writer.append(
        "parents",
        {
            "parent_id": index,
            "phase": parent.phase,
            "E": parent.exposure,
            "exposed": parent.exposed,
            "neutral_children": neutral_count,
            "phase_minimal": same_phase_children == 0,
            "all_children_checked": len(ideals),
        },
    )
    writer.state["parents_complete"] += 1


def run_probe(config_path: Path, *, after_parent: Callable[[int], None] | None = None) -> dict[str, Any]:
    """Execute one prepared run. The callback is for controlled integration tests."""
    package = json.loads(config_path.read_text())
    config = ProbeConfig(**package["config"])
    row = config.validate()
    claims, hashes = _load_claims(config)
    config_hash = hashlib.sha256(json.dumps(asdict(config), sort_keys=True).encode()).hexdigest()
    if (
        hashes != package["code_sha256"]
        or config_hash != package["config_sha256"]
        or _hash(Path(package["preregistration"])) != package["preregistration_sha256"]
    ):
        raise ValueError("Code or preregistration changed after preparation; prepare a fresh run")
    output = Path(package["output"])
    if (output / "checkpoint.json").exists():
        raise FileExistsError("Never overwrite a started run; prepare a fresh run")
    # Atomic exclusion also protects against two launches racing before checkpoint creation.
    with (output / "started.json").open("x") as handle:
        json.dump({"started_utc": datetime.now(timezone.utc).isoformat()}, handle)
    writer = ProbeWriter(output, config, package)
    try:
        writer.tick(force=True)
        ideals = []
        for index, ideal in enumerate(iter_ideals(row)):
            if ideal.rho != sum(2 ** (t + row.U[t]) * 3 ** (row.u - 1 - t) for t in range(row.u)) - 4 * ideal.mass:
                raise ArithmeticError("Cell-mass identity failed")
            if (ideal.core_residue == 0) != (ideal.phase == 0):
                raise ArithmeticError("Core zero equivalence failed")
            writer.append("ideals", _ideal_record(index, ideal))
            ideals.append(ideal)
            writer.state["ideals"] += 1
            writer.state["full_zero_parents"] += ideal.phase == 0
            writer.tick()
        if len(ideals) != row.ideal_count:
            raise ArithmeticError("Enumeration count differs from rational Catalan count")
        writer.state["phase"] = "all-child comparisons"
        writer.tick(force=True)
        for index, parent in enumerate(ideals):
            _audit_parent(index, parent, ideals, claims, writer)
            if after_parent:
                after_parent(index)
            writer.tick()
        return writer.finish("complete")
    except BaseException as error:
        writer.finish("partial", f"{type(error).__name__}: {error}")
        raise
