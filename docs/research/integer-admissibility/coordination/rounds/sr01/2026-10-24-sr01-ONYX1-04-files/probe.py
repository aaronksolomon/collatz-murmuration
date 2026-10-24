#!/usr/bin/env python3
"""ONYX1/04 preregistered fixed-row, fixed-word and bounded native-head probe.

This is not a minimum-start census. Only five specified rational words and
at most four native shadows per distinct 64-bit head are evaluated.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import signal
import time
import traceback
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Any

N_TOTAL, U_TOTAL = 10456, 6597
HEAD_LIMIT = 64
OUT = Path(__file__).resolve().parent


def rat(x: Fraction) -> dict[str, str]:
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}


def approx(x: Fraction) -> str:
    with localcontext() as ctx:
        ctx.prec = 50
        return format(Decimal(x.numerator) / Decimal(x.denominator), ".12f")


def ceil_div(a: int, b: int) -> int:
    if b <= 0:
        raise ValueError("positive denominator required")
    return -((-a) // b)


def window(residue: int, depth: int, lower: int, upper: int) -> dict[str, Any]:
    """Count a dyadic cylinder intersected with m=3 mod4, 3 not dividing m."""
    raw_modulus = 1 << depth
    if depth < 2:
        compatible = (3 % raw_modulus == residue)
        modulus, residue = 4, 3
    else:
        compatible = (residue % 4 == 3)
        modulus = raw_modulus
    if not compatible:
        return {"count": 0, "first_up_to_four": [], "reason": "mod4 conflict"}
    lo = ceil_div(lower - residue, modulus)
    hi = (upper - residue) // modulus
    if hi < lo:
        return {"count": 0, "first_up_to_four": [], "reason": "empty interval"}
    bad = (-residue * pow(modulus, -1, 3)) % 3
    excluded = (hi - bad) // 3 - ((lo - 1 - bad) // 3)
    count = hi - lo + 1 - excluded
    representatives: list[int] = []
    k = lo
    while k <= hi and len(representatives) < 4:
        if k % 3 != bad:
            representatives.append(residue + modulus * k)
        k += 1
    if any(m < lower or m > upper or m % 4 != 3 or m % 3 == 0
           for m in representatives):
        raise AssertionError("window representative invalid")
    return {"count": count, "first_up_to_four": representatives,
            "progression_residue": residue, "modulus": modulus,
            "parameter_lo": lo, "parameter_hi": hi, "excluded_parameter_mod3": bad}


def main() -> None:
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("50-second guard")))
    signal.alarm(50)
    started = time.monotonic()
    evidence: dict[str, Any] = {"status": "running", "row": [N_TOTAL, U_TOTAL],
        "python": platform.python_version(), "new_integer_transitions": 0,
        "rational_branch_updates": 0, "scalar_count_tests": 0,
        "minimum_start_census": False, "new_rows": False,
        "review_status": "author computation; noncoauthor review pending"}
    with (OUT / "progress.log").open("x", encoding="utf-8") as log, \
         (OUT / "evidence.json").open("x", encoding="utf-8") as evidence_file:
        def progress(message: str) -> None:
            line = f"{time.monotonic()-started:.6f}s {message}"
            print(line, flush=True)
            print(line, file=log, flush=True)
        try:
            p3 = [1]
            for _ in range(U_TOTAL):
                p3.append(3 * p3[-1])
            n, u = N_TOTAL, U_TOTAL
            D = (1 << n) - p3[u]
            assert math.gcd(n, u) == 1 and D > 0
            assert (1 << 1054) < p3[665]
            assert (1 << (n+1)) < 3 * p3[u]
            assert 665*n - 1054*u == 2
            assert 665*485 - 1054*306 == 1
            assert n == 2*485 + 9*1054 and u == 2*306 + 9*665
            denom = (1 << (6*n)) - p3[u]**6
            upper = (denom + 2*u*p3[u]**6 - 1) // denom
            lower = ceil_div(p3[u] - (1 << u), D)
            with localcontext() as ctx:
                ctx.prec = 50
                detuning = Decimal(n) - Decimal(u)*Decimal(3).ln()/Decimal(2).ln()
            evidence["parameters"] = {
                "D": str(D), "detuning_approx": str(detuning),
                "aop_minimum_upper": upper, "affine_minimum_lower": lower,
                "full_minimum_window": window(0, 0, lower, upper),
                "exact_power_and_determinant_checks": "passed"}
            candidates = []
            for k in range(1, u):
                length = p3[k].bit_length()
                evidence["scalar_count_tests"] += 1
                if length < n and p3[u-k] < (1 << (n-length)):
                    candidates.append([length, k])
            expected = [[485+1054*h, 306+665*h] for h in range(10)]
            assert candidates == expected, (candidates, expected)
            evidence["proper_contraction_count_pairs"] = candidates
            progress(f"exact parameters and {u-1} scalar count checks passed; window [{lower},{upper}]")

            records = []
            heads: dict[str, list[int]] = {}
            for h in range(5):
                length, k = expected[h]
                r, v = n-length, u-k
                positions = [p3[t].bit_length()-1 for t in range(k)]
                prefix = [0]*length
                for pos in positions:
                    prefix[pos] = 1
                word = prefix + [1]*v + [0]*(r-v)
                assert len(word) == n and sum(word) == u
                R = 0
                for pos in positions:
                    R = 3*R + (1 << pos)
                L = p3[v] - (1 << v)
                B, A, C, F = 1 << length, p3[k], p3[v], 1 << r
                root_numerator = C*R + B*L
                displacement = Fraction((F-C)*R - (B-A)*L, D)
                old_bound = Fraction((F-C)*R, D)
                root = Fraction(root_numerator, D)
                assert displacement > 0
                # A distinct full-word polynomial composition checks the numerator.
                rho, odd_so_far = 0, 0
                for j, bit in enumerate(word):
                    rho = (3 if bit else 1)*rho + bit*(1 << j)
                    odd_so_far += bit
                assert rho == root_numerator and odd_so_far == u
                num = root_numerator
                first_coeff = None
                canonical_max, canonical_index = 0, 0
                odd_so_far = 0
                min_index, min_num = 0, num
                checkpoints = []
                checkpoint_at = {0, HEAD_LIMIT, length, length+v, n}
                for j in range(n+1):
                    if j in checkpoint_at:
                        checkpoints.append({"boundary": j, "state": rat(Fraction(num, D)),
                                            "odd_sources": odd_so_far})
                    if 0 < j < n:
                        assert num > root_numerator, (h, j, "minimum failure")
                        if first_coeff is None and (1 << j) > p3[odd_so_far]:
                            first_coeff = j
                        walk = u*j-n*odd_so_far
                        if walk > canonical_max:
                            canonical_max, canonical_index = walk, j
                    if num < min_num:
                        min_index, min_num = j, num
                    if j == length:
                        assert Fraction(num-root_numerator, D) == displacement
                    if j == n:
                        break
                    bit = word[j]
                    assert num % 2 == bit, (h, j, "non-native rational parity")
                    updated = (3 if bit else 1)*num + bit*D
                    assert updated % 2 == 0
                    num = updated // 2
                    assert num > 0
                    odd_so_far += bit
                    evidence["rational_branch_updates"] += 1
                assert num == root_numerator and first_coeff == length
                assert canonical_index == length and canonical_max == 9-2*h
                assert min_index == 0 and odd_so_far == u
                head = "".join(map(str, word[:HEAD_LIMIT]))
                heads.setdefault(head, []).append(h)
                word_text = "".join(map(str, word))
                records.append({"h": h, "first_hit_length": length, "first_hit_odd_count": k,
                    "walk_height": canonical_max, "numerical_minimum_index": 0,
                    "canonical_index": canonical_index,
                    "prefix_maximum_numerator": str(R), "suffix_minimum_numerator": str(L),
                    "minimum": rat(root), "minimum_approx": approx(root),
                    "sharp_displacement": rat(displacement), "displacement_approx": approx(displacement),
                    "even_integer_upper": 2*(displacement.numerator//(2*displacement.denominator)),
                    "aop_displacement_upper": rat(old_bound), "aop_displacement_approx": approx(old_bound),
                    "aop_even_integer_upper": 2*(old_bound.numerator//(2*old_bound.denominator)),
                    "rational_native_and_minimum_checks": "passed",
                    "least_period_reason": "native rational profile, gcd(n,u)=1",
                    "prefix_word": "".join(map(str, prefix)), "tail_ones": v, "tail_zeros": r-v,
                    "full_word_sha256": hashlib.sha256(word_text.encode()).hexdigest(),
                    "checkpoints": checkpoints})
                evidence["profiles"] = records
                progress(f"h={h}: root {approx(root)}, sharp gap {approx(displacement)}, integer even cap {records[-1]['even_integer_upper']}")

            head_records = []
            for head, owners in heads.items():
                rho, odd = 0, 0
                cylinders = []
                first_empty = None
                for depth in range(HEAD_LIMIT+1):
                    modulus = 1 << depth
                    residue = (-rho * pow(p3[odd], -1, modulus)) % modulus if depth else 0
                    record = {"depth": depth, "odd_sources": odd, "rho": str(rho),
                              "residue": residue, "raw_modulus": modulus,
                              **window(residue, depth, lower, upper)}
                    cylinders.append(record)
                    if first_empty is None and record["count"] == 0:
                        first_empty = depth
                    if depth < HEAD_LIMIT:
                        bit = int(head[depth])
                        rho = (3 if bit else 1)*rho + bit*(1 << depth)
                        odd += bit
                selection_depth = first_empty-1 if first_empty is not None else HEAD_LIMIT
                assert selection_depth >= 0
                selected = cylinders[selection_depth]["first_up_to_four"]
                native_traces = []
                for m in selected:
                    states, bits = [m], []
                    for _ in range(HEAD_LIMIT):
                        x = states[-1]
                        bit = x % 2
                        states.append((3*x+1)//2 if bit else x//2)
                        bits.append(bit)
                        evidence["new_integer_transitions"] += 1
                    mismatch = next((j for j in range(HEAD_LIMIT) if str(bits[j]) != head[j]), None)
                    first_descent = next((j for j in range(1,HEAD_LIMIT+1) if states[j] < m), None)
                    a = 0
                    first_coeff = None
                    for j, bit in enumerate(bits, 1):
                        a += bit
                        if first_coeff is None and (1 << j) > p3[a]:
                            first_coeff = j
                    assert all(str(bits[j]) == head[j] for j in range(selection_depth))
                    if first_empty is not None:
                        assert mismatch == first_empty-1
                    native_traces.append({"start": m, "states": states,
                        "source_bits": "".join(map(str,bits)),
                        "matched_head_length": selection_depth,
                        "first_mismatch_source_position": mismatch,
                        "first_descent_boundary": first_descent,
                        "first_coefficient_crossing_boundary": first_coeff})
                head_records.append({"head": head, "profiles_h": owners,
                    "first_empty_depth": first_empty, "selection_depth": selection_depth,
                    "cylinders": cylinders, "selected_native_traces": native_traces})
                evidence["head_tests"] = head_records
                progress(f"head shared by {owners}: first empty depth {first_empty}, native shadows {selected}")
            evidence["status"] = "PASS"
            evidence["code_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
            evidence["elapsed_seconds"] = time.monotonic()-started
            progress(f"PASS: {evidence['rational_branch_updates']} rational updates; {evidence['new_integer_transitions']} native transitions; no census")
        except BaseException as exc:
            evidence["status"] = "FAILED"
            evidence["error"] = repr(exc)
            progress(traceback.format_exc())
            raise
        finally:
            json.dump(evidence, evidence_file, indent=2, ensure_ascii=False)
            evidence_file.write("\n")
            evidence_file.flush()
            signal.alarm(0)


if __name__ == "__main__":
    main()
