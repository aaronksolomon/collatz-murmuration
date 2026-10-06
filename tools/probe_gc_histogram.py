"""Exact height-histogram Green ceilings and same-depth cylinder audits."""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable

from tools.probe_dx_family_lab import (
    Row,
    Stream,
    bridge_score,
    factor_values,
    localized_factor_test,
    random_bridge,
    thresholds,
    uniform_bridge,
    validate_bridge,
    word_from_bridge,
)
from tools.probe_dx_prefix_cover import interval_count
from tools.probe_dx_small_atlas import cylinder
from tools.probe_eis_collision_circuits import iter_legal_bridges


def kernel_row(row: Row, phase: int) -> tuple[int, ...]:
    """Integer numerators of the mechanical Green row, in cyclic source order."""
    if not 0 <= phase < row.u:
        raise ValueError("phase outside row")
    return tuple(
        (1 << ((phase + step) * row.n // row.u - phase * row.n // row.u)) * 3 ** (row.u - 1 - step)
        for step in range(row.u)
    )


@dataclass
class Kernel:
    row: Row
    prefix: tuple[tuple[int, ...], ...]

    @classmethod
    def build(cls, row: Row, progress: Callable[..., None] | None = None) -> Kernel:
        prefix = []
        for phase in range(row.u):
            weights = sorted(kernel_row(row, phase))
            if weights[-1] * 3**row.u >= weights[0] * (2 << row.n):
                raise ArithmeticError("kernel dispersion bound failed")
            sums = [0]
            for weight in weights:
                sums.append(sums[-1] + weight)
            prefix.append(tuple(sums))
            if progress is not None and phase % 32 == 0:
                progress("kernel_progress", n=row.n, u=row.u, phases=phase + 1)
        return cls(row, tuple(prefix))

    def histogram_numerators(self, histogram: tuple[int, ...]) -> tuple[int, ...]:
        """Numerators with common denominator D*2**H; exact rearrangement."""
        if not histogram or min(histogram) < 0 or sum(histogram) != self.row.u:
            raise ValueError("invalid histogram")
        height = len(histogram) - 1
        values = []
        for prefix in self.prefix:
            index, total = 0, 0
            for h in range(height, -1, -1):
                stop = index + histogram[h]
                total += (prefix[stop] - prefix[index]) << (height - h)
                index = stop
            values.append(total)
        return tuple(values)


def histogram_of(bridge: tuple[int, ...]) -> tuple[int, ...]:
    counts = Counter(bridge[:-1])
    return tuple(counts[h] for h in range(max(bridge) + 1))


def odd_numerators(row: Row, bridge: tuple[int, ...]) -> tuple[int, ...]:
    """Independent physical recurrence; values are rational states times D."""
    validate_bridge(row, bridge)
    rho = sum((1 << (position - bridge[t])) * 3 ** (row.u - 1 - t) for t, position in enumerate(row.positions))
    current = rho
    values = []
    for t in range(row.u):
        values.append(current)
        gap = row.increments[t] + bridge[t] - bridge[t + 1]
        current, remainder = divmod(3 * current + row.d, 1 << (1 + gap))
        if remainder:
            raise ArithmeticError("rational numerator transport failed")
    if current != rho:
        raise ArithmeticError("rational fixed profile failed")
    return tuple(values)


def capacity_audit(
    row: Row, bridge: tuple[int, ...], word: tuple[int, ...], length: int, ceilings: tuple[int, ...]
) -> dict[str, Any]:
    """Nested-domain Hall test at one exact depth; no transition gluing."""
    groups: dict[int, list[tuple[int, int]]] = defaultdict(list)
    windows = factor_values(word, length)
    for t in range(row.u):
        groups[windows[row.positions[t] - bridge[t]]].append((ceilings[t], t))
    minimum = None
    first = None
    for pattern, members in groups.items():
        residue = cylinder(length, pattern)[0]
        members.sort()
        for demand, (ceiling, phase) in enumerate(members, 1):
            available = interval_count(residue, 1 << length, 1, ceiling)
            margin = available - demand
            minimum = margin if minimum is None else min(minimum, margin)
            if margin < 0 and first is None:
                first = dict(
                    phase=phase,
                    pattern=pattern,
                    entrance=residue,
                    ceiling=ceiling,
                    demand=demand,
                    available=available,
                    sites=[t for _, t in members[:demand]],
                )
    return dict(passed=first is None, minimum_margin=minimum, witness=first)


def score(kernel: Kernel, bridge: tuple[int, ...], lengths: tuple[int, ...], bounds: dict) -> dict:
    row = kernel.row
    validate_bridge(row, bridge)
    histogram = histogram_of(bridge)
    height = len(histogram) - 1
    ordered = kernel.histogram_numerators(histogram)
    actual = odd_numerators(row, bridge)
    denominator = row.d << height
    mechanical_caps = tuple((prefix[-1] << bridge[t]) // row.d for t, prefix in enumerate(kernel.prefix))
    histogram_caps = tuple((value << bridge[t]) // denominator for t, value in enumerate(ordered))
    oracle_caps = tuple(value // row.d for value in actual)
    gains = []
    ratios = []
    for t, value in enumerate(ordered):
        numerator = value << bridge[t]
        scaled_actual = actual[t] << height
        if not scaled_actual <= numerator <= (kernel.prefix[t][-1] << (height + bridge[t])):
            raise ArithmeticError("response upper-bound ordering failed")
        ratio = Fraction(numerator, scaled_actual)
        if ratio >= Fraction(2 << row.n, 3**row.u):
            raise ArithmeticError("GC-R2 response ratio failed")
        ratios.append(ratio)
        gains.append(Fraction(kernel.prefix[t][-1] << height, value))
    word = word_from_bridge(row, bridge)
    old = bridge_score(row, bridge, bounds)
    old.update(localized_factor_test(row, bridge))
    audits = {}
    for length in lengths:
        if length >= row.n:
            continue
        outcomes = {
            name: capacity_audit(row, bridge, word, length, caps)
            for name, caps in (
                ("mechanical", mechanical_caps),
                ("histogram", histogram_caps),
                ("oracle", oracle_caps),
            )
        }
        if outcomes["histogram"]["passed"] and not outcomes["mechanical"]["passed"]:
            raise ArithmeticError("capacity monotonicity failed")
        if outcomes["oracle"]["passed"] and not outcomes["histogram"]["passed"]:
            raise ArithmeticError("oracle monotonicity failed")
        audits[str(length)] = outcomes
    return dict(
        n=row.n,
        u=row.u,
        bridge=json.dumps(bridge),
        histogram=json.dumps(histogram),
        height=height,
        support=old["support"],
        components=old["components"],
        rise=sum(max(0, bridge[t + 1] - bridge[t]) for t in range(row.u)),
        changes=sum(bridge[t + 1] != bridge[t] for t in range(row.u)),
        dyadic_occupancy=str(sum((Fraction(c, 1 << h) for h, c in enumerate(histogram)), Fraction())),
        structural_pass=not (old["joint_reject"] or old["local_reject"]),
        scalar_reject=old["scalar_reject"],
        factor_reject=old["factor_reject"],
        localized_reject=old["local_reject"],
        exposure_ge_D=old["exposure_ge_D"],
        rho=actual[0],
        phase=actual[0] % row.d,
        min_gain=str(min(gains)),
        max_gain=str(max(gains)),
        max_relaxation_ratio=str(max(ratios)),
        mechanical_caps=json.dumps(mechanical_caps),
        histogram_caps=json.dumps(histogram_caps),
        oracle_caps=json.dumps(oracle_caps),
        audits=json.dumps(audits),
    )


def sample_panel(row: Row, samples: int, capped: int, seed: int):
    yield "mechanical", -1, (0,) * (row.u + 1)
    for cap in (1, 2, 4, 8, 16, row.z):
        yield f"plateau_{cap}", -1, tuple(min(cap, t * row.z // row.u) for t in range(row.u)) + (0,)
    for sample in range(samples):
        local_seed = seed + row.n * 100_000 + sample
        yield "uniform", local_seed, uniform_bridge(row, local_seed)
    for cap in (1, 2, 4, 8, 16):
        for sample in range(capped):
            local_seed = seed + row.n * 100_000 + 10_000 + cap * 100 + sample
            yield f"random_cap_{cap}", local_seed, random_bridge(row, cap, local_seed)


def process_row(row: Row, exhaustive: bool, args, stream: Stream, summary_writer, summary_handle) -> bool:
    stream.event("row_start", n=row.n, u=row.u, exhaustive=exhaustive)
    kernel = Kernel.build(row, stream.event)
    bounds = thresholds(row)
    panel = (
        (("exhaustive", -1, bridge) for bridge in iter_legal_bridges(row.u, row.z))
        if exhaustive
        else sample_panel(row, args.samples, args.capped, args.seed)
    )
    histograms: Counter[tuple[int, ...]] = Counter()
    counters: Counter[tuple[str, int, str]] = Counter()
    accepted = 0
    complete = True
    for family, seed, bridge in panel:
        if time.monotonic() - stream.start >= args.seconds:
            complete = False
            break
        stream.event("candidate_start", n=row.n, u=row.u, ordinal=accepted + 1, family=family, seed=seed, bridge=bridge)
        record = score(kernel, bridge, args.lengths, bounds)
        stream.emit(dict(index=accepted + 1, family=family, seed=seed, **record))
        accepted += 1
        histograms[histogram_of(bridge)] += 1
        if record["phase"] == 0:
            raise ArithmeticError("apparent zero persisted; independent audit required")
        audits = json.loads(record["audits"])
        for length_text, outcomes in audits.items():
            length = int(length_text)
            for scope in ("all", family, "structural"):
                if scope == "structural" and not record["structural_pass"]:
                    continue
                counters[(scope, length, "tested")] += 1
                for name, outcome in outcomes.items():
                    counters[(scope, length, name)] += outcome["passed"]
    if exhaustive and complete and accepted != math.comb(row.n, row.u) // row.n:
        raise ArithmeticError("enumeration cardinality failed")
    for scope, length in sorted({(scope, length) for scope, length, _ in counters}):
        summary = dict(
            n=row.n,
            u=row.u,
            exhaustive=exhaustive,
            complete=complete,
            scope=scope,
            length=length,
            tested=counters[(scope, length, "tested")],
            mechanical=counters[(scope, length, "mechanical")],
            histogram=counters[(scope, length, "histogram")],
            oracle=counters[(scope, length, "oracle")],
            histograms=len(histograms),
            largest_histogram_class=max(histograms.values(), default=0),
        )
        summary_writer.writerow(summary)
        summary_handle.flush()
    stream.event(
        "row_complete" if complete else "row_partial",
        n=row.n,
        u=row.u,
        rows=accepted,
        histograms=len(histograms),
        largest_histogram_class=max(histograms.values(), default=0),
    )
    return complete


def parse_rows(text: str) -> list[Row]:
    return [Row(*(int(value) for value in item.split(":"))) for item in text.split(",")] if text else []


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exhaustive", default="13:8,18:11,22:13")
    parser.add_argument("--rows", default="27:17,100:63,149:94,485:306,997:629")
    parser.add_argument("--samples", type=int, default=128)
    parser.add_argument("--capped", type=int, default=16)
    parser.add_argument("--seed", type=int, default=20260914)
    parser.add_argument("--lengths", default="4,8,12,16,20")
    parser.add_argument("--seconds", type=int, default=600)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.lengths = tuple(sorted({int(value) for value in args.lengths.split(",")}))
    if not args.lengths or min(args.lengths) < 1 or max(args.lengths) > 24 or args.seconds < 1:
        raise ValueError("invalid time or cylinder ceiling")
    if not 0 <= args.samples <= 512 or not 0 <= args.capped <= 64:
        raise ValueError("invalid sample ceiling")
    exhaustive = parse_rows(args.exhaustive)
    sampled = parse_rows(args.rows)
    if any(math.comb(row.n, row.u) // row.n > 30000 for row in exhaustive):
        raise ValueError("exhaustive row too large")
    if any(row.n > 1000 for row in exhaustive + sampled):
        raise ValueError("row outside local scope")
    stream = Stream(args.output, {**vars(args), "output": str(args.output), "schema": "gc-histogram-v1"})
    status = "failed"
    try:
        with (args.output / "summary.csv").open("x", newline="") as handle:
            fields = [
                "n",
                "u",
                "exhaustive",
                "complete",
                "scope",
                "length",
                "tested",
                "mechanical",
                "histogram",
                "oracle",
                "histograms",
                "largest_histogram_class",
            ]
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            handle.flush()
            status = "complete"
            # Adversarial scale controls first, then full finite calibration.
            for row, is_exhaustive in [(r, False) for r in sampled] + [(r, True) for r in exhaustive]:
                if not process_row(row, is_exhaustive, args, stream, writer, handle):
                    status = "partial"
                    break
    except BaseException:
        status = "failed"
        raise
    finally:
        stream.close(status)


if __name__ == "__main__":
    main()
