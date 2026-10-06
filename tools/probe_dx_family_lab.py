"""Exact row thresholds and legal controls for the DX family laboratory."""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
import threading
import time
from dataclasses import dataclass
from fractions import Fraction
from functools import cached_property
from pathlib import Path
from typing import Any


def ceil_fraction(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def power_threshold(value: Fraction) -> int:
    if value <= 0:
        raise ValueError("positive threshold required")
    exponent = max(1, value.numerator.bit_length() - value.denominator.bit_length())
    while 2**exponent < value:
        exponent += 1
    return exponent


@dataclass(frozen=True)
class Row:
    n: int
    u: int

    def __post_init__(self) -> None:
        if not 0 < self.n - self.u < self.u or math.gcd(self.n, self.u) != 1:
            raise ValueError("positive coprime bridge row required")
        if self.d <= 1:
            raise ValueError("D > 1 required")

    @property
    def z(self) -> int:
        return self.n - self.u

    @cached_property
    def d(self) -> int:
        return (1 << self.n) - 3**self.u

    @cached_property
    def positions(self) -> tuple[int, ...]:
        return tuple(t * self.n // self.u for t in range(self.u))

    @cached_property
    def increments(self) -> tuple[int, ...]:
        return tuple((t + 1) * self.z // self.u - t * self.z // self.u for t in range(self.u))

    @cached_property
    def rho_mech(self) -> int:
        rho = 0
        for position in self.positions:
            rho = 3 * rho + (1 << position)
        return rho

    @cached_property
    def root(self) -> Fraction:
        return Fraction(self.rho_mech, self.d)


def thresholds(row: Row) -> dict[str, Any]:
    """Optimize all eligible S124/S126 windows, using exact rational arithmetic."""
    root = row.root
    eligible_k = [k for k in range(1, row.u) if Fraction(1 << (k * row.n // row.u)) >= 2 * root]
    eligible_ell = [ell for ell in range(1, row.n) if Fraction(1 << ell) >= 6 * root + Fraction(1, 2)]
    k = min(eligible_k, default=None)
    ell = min(eligible_ell, default=None)
    support_floor = max((ceil_fraction(Fraction(row.u, x + 1)) - 1 for x in eligible_k), default=0)
    c_floor = max((ceil_fraction(Fraction(row.n - x - 1, 2 * x - 1)) for x in eligible_ell), default=0)
    delta = Fraction(row.d, 3**row.u)
    # Necessary x_L >= 1 plus the strict S125.2 inequality.
    arch_support_upper = ceil_fraction(12 * delta * (root - 1)) - 1
    tau = (row.u + row.z - 1) // row.z
    support_upper = min(row.u - tau, arch_support_upper)
    c_max = min(row.z - 1, (row.u - tau + 1) // 2, support_upper)
    j_floor = int(Fraction(support_floor, 48) / delta)
    j_max = (int(root) - 1) // 4

    def feasible_c(require_h1: bool) -> list[int]:
        values = []
        for c in range(1, c_max + 1):
            lower = max(c, support_floor, row.u - k - 1 - k * c if k else 0)
            upper = min(support_upper, row.u - tau - c + 1)
            if lower <= upper and (not require_h1 or c >= c_floor) and j_floor <= j_max:
                values.append(c)
        return values

    h1 = feasible_c(True)
    unrestricted = feasible_c(False)
    return dict(
        n=row.n,
        u=row.u,
        z=row.z,
        D=str(row.d),
        rho_mech=str(row.rho_mech),
        root_num=str(root.numerator),
        root_den=str(root.denominator),
        root_floor=int(root),
        k=k,
        eligible_k_count=len(eligible_k),
        ell=ell,
        eligible_ell_count=len(eligible_ell),
        support_floor=support_floor,
        support_upper=support_upper,
        h1_component_floor=max(1, c_floor),
        component_upper=c_max,
        h1_relaxed_min=min(h1, default=None),
        h1_relaxed_count=len(h1),
        unrestricted_relaxed_min=min(unrestricted, default=None),
        unrestricted_relaxed_count=len(unrestricted),
        s126_incremental_components=len(set(unrestricted) - set(h1)),
        nowrap_excluded=support_floor - 1 >= 48 * delta,
        rung_floor=j_floor,
        rung_upper=j_max,
    )


def row_panel(n_min: int, n_max: int):
    """Certify ceil(u log2 3) by integer bit length; mark upper-error records."""
    if not 2 <= n_min <= n_max <= 100_000:
        raise ValueError("require 2 <= n_min <= n_max <= 100000")
    ternary, best = 1, None
    for u in range(1, n_max):
        ternary *= 3
        n = ternary.bit_length()
        expansion = Fraction(1 << n, ternary)
        record = best is None or expansion < best
        if record:
            best = expansion
        if n > n_max:
            break
        if n >= n_min and 0 < n - u < u and math.gcd(n, u) == 1 and (1 << n) - ternary > 1:
            yield Row(n, u), record


def validate_bridge(row: Row, bridge: tuple[int, ...]) -> None:
    if len(bridge) != row.u + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge dimensions/endpoints invalid")
    if any(h < 0 for h in bridge) or any(bridge[t + 1] > bridge[t] + row.increments[t] for t in range(row.u)):
        raise ValueError("bridge is not legal")


def sparse_holes(row: Row, components: int, seed: int | None) -> tuple[int, ...]:
    """Dense height-one support with nonadjacent allowed holes; no phase claim."""
    if row.z * 2 <= row.u or components < 1:
        raise ValueError("construction requires z/u > 1/2 and positive components")
    pools = [[r for r in range(3, row.u - 1) if r % 2 == parity and row.increments[r]] for parity in (0, 1)]
    pool = max(pools, key=len)
    if components - 1 > len(pool):
        raise ValueError("declared hole capacity exceeded")
    holes = pool[: components - 1] if seed is None else random.Random(seed).sample(pool, components - 1)
    result = tuple(0 if t < 2 or t == row.u or t in holes else 1 for t in range(row.u + 1))
    validate_bridge(row, result)
    return result


def random_bridge(row: Row, cap: int, seed: int) -> tuple[int, ...]:
    if cap < 1:
        raise ValueError("positive height cap required")
    rng = random.Random(seed)
    result = [0]
    for t in range(1, row.u):
        upper = min(cap, result[-1] + row.increments[t - 1])
        result.append(upper if rng.random() < 0.8 else rng.randrange(upper + 1))
    result.append(0)
    validate_bridge(row, tuple(result))
    return tuple(result)


def canonical_bridge_from_gaps(row: Row, gaps: tuple[int, ...]) -> tuple[int, ...]:
    if len(gaps) != row.u or min(gaps) < 0 or sum(gaps) != row.z:
        raise ValueError("invalid composition")
    prefix = 0
    walks = []
    for t, gap in enumerate(gaps):
        walks.append(row.u * prefix - t * row.z)
        prefix += gap
    root = max(range(row.u), key=walks.__getitem__)
    rotated = gaps[root:] + gaps[:root]
    prefix = 0
    bridge = [0]
    for t, gap in enumerate(rotated, start=1):
        prefix += gap
        bridge.append(t * row.z // row.u - prefix)
    result = tuple(bridge)
    validate_bridge(row, result)
    return result


def uniform_bridge(row: Row, seed: int) -> tuple[int, ...]:
    """Uniform weak composition followed by its unique coprime canonical root."""
    cuts = [0, *sorted(random.Random(seed).sample(range(1, row.n), row.u - 1)), row.n]
    gaps = tuple(cuts[t + 1] - cuts[t] - 1 for t in range(row.u))
    return canonical_bridge_from_gaps(row, gaps)


def word_from_bridge(row: Row, bridge: tuple[int, ...]) -> tuple[int, ...]:
    validate_bridge(row, bridge)
    word = [0] * row.n
    for t, p in enumerate(row.positions):
        word[p - bridge[t]] = 1
    if sum(word) != row.u:
        raise ArithmeticError("one-position collision")
    return tuple(word)


def factor_count(word: tuple[int, ...], length: int) -> int:
    """Exact cyclic length-l factor count using integer rolling windows."""
    return len(set(factor_values(word, length)))


def factor_values(word: tuple[int, ...], length: int) -> list[int]:
    """Cyclic windows in physical-start order."""
    if not word or not 1 <= length <= len(word):
        raise ValueError("invalid factor length")
    window = 0
    for bit in word[:length]:
        window = (window << 1) | bit
    values = [window]
    mask = (1 << length) - 1
    for t in range(1, len(word)):
        window = ((window << 1) & mask) | word[(t + length - 1) % len(word)]
        values.append(window)
    return values


def localized_factor_test(row: Row, bridge: tuple[int, ...]) -> dict[str, Any]:
    """S105 odd-state ceilings restricted to low-height starting sites."""
    word = word_from_bridge(row, bridge)
    base = power_threshold(2 * row.root)
    tested = 0
    for height in sorted(set(bridge[:-1])):
        length = base + height
        if length >= row.n:
            break
        tested += 1
        windows = factor_values(word, length)
        seen: dict[int, int] = {}
        for t in range(row.u):
            if bridge[t] > height:
                continue
            value = windows[row.positions[t] - bridge[t]]
            if value in seen:
                return dict(
                    local_reject=True,
                    local_h=height,
                    local_ell=length,
                    local_t1=seen[value],
                    local_t2=t,
                    local_levels=tested,
                )
            seen[value] = t
    return dict(local_reject=False, local_h=None, local_ell=None, local_t1=None, local_t2=None, local_levels=tested)


def bridge_score(row: Row, bridge: tuple[int, ...], bounds: dict[str, Any]) -> dict[str, Any]:
    word = word_from_bridge(row, bridge)
    rho = 0
    for t, p in enumerate(row.positions):
        rho = 3 * rho + (1 << (p - bridge[t]))
    sigma = sum(h > 0 for h in bridge[:-1])
    c = sum(bridge[t] == 0 and bridge[t + 1] > 0 for t in range(row.u))
    height = max(bridge)
    k = bounds["k"]
    packing_slack = sigma + k * c - (row.u - k - 1) if k else None
    support_slack = sigma - bounds["support_floor"]
    component_slack = c - bounds["h1_component_floor"] if height == 1 else None
    scalar_reject = bool(
        rho < row.d
        or support_slack < 0
        or (packing_slack is not None and packing_slack < 0)
        or (component_slack is not None and component_slack < 0)
    )
    exponent = power_threshold(3 * 2**height * row.root + Fraction(1, 2))
    ell = exponent if exponent < row.n else None
    factors = factor_count(word, ell) if ell else None
    factor_reject = factors is not None and factors < row.n
    if height == 1 and ell and factors > ell + 1 + c * (2 * ell - 1):
        raise ArithmeticError("S126 factor envelope violated")
    loss = row.rho_mech - rho
    if loss % 4:
        raise ArithmeticError("nonintegral ideal mass")
    mass = loss // 4
    bottom = [
        ((1 << row.positions[t]) * 3 ** (row.u - 1 - t)) // 8
        for t in range(1, row.u)
        if bridge[t] and (t * row.z) % row.u < row.z
    ]
    exposure = mass - min(bottom) if bottom else 0
    if sigma and not 12 * loss > sigma * 3**row.u:
        raise ArithmeticError("S125 loss bound violated")
    return dict(
        n=row.n,
        u=row.u,
        bridge=json.dumps(bridge),
        height=height,
        support=sigma,
        components=c,
        packing_slack=packing_slack,
        support_slack=support_slack,
        component_slack=component_slack,
        scalar_reject=scalar_reject,
        factor_ell=ell,
        distinct_factors=factors,
        factor_reject=factor_reject,
        factor_firing=ell is not None,
        joint_reject=scalar_reject or factor_reject,
        exposure_ge_D=exposure >= row.d,
        mass_rung=mass // row.d,
        rho=str(rho),
        residue=str(rho % row.d),
        integral_zero=rho % row.d == 0,
    )


def controls(row: Row, bounds: dict[str, Any], samples: int, seed: int):
    yield "mechanical", 0, tuple(0 for _ in range(row.u + 1))
    for cap in (1, 2, 4, 8, 16):
        yield f"cap_{cap}", 0, tuple(min(cap, t * row.z // row.u) if t < row.u else 0 for t in range(row.u + 1))
    yield "maximal", 0, tuple(t * row.z // row.u if t < row.u else 0 for t in range(row.u + 1))
    capacity = max(sum(r % 2 == parity and row.increments[r] for r in range(3, row.u - 1)) for parity in (0, 1)) + 1
    for c in sorted(
        {
            1,
            max(1, bounds["h1_component_floor"] - 1),
            bounds["h1_component_floor"],
            bounds["h1_component_floor"] + 1,
            capacity,
        }
    ):
        if c > capacity:
            continue
        yield f"holes_c{c}", -1, sparse_holes(row, c, None)
        for sample in range(samples):
            local_seed = seed + row.n * 100_000 + c * 100 + sample
            yield f"holes_c{c}", local_seed, sparse_holes(row, c, local_seed)
    for cap in (1, 2, 4, 8, 16):
        for sample in range(samples):
            local_seed = seed + row.n * 100_000 + cap * 1000 + sample
            yield f"random_cap_{cap}", local_seed, random_bridge(row, cap, local_seed)


class Stream:
    """Exclusive outputs and a durable heartbeat even during one slow record."""

    def __init__(self, base: Path, args: dict[str, Any]):
        base.mkdir(parents=True, exist_ok=True)
        self.data = (base / "rows.csv").open("x", newline="")
        self.events = (base / "events.jsonl").open("x")
        self.lock = threading.Lock()
        self.stop = threading.Event()
        self.count = 0
        self.start = time.monotonic()
        self.writer: csv.DictWriter | None = None
        self.event("start", args=args, argv=sys.argv)
        self.thread = threading.Thread(target=self.heartbeat, daemon=True)
        self.thread.start()

    def event(self, kind: str, **extra: Any) -> None:
        with self.lock:
            record = dict(kind=kind, accepted=self.count, elapsed=round(time.monotonic() - self.start, 3), **extra)
            self.events.write(json.dumps(record) + "\n")
            self.events.flush()
            print(json.dumps(record), flush=True)

    def heartbeat(self) -> None:
        while not self.stop.wait(3):
            self.event("heartbeat")

    def emit(self, record: dict[str, Any]) -> None:
        if self.writer is None:
            self.writer = csv.DictWriter(self.data, fieldnames=list(record))
            self.writer.writeheader()
        self.writer.writerow(record)
        self.data.flush()
        self.count += 1

    def close(self, status: str) -> None:
        self.stop.set()
        self.thread.join()
        self.event(status)
        self.data.close()
        self.events.close()


def main() -> None:  # noqa: C901 -- explicit preregistered phases and stop dispositions
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--n-min", type=int, default=100)
    parser.add_argument("--n-max", type=int, default=1000)
    parser.add_argument("--seconds", type=int, default=600)
    parser.add_argument("--mode", choices=("thresholds", "controls", "localized"), default="thresholds")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--with-local", action="store_true")
    parser.add_argument("--record-comparisons", action="store_true")
    parser.add_argument("--uniform-only", action="store_true")
    parser.add_argument("--rows", default="")
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--seed", type=int, default=20260912)
    args = parser.parse_args()
    run = Stream(args.output, {k: str(v) for k, v in vars(args).items()})
    status = "complete"
    try:
        if args.mode == "localized":
            if args.input is None:
                raise ValueError("localized replay requires --input")
            with args.input.open() as source:
                for old in csv.DictReader(source):
                    if time.monotonic() - run.start >= args.seconds:
                        status = "time_limit"
                        break
                    row = Row(int(old["n"]), int(old["u"]))
                    local = localized_factor_test(row, tuple(json.loads(old["bridge"])))
                    run.emit(
                        dict(**old, **local, strengthened_reject=old["joint_reject"] == "True" or local["local_reject"])
                    )
            return
        panel = (
            [(Row(*(int(v) for v in pair.split(":"))), False) for pair in args.rows.split(",")]
            if args.rows
            else row_panel(args.n_min, args.n_max)
        )
        if args.record_comparisons:
            population = list(panel)
            chosen = {}
            for i, (row, record) in enumerate(population):
                if record:
                    chosen[row.u] = (row, record)
                    for control, flag in population[i + 1 :]:
                        if not flag:
                            chosen[control.u] = (control, flag)
                            break
            panel = [chosen[u] for u in sorted(chosen)]
        for row, record in panel:
            if time.monotonic() - run.start >= args.seconds:
                status = "time_limit"
                break
            bounds = thresholds(row)
            if args.mode == "thresholds":
                run.emit(dict(**bounds, upper_error_record=record))
            else:
                population = (
                    (
                        (
                            "uniform_legal",
                            args.seed + row.n * 100000 + i,
                            uniform_bridge(row, args.seed + row.n * 100000 + i),
                        )
                        for i in range(args.samples)
                    )
                    if args.uniform_only
                    else controls(row, bounds, args.samples, args.seed)
                )
                for family, seed, bridge in population:
                    if time.monotonic() - run.start >= args.seconds:
                        status = "time_limit"
                        break
                    result = bridge_score(row, bridge, bounds)
                    if args.with_local:
                        local = localized_factor_test(row, bridge)
                        result.update(**local, strengthened_reject=result["joint_reject"] or local["local_reject"])
                    run.emit(dict(**result, family=family, seed=seed))
                    if result["integral_zero"]:
                        raise ArithmeticError("unexpected integral zero: audit preserved witness")
                run.event("control_row", n=row.n, u=row.u)
            if run.count % 25 == 0:
                run.event("rows", n=row.n, u=row.u)
    except BaseException:
        status = "failed"
        raise
    finally:
        run.close(status)


if __name__ == "__main__":
    main()
