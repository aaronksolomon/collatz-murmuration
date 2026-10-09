"""Preregistered finite product-inventory test. Exact-check all solver candidates."""
from __future__ import annotations
from collections import Counter
from fractions import Fraction
from functools import reduce
from pathlib import Path
import hashlib
import json
import math
import signal
import sys
import time

START = time.monotonic()
OUT = Path(__file__).resolve().parent
RESULT: dict = {"status": "running", "domain_max": 2001, "solves": []}


def save() -> None:
    RESULT["elapsed_seconds"] = round(time.monotonic() - START, 6)
    (OUT / "product-summary.json").write_text(
        json.dumps(RESULT, indent=2) + "\n", encoding="utf-8")


def timeout(_signum, _frame) -> None:
    raise TimeoutError("Preregistered 40-second total wall limit")


def factors(n: int) -> Counter:
    ans: Counter = Counter()
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] += 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans[n] += 1
    return ans


def odd_next(x: int) -> tuple[int, int]:
    n = 3 * x + 1
    e = (n & -n).bit_length() - 1
    return n >> e, e


def describe(chosen: list[int]) -> dict:
    successors, exps = zip(*(odd_next(x) for x in chosen))
    assert math.prod(chosen) == math.prod(successors)
    assert math.prod(3*x + 1 for x in chosen) == (1 << sum(exps))*math.prod(chosen)
    u, n = len(chosen), sum(exps)
    pref = [0]
    for e in exps:
        pref.append(pref[-1] + e)
    cut = max(range(u), key=lambda t: u * pref[t] - n * t)
    xs = chosen[cut:] + chosen[:cut]
    es = list(exps[cut:] + exps[:cut])
    ys = [odd_next(x)[0] for x in xs]
    ep = [0]
    for e in es:
        ep.append(ep[-1] + e)
    hs = [t * n // u - ep[t] for t in range(u+1)]
    assert min(hs) == 0 and hs[-1] == 0
    det = (1 << n) - 3**u
    assert det > 0
    rho = sum((1 << ep[t]) * 3**(u-1-t) for t in range(u))
    defect = rho - det * xs[0]
    period = next(r for r in range(1, u+1)
                  if u % r == 0 and all(es[t] == es[t % r] for t in range(u)))
    inventory: Counter = Counter()
    for x, y in zip(xs, ys):
        inventory.update(factors(y))
        inventory.subtract(factors(x))
    assert all(v == 0 for v in inventory.values())
    return {"states": xs, "true_successors": ys, "exponents": es,
            "u": u, "n": n, "D": str(det), "rho": str(rho),
            "root_defect": str(defect), "rational_root": str(Fraction(rho, det)),
            "canonical_cut": cut, "heights": hs, "max_height": max(hs),
            "gap_gcd": reduce(math.gcd, (e-1 for e in es), 0),
            "word_period": period, "distinct_states": len(set(xs)) == u,
            "minimum_state": min(xs), "maximum_state": max(xs),
            "basin_2_to_71": min(xs) > 2**71,
            "state_product": str(math.prod(xs)),
            "successor_product": str(math.prod(ys)),
            "same_successor_multiset": Counter(xs) == Counter(ys),
            "exact_indexed_edges": sum(ys[t] == xs[(t+1) % u] for t in range(u)),
            "all_prime_balances_zero": True,
            "prime_balances": {str(p): v for p, v in sorted(inventory.items())}}


def main() -> None:
    import numpy as np
    import scipy
    from scipy.optimize import Bounds, LinearConstraint, milp
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(max(1, 40 - int(time.monotonic() - START)))
    RESULT.update({"python": sys.version.split()[0], "scipy": scipy.__version__,
                   "numpy": np.__version__,
                   "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    states = [x for x in range(3, 2002, 2) if x % 3]
    cols = []
    for x in states:
        y, _ = odd_next(x)
        col = factors(y)
        col.subtract(factors(x))
        cols.append({p: v for p, v in col.items() if v})
    primes = sorted({p for col in cols for p in col})
    indices = {p: i for i, p in enumerate(primes)}
    matrix = np.zeros((len(primes)+1, len(states)))
    assert matrix.size < 1_000_000
    for j, col in enumerate(cols):
        for p, v in col.items():
            matrix[indices[p], j] = v
    matrix[-1, :] = 1
    lo = np.zeros(len(primes)+1); hi = lo.copy()
    lo[-1] = 1; hi[-1] = np.inf
    RESULT.update({"candidate_states": len(states), "prime_rows": len(primes),
                   "matrix_shape": list(matrix.shape)})
    save()
    for bound in (1, 4):
        t0 = time.monotonic()
        sol = milp(np.ones(len(states)), integrality=np.ones(len(states)),
                   bounds=Bounds(np.zeros(len(states)), np.full(len(states), bound)),
                   constraints=LinearConstraint(matrix, lo, hi),
                   options={"time_limit": 12.0, "node_limit": 20000,
                            "mip_rel_gap": 0.0, "disp": False})
        item = {"multiplicity_bound": bound, "solver_status": int(sol.status),
                "solver_message": str(sol.message), "elapsed": time.monotonic()-t0,
                "exact_witness": None}
        RESULT["solves"].append(item)
        if sol.x is not None:
            coeff = [int(round(v)) for v in sol.x]
            exact = (max(abs(a-b) for a, b in zip(coeff, sol.x)) < 1e-5
                     and all(0 <= v <= bound for v in coeff) and sum(coeff) >= 1
                     and all(sum(col.get(p, 0)*v for col, v in zip(cols, coeff)) == 0
                             for p in primes))
            item["proposed_multiplicities"] = [[x, v] for x, v in zip(states, coeff) if v]
            item["exact_verification_passed"] = exact
            if exact:
                chosen = [x for x, v in zip(states, coeff) for _ in range(v)]
                item["exact_witness"] = describe(chosen)
                RESULT["status"] = "exact_witness_found"
                save()
                break
        save()
    else:
        RESULT["status"] = "no_exact_witness_returned_within_declared_domain"
    signal.alarm(0)
    save()
    print(json.dumps(RESULT, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        RESULT["status"] = "error_or_limit"
        RESULT["error"] = repr(exc)
        save()
        raise
