#!/usr/bin/env python3
"""Bounded exact checks for EXPR1's ternary-spacer construction.

Run: python3 code/check_spacer.py --out data
No third-party packages or network access. This checks finite instances;
it does not replace the analytic proof or independent review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import resource
import time
from fractions import Fraction
from pathlib import Path
from typing import Iterator

PER_ROW_LIMIT = 100_000
TOTAL_LIMIT = 500_000


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def numerator(profile: tuple[int, ...], u: int, z: int) -> int:
    return sum(2 ** (t + t*z//u - profile[t]) * 3 ** (u-1-t)
               for t in range(u))


def word_and_numerator(profile: tuple[int, ...], u: int, z: int) -> tuple[str, int]:
    bits = []
    for t in range(u):
        gap = (t+1)*z//u - t*z//u + profile[t] - profile[t+1]
        require(gap >= 0, f"negative gap at {t}")
        bits.append("1" + "0"*gap)
    word = "".join(bits)
    value = 0
    for j, bit in enumerate(word):
        if bit == "1":
            value = 3*value + 2**j
    return word, value


def cells(profile: tuple[int, ...], u: int, z: int) -> list[tuple[int, int]]:
    return [((z*t) % u + (h-1)*u,
             2 ** (t + t*z//u - h - 2) * 3 ** (u-1-t))
            for t in range(1, u) for h in range(1, profile[t]+1)]


def count_downset(ceiling: tuple[int, ...], u: int, z: int) -> int:
    counts = {0: 1}
    for t in range(1, u):
        step = t*z//u - (t-1)*z//u
        new: dict[int, int] = {}
        for previous, count in counts.items():
            for h in range(min(ceiling[t], previous+step)+1):
                new[h] = new.get(h, 0) + count
        counts = new
    return sum(counts.values())


def enumerate_downset(ceiling: tuple[int, ...], u: int, z: int) -> Iterator[tuple[tuple[int, ...], int]]:
    terms = [[2 ** (t + t*z//u - h) * 3 ** (u-1-t)
              for h in range(ceiling[t]+1)] for t in range(u)]
    prefix = [0]

    def visit(t: int, value: int) -> Iterator[tuple[tuple[int, ...], int]]:
        if t == u:
            yield tuple(prefix + [0]), value
            return
        step = t*z//u - (t-1)*z//u
        for h in range(min(ceiling[t], prefix[-1]+step)+1):
            prefix.append(h)
            yield from visit(t+1, value+terms[t][h])
            prefix.pop()

    yield from visit(1, terms[0][0])


def parity_prefix(value: Fraction, length: int) -> str:
    answer = []
    for _ in range(length):
        require(value.denominator % 2 == 1, "even rational denominator")
        odd = value.numerator % 2
        answer.append(str(odd))
        value = (3*value+1)/2 if odd else value/2
    return "".join(answer)


def check_row(u: int, z: int, enumerated_before: int) -> dict:
    n = u+z
    determinant = 2**n - 3**u
    require(determinant > 1 and math.gcd(u, z) == 1, "bad row")
    require(u < 2*z and 3*z < 2*u, "bad slope")
    rho0 = sum(2**(t+t*z//u)*3**(u-1-t) for t in range(u))
    ell = 4
    while 3**ell*determinant <= 64*rho0+23*determinant:
        ell += 1
    cutoff = u-ell-1
    receipt = {"n": n, "u": u, "z": z, "ell": ell, "q": cutoff,
               "D": determinant, "rho0": rho0}
    if cutoff < 2:
        receipt["status"] = "cutoff_inadmissible"
        return receipt
    ceiling = tuple(t*z//u if t <= cutoff else int(t >= u-3)
                    for t in range(u)) + (0,)
    require(ceiling[0] == ceiling[u] == 0, "bad endpoints")
    for t in range(u):
        require(0 <= ceiling[t+1] <= ceiling[t]+(t+1)*z//u-t*z//u,
                f"illegal ceiling t={t}")
    weights = [2**(t+t*z//u-3)*3**(u-1-t) for t in range(u-3, u)]
    require(weights == [2**(n-8)*r for r in (9, 6, 8)], "tail weights")
    tails = [(a, b, c) for a in range(2) for b in range(2)
             for c in range(2) if b <= a]
    tail_coefficients = sorted(9*a+6*b+8*c for a, b, c in tails)
    require(tail_coefficients == [0, 8, 9, 15, 17, 23], "tail spectrum")
    peak_sites = [t for t in range(3, cutoff+1) if t*z//u > (t-1)*z//u]
    require(len(peak_sites) == cutoff*z//u-1, "cube dimension")
    base = [int(2 <= t <= cutoff) for t in range(u)] + [0]
    residues = []
    modulus = 3**ell
    for tail in ((0, 0, 1), (1, 1, 1)):
        profile = tuple(base[:u-3] + list(tail) + [0])
        residues.append(numerator(profile, u, z)*pow(2**n, -1, modulus) % modulus)
    windows = [1 <= c <= rho0//determinant for c in residues]
    require(not all(windows), "both tail root windows occupied")
    require((64*(residues[1]-residues[0])+15) % modulus == 0,
            "tail root difference")
    tail_index = 1 if windows[0] else 0
    chosen_tail = ((0, 0, 1), (1, 1, 1))[tail_index]
    masks = [0, (1 << len(peak_sites))-1,
             sum(1 << i for i in range(0, len(peak_sites), 2)),
             sum(1 << i for i in range(1, len(peak_sites), 2))]
    fixtures = []
    for mask in sorted(set(masks)):
        profile_list = base.copy()
        for i, t in enumerate(peak_sites):
            profile_list[t] += (mask >> i) & 1
        profile_list[u-3:u] = chosen_tail
        profile = tuple(profile_list)
        require(all(0 <= h <= cap for h, cap in zip(profile, ceiling)), "containment")
        word, direct = word_and_numerator(profile, u, z)
        rho = numerator(profile, u, z)
        require(len(word) == n and word.count("1") == u, "word composition")
        require(direct == rho, "two numerator methods disagree")
        weighted_cells = cells(profile, u, z)
        mass = sum(weight for _, weight in weighted_cells)
        require(rho0-rho == 4*mass, "cell mass identity")
        require(math.gcd(*(weight for _, weight in weighted_cells)) == 1, "cell gcd")
        require(rho % determinant != 0, "selected cube contains a zero")
        require(rho*pow(2**n, -1, modulus) % modulus == residues[tail_index],
                "root residue depends on early cube mask")
        gaps = {gap for gap, _ in weighted_cells}
        bottom = [weight for gap, weight in weighted_cells
                  if gap-u not in gaps and gap-z not in gaps]
        require(bool(bottom), "no minimal ideal cell")
        exposure = mass-min(bottom)
        maximum_multiplier = exposure//determinant
        support = sum(h > 0 for h in profile[:-1])
        require(support == cutoff + (2 if tail_index else 0), "support count")
        require(max(profile) <= 2, "height bound")
        require(min(t+t*z//u-profile[t] for t in range(u) if profile[t]) == 2,
                "FirstShift")
        for t in range(u):
            gap = (t+1)*z//u-t*z//u+profile[t]-profile[t+1]
            require(gap <= 3, "gap bound")
        root = Fraction(rho, determinant)
        current = root
        minimum_state = root
        for bit in word:
            current = (3*current+1)/2 if bit == "1" else current/2
            minimum_state = min(minimum_state, current)
        require(current == root and minimum_state > 0, "rational cycle")
        near_critical = determinant*u < 3**u
        if near_critical:
            require(Fraction(exposure, determinant) > Fraction(u*(support-4), 48),
                    "exposure lower bound")
            require(minimum_state > Fraction(u*u, 24), "rational state lower bound")
        checked_multipliers = min(64, maximum_multiplier)
        for m in range(1, checked_multipliers+1, 2):
            require(parity_prefix(root+4*m, 3) == "110", "odd-m first disagreement")
        fixtures.append({"mask": mask, "rho": rho, "phase": rho % determinant,
                         "cofactor": determinant//math.gcd(rho, determinant),
                         "support": support, "height": max(profile), "S": mass,
                         "E": exposure, "M": maximum_multiplier,
                         "tested_multiplier_range": checked_multipliers,
                         "state_lower_bound_checked": near_critical})
    count = count_downset(ceiling, u, z)
    receipt.update({"status": "checked", "cube_dimension": len(peak_sites),
                    "tail_coefficients": tail_coefficients, "tail_root_residues": residues,
                    "tail_windows_nonempty": windows, "selected_tail": chosen_tail,
                    "fixtures": fixtures, "downset_size": count,
                    "enumerated": 0, "phase_collisions": None, "downset_zeros": None})
    if u <= 24 and count <= PER_ROW_LIMIT and enumerated_before+count <= TOTAL_LIMIT:
        phase_to_profile: dict[int, tuple[int, ...]] = {}
        digest = hashlib.sha256()
        zero_count = 0
        for profile, rho in enumerate_downset(ceiling, u, z):
            phase = rho % determinant
            require(phase not in phase_to_profile,
                    f"phase collision {phase}: {phase_to_profile.get(phase)} versus {profile}")
            phase_to_profile[phase] = profile
            zero_count += phase == 0
            digest.update((str(profile)+":"+str(rho)+"\n").encode())
        require(len(phase_to_profile) == count, "DP enumeration count mismatch")
        receipt.update({"enumerated": count, "phase_collisions": 0,
                        "downset_zeros": zero_count, "enumeration_sha256": digest.hexdigest()})
    else:
        receipt["enumeration_scope"] = "not executed: large fixed row or declared count budget"
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("data"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    resource.setrlimit(resource.RLIMIT_CPU, (45, 46))
    resource.setrlimit(resource.RLIMIT_AS, (512*1024**2, 512*1024**2))
    started = time.monotonic()
    summary = {"python": platform.python_version(), "status": "running",
               "rows": 0, "admissible_rows": 0, "enumerated_profiles": 0,
               "fixture_profiles": 0, "phase_collisions": 0}
    domain = [(u, z) for u in range(7, 25) for z in range(1, u)
              if u < 2*z and 3*z < 2*u and math.gcd(u, z) == 1
              and 2**(u+z)-3**u > 1]
    domain.extend([(29, 17), (41, 24), (306, 179)])
    try:
        with (args.out/"rows.jsonl").open("w") as stream:
            for u, z in domain:
                row = check_row(u, z, summary["enumerated_profiles"])
                stream.write(json.dumps(row, sort_keys=True)+"\n")
                stream.flush()
                summary["rows"] += 1
                summary["admissible_rows"] += row["status"] == "checked"
                summary["enumerated_profiles"] += row.get("enumerated", 0)
                summary["fixture_profiles"] += len(row.get("fixtures", []))
                (args.out/"summary.json").write_text(json.dumps(summary, indent=2)+"\n")
                print(json.dumps({"row": [u+z, u], "status": row["status"],
                                  "ell": row["ell"], "q": row["q"],
                                  "enumerated": row.get("enumerated", 0)}), flush=True)
        summary["status"] = "completed"
    except Exception as error:
        summary.update({"status": "failed", "error": repr(error), "failed_row": [u+z, u]})
        raise
    finally:
        summary["elapsed_seconds"] = round(time.monotonic()-started, 6)
        (args.out/"summary.json").write_text(json.dumps(summary, indent=2)+"\n")
        print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
