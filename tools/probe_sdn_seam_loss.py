#!/usr/bin/env python3
"""Probe the exact arbitrary-seam loss decomposition on noncoprime rows.

For a legal bridge on ``(n, u) = d (n0, u0)``, the probe clears every
reduced-clock slice at the maximum seam height ``H``.  It checks the exact
identity

    2**H * Delta = sum_s U**s * V**(d - 1 - s) * A_s,

the equivalent cofactor divisibility tests, the one-sheet repetition and
oscillation gates, and both candidate strict bounds ``2 * Delta > V**d`` and
``96 * Delta > 55 * V**d`` in a declared bounded panel.  On two-sheet rows it
also checks the stronger ``4 * Delta > 3 * V**2`` bound.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import shlex
import signal
import time
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from math import gcd
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.resonant_transfer import mechanical_increments, sheet_parameters  # noqa: E402
from tools.probe_sdn_sheet_core import legal_bridges  # noqa: E402

SCHEMA_VERSION = "sdn-seam-loss-v1"


@dataclass(frozen=True)
class PanelRow:
    """One exact height-capped positive noncoprime row."""

    n: int
    u: int
    height: int

    def __post_init__(self) -> None:
        z = self.n - self.u
        if not 0 < z < self.u:
            raise ValueError("a seam-loss row requires 0 < n-u < u")
        if gcd(self.n, self.u) <= 1:
            raise ValueError("a seam-loss row must be noncoprime")
        if (1 << self.n) <= 3**self.u:
            raise ValueError("a seam-loss row requires positive D")
        if self.height < 0:
            raise ValueError("height must be nonnegative")


@dataclass(frozen=True)
class RowParameters:
    """Reduced-ray arithmetic for one noncoprime row."""

    n: int
    u: int
    z: int
    d: int
    n0: int
    u0: int
    z0: int
    capital_u: int
    capital_v: int
    reduced_determinant: int
    cofactor: int
    determinant: int


DEFAULT_PANEL = (
    PanelRow(10, 6, 3),
    PanelRow(15, 9, 3),
    PanelRow(16, 10, 3),
    PanelRow(18, 10, 3),
    PanelRow(20, 12, 3),
    PanelRow(24, 15, 2),
    PanelRow(26, 16, 2),
)


def row_parameters(n: int, u: int) -> RowParameters:
    """Return the exact reduced-ray parameters, validating probe scope."""
    row = PanelRow(n, u, 0)
    z = row.n - row.u
    d = gcd(row.n, row.u)
    n0 = row.n // d
    u0 = row.u // d
    z0 = z // d
    capital_u = 1 << n0
    capital_v = 3**u0
    reduced_determinant = capital_u - capital_v
    determinant = capital_u**d - capital_v**d
    cofactor, remainder = divmod(determinant, reduced_determinant)
    if remainder or cofactor <= 0:
        raise ArithmeticError("the determinant did not split by the geometric cofactor")
    return RowParameters(
        n=row.n,
        u=row.u,
        z=z,
        d=d,
        n0=n0,
        u0=u0,
        z0=z0,
        capital_u=capital_u,
        capital_v=capital_v,
        reduced_determinant=reduced_determinant,
        cofactor=cofactor,
        determinant=determinant,
    )


def _validate_bridge(bridge: Sequence[int], parameters: RowParameters) -> tuple[int, ...]:
    values = tuple(bridge)
    if len(values) != parameters.u + 1 or values[0] != 0 or values[-1] != 0:
        raise ValueError("a bridge must have length u+1 and zero global endpoints")
    if any(type(height) is not int or height < 0 for height in values):
        raise ValueError("bridge heights must be nonnegative integers")
    increments = mechanical_increments(sheet_parameters(parameters.n, parameters.u))
    if any(values[phase + 1] > values[phase] + increments[phase] for phase in range(parameters.u)):
        raise ValueError("bridge violates the legal one-step inequality")
    return values


def reduced_weights(n0: int, u0: int) -> tuple[int, ...]:
    """Return the primitive-clock mechanical weights ``omega_r``."""
    if not 0 < n0 - u0 < u0 or gcd(n0, u0) != 1:
        raise ValueError("reduced weights require a coprime row with 0 < z0 < u0")
    z0 = n0 - u0
    return tuple((1 << (phase + (phase * z0) // u0)) * 3 ** (u0 - 1 - phase) for phase in range(u0))


def sheet_slices(bridge: Sequence[int], *, n: int, u: int) -> tuple[tuple[int, ...], ...]:
    """Split a legal bridge into its ``d`` reduced-clock temporal slices."""
    parameters = row_parameters(n, u)
    values = _validate_bridge(bridge, parameters)
    return tuple(values[sheet * parameters.u0 : (sheet + 1) * parameters.u0] for sheet in range(parameters.d))


def cleared_sheet_losses(bridge: Sequence[int], *, n: int, u: int) -> tuple[int, tuple[int, ...]]:
    """Return ``H`` and the integral cleared slice losses ``A_s``.

    Legality gives ``H + b_r - L_{s u0+r} >= 0`` even when an interior
    height exceeds every seam height, so every term is evaluated as an exact
    integer rather than through a rational intermediate.
    """
    parameters = row_parameters(n, u)
    values = _validate_bridge(bridge, parameters)
    seam_heights = tuple(values[sheet * parameters.u0] for sheet in range(parameters.d))
    maximum_seam = max(seam_heights)
    losses: list[int] = []
    for sheet in range(parameters.d):
        loss = 0
        for phase in range(parameters.u0):
            height = values[sheet * parameters.u0 + phase]
            base_exponent = phase + (phase * parameters.z0) // parameters.u0
            lower_exponent = maximum_seam + base_exponent - height
            if lower_exponent < 0:
                raise ArithmeticError("legality failed to clear an interior sheet height")
            ternary = 3 ** (parameters.u0 - 1 - phase)
            loss += ((1 << (maximum_seam + base_exponent)) - (1 << lower_exponent)) * ternary
        losses.append(loss)
    return maximum_seam, tuple(losses)


def rooted_loss(bridge: Sequence[int], *, n: int, u: int) -> int:
    """Return the exact full-row rooted mechanical loss ``Delta``."""
    parameters = row_parameters(n, u)
    values = _validate_bridge(bridge, parameters)
    loss = 0
    for phase, height in enumerate(values[:-1]):
        exponent = phase + (phase * parameters.z) // parameters.u
        lower_exponent = exponent - height
        if lower_exponent < 0:
            raise ArithmeticError("bridge height did not divide its full mechanical weight")
        ternary = 3 ** (parameters.u - 1 - phase)
        loss += ((1 << exponent) - (1 << lower_exponent)) * ternary
    return loss


def theta(cleared_losses: Sequence[int], *, capital_u: int, capital_v: int) -> int:
    """Evaluate the exact sheet Horner form ``Theta(A)``."""
    if not cleared_losses:
        raise ValueError("Theta requires at least one sheet")
    if capital_u <= 0 or capital_v <= 0:
        raise ValueError("Theta bases must be positive")
    sheet_count = len(cleared_losses)
    return sum(
        capital_u**sheet * capital_v ** (sheet_count - 1 - sheet) * value for sheet, value in enumerate(cleared_losses)
    )


def audit_bridge(bridge: Sequence[int], *, n: int, u: int) -> dict[str, object]:
    """Return all exact arbitrary-seam identities and theorem predicates."""
    parameters = row_parameters(n, u)
    values = _validate_bridge(bridge, parameters)
    slices = sheet_slices(values, n=n, u=u)
    seam_heights = tuple(values[sheet * parameters.u0] for sheet in range(parameters.d))
    maximum_seam, cleared_losses = cleared_sheet_losses(values, n=n, u=u)
    loss = rooted_loss(values, n=n, u=u)
    theta_value = theta(
        cleared_losses,
        capital_u=parameters.capital_u,
        capital_v=parameters.capital_v,
    )
    repeated = all(block == slices[0] for block in slices[1:])
    constant_cleared_loss = len(set(cleared_losses)) == 1
    cofactor_admissible = loss % parameters.cofactor == 0
    theta_cofactor_admissible = theta_value % parameters.cofactor == 0
    nonrepeated_admissible = cofactor_admissible and not repeated
    oscillation = max(cleared_losses) - min(cleared_losses)
    oscillation_threshold = parameters.capital_u + parameters.capital_v
    bound_lhs = 2 * loss
    bound_rhs = parameters.capital_v**parameters.d
    sharp_bound_lhs = 96 * loss
    sharp_bound_rhs = 55 * bound_rhs
    d2_bound_applicable = nonrepeated_admissible and parameters.d == 2
    d2_bound_lhs = 4 * loss
    d2_bound_rhs = 3 * parameters.capital_v**2
    if maximum_seam == 0:
        height_case = "H=0"
        height_case_bound_lhs = loss
        height_case_bound_rhs = 2 * bound_rhs
    elif maximum_seam == 1:
        height_case = "H=1"
        height_case_bound_lhs = loss
        height_case_bound_rhs = bound_rhs
    elif maximum_seam == 2:
        height_case = "H=2"
        height_case_bound_lhs = 8 * loss
        height_case_bound_rhs = 5 * bound_rhs
    else:
        height_case = "H>=3"
        height_case_bound_lhs = sharp_bound_lhs
        height_case_bound_rhs = sharp_bound_rhs
    identity_ok = (1 << maximum_seam) * loss == theta_value
    cofactor_equivalence_ok = cofactor_admissible == theta_cofactor_admissible
    one_sheet_repetition_ok = constant_cleared_loss == repeated
    oscillation_ok = not nonrepeated_admissible or oscillation >= oscillation_threshold
    candidate_bound_ok = not nonrepeated_admissible or bound_lhs > bound_rhs
    sharp_bound_ok = not nonrepeated_admissible or sharp_bound_lhs > sharp_bound_rhs
    d2_bound_ok = not d2_bound_applicable or d2_bound_lhs > d2_bound_rhs
    height_case_bound_ok = not nonrepeated_admissible or height_case_bound_lhs > height_case_bound_rhs
    checks = {
        "identity_ok": identity_ok,
        "cofactor_equivalence_ok": cofactor_equivalence_ok,
        "one_sheet_repetition_ok": one_sheet_repetition_ok,
        "oscillation_ok": oscillation_ok,
        "candidate_bound_ok": candidate_bound_ok,
        "sharp_bound_ok": sharp_bound_ok,
        "d2_bound_ok": d2_bound_ok,
        "height_case_bound_ok": height_case_bound_ok,
    }
    return {
        "bridge": values,
        "slices": slices,
        "seam_heights": seam_heights,
        "H": maximum_seam,
        "A": cleared_losses,
        "Delta": loss,
        "Theta": theta_value,
        "d": parameters.d,
        "n0": parameters.n0,
        "u0": parameters.u0,
        "z0": parameters.z0,
        "U": parameters.capital_u,
        "V": parameters.capital_v,
        "D_red": parameters.reduced_determinant,
        "S_d": parameters.cofactor,
        "D": parameters.determinant,
        "repeated": repeated,
        "constant_A": constant_cleared_loss,
        "cofactor_admissible": cofactor_admissible,
        "theta_cofactor_admissible": theta_cofactor_admissible,
        "cofactor_quotient": loss // parameters.cofactor if cofactor_admissible else None,
        "nonrepeated_admissible": nonrepeated_admissible,
        "oscillation": oscillation,
        "oscillation_threshold": oscillation_threshold,
        "bound_lhs": bound_lhs,
        "bound_rhs": bound_rhs,
        "bound_margin": bound_lhs - bound_rhs,
        "sharp_bound_lhs": sharp_bound_lhs,
        "sharp_bound_rhs": sharp_bound_rhs,
        "sharp_bound_margin": sharp_bound_lhs - sharp_bound_rhs,
        "d2_bound_applicable": d2_bound_applicable,
        "d2_bound_lhs": d2_bound_lhs,
        "d2_bound_rhs": d2_bound_rhs,
        "d2_bound_margin": d2_bound_lhs - d2_bound_rhs,
        "height_case": height_case,
        "height_case_bound_lhs": height_case_bound_lhs,
        "height_case_bound_rhs": height_case_bound_rhs,
        "height_case_bound_margin": height_case_bound_lhs - height_case_bound_rhs,
        **checks,
        "failed_checks": tuple(name for name, passed in checks.items() if not passed),
        "all_checks_ok": all(checks.values()),
    }


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    _write_text_atomic(path, json.dumps(payload, indent=2, sort_keys=True) + "\n")


def _flush_durable(*handles: object) -> None:
    for handle in handles:
        handle.flush()  # type: ignore[attr-defined]
        os.fsync(handle.fileno())  # type: ignore[attr-defined]


def _artifact_paths(output_prefix: Path) -> dict[str, Path]:
    return {
        "rows": output_prefix.with_name(output_prefix.name + "_rows.csv"),
        "hits": output_prefix.with_name(output_prefix.name + "_hits.jsonl"),
        "worst": output_prefix.with_name(output_prefix.name + "_worst.jsonl"),
        "failures": output_prefix.with_name(output_prefix.name + "_failures.jsonl"),
        "metadata": output_prefix.with_name(output_prefix.name + "_metadata.json"),
        "summary": output_prefix.with_name(output_prefix.name + "_summary.md"),
        "launcher": output_prefix.with_name("run_" + output_prefix.name + ".zsh"),
    }


def _panel_arguments(panel: Sequence[PanelRow]) -> list[str]:
    arguments: list[str] = []
    for row in panel:
        arguments.extend(("--row", f"{row.n},{row.u},{row.height}"))
    return arguments


def launch_metadata(
    *,
    panel: Sequence[PanelRow],
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
) -> dict[str, str]:
    """Return reproducible direct and detached launch metadata."""
    paths = _artifact_paths(output_prefix)
    arguments = [
        "uv",
        "run",
        "python",
        "tools/probe_sdn_seam_loss.py",
        "--output-prefix",
        str(output_prefix),
        "--checkpoint-every",
        str(checkpoint_every),
        "--heartbeat-seconds",
        str(heartbeat_seconds),
        "--session-name",
        session_name,
        "--log-path",
        str(log_path),
        *_panel_arguments(panel),
    ]
    command = shlex.join(arguments)
    project_root = Path(__file__).resolve().parents[1]
    launcher_script = "\n".join(
        (
            "#!/bin/zsh",
            "set -euo pipefail",
            f"cd {shlex.quote(str(project_root))}",
            f"exec {command} >> {shlex.quote(str(log_path))} 2>&1",
            "",
        )
    )
    return {
        "command": command,
        "launcher_path": str(paths["launcher"]),
        "launcher_script": launcher_script,
        "screen_launch_command": shlex.join(("screen", "-dmS", session_name, "/bin/zsh", str(paths["launcher"]))),
        "screen_status_command": shlex.join(("screen", "-ls", session_name)),
        "log_tail_command": shlex.join(("tail", "-n", "40", str(log_path))),
    }


def _summary_text(metadata: dict[str, object]) -> str:
    paths = {name: Path(str(metadata[f"{name}_path"])) for name in ("rows", "hits", "worst", "failures", "metadata")}
    return f"""# SDN Arbitrary-Seam Loss Panel

Date: {date.today().isoformat()}

Status: {metadata["status"]}

- schema: `{metadata["schema_version"]}`
- exact height-capped panel: `{json.dumps(metadata["panel"], separators=(",", ":"))}`
- attempted legal bridges: `{metadata["attempted_bridges"]}`
- audited legal bridges: `{metadata["audited_bridges"]}`
- profiles with a nonzero internal seam: `{metadata["nonzero_seam_profiles"]}`
- cofactor-admissible profiles: `{metadata["cofactor_admissible"]}`
- cofactor-admissible nonrepeated profiles: `{metadata["nonrepeated_admissible"]}`
- exact check failures: `{metadata["failures"]}`
- seam-height histogram: `{json.dumps(metadata.get("H_histogram", {}), sort_keys=True)}`
- admissible nonrepeated seam-height histogram:
  `{json.dumps(metadata.get("candidate_H_histogram", {}), sort_keys=True)}`
- least observed cofactor-admissible nonrepeated ratio `2 Delta / V^d`:
  `{metadata.get("minimum_ratio", "none")}`
- least observed cofactor-admissible nonrepeated two-sheet margin
  `4 Delta - 3 V^2`:
  `{metadata.get("minimum_d2_margin", "none")}`
- row CSV: [`{paths["rows"].name}`]({paths["rows"].name})
- cofactor-admissible nonrepeated hits: [`{paths["hits"].name}`]({paths["hits"].name})
- worst-so-far records: [`{paths["worst"].name}`]({paths["worst"].name})
- failures: [`{paths["failures"].name}`]({paths["failures"].name})
- metadata: [`{paths["metadata"].name}`]({paths["metadata"].name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- executable command: `{metadata["command"]}`
- detached launch: `{metadata["screen_launch_command"]}`
- status check: `{metadata["screen_status_command"]}`
- log tail: `{metadata["log_tail_command"]}`
- random seed: `{metadata["random_seed"]}` (deterministic exhaustive enumeration)

For each legal bridge, this probe computes the global rooted mechanical loss
directly and independently computes the maximum-seam-cleared losses `A_s`.
It checks the exact identity `2^H Delta = Theta(A)`, equivalence of
`S_d | Delta` and `S_d | Theta(A)`, constant-`A`/one-sheet repetition,
the `U+V` oscillation gate, the baseline `2 Delta > V^d` inequality, the
sharpened `96 Delta > 55 V^d` inequality, and its direct seam-height case
bound on every cofactor-admissible nonrepeated profile. On `d=2`, it also
checks the stronger `4 Delta > 3 V^2` inequality.

The result is an exact finite statement only for the displayed rows and
height caps. It neither asserts that a cofactor-admissible profile is a full
cycle candidate nor claims an unbounded theorem.
"""


ROW_FIELDS = (
    "status",
    "n",
    "u",
    "d",
    "n0",
    "u0",
    "z0",
    "height_cap",
    "attempted_bridges",
    "audited_bridges",
    "nonzero_seam_profiles",
    "repeated",
    "constant_A",
    "cofactor_admissible",
    "nonrepeated_admissible",
    "identity_failures",
    "repetition_failures",
    "oscillation_failures",
    "bound_failures",
    "sharp_bound_failures",
    "d2_bound_failures",
    "height_case_bound_failures",
    "minimum_ratio",
    "minimum_margin",
    "minimum_d2_margin",
    "H_histogram",
    "candidate_H_histogram",
)


def _json_record(record: dict[str, object], *, n: int, u: int, ordinal: int) -> str:
    return json.dumps({"n": n, "u": u, "ordinal": ordinal, **record}, separators=(",", ":")) + "\n"


def run_probe(  # noqa: C901
    *,
    panel: Sequence[PanelRow],
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    session_name: str,
    command: str,
    log_path: Path,
    screen_launch_command: str | None = None,
    screen_status_command: str | None = None,
    log_tail_command: str | None = None,
) -> dict[str, object]:
    """Run the exact bounded panel with durable incremental artifacts."""
    if not panel:
        raise ValueError("the probe panel must be nonempty")
    if checkpoint_every < 1 or heartbeat_seconds <= 0:
        raise ValueError("checkpoint and heartbeat intervals must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _artifact_paths(output_prefix)
    for name in ("rows", "hits", "worst", "failures", "metadata", "summary"):
        if paths[name].exists():
            raise FileExistsError(f"refusing to overwrite {paths[name]}")

    launch = launch_metadata(
        panel=panel,
        output_prefix=output_prefix,
        checkpoint_every=checkpoint_every,
        heartbeat_seconds=heartbeat_seconds,
        session_name=session_name,
        log_path=log_path,
    )
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "panel": [{"n": row.n, "u": row.u, "height": row.height} for row in panel],
        "checkpoint_every": checkpoint_every,
        "heartbeat_seconds": heartbeat_seconds,
        "random_seed": None,
        "attempted_bridges": 0,
        "audited_bridges": 0,
        "nonzero_seam_profiles": 0,
        "cofactor_admissible": 0,
        "nonrepeated_admissible": 0,
        "failures": 0,
        "rows_path": str(paths["rows"]),
        "hits_path": str(paths["hits"]),
        "worst_path": str(paths["worst"]),
        "failures_path": str(paths["failures"]),
        "metadata_path": str(paths["metadata"]),
        "summary_path": str(paths["summary"]),
        "log_path": str(log_path),
        "launcher_path": launch["launcher_path"],
        "session_name": session_name,
        "command": command,
        "screen_launch_command": screen_launch_command or launch["screen_launch_command"],
        "screen_status_command": screen_status_command or launch["screen_status_command"],
        "log_tail_command": log_tail_command or launch["log_tail_command"],
        "started_unix": time.time(),
    }
    global_counts: Counter[str] = Counter()
    height_counts: Counter[int] = Counter()
    candidate_height_counts: Counter[int] = Counter()
    minimum_ratio: Fraction | None = None
    minimum_d2_margin: int | None = None
    minimum_record: dict[str, object] | None = None
    stop_requested = False
    stop_signal: str | None = None

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_requested, stop_signal
        stop_requested = True
        stop_signal = signal.Signals(signum).name

    handled_signals = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
    previous_handlers = {number: signal.signal(number, request_stop) for number in handled_signals}
    last_checkpoint = time.monotonic()

    try:
        with (
            paths["rows"].open("x", newline="", encoding="utf-8") as rows_handle,
            paths["hits"].open("x", encoding="utf-8") as hits_handle,
            paths["worst"].open("x", encoding="utf-8") as worst_handle,
            paths["failures"].open("x", encoding="utf-8") as failures_handle,
        ):
            writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
            writer.writeheader()

            def checkpoint(event: str) -> None:
                nonlocal last_checkpoint
                _flush_durable(rows_handle, hits_handle, worst_handle, failures_handle)
                metadata["event"] = event
                metadata["updated_unix"] = time.time()
                metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
                metadata["counts"] = dict(global_counts)
                metadata["H_histogram"] = {str(key): value for key, value in sorted(height_counts.items())}
                metadata["candidate_H_histogram"] = {
                    str(key): value for key, value in sorted(candidate_height_counts.items())
                }
                metadata["minimum_ratio"] = "none" if minimum_ratio is None else str(minimum_ratio)
                metadata["minimum_d2_margin"] = "none" if minimum_d2_margin is None else minimum_d2_margin
                metadata["minimum_record"] = minimum_record
                _write_json_atomic(paths["metadata"], metadata)
                _write_text_atomic(paths["summary"], _summary_text(metadata))
                last_checkpoint = time.monotonic()

            checkpoint("start")
            try:
                for row in panel:
                    parameters = row_parameters(row.n, row.u)
                    row_counts: Counter[str] = Counter()
                    row_height_counts: Counter[int] = Counter()
                    row_candidate_height_counts: Counter[int] = Counter()
                    row_minimum_ratio: Fraction | None = None
                    row_minimum_margin: int | None = None
                    row_minimum_d2_margin: int | None = None
                    row_complete = True
                    metadata["current_row"] = {"n": row.n, "u": row.u, "height": row.height}
                    for ordinal, bridge in enumerate(
                        legal_bridges(row.n, row.u, height=row.height),
                        start=1,
                    ):
                        metadata["current_ordinal"] = ordinal
                        metadata["attempted_bridges"] = int(metadata["attempted_bridges"]) + 1
                        row_counts["attempted_bridges"] += 1
                        try:
                            record = audit_bridge(bridge, n=row.n, u=row.u)
                        except Exception as error:  # preserve arithmetic failures and continue the exact panel
                            failure = {
                                "bridge": bridge,
                                "failure_kind": "audit_exception",
                                "error_type": type(error).__name__,
                                "error": str(error),
                            }
                            failures_handle.write(_json_record(failure, n=row.n, u=row.u, ordinal=ordinal))
                            metadata["failures"] = int(metadata["failures"]) + 1
                            row_counts["identity_failures"] += 1
                            global_counts["audit_exceptions"] += 1
                        else:
                            metadata["audited_bridges"] = int(metadata["audited_bridges"]) + 1
                            row_counts["audited_bridges"] += 1
                            height = int(record["H"])
                            height_counts[height] += 1
                            row_height_counts[height] += 1
                            nonzero_seam = any(int(value) > 0 for value in record["seam_heights"])
                            metadata["nonzero_seam_profiles"] = int(metadata["nonzero_seam_profiles"]) + int(
                                nonzero_seam
                            )
                            row_counts["nonzero_seam_profiles"] += int(nonzero_seam)
                            for count_name, record_name in (
                                ("repeated", "repeated"),
                                ("constant_A", "constant_A"),
                                ("cofactor_admissible", "cofactor_admissible"),
                                ("nonrepeated_admissible", "nonrepeated_admissible"),
                            ):
                                row_counts[count_name] += int(record[record_name])
                            metadata["cofactor_admissible"] = int(metadata["cofactor_admissible"]) + int(
                                record["cofactor_admissible"]
                            )
                            metadata["nonrepeated_admissible"] = int(metadata["nonrepeated_admissible"]) + int(
                                record["nonrepeated_admissible"]
                            )
                            foundational_failure = not (record["identity_ok"] and record["cofactor_equivalence_ok"])
                            row_counts["identity_failures"] += int(foundational_failure)
                            row_counts["repetition_failures"] += int(not record["one_sheet_repetition_ok"])
                            row_counts["oscillation_failures"] += int(not record["oscillation_ok"])
                            row_counts["bound_failures"] += int(not record["candidate_bound_ok"])
                            row_counts["sharp_bound_failures"] += int(not record["sharp_bound_ok"])
                            row_counts["d2_bound_failures"] += int(not record["d2_bound_ok"])
                            row_counts["height_case_bound_failures"] += int(not record["height_case_bound_ok"])
                            if record["failed_checks"]:
                                failures_handle.write(_json_record(record, n=row.n, u=row.u, ordinal=ordinal))
                                metadata["failures"] = int(metadata["failures"]) + 1
                                global_counts.update(str(name) for name in record["failed_checks"])
                            if record["nonrepeated_admissible"]:
                                hits_handle.write(_json_record(record, n=row.n, u=row.u, ordinal=ordinal))
                                candidate_height_counts[height] += 1
                                row_candidate_height_counts[height] += 1
                                ratio = Fraction(int(record["bound_lhs"]), int(record["bound_rhs"]))
                                margin = int(record["bound_margin"])
                                if row_minimum_ratio is None or ratio < row_minimum_ratio:
                                    row_minimum_ratio = ratio
                                if row_minimum_margin is None or margin < row_minimum_margin:
                                    row_minimum_margin = margin
                                if record["d2_bound_applicable"]:
                                    d2_margin = int(record["d2_bound_margin"])
                                    if row_minimum_d2_margin is None or d2_margin < row_minimum_d2_margin:
                                        row_minimum_d2_margin = d2_margin
                                    if minimum_d2_margin is None or d2_margin < minimum_d2_margin:
                                        minimum_d2_margin = d2_margin
                                if minimum_ratio is None or ratio < minimum_ratio:
                                    minimum_ratio = ratio
                                    minimum_record = {
                                        "n": row.n,
                                        "u": row.u,
                                        "ordinal": ordinal,
                                        **record,
                                        "ratio": str(ratio),
                                    }
                                    worst_handle.write(json.dumps(minimum_record, separators=(",", ":")) + "\n")

                        due_count = int(metadata["attempted_bridges"]) % checkpoint_every == 0
                        due_time = time.monotonic() - last_checkpoint >= heartbeat_seconds
                        if due_count or due_time or stop_requested:
                            checkpoint("signal_stop" if stop_requested else "checkpoint")
                            print(
                                f"[progress] row=({row.n},{row.u}) ordinal={ordinal} "
                                f"attempted={metadata['attempted_bridges']} "
                                f"candidates={metadata['nonrepeated_admissible']} "
                                f"failures={metadata['failures']}",
                                flush=True,
                            )
                        if stop_requested:
                            row_complete = False
                            break

                    writer.writerow(
                        {
                            "status": "complete" if row_complete else f"stopped:{stop_signal}",
                            "n": row.n,
                            "u": row.u,
                            "d": parameters.d,
                            "n0": parameters.n0,
                            "u0": parameters.u0,
                            "z0": parameters.z0,
                            "height_cap": row.height,
                            "attempted_bridges": row_counts["attempted_bridges"],
                            "audited_bridges": row_counts["audited_bridges"],
                            "nonzero_seam_profiles": row_counts["nonzero_seam_profiles"],
                            "repeated": row_counts["repeated"],
                            "constant_A": row_counts["constant_A"],
                            "cofactor_admissible": row_counts["cofactor_admissible"],
                            "nonrepeated_admissible": row_counts["nonrepeated_admissible"],
                            "identity_failures": row_counts["identity_failures"],
                            "repetition_failures": row_counts["repetition_failures"],
                            "oscillation_failures": row_counts["oscillation_failures"],
                            "bound_failures": row_counts["bound_failures"],
                            "sharp_bound_failures": row_counts["sharp_bound_failures"],
                            "d2_bound_failures": row_counts["d2_bound_failures"],
                            "height_case_bound_failures": row_counts["height_case_bound_failures"],
                            "minimum_ratio": "" if row_minimum_ratio is None else str(row_minimum_ratio),
                            "minimum_margin": "" if row_minimum_margin is None else row_minimum_margin,
                            "minimum_d2_margin": ("" if row_minimum_d2_margin is None else row_minimum_d2_margin),
                            "H_histogram": json.dumps(row_height_counts, sort_keys=True),
                            "candidate_H_histogram": json.dumps(row_candidate_height_counts, sort_keys=True),
                        }
                    )
                    global_counts.update({f"row_{row.n}_{row.u}_{key}": value for key, value in row_counts.items()})
                    checkpoint("row_complete" if row_complete else "row_partial")
                    row_failure_count = sum(
                        row_counts[name]
                        for name in (
                            "identity_failures",
                            "repetition_failures",
                            "oscillation_failures",
                            "bound_failures",
                            "sharp_bound_failures",
                            "d2_bound_failures",
                            "height_case_bound_failures",
                        )
                    )
                    print(
                        f"[row] row=({row.n},{row.u}) attempted={row_counts['attempted_bridges']} "
                        f"candidates={row_counts['nonrepeated_admissible']} failures="
                        f"{row_failure_count}",
                        flush=True,
                    )
                    if stop_requested:
                        break

                if stop_requested:
                    metadata["status"] = f"stopped with usable partial output ({stop_signal})"
                    metadata["stop_signal"] = stop_signal
                    checkpoint("stopped")
                else:
                    metadata["status"] = "complete exact bounded panel"
                    metadata.pop("current_row", None)
                    metadata.pop("current_ordinal", None)
                    checkpoint("complete")
            except BaseException as error:
                metadata["status"] = "failed with usable partial output"
                metadata["last_error_type"] = type(error).__name__
                metadata["last_error"] = str(error)
                checkpoint("failed")
                raise
    finally:
        for number, handler in previous_handlers.items():
            signal.signal(number, handler)

    print(
        f"[complete] status={metadata['status']} attempted={metadata['attempted_bridges']} "
        f"candidates={metadata['nonrepeated_admissible']} failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def _parse_row(value: str) -> PanelRow:
    try:
        n_text, u_text, height_text = value.split(",")
        return PanelRow(int(n_text), int(u_text), int(height_text))
    except (TypeError, ValueError) as error:
        raise argparse.ArgumentTypeError("rows must have the form N,U,HEIGHT") from error


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument(
        "--row",
        action="append",
        type=_parse_row,
        help="repeatable N,U,HEIGHT row; defaults to built-in panel",
    )
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="sdn-seam-loss")
    parser.add_argument(
        "--prepare-launcher",
        action="store_true",
        help="write a fresh detached-screen launcher and exit without running the panel",
    )
    return parser.parse_args(argv)


def main() -> None:
    """Prepare a detached launcher or run the requested exact panel."""
    args = parse_args()
    panel = tuple(args.row or DEFAULT_PANEL)
    launch = launch_metadata(
        panel=panel,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
    )
    if args.prepare_launcher:
        launcher_path = Path(launch["launcher_path"])
        launcher_path.parent.mkdir(parents=True, exist_ok=True)
        with launcher_path.open("x", encoding="utf-8") as handle:
            handle.write(launch["launcher_script"])
            handle.flush()
            os.fsync(handle.fileno())
        launcher_path.chmod(0o755)
        print(json.dumps({key: value for key, value in launch.items() if key != "launcher_script"}, indent=2))
        return
    run_probe(
        panel=panel,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        command=launch["command"],
        log_path=args.log_path,
        screen_launch_command=launch["screen_launch_command"],
        screen_status_command=launch["screen_status_command"],
        log_tail_command=launch["log_tail_command"],
    )


if __name__ == "__main__":
    main()
