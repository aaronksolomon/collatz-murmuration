#!/usr/bin/env python3
"""One preregistered LC-1 certificate; no row or subset search. Python stdlib."""
from __future__ import annotations

import argparse
from collections import Counter, deque
import hashlib
import json
from math import comb, gcd
from pathlib import Path
import platform
import resource
import sys
import time


class LimitReached(RuntimeError):
    pass


class CheckFailed(RuntimeError):
    pass


class Budget:
    def __init__(self, limit: int = 95_000) -> None:
        self.limit = limit
        self.total = 0
        self.counts: Counter[str] = Counter()

    def tick(self, label: str, count: int = 1) -> None:
        self.total += count
        self.counts[label] += count
        if self.total > self.limit:
            raise LimitReached(f"loop-visit limit {self.limit} exceeded")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailed(message)


def digest(value: object) -> str:
    raw = json.dumps(value, separators=(",", ":"), sort_keys=True).encode()
    return hashlib.sha256(raw).hexdigest()


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def verify(out: dict[str, object], budget: Budget) -> None:
    n, u, z, ell = 1587, 1001, 586, 2
    out["stage"] = "row"
    require(n == u + z and 0 < z < u and gcd(u, z) == 1, "invalid row")
    require(n <= 1600 and u <= 1024, "row cap")
    D = (1 << n) - 3**u
    require(D > 1, "determinant positivity")
    R = None
    for candidate in range(1, 20):
        budget.tick("ceiling_candidates")
        if (3 * (1 << (candidate - 1)) + 1)**u <= 1 << (n + (candidate - 1)*u):
            R = candidate
            break
    if R is None:
        raise LimitReached("R exceeds preregistered cap 19")
    H = 2*R + 10
    require(H <= 48, "height cap")
    U = []
    for t in range(u + 1):
        budget.tick("row_columns")
        U.append(t*z // u)
    a = [U[t + 1] - U[t] for t in range(u)]
    budget.tick("mechanical_increments", u)
    L = [0] + [min(U[t], H + a[t - 1]) for t in range(1, u)] + [0]
    budget.tick("parent_construction", u - 1)
    require(sum(L) <= 50_000, "conceptual parent-cell cap")

    def legal(profile: list[int]) -> bool:
        if len(profile) != u + 1 or profile[0] != 0 or profile[-1] != 0:
            return False
        for t in range(u):
            budget.tick("legality_columns")
            if profile[t] < 0 or profile[t + 1] > profile[t] + a[t]:
                return False
        return True

    def numerator(profile: list[int]) -> int:
        total = 0
        for t in range(u):
            budget.tick("numerator_terms")
            total += (1 << (t + U[t] - profile[t])) * 3**(u - 1 - t)
        return total

    require(legal(L), "parent illegal")
    rho = numerator(L)
    rho_mech = numerator([0]*(u + 1))
    require((rho_mech - rho) % 4 == 0, "parent mass divisibility")
    S_I = (rho_mech - rho) // 4
    binary_min = n
    ternary_min = u
    column_mass = 0
    gaps = []
    for t in range(u):
        budget.tick("parent_column_checks")
        gaps.append(a[t] + L[t] - L[t + 1])
        if L[t]:
            binary_min = min(binary_min, t + U[t] - L[t] - 2)
            ternary_min = min(ternary_min, u - 1 - t)
            omega = (1 << (t + U[t])) * 3**(u - 1 - t)
            column_mass += (omega - (omega >> L[t])) // 4
    require(column_mass == S_I, "independent parent column mass mismatch")
    require(binary_min == ternary_min == 0, "parent cell gcd is not one")
    require(L[2] == 1 and L[u - 1] > 0, "parent boundaries")
    flat_max = run = 0
    previous = None
    for i in range(2*u):
        budget.tick("flat_run_vertices")
        value = L[i % u]
        run = run + 1 if value == previous else 1
        previous = value
        flat_max = max(flat_max, run)
    require(flat_max <= 2, "constant-height run exceeds two vertices")
    out["row"] = {"n": n, "u": u, "z": z, "D": str(D), "ell": ell,
                  "R": R, "H": H, "conceptual_parent_cells": sum(L)}
    out["parent"] = {"L": L, "sha256": digest(L), "rho": str(rho),
                     "mass": str(S_I), "cell_gcd": 1, "flat_max_vertices": flat_max}

    out["stage"] = "HL_window_summaries"
    quota_records = []
    for h in range(H + 2):
        budget.tick("quota_cases")
        k = ceil_div((R + 2*h)*u, n)
        require(1 <= k <= 128, "quota observation-depth cap")
        P = comb(ceil_div(n*k, u) + h, k)
        tau = sum(value >= h + 1 for value in L[:-1])
        # One O(u+k) cyclic sliding-maximum scan, not subset enumeration.
        window: deque[tuple[int, int]] = deque()
        W = 0
        for i in range(u + k):
            budget.tick("quota_window_vertices")
            value = L[i % u]
            while window and window[-1][1] <= value:
                window.pop()
            window.append((i, value))
            while window[0][0] < i - k:
                window.popleft()
            if i >= k and window[0][1] <= h:
                W += 1
        lower = max(0, ceil_div(u - P, k + 1))
        require(W <= P, f"actual low-window bound failed at h={h}")
        require(tau >= lower, f"HL1 quota failed at h={h}")
        quota_records.append({"h": h, "k": k, "P": str(P), "tau": tau,
                              "W": W, "quota_lower": lower})
    require(int(quota_records[H]["P"]) >= u, "large-height monotonicity gate")
    out["quota_checks"] = quota_records

    out["stage"] = "natural_offset_cube"
    p, q = ceil_div(u, 32), 31*u // 32
    A = []
    weights = {}
    for t in range(p, q + 1):
        budget.tick("antichain_candidates")
        if a[t - 1] == 1:
            require(L[t] >= ell, "selected cell absent")
            A.append(t)
            weights[t] = (1 << (t + U[t] - ell - 2)) * 3**(u - 1 - t)
    require(len({U[t] for t in A}) == len(A), "antichain U-values repeat")
    tau_ell = sum(v >= ell for v in L[:-1])
    require(len(A) >= ceil_div(tau_ell, 2), "full HL half-quota")
    S_A = sum(weights.values())
    require(max(weights.values()) < D < S_A, "cheap-cell/large-width finite gate")
    Gamma = 1 << (p - 2)
    selected = set(A)
    K_all = [0]*(u + 1)
    K_empty = [0]*(u + 1)
    last_U = None
    S_V = 0
    V_count = 0
    V_hash = hashlib.sha256()
    V_binary = n
    V_ternary = u
    for t in range(1, u):
        budget.tick("closure_columns")
        if t in selected:
            last_U = U[t]
        minimum = L[t] + 1 if last_U is None else ell + U[t] - last_U
        K_all[t] = min(L[t], minimum - 1)
        K_empty[t] = K_all[t] + int(t in selected)
        for height in range(minimum, L[t] + 1):
            budget.tick("upper_closure_cells")
            V_count += 1
            require(V_count <= 50_000, "upper-closure cell cap")
            binary, ternary = t + U[t] - height - 2, u - 1 - t
            weight = (1 << binary) * 3**ternary
            require(weight % Gamma == 0, "local smooth divisor failed")
            V_binary = min(V_binary, binary)
            V_ternary = min(V_ternary, ternary)
            S_V += weight
            V_hash.update(f"{t},{height};".encode())
    S_B = S_V - S_A
    require(0 < S_B < S_V < S_I, "nonempty/proper interval endpoints")
    require(S_V < Gamma*D and gcd(Gamma, D) == 1, "natural-target certificate failed")
    vertices = [[], A, A[::2], A[:len(A)//2]]
    vertex_checks = []
    for X in vertices:
        budget.tick("fixed_cube_vertices")
        X_set = set(X)
        K = [K_empty[t] - int(t in X_set) for t in range(u + 1)]
        budget.tick("fixed_vertex_columns", u + 1)
        require(legal(K), "fixed cube child illegal")
        require(all(0 <= K[t] <= L[t] for t in range(u + 1)), "cube containment")
        removed = S_B + sum(weights[t] for t in X)
        require(numerator(K) - rho == 4*removed, "cell/numerator mass disagreement")
        require(removed % D != 0, "fixed cube vertex unexpectedly neutral")
        vertex_checks.append({"selected_count": len(X), "child_sha256": digest(K),
                              "removed_mass": str(removed), "residue": str(removed % D)})
    out["cube"] = {"p": p, "q": q, "A_columns": A, "dimension": len(A),
                   "tau_ell": tau_ell, "upper_closure_cells": V_count,
                   "upper_closure_sha256": V_hash.hexdigest(), "Gamma": str(Gamma),
                   "exact_V_gcd_exponents": [V_binary, V_ternary],
                   "mass_A": str(S_A), "mass_B": str(S_B), "mass_V": str(S_V),
                   "max_increment": str(max(weights.values())),
                   "natural_shifted_target": str((-S_B) % D),
                   "interior_multiples": max(0, (S_V - 1)//D - S_B//D),
                   "all_vertices_nonneutral_by_divisor": True,
                   "fixed_vertices": vertex_checks}

    out["stage"] = "omitted_integer_transport"
    common_gcd = gcd(D, rho)
    cofactor = D // common_gcd
    Ns = []
    N = rho
    for t in range(u):
        budget.tick("rational_odd_transitions")
        Ns.append(N)
        require(N > 0 and N % 2 == 1 and N % common_gcd == 0, "odd-state encoding")
        require(N < D * (1 << (R + L[t])), "exact rational state ceiling")
        value = 3*N + D
        divisor = 1 << (gaps[t] + 1)
        require(value % divisor == 0, "odd rational transition not integral in numerator")
        N = value // divisor
    require(N == rho, "rational cycle failed to close")
    require(len(set(Ns)) == u, "primitive rational odd states repeat")
    t0 = next(t for t in range(1, u) if U[t] >= H + 1)
    k = u // 12
    require(k <= 128 and t0 + 2*k + 1 < u, "factor observation cap/interiority")
    for t in range(t0, t0 + 2*k + 1):
        budget.tick("plateau_gap_checks")
        require(gaps[t] == a[t - 1], "shifted mechanical gap identity")
    code = 0
    for value in gaps[t0:t0 + k]:
        budget.tick("initial_factor_bits")
        code = (code << 1) | value
    mask = (1 << k) - 1
    seen = {}
    pair = None
    for offset in range(k + 2):
        budget.tick("factor_starts")
        if code in seen:
            pair = (t0 + seen[code], t0 + offset)
            break
        seen[code] = offset
        if offset < k + 1:
            code = ((code << 1) & mask) | gaps[t0 + offset + k]
    require(pair is not None, "expected repeated mechanical factor absent")
    first, second = pair
    budget.tick("factor_pair_comparison", k)
    require(gaps[first:first+k] == gaps[second:second+k], "rolling factor collision invalid")
    physical = k + sum(gaps[first:first+k])
    delta_N = (Ns[second] - Ns[first]) // common_gcd
    require(delta_N != 0 and delta_N % (1 << physical) == 0, "cleared-state cylinder failed")
    require(physical >= n*k//u, "factor physical-length bound")
    require(physical >= R + H + 1, "finite ordinary-integer rejection does not fire")
    require(cofactor * (1 << (R + H + 1)) > 1 << physical, "cofactor lower bound failed")
    require(cofactor > 1 and rho % D != 0, "parent unexpectedly zero")
    out["integer_transport_failure"] = {"cofactor": str(cofactor),
        "parent_phase": str(rho % D), "k": k, "starts": list(pair),
        "physical_length": physical, "integer_ceiling_bits": R + H + 1,
        "cleared_start_numerators": [str(Ns[first]//common_gcd), str(Ns[second]//common_gcd)],
        "nonzero_difference_quotient": str(delta_N // (1 << physical)),
        "ordinary_integer_cycle_excluded": True}
    out["stage"] = "complete"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024, 256*1024*1024))
    budget = Budget()
    start = time.process_time()
    out: dict[str, object] = {"experiment": "RAVN10-LC-1", "status": "STARTED",
        "environment": {"python": sys.version, "platform": platform.platform()},
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "one legal rational parent; no subset search; not the asymptotic gamma specialization"}
    exit_code = 0
    try:
        verify(out, budget)
        out["status"] = "PASS"
    except (LimitReached, MemoryError) as exc:
        out["status"], out["error"] = "UNKNOWN", str(exc)
        exit_code = 2
    except (CheckFailed, ArithmeticError, ValueError) as exc:
        out["status"], out["error"] = "FAIL", str(exc)
        exit_code = 1
    out["cpu_seconds"] = time.process_time() - start
    out["loop_visits"] = budget.total
    out["visit_counters"] = dict(budget.counts)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: out.get(key) for key in ("status", "stage", "error", "loop_visits", "cpu_seconds")}))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
