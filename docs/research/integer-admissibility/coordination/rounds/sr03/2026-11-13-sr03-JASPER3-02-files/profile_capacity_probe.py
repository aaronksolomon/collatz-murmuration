"""Fixed 49-variable SR03 profile projection; see preregistered run.md."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import signal
import sys
import threading
import time
from fractions import Fraction
from typing import Any

ROOT = Path(__file__).resolve().parent
U = 6597
CAPS = (915263, 895675)
TYPES = [(a, b, ell) for a in (0, 1) for b in (0, 1) for ell in range(1, 13)]
START = time.monotonic()
STOP_HEARTBEAT = threading.Event()
LOG_LOCK = threading.Lock()


def event(kind: str, **data: Any) -> None:
    record = {"event": kind, "elapsed_seconds": time.monotonic() - START, **data}
    line = json.dumps(record, sort_keys=True)
    with LOG_LOCK:
        with (ROOT / "profile_capacity_progress.jsonl").open("a") as stream:
            stream.write(line + "\n")
            stream.flush()
        print(line, flush=True)


def heartbeat() -> None:
    while not STOP_HEARTBEAT.wait(3):
        event("heartbeat")


def checkpoint(result: dict[str, Any]) -> None:
    temp = ROOT / "profile_capacity_results.partial.json"
    temp.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    temp.replace(ROOT / "profile_capacity_results.json")


def strict_integer(value: Fraction) -> int:
    return (value.numerator - 1) // value.denominator


def build_model(m: int) -> dict[str, Any]:
    names: list[str] = []
    rows: list[list[int]] = []
    bounds: list[int] = []
    capacities: dict[str, int] = {}

    def add(name: str, row: list[int], rhs: int) -> None:
        names.append(name)
        rows.append(row)
        bounds.append(rhs)
        capacities[name] = rhs

    for j in range(1, 12):
        choices = (
            Fraction(m, 3 ** (j + 1)) + Fraction(4 * (j + 1), 3),
            Fraction(m, 4 * 3**j) + 2 * (j + 1),
            Fraction(8 * m + 1, 36 * 3**j) + 2 * j + Fraction(7, 3),
        )
        add(f"L{j}", [max(ell - j, 0) for a, b, ell in TYPES] + [0],
            min(map(strict_integer, choices)))
        cap_w = Fraction(58 * m - 11, 432 * 3**j) + 4 * (j + 3)
        add(f"W{j}", [max(ell - j, 0) - b * int(ell > j)
                     for a, b, ell in TYPES] + [0], strict_integer(cap_w))
    for r in range(1, 13):
        cap_e = Fraction(8 * m + 1, 36 * 3 ** (r + 1)) + 2 * r + Fraction(7, 3)
        add(f"E{r}", [(1 - a) * int(ell >= r) for a, b, ell in TYPES] + [0],
            strict_integer(cap_e))
    add("q_positive", [-1] * 48 + [0], -1)
    return {
        "names": names, "A": rows, "rhs": bounds, "capacities": capacities,
        "eq_names": ["total", "flow"],
        "E": [[ell + 1 + b for a, b, ell in TYPES] + [1],
              [b - a for a, b, ell in TYPES] + [0]],
        "f": [U, 0],
        "cost": [1 + b for a, b, ell in TYPES] + [1],
    }


def dot(a: list[Any], b: list[Any]) -> Any:
    return sum(x * y for x, y in zip(a, b, strict=True))


def verify_dual(model: dict[str, Any], lam: list[Fraction],
                nu: list[Fraction]) -> dict[str, Any] | None:
    if any(x > 0 for x in lam):
        return None
    slack = []
    for j, cost in enumerate(model["cost"]):
        lhs = sum(lam[i] * row[j] for i, row in enumerate(model["A"]))
        lhs += sum(nu[i] * row[j] for i, row in enumerate(model["E"]))
        slack.append(Fraction(cost) - lhs)
    if min(slack) < 0:
        return None
    value = dot(lam, model["rhs"]) + dot(nu, model["f"])
    return {
        "lambda": {name: str(v) for name, v in zip(model["names"], lam, strict=True) if v},
        "nu": {name: str(v) for name, v in zip(model["eq_names"], nu, strict=True) if v},
        "lower_bound": str(value),
        "integer_floor": -((-value.numerator) // value.denominator),
        "coefficient_slack": [str(v) for v in slack],
    }


def recover_dual(model: dict[str, Any], result: Any) -> dict[str, Any] | None:
    lam = [Fraction(float(v)).limit_denominator(1_000_000)
           for v in result.ineqlin.marginals]
    nu = [Fraction(float(v)).limit_denominator(1_000_000)
          for v in result.eqlin.marginals]
    direct = verify_dual(model, lam, nu)
    if direct is not None:
        direct["recovery"] = "rationalized_solver_dual"
        return direct
    # The one preregistered repair: exact active support equations.
    import sympy

    support_l = [i for i, v in enumerate(result.ineqlin.marginals) if abs(v) > 1e-8]
    support_n = [i for i, v in enumerate(result.eqlin.marginals) if abs(v) > 1e-8]
    positive_x = [j for j, v in enumerate(result.x) if v > 1e-8]
    mat = [[model["A"][i][j] for i in support_l]
           + [model["E"][i][j] for i in support_n] for j in positive_x]
    target = [model["cost"][j] for j in positive_x]
    sol = sympy.linsolve((sympy.Matrix(mat), sympy.Matrix(target)))
    if sol is sympy.EmptySet or not sol:
        return None
    candidate = next(iter(sol))
    symbols = set().union(*(v.free_symbols for v in candidate))
    values = [Fraction(str(v.subs({s: 0 for s in symbols}))) for v in candidate]
    lam = [Fraction(0)] * len(model["A"])
    nu = [Fraction(0)] * len(model["E"])
    for i, v in zip(support_l, values[:len(support_l)], strict=True):
        lam[i] = v
    for i, v in zip(support_n, values[len(support_l):], strict=True):
        nu[i] = v
    exact = verify_dual(model, lam, nu)
    if exact is not None:
        exact["recovery"] = "exact_active_support_equations"
    return exact


def cyclic_witness(model: dict[str, Any], values: list[int], case: str) -> dict[str, Any]:
    if any(v < 0 for v in values) or len(values) != 49:
        raise ValueError("Invalid nonnegative integral count vector")
    if any(dot(row, values) > rhs for row, rhs in zip(model["A"], model["rhs"], strict=True)):
        raise ValueError("Capacity violation")
    if any(dot(row, values) != rhs for row, rhs in zip(model["E"], model["f"], strict=True)):
        raise ValueError("Equality violation")
    adjacency: dict[int, list[int]] = {0: [], 1: []}
    for j, (a, b, ell) in enumerate(TYPES):
        adjacency[a].extend([j] * values[j])
    start = 0 if adjacency[0] else 1
    stack: list[tuple[int, int | None]] = [(start, None)]
    reversed_order = []
    while stack:
        vertex = stack[-1][0]
        if adjacency[vertex]:
            edge = adjacency[vertex].pop()
            stack.append((TYPES[edge][1], edge))
        else:
            _, edge = stack.pop()
            if edge is not None:
                reversed_order.append(edge)
    order = list(reversed(reversed_order))
    if len(order) != sum(values[:-1]):
        raise ValueError("Disconnected histogram: no single Euler circuit")
    for i, edge in enumerate(order):
        if TYPES[edge][1] != TYPES[order[(i + 1) % len(order)]][0]:
            raise ValueError("Cyclic boundary mismatch")
    extra_pos = next((i for i, j in enumerate(order) if TYPES[j][1]), None)
    if values[-1] and extra_pos is None:
        raise ValueError("High excess with no nonsingleton block")
    if case == "singleton" and (values[-1] or any(values[j] for j, (a, b, ell) in enumerate(TYPES) if a or b)):
        raise ValueError("Singleton case violation")
    if case == "nonsingleton" and any(values[j] for j, (a, b, ell) in enumerate(TYPES) if (a, b) != (1, 1)):
        raise ValueError("Nonsingleton case violation")
    if case == "mixed" and sum(values[j] for j, (a, b, ell) in enumerate(TYPES) if (a, b) == (0, 1)) < 1:
        raise ValueError("Mixed case disconnected")
    return {
        "counts": values,
        "nonzero": [{"a": a, "b": b, "ell": ell, "count": values[j]}
                    for j, (a, b, ell) in enumerate(TYPES) if values[j]],
        "R": values[-1], "q": len(order), "h": dot(model["cost"], values),
        "edge_order": order, "extra_high_edge_position": extra_pos,
        "observables": {name: dot(row, values) for name, row in zip(model["names"], model["A"], strict=True)},
    }


def main() -> None:
    import numpy as np
    import scipy
    from scipy.optimize import Bounds, LinearConstraint, linprog, milp

    if (ROOT / "profile_capacity_results.json").exists():
        raise RuntimeError("Refusing to overwrite an earlier run; preserve evidence first")
    result: dict[str, Any] = {
        "status": "running",
        "domain": {"u": U, "minimum_caps": list(CAPS), "low_lengths": [1, 12],
                   "types": TYPES, "variable_count": 49},
        "environment": {"python": sys.version, "numpy": np.__version__, "scipy": scipy.__version__,
                        "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"),
                        "OPENBLAS_NUM_THREADS": os.environ.get("OPENBLAS_NUM_THREADS")},
        "sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                   for name in ("profile_capacity_probe.py", "profile_certificate_check.py", "run.md")},
        "cases": {},
    }
    checkpoint(result)
    event("start", caps=CAPS, variables=49)
    threading.Thread(target=heartbeat, daemon=True).start()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("180-second wall limit")))
    signal.alarm(180)
    try:
        for m in CAPS:
            model = build_model(m)
            output: dict[str, Any] = {"capacities": model["capacities"], "integer_cases": {}}
            result["cases"][str(m)] = output
            event("lp_start", M=m)
            lp = linprog(np.array(model["cost"], dtype=float), A_ub=np.array(model["A"], dtype=float),
                         b_ub=model["rhs"], A_eq=np.array(model["E"], dtype=float), b_eq=model["f"],
                         bounds=(0, None), method="highs", options={"time_limit": 5})
            output["lp"] = {"status": int(lp.status), "message": str(lp.message),
                            "numerical_objective": None if lp.fun is None else float(lp.fun)}
            if lp.success:
                output["lp"]["exact_dual"] = recover_dual(model, lp)
            checkpoint(result)
            event("lp_complete", M=m, status=int(lp.status),
                  exact_lower=output["lp"].get("exact_dual", {}).get("lower_bound") if output["lp"].get("exact_dual") else None)
            for case in ("singleton", "nonsingleton", "mixed"):
                upper = np.full(49, np.inf)
                extra_rows, extra_bounds = [], []
                for j, (a, b, ell) in enumerate(TYPES):
                    if (case == "singleton" and (a, b) != (0, 0)) or (case == "nonsingleton" and (a, b) != (1, 1)):
                        upper[j] = 0
                if case == "singleton":
                    upper[-1] = 0
                elif case == "mixed":
                    extra_rows = [[-int((a, b) == (0, 1)) for a, b, ell in TYPES] + [0]]
                    extra_bounds = [-1]
                rows = model["A"] + extra_rows
                rhs = model["rhs"] + extra_bounds
                constraints = [LinearConstraint(np.array(rows, dtype=float), -np.inf, rhs),
                               LinearConstraint(np.array(model["E"], dtype=float), model["f"], model["f"])]
                event("milp_start", M=m, case=case)
                sol = milp(np.array(model["cost"], dtype=float), integrality=np.ones(49),
                           bounds=Bounds(np.zeros(49), upper), constraints=constraints,
                           options={"time_limit": 15, "mip_rel_gap": 0.0, "node_limit": 100000})
                entry: dict[str, Any] = {"status": int(sol.status), "message": str(sol.message),
                                         "numerical_objective": None if sol.fun is None else float(sol.fun)}
                if sol.x is not None:
                    values = [int(round(v)) for v in sol.x]
                    entry["witness"] = cyclic_witness(model, values, case)
                output["integer_cases"][case] = entry
                checkpoint(result)
                event("milp_complete", M=m, case=case, status=int(sol.status),
                      h=entry.get("witness", {}).get("h"))
        result["status"] = "completed"
    except BaseException as exc:
        result["status"] = "failed_or_partial"
        result["error"] = repr(exc)
        raise
    finally:
        signal.alarm(0)
        STOP_HEARTBEAT.set()
        result["elapsed_seconds"] = time.monotonic() - START
        checkpoint(result)
        event("finish", status=result["status"])


if __name__ == "__main__":
    main()
