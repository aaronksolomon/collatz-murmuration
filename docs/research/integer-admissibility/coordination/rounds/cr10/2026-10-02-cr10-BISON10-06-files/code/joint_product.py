#!/usr/bin/env python3
"""R3: joint prime-valuation propagation on BISON10's fixed R1 anchor cube."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from collections import defaultdict, deque
from pathlib import Path

INPUT_SHA = "7ef43976fef4f9418defa3b395e38a8b7d7cb1fc54f167af3f571c2f15d5c960"
N, U, Z, ROOT = 24727, 15601, 9126, 171816095
FORCED_PRIME = 3846629
MAX_FACTOR_INPUTS = 65000
MAX_FACTOR_STEPS = 25_000_000
MAX_DFS_NODES = 100_000
WALL_SECONDS = 20.0
SPARSE_SCAN = 64
DFS_COMPONENT = 24


class Budget:
    def __init__(self) -> None:
        self.start = time.monotonic()
        self.factor_inputs = 0
        self.factor_steps = 0
        self.dfs_nodes = 0

    def check(self) -> None:
        if time.monotonic() - self.start > WALL_SECONDS:
            raise RuntimeError("wall cap")
        if self.factor_inputs > MAX_FACTOR_INPUTS:
            raise RuntimeError("factor-input cap")
        if self.factor_steps > MAX_FACTOR_STEPS:
            raise RuntimeError("factor-step cap")
        if self.dfs_nodes > MAX_DFS_NODES:
            raise RuntimeError("dfs-node cap")

    def step(self, k: int = 1) -> None:
        self.factor_steps += k
        if (self.factor_steps & 4095) == 0:
            self.check()


def atomic_write(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")
    tmp.replace(path)


def is_prime(n: int, budget: Budget) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        budget.step()
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # More than sufficient for 32-bit inputs.
    for a in (2, 3, 5, 7, 11):
        if a >= n:
            continue
        budget.step()
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            budget.step()
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n: int, budget: Budget) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in range(1, 65):
        x = y = 2
        d = 1
        while d == 1:
            budget.step(3)
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise RuntimeError(f"pollard failed for {n}")


def factor_rec(n: int, out: dict[int, int], budget: Budget) -> None:
    if n == 1:
        return
    if is_prime(n, budget):
        out[n] = out.get(n, 0) + 1
        return
    d = pollard(n, budget)
    factor_rec(d, out, budget)
    factor_rec(n // d, out, budget)


def factor(n: int, cache: dict[int, dict[int, int]], budget: Budget) -> dict[int, int]:
    if n in cache:
        return cache[n]
    budget.factor_inputs += 1
    budget.check()
    original = n
    out: dict[int, int] = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
              53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        while n % p == 0:
            budget.step()
            out[p] = out.get(p, 0) + 1
            n //= p
        budget.step()
    factor_rec(n, out, budget)
    assert math.prod(p ** e for p, e in out.items()) == original
    cache[original] = out
    return out


def exponent_diff(fy: dict[int, int], fx: dict[int, int]) -> dict[int, int]:
    keys = fy.keys() | fx.keys()
    return {p: fy.get(p, 0) - fx.get(p, 0) for p in keys
            if fy.get(p, 0) != fx.get(p, 0)}


def add_to(dst: dict[int, int], src: dict[int, int], scale: int = 1) -> None:
    for p, e in src.items():
        dst[p] = dst.get(p, 0) + scale * e
        if dst[p] == 0:
            del dst[p]


def interval(eq: dict, assignment: list[int | None]) -> tuple[int, int, int, int]:
    base = eq["baseline"]
    lo = hi = base
    remaining = 0
    for t, d in eq["terms"].items():
        a = assignment[t]
        if a is None:
            remaining += 1
            lo += min(0, d)
            hi += max(0, d)
        elif a:
            lo += d
            hi += d
    return lo, hi, base, remaining


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    budget = Budget()
    report: dict = {
        "run": "R3",
        "object": "TF/R0 fixed R1 binary-choice cube",
        "status": "working",
        "input_sha256": INPUT_SHA,
        "limits": {
            "factor_inputs": MAX_FACTOR_INPUTS,
            "factor_steps": MAX_FACTOR_STEPS,
            "dfs_nodes": MAX_DFS_NODES,
            "wall_seconds": WALL_SECONDS,
        },
        "omitted": [
            "mixed-window collision constraints",
            "TF/R0 repeated-phase representative identification",
            "connected-block seam closure",
            "stronger cycle-only priors",
        ],
    }
    try:
        raw = args.input.read_bytes()
        if hashlib.sha256(raw).hexdigest() != INPUT_SHA:
            raise ValueError("input hash mismatch")
        data = json.loads(raw)
        low, high = data["minus"], data["plus"]
        if len(low) != U or len(high) != U or low[0] != ROOT or high[0] != ROOT:
            raise ValueError("anchor shape/root mismatch")
        if any((not isinstance(x, int) or x <= 0 or x >= (1 << 32)) for x in low + high):
            raise ValueError("anchor integer bounds")
        a = [((t + 1) * Z) // U - (t * Z) // U for t in range(U)]
        eligible = [t for t in range(1, U) if a[t - 1] == 1]
        heights = [0] * U
        for i, t in enumerate(eligible):
            heights[t] = int(i % 2 == 0)
        exponents = [a[t] + heights[t] - heights[(t + 1) % U] + 1 for t in range(U)]
        if sum(exponents) != N:
            raise ValueError("wrong total exponent")

        cache: dict[int, dict[int, int]] = {}
        baseline: dict[int, int] = {}
        terms_by_prime: dict[int, dict[int, int]] = defaultdict(dict)
        forced_prime_record = None

        for t in range(U):
            per_choice = []
            for x in (low[t], high[t]):
                y, rem = divmod(3 * x + 1, 1 << exponents[t])
                if rem or y <= 0 or y % 2 == 0:
                    raise ValueError(f"wrong successor/gap at phase {t}")
                fx = factor(x, cache, budget)
                fy = factor(y, cache, budget)
                per_choice.append((y, exponent_diff(fy, fx)))
            dm, dp = per_choice[0][1], per_choice[1][1]
            add_to(baseline, dm)
            for p in dm.keys() | dp.keys():
                d = dp.get(p, 0) - dm.get(p, 0)
                if d:
                    terms_by_prime[p][t] = d
            if (t + 1) % 2048 == 0:
                atomic_write(
                    args.output.with_name("r3.checkpoint.json"),
                    {
                        "status": "factoring",
                        "processed_phases": t + 1,
                        "distinct_factor_inputs": budget.factor_inputs,
                        "factor_steps": budget.factor_steps,
                        "elapsed_seconds": time.monotonic() - budget.start,
                    },
                )
                budget.check()

        # Make equations for every fully factored prime.
        primes = sorted(set(baseline) | set(terms_by_prime))
        equations = {
            p: {"baseline": baseline.get(p, 0), "terms": terms_by_prime.get(p, {})}
            for p in primes
        }

        # Explicitly recover the R2 forced-prime phase before global propagation.
        eqf = equations.get(FORCED_PRIME, {"baseline": 0, "terms": {}})
        support = sorted(eqf["terms"])
        if len(support) != 1:
            raise ValueError(f"expected one differing phase for {FORCED_PRIME}, got {len(support)}")
        ft = support[0]
        fd = eqf["terms"][ft]
        options = {0: eqf["baseline"], 1: eqf["baseline"] + fd}
        allowed = [v for v, total in options.items() if total == 0]
        if len(allowed) != 1:
            raise ValueError(f"forced-prime equation is not uniquely forcing: {options}")
        fy0 = (3 * low[ft] + 1) // (1 << exponents[ft])
        fy1 = (3 * high[ft] + 1) // (1 << exponents[ft])
        forced_prime_record = {
            "prime": FORCED_PRIME,
            "phase": ft,
            "required_choice": "plus" if allowed[0] else "minus",
            "minus_anchor": low[ft],
            "plus_anchor": high[ft],
            "minus_successor": fy0,
            "plus_successor": fy1,
            "baseline_exponent_sum": eqf["baseline"],
            "choice_delta": fd,
            "totals_by_choice": {str(k): v for k, v in options.items()},
        }

        assignment: list[int | None] = [None] * U
        reasons: list[dict] = []
        for t in range(U):
            if low[t] == high[t]:
                assignment[t] = 0
        assignment[ft] = allowed[0]
        reasons.append({"phase": ft, "choice": allowed[0], "prime": FORCED_PRIME,
                        "kind": "single-support"})

        var_to_primes: dict[int, list[int]] = defaultdict(list)
        for p, eq in equations.items():
            for t in eq["terms"]:
                var_to_primes[t].append(p)

        queue = deque(primes)
        queued = set(primes)
        contradiction = None
        scans = 0
        while queue and contradiction is None:
            p = queue.popleft()
            queued.discard(p)
            eq = equations[p]
            lo, hi, _, remaining = interval(eq, assignment)
            scans += 1
            if lo > 0 or hi < 0:
                contradiction = {
                    "prime": p,
                    "minimum": lo,
                    "maximum": hi,
                    "remaining_support": remaining,
                }
                break
            if remaining == 0:
                continue
            if remaining > SPARSE_SCAN:
                continue
            # Exact single-equation interval arc consistency.
            un = [(t, d) for t, d in eq["terms"].items() if assignment[t] is None]
            base_fixed = eq["baseline"] + sum(
                d for t, d in eq["terms"].items() if assignment[t] == 1
            )
            rem_min = sum(min(0, d) for _, d in un)
            rem_max = sum(max(0, d) for _, d in un)
            for t, d in un:
                if assignment[t] is not None:
                    continue
                min_rest = rem_min - min(0, d)
                max_rest = rem_max - max(0, d)
                possible = []
                for val in (0, 1):
                    qlo = base_fixed + val * d + min_rest
                    qhi = base_fixed + val * d + max_rest
                    if qlo <= 0 <= qhi:
                        possible.append(val)
                if not possible:
                    contradiction = {
                        "prime": p,
                        "phase": t,
                        "kind": "no-binary-value",
                        "remaining_support": remaining,
                    }
                    break
                if len(possible) == 1:
                    val = possible[0]
                    assignment[t] = val
                    reasons.append({"phase": t, "choice": val, "prime": p,
                                    "kind": "interval-forced"})
                    for q in var_to_primes.get(t, []):
                        if q not in queued:
                            queue.append(q)
                            queued.add(q)
                    # Requeue this equation after its state change.
                    if p not in queued:
                        queue.append(p)
                        queued.add(p)
                    break
            budget.check()

        forced = [(t, a) for t, a in enumerate(assignment) if a is not None and low[t] != high[t]]
        unresolved = [t for t, a0 in enumerate(assignment) if a0 is None]

        # Summarize residual equation sizes and connected components for exact small DFS.
        residual_terms: dict[int, list[tuple[int, int]]] = {}
        for p, eq in equations.items():
            arr = [(t, d) for t, d in eq["terms"].items() if assignment[t] is None]
            if arr:
                residual_terms[p] = arr
        adjacency: dict[int, set[int]] = {t: set() for t in unresolved}
        for arr in residual_terms.values():
            vars_ = [t for t, _ in arr]
            if len(vars_) <= SPARSE_SCAN:
                for t in vars_:
                    adjacency[t].update(v for v in vars_ if v != t)
        components = []
        seen = set()
        for t in unresolved:
            if t in seen:
                continue
            stack = [t]
            seen.add(t)
            comp = []
            while stack:
                v = stack.pop()
                comp.append(v)
                for w in adjacency[v]:
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
            components.append(comp)
        comp_sizes = sorted((len(c) for c in components), reverse=True)

        report.update(
            status="complete",
            fully_factored_prime_count=len(primes),
            distinct_factor_inputs=budget.factor_inputs,
            factor_steps=budget.factor_steps,
            forced_prime=forced_prime_record,
            propagation_scans=scans,
            forced_variable_count=len(forced),
            unresolved_variable_count=len(unresolved),
            forced_assignments=[{"phase": t, "choice": "plus" if v else "minus"} for t, v in forced],
            forcing_reasons=reasons,
            contradiction=contradiction,
            cube_product_equality_ruled_out=(contradiction is not None),
            residual_component_sizes=comp_sizes[:100],
            residual_prime_support_histogram={
                str(k): sum(1 for arr in residual_terms.values() if len(arr) == k)
                for k in sorted(set(len(arr) for arr in residual_terms.values()))
            },
            exact_attainment_established=False,
        )
    except Exception as exc:
        report.update(status="incomplete", error_type=type(exc).__name__, error=str(exc))
    finally:
        report.update(
            distinct_factor_inputs=budget.factor_inputs,
            factor_steps=budget.factor_steps,
            dfs_nodes=budget.dfs_nodes,
            elapsed_seconds=time.monotonic() - budget.start,
        )
        atomic_write(args.output, report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
