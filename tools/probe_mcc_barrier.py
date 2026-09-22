"""Stream the preregistered MCC joint-failure control panel; never launch jobs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import signal
import threading
import time
from collections import defaultdict
from collections.abc import Callable, Sequence
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import gcd
from pathlib import Path
from random import Random
from typing import Any

from collatz.mcc import Ideal, Row, contained
from collatz.mcc_barrier import effective_physical_heights, iter_subideals, legal_growth_parent
from collatz.mcc_theory import cap_certificate, cap_ideal, neutral_pair_control, relative_response
from tools.probe_dx_family_lab import Row as DXRow
from tools.probe_dx_family_lab import factor_values, localized_factor_test, power_threshold

PREREG = Path("docs/research/integer-admissibility/descent-completion/preregistrations/MCC-joint-failure-01.md")
GROWTH_SIZES = (15,) * 4 + (20,) * 4 + (25,) * 4


@dataclass(frozen=True)
class Config:
    seed: int = 0
    max_parents: int = 15
    max_children: int = 100_000
    max_total_children: int = 1_000_000
    seconds: float = 300.0

    def validate(self) -> None:
        if type(self.seed) is not int or self.seed != 0:
            raise ValueError("The preregistered seed is zero")
        for value, ceiling in (
            (self.max_parents, 15),
            (self.max_children, 100_000),
            (self.max_total_children, 1_000_000),
        ):
            if type(value) is not int or not 1 <= value <= ceiling:
                raise ValueError("Resource limits must be positive integers within preregistered ceilings")
        if not 0 < self.seconds <= 300:
            raise ValueError("seconds must lie in (0,300]")


@dataclass(frozen=True)
class ParentSpec:
    label: str
    parent: Ideal
    cap_control: bool = False
    expected_child: Ideal | None = None


class ProbeStop(Exception):
    """An ordinary partial disposition, with durable accepted records."""


class ModelError(ArithmeticError):
    """A stated exact control or arithmetic identity disagreed."""


def _fraction(value: Fraction | int) -> dict[str, int]:
    value = Fraction(value)
    return {"numerator": value.numerator, "denominator": value.denominator}


def _atomic_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, sort_keys=True) + "\n")
    temporary.replace(path)


def certified_caps(row: Row) -> tuple[tuple[int, Ideal], ...]:
    return tuple((c, cap_ideal(row, c)) for c in range(row.z - 1) if cap_certificate(row, c))


def fixed_panel() -> tuple[ParentSpec, ...]:
    parent, child = neutral_pair_control()
    response = relative_response(parent, child)
    expected = (20, 30, 45, 34, 51, 77, 58, 87, 131, 99, 149, 56, 84, 126, 189, 142, 213)
    if (
        parent.phase != child.phase
        or parent.phase == 0
        or parent.mass - child.mass != 5 * parent.row.D
        or response != expected
    ):
        raise ModelError("Supplied carry-5 pair or integral response disagrees")
    panel = [ParentSpec("carry5-parent", parent, expected_child=child), ParentSpec("carry5-child", child)]
    caps = certified_caps(parent.row)
    if caps:
        c, cap = caps[0]
        panel.append(ParentSpec(f"certified-cap-{c}", cap, cap_control=True))
    return tuple(panel)


def odd_levels(parent: Ideal, row: DXRow) -> list[dict[str, Any]]:
    """Audit every attained odd-height level, including levels after a collision."""
    word = tuple(int(bit) for bit in parent.word)
    base = power_threshold(2 * row.root)
    levels = []
    for height in sorted(set(parent.L[:-1])):
        length = base + height
        if length >= row.n:
            break
        starts = [row.positions[t] - parent.L[t] for t in range(row.u) if parent.L[t] <= height]
        values = factor_values(word, length)
        groups: dict[int, list[int]] = defaultdict(list)
        for start in starts:
            groups[values[start]].append(start)
        levels.append(
            dict(
                height=height,
                length=length,
                starts=starts,
                tested=True,
                active=len(starts) >= 2,
                distinct_factors=len(groups),
                factor_groups=[dict(value=value, starts=sites) for value, sites in groups.items()],
                collisions=[sites for sites in groups.values() if len(sites) > 1],
                threshold=_fraction(2 ** (height + 1) * row.root),
            )
        )
    return levels


def parent_diagnostics(parent: Ideal, caps: Sequence[tuple[int, Ideal]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Exact geometric predicates; no rational profile is treated as an integer cycle."""
    row = parent.row
    dx_row = DXRow(row.n, row.u)
    reference = Ideal(row, (0,) * (row.u + 1))
    if dx_row.d != row.D or dx_row.root != reference.root or dx_row.increments != row.a:
        raise ModelError("DX/MCC row adapters disagree")
    heights = effective_physical_heights(parent)
    word = tuple(int(bit) for bit in parent.word)
    base = power_threshold(3 * reference.root + Fraction(1, 2))
    rise = sum(max(b - a, 0) for a, b in zip(parent.L, parent.L[1:]))
    change = sum(a != b for a, b in zip(parent.L, parent.L[1:]))
    levels = []
    for height in range(max(parent.L) + 1):
        length = height + base
        starts = [j for j, value in enumerate(heights) if value <= height]
        groups: dict[int, list[int]] = defaultdict(list)
        if length < row.n:
            values = factor_values(word, length)
            for j in starts:
                groups[values[j]].append(j)
        collisions = [positions for positions in groups.values() if len(positions) > 1]
        bound = height + base + 1 + rise + (height + base - 1) * change
        levels.append(
            dict(
                height=height,
                length=length,
                starts=starts,
                tested=length < row.n,
                active=length < row.n and len(starts) >= 2,
                distinct_factors=len(groups) if length < row.n else None,
                factor_groups=[dict(value=value, starts=positions) for value, positions in groups.items()],
                collisions=collisions,
                threshold=_fraction(3 * 2**height * reference.root + Fraction(1, 2)),
                occupancy_bound=bound,
                occupancy_slack=bound - len(starts),
                occupancy_bound_nontrivial=bound < row.n,
            )
        )
    odd = localized_factor_test(dx_row, parent.L)
    odd_audit = odd_levels(parent, dx_row)
    if bool(any(level["collisions"] for level in odd_audit)) != odd["local_reject"]:
        raise ModelError("Complete odd-level audit disagrees with imported DX-R3 test")
    mass_gcd = gcd(*(cell.mass for cell in parent.cells))
    memberships = [c for c, cap in caps if contained(parent, cap)]
    active = any(level["active"] for level in levels)
    dx_pass = not odd["local_reject"] and all(not level["collisions"] for level in levels)
    carries = parent.exposure // row.D
    reasons = []
    for condition, reason in (
        (parent.phase != 0, "full-zero"),
        (carries >= 3, "fewer-than-three-targets"),
        (mass_gcd == 1, "nonunit-cell-gcd"),
        (not memberships, "certified-cap-member"),
        (active, "dx-non-firing"),
        (dx_pass, "dx-rejection"),
    ):
        if not condition:
            reasons.append(reason)
    dyadic = sum((Fraction(1, 2**value) for value in parent.L[:-1]), Fraction(0))
    bound = (change + 1) * base + rise + 2
    record = dict(
        n=row.n,
        u=row.u,
        D=row.D,
        L=parent.L,
        word=parent.word,
        phase=parent.phase,
        rho=parent.rho,
        mass=parent.mass,
        E=parent.exposure,
        targets=carries,
        cells=len(parent.cells),
        cell_gcd=mass_gcd,
        cap_memberships=memberships,
        base_length=base,
        rise=rise,
        change=change,
        effective_heights=heights,
        dx_pass=dx_pass,
        dx_active=active,
        odd_factor_test=odd,
        odd_levels=odd_audit,
        dyadic_mass=_fraction(dyadic),
        dyadic_mass_bound=bound,
        dyadic_mass_slack=_fraction(bound - dyadic),
        eligible=not reasons,
        rejection_reasons=reasons,
        gcd_excludes_all_targets=mass_gcd > carries > 0,
    )
    return record, levels


class Collector:
    def __init__(self, output: Path, config: Config, provenance: dict[str, Any]) -> None:
        self.output, self.config = output, config
        output.mkdir(parents=True, exist_ok=True)
        reserved = (
            "config.json",
            "checkpoint.json",
            "summary.json",
            "children.jsonl",
            "parents.jsonl",
            "dx_levels.jsonl",
            "odd_levels.jsonl",
            "targets.csv",
        )
        if any((output / name).exists() for name in reserved):
            raise FileExistsError("Refusing an output directory containing prior probe artifacts")
        self.started = time.monotonic()
        self.lock = threading.RLock()
        self.stop_event = threading.Event()
        self.handles: dict[str, Any] = {}
        self.last_checkpoint = self.started
        self.last_checkpoint_rows = 0
        with (output / "config.json").open("x") as handle:
            json.dump(dict(config=asdict(config), **provenance), handle, indent=2)
        self.state: dict[str, Any] = dict(
            status="running",
            phase="P0",
            distinct_parents=0,
            parents_complete=0,
            parents_incomplete=0,
            total_children=0,
            attempts=0,
            primary_witnesses=[],
            current_parent=None,
            rng_state=None,
            parent_summaries=[],
        )
        self.checkpoint(force=True)
        self.heartbeat = threading.Thread(target=self._heartbeat, daemon=True)
        self.heartbeat.start()

    def _heartbeat(self) -> None:
        while not self.stop_event.wait(1):
            self.checkpoint(force=True)

    def emit(self, stream: str, record: dict[str, Any]) -> None:
        with self.lock:
            if stream not in self.handles:
                self.handles[stream] = (self.output / f"{stream}.jsonl").open("x")
            self.handles[stream].write(json.dumps(record, sort_keys=True) + "\n")
            self.handles[stream].flush()

    def checkpoint(self, *, force: bool = False) -> None:
        with self.lock:
            now = time.monotonic()
            if (
                not force
                and now - self.last_checkpoint < 2
                and self.state["total_children"] - self.last_checkpoint_rows < 256
            ):
                return
            self.state["elapsed_seconds"] = now - self.started
            _atomic_json(self.output / "checkpoint.json", self.state)
            self.last_checkpoint, self.last_checkpoint_rows = now, self.state["total_children"]
            print(
                f"[progress] phase={self.state['phase']} parents={self.state['parents_complete']} "
                f"children={self.state['total_children']} elapsed={now - self.started:.1f}s",
                flush=True,
            )

    def check_time(self) -> None:
        if time.monotonic() - self.started >= self.config.seconds:
            raise ProbeStop("time_limit")

    def finish_parent(self, status: str, reason: str = "") -> None:
        with self.lock:
            current = self.state["current_parent"]
            if current is None or current.get("finalized"):
                return
            current.update(finalized=True, status=status, reason=reason)
            complete = status == "complete"
            current["all_targets_fail"] = current["neutral_children"] == 0 if complete else None
            current["target_range_nonempty"] = bool(current["target_records"])
            current["primary_witness"] = complete and current["eligible"] and current["all_targets_fail"]
            self.state["parents_complete" if complete else "parents_incomplete"] += 1
            if current["primary_witness"]:
                self.state["primary_witnesses"].append(current["parent_id"])
            self.emit("parents", dict(event="completion", **current))
            self.state["parent_summaries"].append(json.loads(json.dumps(current)))
            if complete:
                self._write_targets(current)
            self.checkpoint(force=True)

    def _write_targets(self, current: dict[str, Any]) -> None:
        path = self.output / "targets.csv"
        fresh = not path.exists()
        fields = ["parent_id", "m", "target", "hits", "witness", "below", "above"]
        with path.open("a", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            if fresh:
                writer.writeheader()
            for value in current["target_records"].values():
                writer.writerow(
                    {
                        "parent_id": current["parent_id"],
                        **{
                            key: json.dumps(value[key], sort_keys=True)
                            if key in ("witness", "below", "above")
                            else value[key]
                            for key in fields[1:]
                        },
                    }
                )
                handle.flush()

    def finish(self, status: str, reason: str) -> dict[str, Any]:
        self.stop_event.set()
        self.heartbeat.join()
        if self.state["current_parent"] and not self.state["current_parent"].get("finalized"):
            self.finish_parent("incomplete", reason or status)
        with self.lock:
            self.state.update(status=status, reason=reason)
            self.checkpoint(force=True)
            _atomic_json(self.output / "summary.json", self.state)
            for handle in self.handles.values():
                handle.close()
        return self.state


def _analyze_parent(  # noqa: C901 -- explicit streamed acceptance and control branches
    writer: Collector,
    spec: ParentSpec,
    diagnostic: dict[str, Any],
    parent_id: int,
    after_child: Callable[[Collector], None] | None,
) -> None:
    parent = spec.parent
    with writer.lock:
        writer.state["current_parent"] = dict(
            parent_id=parent_id,
            label=spec.label,
            L=parent.L,
            eligible=diagnostic["eligible"],
            cap_control=spec.cap_control,
            child_ordinal=0,
            child_profile=None,
            neutral_children=0,
            same_phase_children=0,
            max_proper_mass=0,
            expected_child_seen=False,
            empty_child_same_phase=None,
            empty_child_removed_mass=None,
            target_records={
                str(m): dict(m=m, target=m * parent.row.D, hits=0, witness=None, below=None, above=None)
                for m in range(1, diagnostic["targets"] + 1)
            },
        )
        writer.checkpoint(force=True)
    for child in iter_subideals(parent):
        writer.check_time()
        current = writer.state["current_parent"]
        if current["child_ordinal"] >= writer.config.max_children:
            writer.finish_parent("incomplete", "parent_child_limit")
            return
        if writer.state["total_children"] >= writer.config.max_total_children:
            raise ProbeStop("total_child_limit")
        mass = parent.mass - child.mass
        if not contained(child, parent) or child.rho - parent.rho != 4 * mass:
            raise ModelError("Contained-child mass identity failed")
        unchanged, empty = child == parent, not child.cells
        proper = not unchanged and not empty
        neutral = proper and mass % parent.row.D == 0
        with writer.lock:
            ordinal = current["child_ordinal"] + 1
            record = dict(
                parent_id=parent_id,
                ordinal=ordinal,
                L=child.L,
                word=child.word,
                phase=child.phase,
                removed_mass=mass,
                contained=True,
                empty=empty,
                unchanged=unchanged,
                same_phase=child.phase == parent.phase,
                proper=proper,
                neutral=neutral,
                carry=mass // parent.row.D if neutral else None,
            )
            writer.emit("children", record)
            current.update(child_ordinal=ordinal, child_profile=child.L)
            writer.state["total_children"] += 1
            current["same_phase_children"] += not unchanged and child.phase == parent.phase
            if empty:
                current.update(empty_child_same_phase=child.phase == parent.phase, empty_child_removed_mass=mass)
            if spec.expected_child is not None and child == spec.expected_child:
                if not neutral or mass != 5 * parent.row.D:
                    raise ModelError("Enumerated carry-5 child disagrees")
                current["expected_child_seen"] = True
            if proper:
                current["max_proper_mass"] = max(current["max_proper_mass"], mass)
                current["neutral_children"] += neutral
                for target in current["target_records"].values():
                    candidate = dict(mass=mass, signed_defect=mass - target["target"], L=child.L, word=child.word)
                    if mass == target["target"]:
                        target["hits"] += 1
                        target["witness"] = candidate
                    elif mass < target["target"] and (target["below"] is None or mass > target["below"]["mass"]):
                        target["below"] = candidate
                    elif mass > target["target"] and (target["above"] is None or mass < target["above"]["mass"]):
                        target["above"] = candidate
            writer.checkpoint()
        if after_child:
            after_child(writer)
    current = writer.state["current_parent"]
    if current["max_proper_mass"] != parent.exposure:
        raise ModelError("Complete proper-removal maximum disagrees with E")
    if spec.expected_child is not None and not current["expected_child_seen"]:
        raise ModelError("Complete catalog omitted the supplied carry-5 child")
    if spec.cap_control and current["same_phase_children"]:
        raise ModelError("Completed certified cap has an equal-phase descendant")
    writer.finish_parent("complete")


def run_probe(  # noqa: C901 -- bounded preregistered phase and partial-outcome protocol
    output: Path,
    config: Config = Config(),
    *,
    panel: Sequence[ParentSpec] | None = None,
    growth_sizes: Sequence[int] | None = None,
    after_child: Callable[[Collector], None] | None = None,
) -> dict[str, Any]:
    """Run the bounded collector; explicit panel overrides are test-only, absent from CLI."""
    config.validate()
    test_override = panel is not None or growth_sizes is not None
    source_paths = [
        Path(__file__),
        Path("collatz/mcc_barrier.py"),
        Path("collatz/mcc.py"),
        Path("collatz/mcc_theory.py"),
        Path("tools/probe_dx_family_lab.py"),
        PREREG,
    ]
    provenance = dict(
        test_override=test_override,
        preregistration=str(PREREG),
        code_sha256={str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in source_paths},
        command_arguments=dict(output=str(output), **asdict(config)),
        growth_sizes=list(GROWTH_SIZES if growth_sizes is None else growth_sizes),
    )
    writer = Collector(output, config, provenance)
    rng = Random(config.seed)
    seen: dict[tuple[int, int, tuple[int, ...]], int] = {}
    status, reason = "complete", ""
    try:
        selected = tuple(fixed_panel() if panel is None else panel)
        if not selected:
            raise ValueError("The initial panel must be nonempty")
        row = selected[0].parent.row
        caps = certified_caps(row)
        writer.emit("parents", dict(event="cap_inventory", certified_parameters=[c for c, _ in caps], missing=not caps))
        with writer.lock:
            writer.state["rng_state"] = rng.getstate()

        def select(spec: ParentSpec, *, always_analyze: bool) -> None:
            writer.check_time()
            if spec.parent.row != row:
                raise ValueError("A panel must use one row")
            key = (row.n, row.u, spec.parent.L)
            if key in seen:
                writer.emit("parents", dict(event="selection", label=spec.label, duplicate=True, parent_id=seen[key]))
                return
            if len(seen) >= config.max_parents:
                raise ProbeStop("parent_limit")
            controls = [control for control in selected if control.parent == spec.parent]
            expected = [control.expected_child for control in controls if control.expected_child is not None]
            if controls:
                spec = replace(
                    spec,
                    cap_control=any(control.cap_control for control in controls),
                    expected_child=expected[0] if expected else None,
                )
            parent_id = len(seen)
            seen[key] = parent_id
            diagnostic, levels = parent_diagnostics(spec.parent, caps)
            odd_audit = diagnostic.pop("odd_levels")
            with writer.lock:
                writer.state["distinct_parents"] = len(seen)
                writer.emit(
                    "parents",
                    dict(
                        event="selection",
                        label=spec.label,
                        parent_id=parent_id,
                        duplicate=False,
                        panel_phase=writer.state["phase"],
                        **diagnostic,
                    ),
                )
                for level in levels:
                    writer.emit("dx_levels", dict(parent_id=parent_id, **level))
                for level in odd_audit:
                    writer.emit("odd_levels", dict(parent_id=parent_id, **level))
                writer.checkpoint(force=True)
            if spec.parent.phase == 0:
                raise ProbeStop("positive_full_zero_candidate")
            if always_analyze or diagnostic["eligible"]:
                _analyze_parent(writer, spec, diagnostic, parent_id, after_child)
            else:
                writer.emit(
                    "parents",
                    dict(
                        event="not_analyzed",
                        parent_id=parent_id,
                        reason="failed_primary_preconditions",
                        all_targets_fail=None,
                    ),
                )

        for spec in selected:
            select(spec, always_analyze=True)
        with writer.lock:
            writer.state["p1_gate_open"] = not writer.state["primary_witnesses"]
        if writer.state["p1_gate_open"]:
            with writer.lock:
                writer.state["phase"] = "P1"
            for attempt, cells in enumerate(GROWTH_SIZES if growth_sizes is None else growth_sizes, start=1):
                writer.check_time()
                with writer.lock:
                    writer.state["current_growth_attempt"] = dict(attempt=attempt, cells=cells, status="started")
                    writer.emit(
                        "parents", dict(event="growth_start", attempt=attempt, cells=cells, rng_state=rng.getstate())
                    )
                    writer.checkpoint(force=True)
                parent = legal_growth_parent(row, cells, rng)
                with writer.lock:
                    writer.state["attempts"] = attempt
                    writer.state["rng_state"] = rng.getstate()
                    writer.state["current_growth_attempt"].update(status="generated", L=parent.L)
                    writer.emit(
                        "parents",
                        dict(
                            event="growth_attempt", attempt=attempt, cells=cells, L=parent.L, rng_state=rng.getstate()
                        ),
                    )
                select(ParentSpec(f"growth-{attempt:02d}-{cells}", parent), always_analyze=False)
        if writer.state["parents_incomplete"]:
            status, reason = "partial", "one_or_more_parent_limits"
    except ProbeStop as error:
        status, reason = "partial", str(error)
    except KeyboardInterrupt:
        status, reason = "partial", "interrupted"
    except ModelError as error:
        status, reason = "model_error", str(error)
    except BaseException as error:
        writer.finish("error", f"{type(error).__name__}: {error}")
        raise
    return writer.finish(status, reason)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed", type=int, choices=(0,), default=0)
    parser.add_argument("--max-parents", type=int, default=15)
    parser.add_argument("--max-children", type=int, default=100_000)
    parser.add_argument("--max-total-children", type=int, default=1_000_000)
    parser.add_argument("--seconds", type=float, default=300)
    args = parser.parse_args()
    config = Config(**{key: value for key, value in vars(args).items() if key != "output"})
    config.validate()

    def interrupted(signum: int, frame: object) -> None:
        raise KeyboardInterrupt(f"signal {signum}")

    def timed_out(signum: int, frame: object) -> None:
        raise ProbeStop("time_limit")

    signal.signal(signal.SIGINT, interrupted)
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGALRM, timed_out)
    signal.setitimer(signal.ITIMER_REAL, config.seconds)
    try:
        result = run_probe(args.output, config)
        print(f"[status] {result['status']} {result['reason']}", flush=True)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    main()
