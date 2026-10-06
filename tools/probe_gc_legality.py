"""Exact certificates for small histogram transport LPs with cyclic legality."""

from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from tools.probe_dx_family_lab import Row, Stream
from tools.probe_gc_histogram import kernel_row
from tools.probe_gc_joint import legal_envelope


@dataclass
class Model:
    pairs: tuple[tuple[int, int], ...]
    eq: list[list[int]]
    eq_rhs: list[int]
    ub: list[list[int]]
    ub_rhs: list[int]
    cost: list[int]
    constant: int
    denominator: int
    fixed: dict[int, int]
    height: int
    u: int


def build_model(row: Row, histogram: tuple[int, ...], length: int, prefix: int, capped: bool) -> Model:  # noqa: C901
    """Transport equalities, expected-value adjacency and the full prefix."""
    if sum(histogram) != row.u or min(histogram) < 0 or not 0 < length < row.n:
        raise ValueError("bad histogram/window")
    bits = f"{prefix:0{length}b}"
    if len(bits) != length or bits[0] != "1":
        raise ValueError("odd-root prefix required")
    starts = [i for i, bit in enumerate(bits) if bit == "1"]
    fixed = {t: row.positions[t] - position for t, position in enumerate(starts)}
    height = len(histogram) - 1
    residual = list(histogram)
    for h in fixed.values():
        if not 0 <= h <= height:
            raise ValueError("invalid prefix height")
        residual[h] -= 1
    if min(residual) < 0:
        raise ValueError("inconsistent prefix histogram")
    caps = legal_envelope(row, fixed) if capped else (height,) * row.u
    pairs = tuple(
        (t, h) for t in range(row.u) if t not in fixed for h, count in enumerate(residual) if count and h <= caps[t]
    )
    eq, rhs = [], []
    for t in range(row.u):
        if t not in fixed:
            eq.append([int(i == t) for i, _ in pairs])
            rhs.append(1)
    for h, count in enumerate(residual):
        if count:
            eq.append([int(k == h) for _, k in pairs])
            rhs.append(count)
    values = [[(1 << (height - h)) if i == t else 0 for i, h in pairs] for t in range(row.u)]
    constants = [(1 << (height - fixed[t])) if t in fixed else 0 for t in range(row.u)]
    ub, ub_rhs = [], []
    for t in range(row.u):
        nxt = (t + 1) % row.u
        multiplier = 1 << row.increments[t]
        ub.append([a - multiplier * b for a, b in zip(values[t], values[nxt], strict=True)])
        ub_rhs.append(multiplier * constants[nxt] - constants[t])
    q = len(starts)
    if q < row.u:
        cap = row.positions[q] - length
        threshold = 1 << max(0, height - cap)
        ub.append([-a for a in values[q]])
        ub_rhs.append(constants[q] - threshold)
    weights = kernel_row(row, 0)
    cost = [-weights[t] * (1 << (height - h)) for t, h in pairs]
    constant = sum(weights[t] * constants[t] for t in range(row.u))
    return Model(pairs, eq, rhs, ub, ub_rhs, cost, constant, row.d << height, fixed, height, row.u)


def dot(a, b) -> Fraction:
    return sum((x * y for x, y in zip(a, b, strict=True)), Fraction())


def verify_primal(model: Model, values: list[Fraction]) -> bool:
    return (
        len(values) == len(model.cost)
        and all(x >= 0 for x in values)
        and all(dot(a, values) == b for a, b in zip(model.eq, model.eq_rhs, strict=True))
        and all(dot(a, values) <= b for a, b in zip(model.ub, model.ub_rhs, strict=True))
    )


def verify_dual(model: Model, eq: list[Fraction], ub: list[Fraction]) -> bool:
    if len(eq) != len(model.eq) or len(ub) != len(model.ub) or any(x > 0 for x in ub):
        return False
    return all(
        sum((a[j] * x for a, x in zip(model.eq, eq, strict=True)), Fraction())
        + sum((a[j] * x for a, x in zip(model.ub, ub, strict=True)), Fraction())
        <= c
        for j, c in enumerate(model.cost)
    )


def reconstruct(values, limit: int) -> list[Fraction]:
    return [Fraction(float(x)).limit_denominator(limit) for x in values]


def solve_model(model: Model) -> dict:
    """Numerical proposals become claims only through exact certificate checks."""
    if not model.pairs:
        if not verify_primal(model, []):
            raise ArithmeticError("empty model inconsistent")
        return dict(
            status="exact",
            lower=str(Fraction(model.constant, model.denominator)),
            upper=str(Fraction(model.constant, model.denominator)),
            primal=[],
            dual_eq=[],
            dual_ub=[],
            profile=[str(1 << (model.height - model.fixed[t])) for t in range(model.u)],
            fractional=False,
        )
    from scipy.optimize import linprog

    result = linprog(
        model.cost, A_ub=model.ub, b_ub=model.ub_rhs, A_eq=model.eq, b_eq=model.eq_rhs, bounds=(0, None), method="highs"
    )
    if not result.success:
        raise ArithmeticError(f"LP failed: {result.message}")
    primal = eq = ub = None
    for limit in (100, 10000, 1000000):
        proposed = reconstruct(result.x, limit)
        if verify_primal(model, proposed):
            primal = proposed
        proposed_eq = reconstruct(result.eqlin.marginals, limit)
        proposed_ub = reconstruct(result.ineqlin.marginals, limit)
        if verify_dual(model, proposed_eq, proposed_ub):
            eq, ub = proposed_eq, proposed_ub
        if (
            primal is not None
            and eq is not None
            and dot(model.cost, primal) == dot(model.eq_rhs, eq) + dot(model.ub_rhs, ub)
        ):
            break
    lower = (
        Fraction(model.constant, model.denominator) - dot(model.cost, primal) / model.denominator
        if primal is not None
        else None
    )
    upper = (
        (
            Fraction(model.constant, model.denominator)
            - (dot(model.eq_rhs, eq) + dot(model.ub_rhs, ub)) / model.denominator
        )
        if eq is not None
        else None
    )
    profile = None
    if primal is not None:
        profile = [
            Fraction(1 << (model.height - model.fixed[t])) if t in model.fixed else Fraction() for t in range(model.u)
        ]
        for (t, h), p in zip(model.pairs, primal, strict=True):
            profile[t] += (1 << (model.height - h)) * p
    return dict(
        status="exact" if lower is not None and lower == upper else "uncertified",
        lower=str(lower),
        upper=str(upper),
        primal=[str(x) for x in primal] if primal is not None else None,
        dual_eq=[str(x) for x in eq] if eq is not None else None,
        dual_ub=[str(x) for x in ub] if ub is not None else None,
        profile=[str(x) for x in profile] if profile is not None else None,
        fractional=any(x.denominator != 1 for x in primal) if primal is not None else None,
        numerical_objective=float(result.fun),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=600)
    args = parser.parse_args()
    stream = Stream(args.output, {k: str(v) for k, v in vars(args).items()})
    status = "failed"
    try:
        with args.input.open(newline="") as handle:
            records = list(csv.DictReader(handle))
        if len(records) != 2022:
            raise ArithmeticError("input panel count")
        records.sort(
            key=lambda r: (
                not (r["n"] == "18" and r["length"] == "8" and r["histogram"] == "[4, 4, 3]" and r["prefix"] == "248")
            )
        )
        for index, record in enumerate(records, 1):
            row = Row(int(record["n"]), int(record["u"]))
            hist = tuple(json.loads(record["histogram"]))
            for capped in (False, True):
                if time.monotonic() - stream.start > args.seconds:
                    status = "partial"
                    return
                stream.event("carrier", index=index, capped=capped, input=record)
                model = build_model(row, hist, int(record["length"]), int(record["prefix"]), capped)
                result = solve_model(model)
                lower = Fraction(result["lower"]) if result["lower"] != "None" else None
                upper = Fraction(result["upper"]) if result["upper"] != "None" else None
                legal = Fraction(record["maximum"])
                gap = lower is not None and lower > legal
                stream.emit(
                    dict(
                        index=index,
                        n=row.n,
                        u=row.u,
                        length=record["length"],
                        prefix=record["prefix"],
                        histogram=record["histogram"],
                        legal_count=record["count"],
                        legal_maximum=str(legal),
                        old_capped_maximum=record["upper"],
                        capped=capped,
                        gap=gap,
                        certificate=json.dumps(result),
                        pairs=json.dumps(model.pairs),
                    )
                )
                if upper is not None and upper < legal:
                    raise ArithmeticError("certified LP excludes known legal maximizer")
                if capped and lower is not None and lower > Fraction(record["upper"]):
                    raise ArithmeticError("capped LP exceeds old capped maximum")
                if gap and not result["fractional"]:
                    raise ArithmeticError("discrete assignment exceeds legal census")
        status = "complete"
    finally:
        stream.close(status)


if __name__ == "__main__":
    main()
