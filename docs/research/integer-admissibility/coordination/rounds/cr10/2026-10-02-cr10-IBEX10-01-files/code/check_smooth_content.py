#!/usr/bin/env python3
"""SC-1: one preregistered exact SF/R0 control, not a cycle search."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import resource
import signal
import time

U_CAP = 10007
CELL_CAP = 2500
VISIT_CAP = 100000


def digest(value: int) -> dict[str, int | str]:
    text = format(value, "x")
    return {"bit_length": value.bit_length(),
            "sha256_hex": hashlib.sha256(text.encode("ascii")).hexdigest()}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    signal.alarm(30)
    start = time.process_time()
    visits = 0

    def visit(count: int = 1) -> None:
        nonlocal visits
        visits += count
        require(visits <= VISIT_CAP, "loop-visit ceiling exceeded")

    def save(path: Path, payload: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    u = U_CAP
    three = 3**u
    n = three.bit_length()
    z = n - u
    two = 1 << n
    D = two - three
    require(n <= 20000 and D > 1 and math.gcd(u, z) == 1,
            "preregistered row fails size/determinant/coprimality")
    require(u < 2*z and 3*z < 2*u, "row outside strict half/two-thirds strip")
    U = []
    for t in range(u + 1):
        visit()
        U.append(t*z//u)
    a = []
    for t in range(u):
        visit()
        a.append(U[t+1] - U[t])
    p, q = (u+2)//3, (2*u)//3
    indices = []
    for t in range(p, q+1):
        visit()
        if a[t-1] == 1:
            indices.append(t)
    require(2 <= len(indices) <= CELL_CAP, "selected-cell count outside cap")
    require(len(indices) == U[q] - U[p-1], "telescoping count failed")
    chosen = set(indices)
    A, B = p + U[p] - 3, u - 1 - q
    gamma = (1 << A) * 3**B
    require(A >= 0 and B >= 0 and math.gcd(gamma, D) == 1,
            "common-content setup failed")
    omega = 3**(u-1)
    rho_mech = 0
    weights: dict[int, int] = {}
    for t in range(u):
        visit()
        rho_mech += omega
        if t in chosen:
            require(omega % 8 == 0, "cell normalization not integral")
            weight = omega//8
            gap = t*z - u*U[t]
            require(0 < gap < z, "selected cell is not an ambient minimum")
            require(weight % gamma == 0, "cell lacks declared common content")
            require(36*weight > three and 24*weight < two,
                    "OAC bottom-weight bounds failed")
            weights[t] = weight
        if t+1 < u:
            scaled = omega << (1 + a[t])
            require(scaled % 3 == 0, "mechanical recurrence not exact")
            omega = scaled//3
    S_plus = sum(weights.values())
    rho_plus = rho_mech - 4*S_plus
    templates = 1
    if rho_plus % D == 0:
        chosen.remove(indices[0])
        templates = 2
    S = sum(weights[t] for t in chosen)
    rho = rho_mech - 4*S
    E = S - min(weights[t] for t in chosen)
    require(rho > 0 and rho % D != 0, "nonzero two-template selection failed")
    require(S_plus < gamma*D and S < gamma*D, "smooth-content certificate failed")
    require(E > D, "exposure failed")
    require(len(chosen) >= 1867, "finite support floor failed")
    require(len(chosen) >= 934, "finite bottom-count floor failed")
    # Accounting includes these bounded comprehensions and aggregate visits.
    visit(4*len(indices))
    profile = [int(t in chosen) for t in range(u)] + [0]
    visit(u)
    g = []
    for t in range(u):
        visit()
        gap = a[t] + profile[t] - profile[t+1]
        require(gap >= 0, "profile legality failed")
        g.append(gap)
    require(profile[0] == 0 and sum(g) == z, "root or total gap failed")
    visit(u)
    checkpoint = {"stage": "parent_constructed", "u": u, "n": n, "z": z,
                  "cells": len(chosen), "templates_checked": templates,
                  "loop_visits": visits, "gamma_exponents": [A, B],
                  "neutral_free_certificate": True, "parent_zero": False}
    checkpoint_path = args.output.with_suffix(".checkpoint.json")
    save(checkpoint_path, checkpoint)
    print(json.dumps(checkpoint), flush=True)

    current = rho
    minimum = maximum = current
    state_hash = hashlib.sha256()
    for t in range(u):
        visit()
        require(current > 0 and current % 2 == 1, "rational odd numerator failed")
        minimum, maximum = min(minimum, current), max(maximum, current)
        state_hash.update((format(current, "x") + "\n").encode("ascii"))
        scaled = 3*current + D
        divisor = 1 << (g[t]+1)
        require(scaled % divisor == 0, "rational successor division failed")
        current = scaled//divisor
    require(current == rho, "full rational cycle did not return")
    require(12*minimum > u*three, "SF3 all-phase lower bound failed")
    require(3*maximum < 4*u*two, "SF3 all-phase upper bound failed")
    reduced_denominator = D//math.gcd(D, rho)
    require(reduced_denominator > 1, "nonintegral control unexpectedly integral")
    payload = {"run": "SC-1", "status": "pass", "python": platform.python_version(),
               "row": {"u": u, "n": n, "z": z},
               "selection": {"p": p, "q": q, "all_cells": len(indices),
                             "selected_cells": len(chosen),
                             "omitted_first_cell": templates == 2,
                             "templates_checked": templates},
               "gamma": {"power_of_two": A, "power_of_three": B, **digest(gamma)},
               "determinant": digest(D), "mass": digest(S),
               "canonical_numerator": digest(rho),
               "endpoint_residue": digest(rho % D),
               "reduced_denominator": digest(reduced_denominator),
               "exposure_in_D_floor": E//D,
               "gamma_D_over_parent_mass_floor": digest(gamma*D//S),
               "state_floor_range": [minimum//D, maximum//D],
               "all_rational_odd_states_above_2_to_71": minimum > (1 << 71)*D,
               "state_numerators_sha256": state_hash.hexdigest(),
               "profile_sha256": hashlib.sha256(bytes(profile)).hexdigest(),
               "certificates": {"legal_bottom_antichain": True,
                   "all_cell_masses_divisible_by_gamma": True,
                   "parent_mass_below_gamma_D": True,
                   "full_filter_lattice_neutral_free": True,
                   "positive_rational_cycle": True,
                   "all_phase_SF3_bounds": True, "parent_zero": False},
               "terminal": {"loop_visits": visits, "row_candidates": 1,
                            "filter_subsets_enumerated": 0,
                            "cpu_seconds": round(time.process_time()-start, 6)}}
    save(args.output, payload)
    print(json.dumps({"status": "pass", "output": str(args.output),
                      "terminal": payload["terminal"]}), flush=True)
    signal.alarm(0)


if __name__ == "__main__":
    main()
