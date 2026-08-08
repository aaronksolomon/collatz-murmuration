#!/usr/bin/env python3
"""Test exact legal realizability of prescribed APS unit-seam mismatches.

For each cyclic rotation and sign of the fixed word ``(1,-2,1,0,1)``, solve
the following exact necessary gates in adversarial order:

1. two centered transfer cells;
2. a legal binary-parity decoder;
3. a legal dyadic-bridge snap decoder;
4. both decoders sharing one residual;
5. the full inverse-top coupling.

Every SMT check runs in a worker thread while the main thread emits heartbeat
lines and rewrites a durable checkpoint.  Gate outcomes and accepted models
are appended and flushed immediately, so interrupted runs remain auditable.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import threading
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import z3

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_aps_snap_lift_collisions import child_data, inverse_top_pair
from tools.probe_aps_top_mask_parity_atlas import count_legal_binary_masks, iter_legal_binary_masks, parity_quantizer
from tools.probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments, row_denominator

GATES = ("centered_cells", "parity_decoder", "dyadic_decoder", "bi_decoder", "inverse_top")

OUTCOME_FIELDS = [
    "u",
    "z",
    "n",
    "denominator",
    "template_index",
    "rotation",
    "sign",
    "delta",
    "gate",
    "status",
    "elapsed_seconds",
    "reason_unknown",
    "q",
    "top_mask",
    "top_set",
    "bridge",
    "height",
    "parity_masks_tested",
    "first_failed_gate",
]


@dataclass(frozen=True)
class SeamTemplate:
    """One signed cyclic placement of the five-phase primitive seam."""

    rotation: int
    sign: int
    delta: tuple[int, ...]


@dataclass
class GateProblem:
    """A solver and typed variable families for one necessary gate."""

    solver: z3.Solver
    q: tuple[z3.IntNumRef, ...]
    e: tuple[z3.IntNumRef, ...] = ()
    s: tuple[z3.IntNumRef, ...] = ()
    depth: tuple[z3.IntNumRef, ...] = ()
    height: z3.IntNumRef | None = None
    m: tuple[z3.IntNumRef, ...] = ()


@dataclass(frozen=True)
class GateEvaluation:
    """One exact or explicitly inconclusive necessary-gate outcome."""

    status: str
    elapsed: float
    reason: str
    model_data: dict[str, object]
    parity_masks_tested: int = 0


def primitive_seam_templates(u: int) -> tuple[SeamTemplate, ...]:
    """Return every unique rotation and sign of the fixed primitive seam."""
    if u < 6:
        raise ValueError("primitive seam rows require u >= 6")
    base = [0] * u
    for phase, value in enumerate((1, -2, 1, 0, 1), start=1):
        base[phase] = value
    templates: list[SeamTemplate] = []
    seen: set[tuple[int, ...]] = set()
    for rotation in range(u):
        rotated = tuple(base[(phase - rotation) % u] for phase in range(u))
        for sign in (1, -1):
            delta = tuple(sign * value for value in rotated)
            if delta in seen:
                continue
            seen.add(delta)
            templates.append(SeamTemplate(rotation=rotation, sign=sign, delta=delta))
    return tuple(templates)


def _character_coefficients(increments: Sequence[int], root: int) -> tuple[int, ...]:
    """Return coefficients of the rooted APS transfer character."""
    size = len(increments)
    coefficients = [0] * size
    binary_prefix = 1
    for offset in range(size):
        phase = (root + offset) % size
        coefficients[phase] = binary_prefix * 3 ** (size - 1 - offset)
        binary_prefix *= 1 << (increments[phase] + 1)
    return tuple(coefficients)


def _linear_character(values: Sequence[z3.ArithRef], coefficients: Sequence[int]) -> z3.ArithRef:
    return z3.Sum(*(coefficient * value for coefficient, value in zip(coefficients, values, strict=True)))


def _add_centered_cell(
    solver: z3.Solver,
    values: Sequence[z3.ArithRef],
    increments: Sequence[int],
    denominator: int,
) -> None:
    for root in range(len(increments)):
        character = _linear_character(values, _character_coefficients(increments, root))
        solver.add(2 * character < denominator, 2 * character > -denominator)


def _add_residual_alphabet(
    solver: z3.Solver,
    values: Sequence[z3.ArithRef],
    increments: Sequence[int],
) -> None:
    for phase, increment in enumerate(increments):
        bound = 2 if increment == 0 else 3
        solver.add(values[phase] >= -bound, values[phase] <= bound)


def _add_parity_decoder(
    solver: z3.Solver,
    *,
    q: Sequence[z3.ArithRef],
    delta: Sequence[int],
    increments: Sequence[int],
) -> tuple[tuple[z3.IntNumRef, ...], tuple[z3.IntNumRef, ...]]:
    size = len(increments)
    e = tuple(z3.Int(f"e_{phase}") for phase in range(size))
    s = tuple(z3.Int(f"s_{phase}") for phase in range(size))
    for phase in range(size):
        next_phase = (phase + 1) % size
        solver.add(e[phase] >= 0, e[phase] <= 1)
        solver.add(increments[phase] + e[phase] - e[next_phase] >= 0)
        solver.add(
            (1 << (increments[phase] + 1)) * s[next_phase] - 3 * s[phase] - e[phase]
            == 2 * (q[phase] - int(delta[phase]))
        )
    solver.add(e[0] == 0, z3.Sum(*e) > 0)
    return e, s


def _add_dyadic_decoder(
    solver: z3.Solver,
    *,
    q: Sequence[z3.ArithRef],
    increments: Sequence[int],
    z: int,
) -> tuple[z3.IntNumRef, tuple[z3.IntNumRef, ...], tuple[z3.IntNumRef, ...]]:
    size = len(increments)
    height = z3.Int("height")
    depth = tuple(z3.Int(f"depth_{phase}") for phase in range(size))
    m = tuple(z3.Int(f"m_{phase}") for phase in range(size))
    solver.add(height >= 0, height <= z)
    solver.add(depth[0] == height)
    for phase in range(size):
        next_phase = (phase + 1) % size
        solver.add(depth[phase] >= 0, depth[phase] <= height)
        solver.add(depth[next_phase] - depth[phase] + increments[phase] >= 0)
        source = z3.Sum(*(z3.If(depth[phase] == exponent, 1 << exponent, 0) for exponent in range(z + 1)))
        solver.add((1 << (increments[phase] + 1)) * m[next_phase] - 3 * m[phase] - source == q[phase])
    solver.add(z3.Or(*(value == 0 for value in depth)))
    return height, depth, m


def _add_inverse_top_coupling(
    solver: z3.Solver,
    *,
    e: Sequence[z3.ArithRef],
    depth: Sequence[z3.ArithRef],
    increments: Sequence[int],
) -> None:
    for phase in range(len(increments)):
        next_phase = (phase + 1) % len(increments)
        solver.add(z3.Implies(e[phase] == 1, depth[phase] == 0))
        child_gap = increments[phase] + depth[next_phase] - depth[phase]
        solver.add(child_gap + e[phase] - e[next_phase] >= 0)


def build_gate_problem(
    *,
    u: int,
    z: int,
    delta: Sequence[int],
    gate: str,
    timeout_seconds: float,
) -> GateProblem:
    """Build one exact gate using finite-domain and linear integer constraints."""
    if gate not in GATES:
        raise ValueError(f"unknown gate: {gate}")
    if len(delta) != u:
        raise ValueError("delta length must equal u")
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    if denominator <= 1:
        raise ValueError("prescribed-seam solver requires D > 1")
    solver = z3.Solver()
    if timeout_seconds > 0:
        solver.set(timeout=max(1, round(1000 * timeout_seconds)))

    q = tuple(z3.Int(f"q_{phase}") for phase in range(u))
    parity_residual = tuple(q[phase] - int(delta[phase]) for phase in range(u))
    _add_residual_alphabet(solver, q, increments)
    _add_residual_alphabet(solver, parity_residual, increments)
    _add_centered_cell(solver, q, increments, denominator)
    _add_centered_cell(solver, parity_residual, increments, denominator)

    need_parity = gate in {"parity_decoder", "bi_decoder", "inverse_top"}
    need_dyadic = gate in {"dyadic_decoder", "bi_decoder", "inverse_top"}
    e: tuple[z3.IntNumRef, ...] = ()
    s: tuple[z3.IntNumRef, ...] = ()
    depth: tuple[z3.IntNumRef, ...] = ()
    height: z3.IntNumRef | None = None
    m: tuple[z3.IntNumRef, ...] = ()

    if need_parity:
        e, s = _add_parity_decoder(solver, q=q, delta=delta, increments=increments)

    if need_dyadic:
        height, depth, m = _add_dyadic_decoder(solver, q=q, increments=increments, z=z)

    if gate == "inverse_top":
        if height is None:
            raise AssertionError("inverse-top gate requires dyadic variables")
        _add_inverse_top_coupling(solver, e=e, depth=depth, increments=increments)

    return GateProblem(solver=solver, q=q, e=e, s=s, depth=depth, height=height, m=m)


def _model_ints(model: z3.ModelRef, variables: Sequence[z3.ArithRef]) -> tuple[int, ...]:
    return tuple(model.eval(variable, model_completion=True).as_long() for variable in variables)


def _validate_centered_cells(
    q: Sequence[int], delta: Sequence[int], increments: Sequence[int], denominator: int
) -> None:
    for values in (q, tuple(q[phase] - int(delta[phase]) for phase in range(len(q)))):
        for root in range(len(q)):
            coefficients = _character_coefficients(increments, root)
            character = sum(coefficients[phase] * values[phase] for phase in range(len(q)))
            if not 2 * abs(character) < denominator:
                raise ArithmeticError("accepted SMT model escaped a centered transfer cell")


def _validate_parity_model(
    *,
    problem: GateProblem,
    model: z3.ModelRef,
    q: Sequence[int],
    delta: Sequence[int],
    increments: Sequence[int],
    denominator: int,
) -> dict[str, object]:
    mask = _model_ints(model, problem.e)
    _alpha, parity_state, parity_residual = parity_quantizer(mask, increments, denominator)
    expected = tuple(q[phase] - int(delta[phase]) for phase in range(len(q)))
    if parity_residual != expected:
        raise ArithmeticError("SMT parity decoder disagrees with the canonical parity quantizer")
    if _model_ints(model, problem.s) != parity_state:
        raise ArithmeticError("SMT parity state disagrees with the canonical parity state")
    return {"top_mask": mask, "top_set": tuple(phase for phase, value in enumerate(mask) if value)}


def _validate_dyadic_model(
    *,
    problem: GateProblem,
    model: z3.ModelRef,
    q: Sequence[int],
    u: int,
    z: int,
    increments: Sequence[int],
    denominator: int,
) -> dict[str, object]:
    if problem.height is None:
        raise AssertionError("depth variables require a height")
    height = model.eval(problem.height, model_completion=True).as_long()
    depth = _model_ints(model, problem.depth)
    bridge_values = tuple(height - value for value in depth)
    bridge = bridge_values + (0,)
    legal_gap_word(bridge, increments)
    child = child_data(bridge, u=u, z=z, denominator=denominator)
    if child.residual != tuple(q):
        raise ArithmeticError("SMT dyadic decoder disagrees with the canonical snap quantizer")
    return {"bridge": bridge, "height": height}


def validate_model(
    *,
    problem: GateProblem,
    model: z3.ModelRef,
    u: int,
    z: int,
    delta: Sequence[int],
    gate: str,
) -> dict[str, object]:
    """Reconstruct and independently verify every decoder present in a SAT model."""
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    q = _model_ints(model, problem.q)
    record: dict[str, object] = {"q": q, "top_mask": (), "top_set": (), "bridge": (), "height": ""}
    _validate_centered_cells(q, delta, increments, denominator)

    if problem.e:
        record.update(
            _validate_parity_model(
                problem=problem,
                model=model,
                q=q,
                delta=delta,
                increments=increments,
                denominator=denominator,
            )
        )

    if problem.depth:
        record.update(
            _validate_dyadic_model(
                problem=problem,
                model=model,
                q=q,
                u=u,
                z=z,
                increments=increments,
                denominator=denominator,
            )
        )

        if gate == "inverse_top":
            mask = tuple(int(value) for value in record["top_mask"])
            bridge = tuple(int(value) for value in record["bridge"])
            bridge_values = bridge[:-1]
            parent = tuple(bridge_values[phase] + mask[phase] for phase in range(u)) + (0,)
            legal_gap_word(parent, increments)
            rebuilt_child, top_set = inverse_top_pair(parent)
            if rebuilt_child != bridge or top_set != tuple(record["top_set"]):
                raise ArithmeticError("SMT model failed inverse-top reconstruction")

    return record


def solve_gate_with_heartbeat(
    problem: GateProblem,
    *,
    heartbeat_seconds: float,
    heartbeat: Any,
) -> tuple[z3.CheckSatResult, float, str]:
    """Check one solver in a worker while the caller remains observably alive."""
    holder: dict[str, object] = {}

    def check() -> None:
        try:
            holder["result"] = problem.solver.check()
        except BaseException as error:  # pragma: no cover - defensive worker boundary
            holder["error"] = error

    started = time.monotonic()
    worker = threading.Thread(target=check, daemon=True)
    worker.start()
    while worker.is_alive():
        worker.join(timeout=heartbeat_seconds)
        if worker.is_alive():
            heartbeat(time.monotonic() - started)
    if "error" in holder:
        raise RuntimeError("SMT worker failed") from holder["error"]
    elapsed = time.monotonic() - started
    result = holder["result"]
    if not isinstance(result, z3.CheckSatResult):
        raise TypeError("SMT worker returned an invalid result")
    reason = problem.solver.reason_unknown() if result == z3.unknown else ""
    return result, elapsed, reason


def enumerate_parity_decoder(
    *,
    u: int,
    z: int,
    delta: Sequence[int],
    heartbeat_seconds: float,
    progress: Any,
) -> GateEvaluation:
    """Exhaust the legal top-mask image for one prescribed mismatch."""
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    total = count_legal_binary_masks(u, z)
    started = last_heartbeat = time.monotonic()
    scanned = 0
    for scanned, mask in enumerate(iter_legal_binary_masks(u, z), start=1):
        _alpha, _state, parity_residual = parity_quantizer(mask, increments, denominator)
        q = tuple(parity_residual[phase] + int(delta[phase]) for phase in range(u))
        characters = all_transfer_characters(q, increments, denominator)
        if 2 * max(map(abs, characters)) < denominator:
            _validate_centered_cells(q, delta, increments, denominator)
            elapsed = time.monotonic() - started
            return GateEvaluation(
                status="sat",
                elapsed=elapsed,
                reason="",
                model_data={
                    "q": q,
                    "top_mask": mask,
                    "top_set": tuple(phase for phase, value in enumerate(mask) if value),
                    "bridge": (),
                    "height": "",
                },
                parity_masks_tested=scanned,
            )
        now = time.monotonic()
        if now - last_heartbeat >= heartbeat_seconds:
            progress(scanned, total, now - started)
            last_heartbeat = now
    return GateEvaluation(
        status="unsat",
        elapsed=time.monotonic() - started,
        reason="",
        model_data={"q": (), "top_mask": (), "top_set": (), "bridge": (), "height": ""},
        parity_masks_tested=scanned,
    )


def evaluate_smt_gate(
    *,
    u: int,
    z: int,
    delta: Sequence[int],
    gate: str,
    args: argparse.Namespace,
    heartbeat: Any,
) -> GateEvaluation:
    problem = build_gate_problem(
        u=u,
        z=z,
        delta=delta,
        gate=gate,
        timeout_seconds=args.solver_timeout_seconds,
    )
    result, elapsed, reason = solve_gate_with_heartbeat(
        problem,
        heartbeat_seconds=args.heartbeat_seconds,
        heartbeat=heartbeat,
    )
    model_data: dict[str, object] = {"q": (), "top_mask": (), "top_set": (), "bridge": (), "height": ""}
    if result == z3.sat:
        model_data = validate_model(
            problem=problem,
            model=problem.solver.model(),
            u=u,
            z=z,
            delta=delta,
            gate=gate,
        )
    return GateEvaluation(status=str(result), elapsed=elapsed, reason=reason, model_data=model_data)


def _write_checkpoint(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_summary(path: Path, *, status: str, counters: dict[str, int], args: argparse.Namespace) -> None:
    lines = [
        "# APS Prescribed Unit-Seam Legal-Realizability Probe",
        "",
        f"Status: {status}",
        "",
        f"- rows requested: `{args.rows}`",
        f"- parity backend: `{args.parity_backend}`",
        f"- templates completed: `{counters['templates']}`",
        f"- gate checks completed: `{counters['gates']}`",
        f"- SAT gates: `{counters['sat']}`",
        f"- UNSAT gates: `{counters['unsat']}`",
        f"- UNKNOWN gates: `{counters['unknown']}`",
        f"- fully inverse-top realizable templates: `{counters['full_sat']}`",
        f"- outcomes CSV: `{args.output_prefix}_outcomes.csv`",
        f"- events: `{args.output_prefix}_events.jsonl`",
        f"- checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- session: `{args.session_name or 'not supplied'}`",
        f"- log: `{args.log_path or 'not supplied'}`",
        "",
        "Every status is an exact SMT outcome except `UNKNOWN`, which is explicitly inconclusive.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_row(value: str) -> tuple[int, int]:
    try:
        left, right = value.split(",", maxsplit=1)
        u, z = int(left), int(right)
    except (ValueError, TypeError) as error:
        raise argparse.ArgumentTypeError("row must have form u,z") from error
    if u < 6 or not 0 < z < u or math.gcd(u, z) != 1:
        raise argparse.ArgumentTypeError("row must be coprime with u>=6 and 0<z<u")
    if row_denominator(u, z) <= 1:
        raise argparse.ArgumentTypeError("row must have D>1")
    return u, z


def _update_gate_counters(
    *,
    status: str,
    gate: str,
    counters: dict[str, int],
    first_failed: str,
) -> str:
    counters["gates"] += 1
    counters[status] += 1
    if status == "sat":
        if gate == "inverse_top":
            counters["full_sat"] += 1
    elif status == "unsat":
        first_failed = gate
    return first_failed


def _call_gate_evaluation(
    *,
    gate: str,
    u: int,
    z: int,
    delta: Sequence[int],
    args: argparse.Namespace,
    heartbeat: Any,
    parity_progress: Any,
) -> GateEvaluation:
    if gate == "parity_decoder" and args.parity_backend == "enumerate":
        return enumerate_parity_decoder(
            u=u,
            z=z,
            delta=delta,
            heartbeat_seconds=args.heartbeat_seconds,
            progress=parity_progress,
        )
    return evaluate_smt_gate(u=u, z=z, delta=delta, gate=gate, args=args, heartbeat=heartbeat)


def _run_template_gates(
    *,
    u: int,
    z: int,
    denominator: int,
    template_index: int,
    template_count: int,
    template: SeamTemplate,
    args: argparse.Namespace,
    writer: csv.DictWriter,
    outcome_handle: TextIO,
    event_handle: TextIO,
    counters: dict[str, int],
    metadata: dict[str, object],
    checkpoint_path: Path,
    summary_path: Path,
    out: TextIO | None,
) -> str:
    first_failed = ""
    for gate in GATES:
        metadata["current"] = {
            "u": u,
            "z": z,
            "template_index": template_index,
            "rotation": template.rotation,
            "sign": template.sign,
            "gate": gate,
        }
        _write_checkpoint(checkpoint_path, metadata)

        def heartbeat(elapsed: float) -> None:
            metadata["elapsed_current_gate"] = elapsed
            _write_checkpoint(checkpoint_path, metadata)
            if out is not None:
                print(
                    f"[heartbeat] row=({u},{z}) template={template_index}/{template_count} "
                    f"rotation={template.rotation} sign={template.sign} gate={gate} elapsed={elapsed:.1f}s",
                    file=out,
                    flush=True,
                )

        def parity_progress(scanned: int, total: int, elapsed: float) -> None:
            metadata["parity_masks_scanned"] = scanned
            metadata["parity_masks_total"] = total
            metadata["elapsed_current_gate"] = elapsed
            _write_checkpoint(checkpoint_path, metadata)
            if out is not None:
                print(
                    f"[heartbeat] row=({u},{z}) template={template_index}/{template_count} "
                    f"rotation={template.rotation} sign={template.sign} gate={gate} "
                    f"masks={scanned}/{total} elapsed={elapsed:.1f}s",
                    file=out,
                    flush=True,
                )

        evaluation = _call_gate_evaluation(
            gate=gate,
            u=u,
            z=z,
            delta=template.delta,
            args=args,
            heartbeat=heartbeat,
            parity_progress=parity_progress,
        )
        status = evaluation.status
        first_failed = _update_gate_counters(
            status=status,
            gate=gate,
            counters=counters,
            first_failed=first_failed,
        )

        row = {
            "u": u,
            "z": z,
            "n": u + z,
            "denominator": denominator,
            "template_index": template_index,
            "rotation": template.rotation,
            "sign": template.sign,
            "delta": json.dumps(template.delta),
            "gate": gate,
            "status": status,
            "elapsed_seconds": f"{evaluation.elapsed:.6f}",
            "reason_unknown": evaluation.reason,
            "q": json.dumps(evaluation.model_data["q"]),
            "top_mask": json.dumps(evaluation.model_data["top_mask"]),
            "top_set": json.dumps(evaluation.model_data["top_set"]),
            "bridge": json.dumps(evaluation.model_data["bridge"]),
            "height": evaluation.model_data["height"],
            "parity_masks_tested": evaluation.parity_masks_tested,
            "first_failed_gate": first_failed,
        }
        writer.writerow(row)
        outcome_handle.flush()
        event_handle.write(json.dumps(row) + "\n")
        event_handle.flush()
        if out is not None:
            print(
                f"[gate] row=({u},{z}) template={template_index}/{template_count} "
                f"rotation={template.rotation} sign={template.sign} gate={gate} status={status} "
                f"elapsed={evaluation.elapsed:.3f}s",
                file=out,
                flush=True,
            )
        metadata["counters"] = counters
        _write_checkpoint(checkpoint_path, metadata)
        _write_summary(summary_path, status="running", counters=counters, args=args)
        if status != "sat":
            break
    return first_failed


def run_probe(
    args: argparse.Namespace,
    *,
    out: TextIO | None = sys.stdout,
    templates_by_row: dict[tuple[int, int], Sequence[SeamTemplate]] | None = None,
) -> dict[str, int]:
    """Run every requested row/template and durably stream gate outcomes."""
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    outcomes_path = Path(f"{prefix}_outcomes.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    counters = {"templates": 0, "gates": 0, "sat": 0, "unsat": 0, "unknown": 0, "full_sat": 0}
    rows = tuple(tuple(row) for row in args.rows)
    metadata = {
        "status": "running",
        "date": str(date.today()),
        "rows": rows,
        "solver_timeout_seconds": args.solver_timeout_seconds,
        "parity_backend": args.parity_backend,
        "gates": GATES,
        "counters": counters,
        "current": None,
    }
    _write_checkpoint(checkpoint_path, metadata)
    _write_summary(summary_path, status="running", counters=counters, args=args)

    with (
        outcomes_path.open("w", newline="", encoding="utf-8") as outcome_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        writer = csv.DictWriter(outcome_handle, fieldnames=OUTCOME_FIELDS)
        writer.writeheader()
        outcome_handle.flush()
        for u, z in rows:
            denominator = row_denominator(u, z)
            templates = tuple(templates_by_row[(u, z)] if templates_by_row is not None else primitive_seam_templates(u))
            if args.maximum_templates > 0:
                templates = templates[: args.maximum_templates]
            for template_index, template in enumerate(templates, start=1):
                first_failed = _run_template_gates(
                    u=u,
                    z=z,
                    denominator=denominator,
                    template_index=template_index,
                    template_count=len(templates),
                    template=template,
                    args=args,
                    writer=writer,
                    outcome_handle=outcome_handle,
                    event_handle=event_handle,
                    counters=counters,
                    metadata=metadata,
                    checkpoint_path=checkpoint_path,
                    summary_path=summary_path,
                    out=out,
                )
                counters["templates"] += 1
                metadata["counters"] = counters
                metadata["last_template_first_failed_gate"] = first_failed
                _write_checkpoint(checkpoint_path, metadata)

    metadata["status"] = "completed"
    metadata["current"] = None
    _write_checkpoint(checkpoint_path, metadata)
    _write_summary(summary_path, status="completed", counters=counters, args=args)
    if out is not None:
        print(f"[done] counters={counters}", file=out, flush=True)
    return counters


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", dest="rows", action="append", type=parse_row, required=True)
    parser.add_argument("--maximum-templates", type=int, default=0, help="zero means every signed rotation")
    parser.add_argument("--solver-timeout-seconds", type=float, default=0.0, help="zero means no SMT timeout")
    parser.add_argument("--parity-backend", choices=("enumerate", "smt"), default="enumerate")
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name")
    parser.add_argument("--log-path")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.maximum_templates < 0 or args.solver_timeout_seconds < 0 or args.heartbeat_seconds <= 0:
        raise SystemExit("template limit and timeout must be nonnegative; heartbeat must be positive")
    run_probe(args)


if __name__ == "__main__":
    main()
