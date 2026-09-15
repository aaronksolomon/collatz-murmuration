"""Anchored histogram support cuts and exact small-carrier calibration."""

from __future__ import annotations

import argparse
import csv
import heapq
import json
import math
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from tools.probe_dx_family_lab import Row, Stream, factor_values, word_from_bridge
from tools.probe_dx_small_atlas import cylinder
from tools.probe_eis_collision_circuits import iter_legal_bridges
from tools.probe_gc_histogram import capacity_audit, histogram_of, kernel_row, odd_numerators


def anchored_support(
    weights: tuple[int, ...],
    histogram: tuple[int, ...],
    anchors: dict[int, int],
    ceilings: tuple[int, ...] | None = None,
) -> int:
    """Maximum sum weights[i]*2**(H-height[i]), allowing residual permutations."""
    if not histogram or min(histogram) < 0 or sum(histogram) != len(weights):
        raise ValueError("invalid histogram")
    height = len(histogram) - 1
    counts = list(histogram)
    total = 0
    for index, h in anchors.items():
        if not 0 <= index < len(weights) or not 0 <= h <= height:
            raise ValueError("invalid anchor")
        counts[h] -= 1
        if counts[h] < 0:
            raise ValueError("anchors exceed histogram")
        total += weights[index] << (height - h)
    if ceilings is not None:
        if len(ceilings) != len(weights) or any(h > ceilings[i] for i, h in anchors.items()):
            raise ValueError("inconsistent ceilings")
        return total + capped_support(weights, tuple(counts), set(anchors), ceilings)
    remaining = sorted(w for i, w in enumerate(weights) if i not in anchors)
    start = 0
    for h in range(height, -1, -1):
        stop = start + counts[h]
        total += sum(remaining[start:stop]) << (height - h)
        start = stop
    return total


def capped_support(
    weights: tuple[int, ...], counts: tuple[int, ...], fixed: set[int], ceilings: tuple[int, ...]
) -> int:
    """Descending-height greedy optimum for nested eligible position sets."""
    slots = sorted(((ceilings[i], w) for i, w in enumerate(weights) if i not in fixed), reverse=True)
    available = []
    index, total = 0, 0
    for h in range(len(counts) - 1, -1, -1):
        while index < len(slots) and slots[index][0] >= h:
            heapq.heappush(available, slots[index][1])
            index += 1
        for _ in range(counts[h]):
            if not available:
                raise ValueError("histogram cannot fit ceilings")
            total += heapq.heappop(available) << (len(counts) - 1 - h)
    return total


def relaxed_size(histogram: tuple[int, ...], anchors: dict[int, int]) -> tuple[int, int]:
    """Permutation count/dimension; explicitly not legal completion counts."""
    counts = list(histogram)
    for h in anchors.values():
        counts[h] -= 1
    if min(counts) < 0:
        raise ValueError("inconsistent anchors")
    free = sum(counts)
    size = math.factorial(free) // math.prod(math.factorial(c) for c in counts)
    return size, free - 1 if sum(c > 0 for c in counts) > 1 else 0


def phase_weights(row: Row) -> tuple[tuple[int, ...], ...]:
    result = []
    for t in range(row.u):
        cyclic = kernel_row(row, t)
        result.append(tuple(cyclic[(i - t) % row.u] for i in range(row.u)))
    return tuple(result)


def window_anchors(row: Row, bridge: tuple[int, ...], phase: int, length: int) -> dict[int, int]:
    """Known root plus odd starts inside the physical forward window."""
    if not 0 <= phase < row.u or not 0 < length < row.n:
        raise ValueError("invalid phase/window")
    starts = tuple(row.positions[t] - bridge[t] for t in range(row.u))
    return {i: bridge[i] for i in range(row.u) if i == 0 or (starts[i] - starts[phase]) % row.n < length}


def legal_envelope(row: Row, anchors: dict[int, int]) -> tuple[int, ...]:
    """All forward consequences of anchored heights, including cyclic arcs."""
    if not anchors or any(not 0 <= i < row.u or h < 0 for i, h in anchors.items()):
        raise ValueError("nonempty valid anchor set required")
    best = min(h - a * row.z // row.u + row.z for a, h in anchors.items())
    result = []
    for i in range(row.u):
        prefix = i * row.z // row.u
        if i in anchors:
            best = min(best, anchors[i] - prefix)
        result.append(prefix + best)
    return tuple(result)


def joint_audit(row: Row, record: dict[str, str], length: int, matrix: tuple, envelope: bool = False) -> dict:  # noqa: C901
    """Compare all three declared support relaxations with explicit invariant checks."""
    bridge = tuple(json.loads(record["bridge"]))
    hist = histogram_of(bridge)
    denominator = row.d << (len(hist) - 1)
    actual = odd_numerators(row, bridge)
    word = word_from_bridge(row, bridge)
    anchors = [window_anchors(row, bridge, t, length) for t in range(row.u)]
    caps = tuple(
        (
            anchored_support(matrix[t], hist, anchors[t], legal_envelope(row, anchors[t]) if envelope else None)
            << bridge[t]
        )
        // denominator
        for t in range(row.u)
    )
    old_caps = json.loads(record["histogram_caps"])
    if any(actual[t] // row.d > caps[t] or caps[t] > old_caps[t] for t in range(row.u)):
        raise ArithmeticError("conditioned ceiling ordering")
    marginal = capacity_audit(row, bridge, word, length, caps)
    windows = factor_values(word, length)
    groups = defaultdict(list)
    for t in range(row.u):
        groups[windows[row.positions[t] - bridge[t]]].append(t)
    results = {mode: dict(passed=True, witness=None, minimum_slack=None) for mode in ("free", "sites", "windows")}
    cuts = 0
    for pattern, members in sorted(groups.items()):
        members.sort(key=lambda t: (caps[t], t))
        weights = [0] * row.u
        site_anchors = {0: 0}
        union_anchors = {0: 0}
        actual_sum = 0
        residue = cylinder(length, pattern)[0] or (1 << length)
        for q, t in enumerate(members, 1):
            cuts += 1
            for i, value in enumerate(matrix[t]):
                weights[i] += value << bridge[t]
            site_anchors[t] = bridge[t]
            union_anchors.update(anchors[t])
            actual_sum += actual[t]
            demand = q * residue + (1 << length) * q * (q - 1) // 2
            previous = None
            for mode, fixed in (("free", {}), ("sites", site_anchors), ("windows", union_anchors)):
                upper = anchored_support(
                    tuple(weights),
                    hist,
                    fixed,
                    legal_envelope(row, fixed) if envelope and fixed else None,
                )
                if upper < actual_sum << (len(hist) - 1) or (previous is not None and upper > previous):
                    raise ArithmeticError("joint support/conditioning ordering")
                previous = upper
                slack = Fraction(upper, denominator) - demand
                outcome = results[mode]
                if outcome["minimum_slack"] is None or slack < outcome["minimum_slack"]:
                    outcome["minimum_slack"] = slack
                if slack < 0 and outcome["passed"]:
                    count, dimension = relaxed_size(hist, fixed)
                    outcome.update(
                        passed=False,
                        witness=dict(
                            pattern=pattern,
                            sites=members[:q],
                            anchors=fixed.copy(),
                            demand=demand,
                            upper=str(Fraction(upper, denominator)),
                            relaxed_count=str(count),
                            relaxed_dimension=dimension,
                        ),
                    )
    for outcome in results.values():
        outcome["minimum_slack"] = str(outcome["minimum_slack"])
    return dict(
        n=row.n,
        u=row.u,
        length=length,
        index=record["index"],
        seed=record["seed"],
        bridge=record["bridge"],
        histogram=record["histogram"],
        oracle_pass=json.loads(record["audits"])[str(length)]["oracle"]["passed"],
        marginal=json.dumps(marginal),
        caps=json.dumps(caps),
        cuts=cuts,
        joint=json.dumps(results),
    )


def calibration(base: Path, stream: Stream, deadline: float, envelope: bool = False) -> bool:  # noqa: C901
    """Census carriers with explicit consistency, cardinality and timeout branches."""
    fields = (
        "n",
        "u",
        "length",
        "histogram",
        "prefix",
        "count",
        "maximum",
        "upper",
        "relaxed_count",
        "relaxed_dimension",
        "anchors",
        "maximizer",
    )
    with (
        (base / "members.csv").open("x", newline="") as members_file,
        (base / "carriers.csv").open("x", newline="") as out,
    ):
        mw = csv.DictWriter(members_file, fieldnames=("n", "u", "index", "bridge", "rho"))
        cw = csv.DictWriter(out, fieldnames=fields)
        mw.writeheader()
        cw.writeheader()
        for n, u in ((13, 8), (18, 11)):
            row = Row(n, u)
            weights = kernel_row(row, 0)
            classes = {}
            count = 0
            for count, bridge in enumerate(iter_legal_bridges(u, n - u), 1):
                if time.monotonic() > deadline:
                    stream.event("calibration_partial", n=n, u=u, members=count - 1)
                    return False
                hist = histogram_of(bridge)
                word = word_from_bridge(row, bridge)
                rho = odd_numerators(row, bridge)[0]
                mw.writerow(dict(n=n, u=u, index=count, bridge=json.dumps(bridge), rho=rho))
                members_file.flush()
                for length in (2, 4, 6, 8):
                    prefix = factor_values(word, length)[0]
                    key = (length, hist, prefix)
                    fixed = window_anchors(row, bridge, 0, length)
                    upper = Fraction(
                        anchored_support(weights, hist, fixed, legal_envelope(row, fixed) if envelope else None),
                        row.d << (len(hist) - 1),
                    )
                    exact = Fraction(rho, row.d)
                    if exact > upper:
                        raise ArithmeticError("calibration bound failed")
                    if key not in classes:
                        size, dimension = relaxed_size(hist, fixed)
                        classes[key] = dict(
                            n=n,
                            u=u,
                            length=length,
                            histogram=json.dumps(hist),
                            prefix=prefix,
                            count=0,
                            maximum=exact,
                            upper=upper,
                            relaxed_count=size,
                            relaxed_dimension=dimension,
                            anchors=json.dumps(fixed),
                            maximizer=json.dumps(bridge),
                        )
                    item = classes[key]
                    if item["upper"] != upper or item["anchors"] != json.dumps(fixed):
                        raise ArithmeticError("carrier fails to determine anchor bound")
                    item["count"] += 1
                    if exact > item["maximum"]:
                        item["maximum"] = exact
                        item["maximizer"] = json.dumps(bridge)
            if count != math.comb(n, u) // n:
                raise ArithmeticError("calibration census count")
            for item in classes.values():
                cw.writerow(item)
                out.flush()
            stream.event("calibration_complete", n=n, u=u, members=count, classes=len(classes))
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=600)
    parser.add_argument("--envelope", action="store_true")
    args = parser.parse_args()
    stream = Stream(args.output, {k: str(v) for k, v in vars(args).items()})
    status = "failed"
    try:
        deadline = time.monotonic() + args.seconds
        strata = {(100, 63): 4, (149, 94): 8, (485, 306): 12, (997, 629): 8}
        selected = []
        with args.input.open(newline="") as handle:
            for record in csv.DictReader(handle):
                key = (int(record["n"]), int(record["u"]))
                if key not in strata or record["structural_pass"] != "True":
                    continue
                if json.loads(record["audits"])[str(strata[key])]["histogram"]["passed"]:
                    selected.append(record)
        counts = Counter((int(r["n"]), int(r["u"])) for r in selected)
        stream.event("selected", counts={str(k): v for k, v in counts.items()})
        if counts != Counter({(100, 63): 44, (149, 94): 106, (485, 306): 114, (997, 629): 7}):
            raise ArithmeticError("preregistered selection mismatch")
        previous = None
        for record in selected:
            if time.monotonic() > deadline:
                status = "partial"
                return
            key = (int(record["n"]), int(record["u"]))
            if key != previous:
                row = Row(*key)
                matrix = phase_weights(row)
                previous = key
            stream.event("candidate", n=row.n, u=row.u, index=record["index"], bridge=json.loads(record["bridge"]))
            stream.emit(joint_audit(row, record, strata[key], matrix, args.envelope))
        status = "complete" if calibration(args.output, stream, deadline, args.envelope) else "partial"
    finally:
        stream.close(status)


if __name__ == "__main__":
    main()
