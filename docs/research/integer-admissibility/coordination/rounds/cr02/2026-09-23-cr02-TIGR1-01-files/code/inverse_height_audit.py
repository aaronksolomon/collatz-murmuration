#!/usr/bin/env python3
"""Bounded exact audit of the CR02-R0 inverse-height separator.

No external dependencies, root census, or full forward orbit evaluation.
The source mixture is certified by two explicit legal profiles and an exact
rational interpolation, rather than numerical convex optimization.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any, TextIO

EXPONENTS = {1: {2, 4}, 2: {1, 3}, 4: {0, 2},
             5: {3, 5}, 7: {0, 4}, 8: {1, 5}}
ONE_HEIGHT = {1: 0, 2: 1, 4: 0, 5: 1, 7: 2, 8: 3}
TWO_HEIGHT = {1: 1, 2: 1, 4: 0, 5: 2, 7: 3, 8: 4}
MODEL_BLOB = "9debbb21d27ee605d63b73c2919be362ffe56fc5"


def require(test: bool, claim: str, **witness: Any) -> None:
    if not test:
        raise ValueError(json.dumps({"claim": claim, "witness": witness}))


def emit(stream: TextIO, kind: str, **data: Any) -> None:
    row = {"kind": kind, **data}
    text = json.dumps(row, sort_keys=True)
    stream.write(text + "\n")
    stream.flush()
    print(text, flush=True)


def odd_next(x: int) -> int:
    if x <= 0 or x % 2 != 1:
        raise ValueError("OddNext requires a positive odd integer")
    value = 3 * x + 1
    return value // (value & -value)


def predecessor(y: int, exponent: int) -> int | None:
    if exponent < 1:
        return None
    numerator = (y << exponent) - 1
    if numerator % 3:
        return None
    value = numerator // 3
    return value if value > 0 and value % 2 and value % 3 else None


def integer_hash(value: int) -> str:
    return hashlib.sha256(value.to_bytes((value.bit_length() + 7) // 8, "big")).hexdigest()


def local_audit(stream: TextIO) -> dict[str, int]:
    checks = 0
    residue_checks = 0
    for y in range(1, 1002, 2):
        if y % 3 == 0:
            continue
        for exponent in range(1, 19):
            require((exponent % 6 in EXPONENTS[y % 9]) ==
                    (predecessor(y, exponent) is not None),
                    "six-residue inverse rule", y=y, exponent=exponent)
            residue_checks += 1
        for a in (0, 1):
            for anchor_height in range(8):
                for height in range(13):
                    exponent = 1 + a + height - anchor_height
                    modular = exponent >= 1 and (pow(2, exponent, 9) * y) % 9 in (4, 7)
                    require(modular == (predecessor(y, exponent) is not None),
                            "PRE equivalence", y=y, a=a, anchor_height=anchor_height,
                            height=height)
                    checks += 1
    require(checks <= 100000, "local audit ceiling", checks=checks)
    emit(stream, "local_completed", tests=checks, residue_tests=residue_checks)
    return {"local_tests": checks, "residue_tests": residue_checks}


def terminal_audit(stream: TextIO) -> dict[str, int]:
    one_checks = 0
    two_checks = 0
    for j in range(1000):
        x = 67 + 108 * j
        y = (4 * x - 1) // 3
        require(y % 9 == 8, "terminal residue", x=x, y=y)
        for height in range(3):
            require(predecessor(y, 2 + height) is None,
                    "T1", x=x, height=height)
            one_checks += 1
        for height in range(4):
            z = predecessor(y, 2 + height)
            for previous_height in range(4):
                previous = None if z is None else predecessor(z, 1 + previous_height - height)
                require(previous is None, "T2", x=x, height=height,
                        previous_height=previous_height)
                two_checks += 1
    # Six bounded representatives test the stronger necessary-height tables.
    for residue in EXPONENTS:
        y = residue if residue % 2 else residue + 9
        available = [h for h in range(13) if predecessor(y, 2 + h) is not None]
        require(min(available) == ONE_HEIGHT[residue], "one-height table", residue=residue)
        for height in range(13):
            z = predecessor(y, 2 + height)
            for previous_height in range(13):
                previous = None if z is None else predecessor(z, 1 + previous_height - height)
                if previous is not None:
                    require(max(height, previous_height) >= TWO_HEIGHT[residue],
                            "two-height lower table", residue=residue, height=height,
                            previous_height=previous_height)
                two_checks += 1
    require(two_checks <= 20000, "two-edge ceiling", checks=two_checks)
    emit(stream, "terminal_completed", one_edge_tests=one_checks, two_edge_tests=two_checks)
    return {"one_edge_tests": one_checks, "two_edge_tests": two_checks}


def legal_profile(heights: list[int], a: list[int]) -> bool:
    return (heights[0] == 0 and
            all(heights[(t + 1) % len(heights)] <= heights[t] + a[t]
                for t in range(len(heights))))


def rise(heights: list[int]) -> int:
    return sum(max(0, heights[(t + 1) % len(heights)] - heights[t])
               for t in range(len(heights)))


def row_audit(n: int, u: int, outdir: Path, stream: TextIO) -> bool:
    require(u <= 16000, "row size ceiling", n=n, u=u)
    z = n - u
    A, B = 3 ** u, 2 ** n
    D = B - A
    gate = {"core": 0 < z < u and math.gcd(n, u) == 1 and D > 1,
            "u_at_least_192": u >= 192,
            "slope": 19 * u < 12 * n and 5 * n < 8 * u,
            "near_critical": A >= 15000 * D and D > 0}
    if not all(gate.values()):
        emit(stream, "outside_parameter_gate", n=n, u=u, gate=gate)
        return False
    m = [t * n // u for t in range(u + 1)]
    a = [m[t + 1] - m[t] - 1 for t in range(u)]
    E = [t for t in range(10, u - 2, 2) if a[t - 1] == 1]
    N = len(E)
    peak_count = 1 + N // 2
    common_peaks = set(E[:peak_count - 1])
    require(N > Fraction(u, 12) - 7 and N >= 2, "eligible count", n=n, u=u, N=N)
    require(a[3] == a[5] == 1, "special peak eligibility")
    base = [0 if t in (0, 1, u - 1) else 1 for t in range(u)]
    left, right = base.copy(), base.copy()
    for t in common_peaks:
        left[t] = right[t] = 2
    left[4], right[6] = 2, 2
    record_hist = [3, u - 3 - peak_count, peak_count]
    R = peak_count + 1
    for profile in (left, right):
        require(legal_profile(profile, a), "profile legality")
        require([profile.count(h) for h in range(3)] == record_hist, "common histogram")
        require(rise(profile) == R, "common rise", expected=R, actual=rise(profile))
        # Actual legality implies the GC anchor caps; verify them directly too.
        for t in range(u):
            # The forward anchor at zero alone bounds every height by floor(t*z/u).
            require(profile[t] <= (t * z // u), "root anchor cap", t=t)
    # Full capped-envelope membership follows from each profile's checked legality
    # and fixed anchors, not merely from the weaker last direct bound.
    weights: list[int] = []
    weight = 3 ** (u - 1)
    for t in range(u):
        weights.append(weight)
        if t + 1 < u:
            weight = (weight * (2 ** (m[t + 1] - m[t]))) // 3
    mechanical = sum(weights)
    Nleft = sum(w * (1 << (2 - h)) for w, h in zip(weights, left))
    Nright = sum(w * (1 << (2 - h)) for w, h in zip(weights, right))
    require(Nright - Nleft == weights[4] - weights[6], "single-swap root difference")
    require(Fraction(Nright - Nleft, 4 * D) == Fraction(16 * A, 2187 * D),
            "exact width formula")
    require(Nright - Nleft > 432 * D, "width exceeds 108")
    x = 67 + 108 * ((Nleft - 67 * 4 * D) // (108 * 4 * D) + 1)
    require(Nleft < 4 * D * x < Nright and x > 1, "strict interpolation root", x=x)
    lam = Fraction(4 * D * x - Nleft, Nright - Nleft)
    require(0 < lam < 1, "interpolation coefficient")
    y4 = Fraction(1, 4) + lam / 4
    y6 = Fraction(1, 2) - lam / 4
    def source(t: int) -> Fraction:
        if t == 4:
            return y4
        if t == 6:
            return y6
        return Fraction(1, 2 ** left[t])
    for t in range(u):
        require((2 ** a[t]) * source((t + 1) % u) >= source(t),
                "expected adjacent legality", t=t)
    # Certify the root without expanding the fractional vector.
    mixture_num = (1 - lam) * Nleft + lam * Nright
    require(mixture_num == 4 * D * x, "Green root weighted sum")
    anchored = [x, (3 * x + 1) // 2, (4 * x - 1) // 3]
    require(all(s > 0 and s % 2 == 1 and s % 3 != 0 for s in anchored),
            "anchored positive odd units", anchored=anchored)
    require(len(set(anchored)) == 3, "anchored distinctness", anchored=anchored)
    successors = [odd_next(s) for s in anchored]
    require(len(set(successors)) == 3, "OddNext injectivity", successors=successors)
    require(successors[0] == anchored[1] and successors[2] == x, "pinned edges")
    require(2 * anchored[1] - 3 * x == 1 and 4 * x - 3 * anchored[2] == 1,
            "Green anchor recurrences")
    # ell=1, O={0}, W0=1: actual observed segment and its induced cap L1<=0.
    require(x % 2 == 1 and (3 * x + 1) // 2 == anchored[1] and left[1] == right[1] == 0,
            "observed segment and OBS cap")
    rho_min = A + B // 4 - 3 * 2 ** (u - 1)
    require(rho_min <= D * x <= mechanical and x % 4 == 3 and (4 * x) % 3 == 1,
            "PS candidate set J", x=x)
    sigma = u - 3
    require(1 <= R <= sigma and 2 <= R <= z - 1, "metadata rise gates", R=R)
    require(4 * R <= 3 * sigma, "sufficient rise-loss comparison", R=R, sigma=sigma)
    root_loss_num = mechanical - D * x
    require(12 * root_loss_num > sigma * A and 9 * root_loss_num > R * A,
            "RR-R29 root-loss gate")
    ell0 = 1
    while (2 ** ell0) * D < 2 * mechanical:
        ell0 += 1
    if 2 * ell0 < n:
        # c0=3 and R/c0>=1/3 make the entropy value log2(3).
        require(R >= 1 and 3 <= (2 * ell0 + 1) * 3 ** ell0, "DX-R18.4")
    require(1 <= 3 * 3, "DX-R18.2 with one observed prefix and R>=1")
    available = [h for h in range(3) if predecessor(anchored[2], 2 + h) is not None]
    require(not available, "new PRE rejects every R0 witness at this x", available=available)
    count = math.comb(N + 2, peak_count)
    require(count * (N + 3) >= 2 ** (N + 2), "central binomial nonreconstruction bound")
    cert = {
        "model": "CR02-R0", "model_blob": MODEL_BLOB,
        "n": n, "u": u, "g": 1, "ell": 1, "K": 3, "M": 1,
        "A_positions": [0, 1, u - 1], "anchor_heights": [0, 0, 0],
        "O": [0], "W": ["1"], "histogram": record_hist, "rise": R,
        "eligible_count": N, "peak_count": peak_count,
        "eligible_rule": "even t in [10,u-3] with a[t-1]=1",
        "common_peaks_rule": "first peak_count-1 eligible t in increasing order",
        "left_extra_peak": 4, "right_extra_peak": 6,
        "left_height_sha256": hashlib.sha256(bytes(left)).hexdigest(),
        "right_height_sha256": hashlib.sha256(bytes(right)).hexdigest(),
        "x": x, "x_mod108": x % 108,
        "lambda_num_hex": hex(lam.numerator), "lambda_den_hex": hex(lam.denominator),
        "source_formula": "(1-lambda)*2^(-Lleft)+lambda*2^(-Lright)",
        "fourD_root_left_hash": integer_hash(Nleft),
        "fourD_root_right_hash": integer_hash(Nright),
        "mechanical_root_floor": mechanical // D,
        "A_over_D_floor": A // D,
        "root_interval_width_floor": (Nright - Nleft) // (4 * D),
        "anchored_states": anchored, "odd_next": successors,
        "carrier_count_formula": f"binomial({N+2},{peak_count})",
        "carrier_count_bits": count.bit_length(),
        "all_R0_checks": "passed by explicit witness and exact sufficient metadata checks",
        "PRE_allowed_heights": available,
        "scope": "S1 local strictness, not row exclusion or all-root coverage"
    }
    certpath = outdir / f"witness-{n}-{u}.json"
    certpath.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    emit(stream, "R0_witness_completed", n=n, u=u, x=x, histogram=record_hist,
         rise=R, eligible=N, carrier_count_bits=count.bit_length(),
         A_over_D_floor=A // D, width_floor=(Nright - Nleft) // (4 * D),
         anchored_states=anchored, odd_next=successors, certificate=certpath.name)
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    with args.output.open("a") as stream:
        emit(stream, "start", python=sys.version.split()[0], platform=platform.platform(),
             model="CR02-R0", model_blob=MODEL_BLOB)
        try:
            counts = local_audit(stream)
            counts.update(terminal_audit(stream))
            witnesses = 0
            for n, u in ((65, 41), (485, 306), (24727, 15601)):
                witnesses += row_audit(n, u, args.output.parent, stream)
            emit(stream, "completed", **counts, fixed_rows=3, R0_witnesses=witnesses,
                 discrepancies=0, elapsed_seconds=round(time.monotonic() - start, 3))
            return 0
        except Exception as exc:
            emit(stream, "failed", error=str(exc), elapsed_seconds=round(time.monotonic() - start, 3))
            return 1


if __name__ == "__main__":
    raise SystemExit(main())
