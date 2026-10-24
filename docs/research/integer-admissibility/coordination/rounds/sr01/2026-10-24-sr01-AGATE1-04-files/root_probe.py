"""Exact fixed-word SR01/AGATE1/04 root-transfer probe (author checker)."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import signal
import sys
import time
from decimal import Decimal, localcontext
from pathlib import Path

N, U = 10456, 6597
R, V, S, W = 4701, 2966, 5755, 3631


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def approximate(a: int, b: int) -> str:
    with localcontext() as ctx:
        ctx.prec = 24
        return str(Decimal(a) / Decimal(b))


def word_from_positions(length: int, positions: list[int]) -> list[int]:
    require(positions == sorted(set(positions)), "nonincreasing positions")
    require(all(0 <= p < length for p in positions), "position out of range")
    bits = [0] * length
    for p in positions:
        bits[p] = 1
    return bits


def affine_numerator(bits: list[int]) -> int:
    result = 0
    for j, bit in enumerate(bits):
        if bit:
            result = 3 * result + (1 << j)
    return result


def check_profile(name: str, bits: list[int], D: int, C: int,
                  b: list[int]) -> tuple[dict, dict]:
    require(len(bits) == N and sum(bits) == U, "wrong full-row counts")
    rho = affine_numerator(bits)
    value = rho
    minimum = canonical = rho
    minimum_phases = [0]
    canonical_phases = [0]
    walk = max_walk = 0
    phase_hash = hashlib.sha256()
    block_endpoint = None
    all_native = all_three_units = all_positive = True
    for j, bit in enumerate(bits):
        all_native &= (value & 1) == bit
        all_three_units &= value % 3 != 0
        all_positive &= value > 0
        if value < minimum:
            minimum, minimum_phases = value, [j]
        elif value == minimum and j != 0:
            minimum_phases.append(j)
        if walk > max_walk:
            max_walk, canonical, canonical_phases = walk, value, [j]
        elif walk == max_walk and j != 0:
            canonical_phases.append(j)
        if j == R:
            block_endpoint = value
        raw = value.to_bytes((value.bit_length() + 7) // 8, "big")
        phase_hash.update(len(raw).to_bytes(4, "big"))
        phase_hash.update(raw)
        next_numerator = 3 * value + D if bit else value
        require(next_numerator % 2 == 0, f"non-native rational step: {name}/{j}")
        value = next_numerator // 2
        walk += U - N * bit
    require(all_native and all_positive and all_three_units, "profile-domain failure")
    require(value == rho and walk == 0, "nonclosure")
    require(len(canonical_phases) == 1 and len(minimum_phases) == 1,
            "unexpected repeated extremum on coprime row")
    require(canonical >= minimum, "bad minimum")
    require(canonical <= C, "canonical cap")
    # Gap R1 for this SAME profile, with all numerators over D.
    require((canonical - minimum) * (1 << N) < C * D, "R1 gap violation")
    require(minimum * (1 << N) > canonical * pow(3, U), "relative gap violation")
    mphase = minimum_phases[0]
    mbits = bits[mphase:] + bits[:mphase]
    mpositions = [j for j, bit in enumerate(mbits) if bit]
    violations = [[t, p, b[t]] for t, p in enumerate(mpositions) if p > b[t]]
    gcd_rho = math.gcd(rho, D)
    summary = {
        "name": name,
        "root_approx": approximate(rho, D),
        "minimum_approx": approximate(minimum, D),
        "canonical_approx": approximate(canonical, D),
        "canonical_minus_minimum_approx": approximate(canonical - minimum, D),
        "minimum_phase": mphase,
        "canonical_phase": canonical_phases[0],
        "maximum_centered_walk": max_walk,
        "minimum_rooted_canonical_cap_violations": violations,
        "native_parity": all_native,
        "positive": all_positive,
        "all_three_units_in_localization": all_three_units,
        "exact_closure": value == rho,
        "least_period": N,
        "root_is_integer": gcd_rho == D,
        "phase_numerators_sha256": phase_hash.hexdigest(),
        "word_sha256": hashlib.sha256(bytes(bits)).hexdigest(),
        "transitions_checked": N,
    }
    evidence = {
        "name": name,
        "bits": "".join(map(str, bits)),
        "root_numerator": str(rho),
        "minimum_numerator": str(minimum),
        "canonical_numerator": str(canonical),
        "root_gcd_with_D": str(gcd_rho),
        "block_endpoint_numerator": None if block_endpoint is None else str(block_endpoint),
        "summary": summary,
    }
    return summary, evidence


def main(output: Path) -> None:
    if hasattr(signal, "alarm"):
        signal.alarm(30)
    sys.set_int_max_str_digits(100000)
    started = time.monotonic()
    output.mkdir(parents=True, exist_ok=False)
    powers = [1]
    for _ in range(U):
        powers.append(3 * powers[-1])
    pow2 = 1 << N
    D = pow2 - powers[U]
    require(D > 0 and math.gcd(N, U) == 1, "wrong row")
    b = [(N * t) // U for t in range(U)]
    h = [N - powers[U-t].bit_length() for t in range(U)]
    require(h[0] == 0, "row is not ultraclose")
    require(all(bb <= hh <= bb + 1 for bb, hh in zip(b, h)), "deadline comparison")
    C = sum(powers[U-1-t] << b[t] for t in range(U))
    H = sum(powers[U-1-t] << h[t] for t in range(U))
    grouped = powers[U] - (1 << U)
    aop_den = pow2 ** 6 - powers[U] ** 6
    aop_num = aop_den + 2 * U * powers[U] ** 6
    k = max(0, (C - 1).bit_length() - N)
    require(1 << (N+k) >= C, "root-gap bit threshold")
    proper = []
    for t in range(1, U):
        j = powers[t].bit_length()
        if j < N and (1 << (N-j)) > powers[U-t]:
            proper.append([j, t, U*j-N*t])
    brow = word_from_positions(R, [powers[t].bit_length()-1 for t in range(V)])
    grow = [1]*W + [0]*(S-W)
    DB, DG = (1 << R)-powers[V], (1 << S)-powers[W]
    CB, CG = affine_numerator(brow), powers[W]-(1 << W)
    require(DB > 0 and DG > 0 and U*R-N*V == 1, "R3 subblock slope/walk")
    require(CB*DG > CG*DB, "R3 strict fixed-point ordering fails")
    # Independent exact check of every proper B coefficient, not just its root.
    odds = 0
    for j, bit in enumerate(brow, 1):
        odds += bit
        if j < R:
            require(powers[odds] > (1 << j), "B is not coefficient first-hit")
    row = {
        "n": N, "u": U, "positive_D": True, "coprime": True,
        "minimum_lower_ceiling": (grouped + D - 1)//D,
        "canonical_root_upper_floor": C//D,
        "minimum_deadline_relaxation_upper_floor": H//D,
        "AOP_R2_minimum_upper_floor": (aop_num-1)//aop_den,
        "canonical_cap_approx": approximate(C, D),
        "deadline_cap_approx": approximate(H, D),
        "canonical_minimum_gap_bound_approx": approximate(C, pow2),
        "integer_gap_maximum": (C-1)//pow2,
        "equal_prefix_forcing_length": k,
        "deadline_exceptions": [[t, b[t], h[t]] for t in range(U) if h[t] != b[t]],
        "proper_positive_coefficient_boundaries": proper,
        "B_fixedpoint_approx": approximate(CB, DB),
        "G_fixedpoint_approx": approximate(CG, DG),
        "B_seam_centered_walk": U*R-N*V,
    }
    variants = [
        ("canonical_mechanical", word_from_positions(N, b)),
        ("minimum_deadline_maximizer", word_from_positions(N, h)),
        ("first_hit_B_then_grouped_G", brow+grow),
    ]
    summaries = []
    with (output / "evidence.jsonl").open("x", encoding="utf-8") as stream:
        stream.write(json.dumps({"n": N, "u": U, "D": str(D), "C": str(C),
                                 "H": str(H), "C_B": str(CB), "C_G": str(CG)})+"\n")
        stream.flush()
        for name, bits in variants:
            summary, evidence = check_profile(name, bits, D, C, b)
            if name == "first_hit_B_then_grouped_G":
                require(summary["minimum_phase"] == 0, "BG minimum-phase mismatch")
                require(summary["canonical_phase"] == R, "BG canonical-phase mismatch")
                require(int(evidence["canonical_numerator"]) - int(evidence["minimum_numerator"])
                        == DG*CB-DB*CG, "BG exact gap formula")
                require(summary["minimum_rooted_canonical_cap_violations"] == [[V,R,b[V]]],
                        "BG has more than the advertised single cap violation")
            stream.write(json.dumps(evidence, sort_keys=True)+"\n")
            stream.flush()
            summaries.append(summary)
            print(json.dumps(summary, sort_keys=True), flush=True)
    result = {
        "status": "PASS", "author_check_not_independent_review": True,
        "row": row, "profiles": summaries,
        "work": {"rational_profile_transitions": 3*N, "full_words": 3,
                 "ordinary_integer_trajectory_starts": 0,
                 "elapsed_seconds": round(time.monotonic()-started, 6)},
        "sha256": {"root_probe.py": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "evidence.jsonl": hashlib.sha256((output/"evidence.jsonl").read_bytes()).hexdigest()},
    }
    with (output / "summary.json").open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps(row, indent=2), flush=True)
    print("PASS " + str(output / "summary.json"), flush=True)
    if hasattr(signal, "alarm"):
        signal.alarm(0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    main(parser.parse_args().out)
