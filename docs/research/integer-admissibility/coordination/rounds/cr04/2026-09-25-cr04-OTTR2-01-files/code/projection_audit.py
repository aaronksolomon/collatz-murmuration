#!/usr/bin/env python3
"""Bounded, exact OTTR2/01 OAF6-R0 audit; standard library only.

Run from the matching files directory:
    python3 code/projection_audit.py --output data/projection-audit.json
This is not a row search or a common-root/R1 witness constructor.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
import platform
import sys
from typing import Any


def frac(x: F | int) -> str:
    return str(F(x))


def save(path: Path, result: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    tmp.replace(path)


def prefix_numerator(c: tuple[int, ...], high: int) -> tuple[int, int]:
    """C*s_end = 3**d*s_start + B for source 1 on high prefix, else 2."""
    d = len(c)
    assert 0 <= high <= d
    C = 1
    B = 0
    for j, cj in enumerate(c):
        assert cj in (2, 4)
        B += 3 ** (d - 1 - j) * C * (1 if j < high else 2)
        C *= cj
    return C, B


def local_certificate(c: tuple[int, ...], B: int) -> dict[str, Any]:
    """Odd/unit high-entry x and low-exit y; endpoint equation 2*C*y=3**d*x+B.

    Deterministic congruences additionally set x=2 mod 9 and y=3 mod 4,
    so adjoining 11 rise arcs yields odd/unit exterior states. This is
    an independent local port pair, never a cyclic/common-root claim.
    """
    C = 1
    for cj in c:
        C *= cj
    d = len(c)
    assert B % 2 == 1
    modulus = 4 * C
    x0 = ((2 * C - B) * pow(3 ** d, -1, modulus)) % modulus
    y0, rem = divmod(3 ** d * x0 + B, 2 * C)
    assert rem == 0 and x0 % 2 == y0 % 2 == 1
    # One direct CRT construction; no residue scan.
    k9 = ((2 - x0) * pow(modulus, -1, 9)) % 9
    k2 = ((3 - y0) // 2) % 2
    k = k9 + 9 * ((k2 - k9) % 2)
    x = x0 + modulus * k
    y = y0 + 2 * 3 ** d * k
    assert 0 <= k < 18
    assert x > 0 and y > 0
    assert x % 9 == 2 and y % 4 == 3
    assert x % 3 and y % 3
    assert 2 * C * y == 3 ** d * x + B
    succ, rem1 = divmod(3 * x + 1, c[0])
    pred, rem2 = divmod(c[-1] * y - 1, 3)
    left, rem3 = divmod(2 * x - 1, 3)
    right, rem4 = divmod(3 * y + 1, 2)
    assert (rem1, rem2, rem3, rem4) == (0, 0, 0, 0)
    for v in (x, y, succ, pred, left, right):
        assert v > 0 and v % 2 == 1 and v % 3 != 0
    assert left % 4 == 3
    return {
        'c': list(c), 'C': C, 'B': B, 'entry_high': x, 'exit_low': y,
        'successor_high': succ, 'predecessor_low': pred,
        'left_rise_low': left, 'right_rise_high': right,
        'root_residue_shift_k': k,
        'infinite_extension_x_step': 72 * C,
        'infinite_extension_y_step': 36 * 3 ** d,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result: dict[str, Any] = {
        'object': 'OTTR2/01 OAF6-R0', 'status': 'running',
        'python': sys.version, 'platform': platform.platform(),
        'source_sha256': source_hash,
        'scope': 'Exact projection/cut audit and independent local ports; not a cyclic R1 witness.',
    }
    save(args.output, result)
    try:
        patterns = list(product((2, 4), repeat=2))
        ratios: list[F] = []
        table = []
        for c0, c1 in patterns:
            U = F(1)
            V = F(c0, 3) + F(c0 * c1, 9)
            theta = V / (U + V)
            ratios.append(theta)
            table.append({'pattern': [c0, c1], 'V_over_U': frac(V), 'theta': frac(theta)})
        assert ratios == [F(10, 19), F(14, 23), F(20, 29), F(28, 37)]
        result['phase1_ratios'] = {'cases': 4, 'failures': 0, 'table': table}
        save(args.output, result)
        print('phase1: four exact Green ratios checked', flush=True)

        defects = []
        for indices in product(range(4), repeat=3):
            total = sum((ratios[i] for i in indices), F(0))
            defect = abs(total / 2 - 1)
            assert defect > 0
            defects.append((defect, indices, total))
        smallest = min(item[0] for item in defects)
        result['phase2_projection_defect'] = {
            'cases': len(defects), 'failures': 0,
            'minimum_abs_T_minus_one': frac(smallest),
            'minimizers': [
                {'pattern_indices': list(ix), 'theta_sum': frac(total)}
                for gap, ix, total in defects if gap == smallest
            ],
            'all_cases': [
                {'pattern_indices': list(ix), 'theta_sum': frac(total), 'abs_T_minus_one': frac(gap)}
                for gap, ix, total in defects
            ],
        }
        save(args.output, result)
        print(f'phase2: {len(defects)} triples; minimum defect {smallest}', flush=True)

        legal = [states for states in product((-1, 0, 2), repeat=6) if sum(states) == 0]
        assert len(legal) == 76
        saturated = [v for v in legal if v[:3] == (-1, -1, -1)]
        assert len(saturated) == 3
        min_lower: F | None = None
        min_upper: F | None = None
        for states in legal:
            P, Q = states.count(-1), states.count(2)
            assert P == 2 * Q
            if states[:3] == (-1, -1, -1):
                assert (P, Q) == (4, 2)
                assert states[3:].count(-1) == 1 and states[3:].count(2) == 2
            # The extrema are separable in mechanical choices, so these two
            # rational evaluations cover all 4**6 coefficient patterns exactly.
            E_min = sum((F(0) if s == -1 else F(1) if s == 0 else F(19, 9)
                         for s in states[:3]), F(0))
            T_min = sum((F(1) if s == -1 else min(ratios) if s == 0 else F(0)
                         for s in states[3:]), F(0))
            T_max = sum((F(1) if s == -1 else max(ratios) if s == 0 else F(0)
                         for s in states[3:]), F(0))
            lower = T_min + E_min - 1
            upper = 1 + 2 * E_min - T_max
            assert lower >= 0 and upper >= 0
            min_lower = lower if min_lower is None else min(min_lower, lower)
            min_upper = upper if min_upper is None else min(min_upper, upper)
        result['phase3_profile_cuts'] = {
            'ternary_assignments': 3 ** 6, 'legal_assignments': len(legal),
            'saturated_assignments': len(saturated), 'failures': 0,
            'mechanical_patterns_per_assignment': 4 ** 6,
            'exact_domain_assignment_pattern_pairs': len(legal) * 4 ** 6,
            'method': 'Exact separable minima of both inequality slacks, not pointwise enumeration.',
            'rational_slack_evaluations': 2 * len(legal),
            'minimum_lower_slack': frac(min_lower or 0),
            'minimum_upper_slack': frac(min_upper or 0),
        }
        save(args.output, result)
        print(f'phase3: {len(legal)} legal profiles, all 4096 patterns covered by exact extrema', flush=True)

        local_count = 0
        samples = []
        example_c = (2, 4, 2, 4, 4, 2, 4, 4)
        max_x = max_y = 0
        for c in product((2, 4), repeat=8):
            C, Bminus = prefix_numerator(c, 2)
            C0, Bzero = prefix_numerator(c, 3)
            Cplus, Bplus = prefix_numerator(c, 5)
            assert C == C0 == Cplus
            assert (Bzero + Bplus) % 2 == 0
            Bmid = (Bzero + Bplus) // 2
            for name, B in (('negative', Bminus), ('midpoint', Bmid)):
                cert = local_certificate(c, B)
                max_x = max(max_x, cert['entry_high'])
                max_y = max(max_y, cert['exit_low'])
                local_count += 1
                if c == example_c:
                    samples.append({'variant': name, **cert})
        result['phase4_independent_integer_ports'] = {
            'coefficient_words': 2 ** 8, 'variants_per_word': 2,
            'certificates': local_count, 'failures': 0,
            'endpoint_moduli': 'entry x=2 (mod 9), exit y=3 (mod 4)',
            'construction': 'one direct CRT choice; no root or residue search',
            'max_entry_high': max_x, 'max_exit_low': max_y,
            'samples': samples,
            'boundary': 'Independent local endpoint pairs; no shared root, cyclic closure, global screens, or R1 witness.',
        }
        assert local_count == 512
        result['status'] = 'completed'
        result['total_failures'] = 0
        save(args.output, result)
        print(f'phase4: {local_count} independent odd/unit port certificates; completed', flush=True)
    except Exception as exc:
        result['status'] = 'failed'
        result['error'] = f'{type(exc).__name__}: {exc}'
        save(args.output, result)
        raise


if __name__ == '__main__':
    main()
