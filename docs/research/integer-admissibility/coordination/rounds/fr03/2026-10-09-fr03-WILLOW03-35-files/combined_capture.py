"""WILLOW03/35: actual original ARR same-label source parity and stopped-code bound.

Bounded test after the preregistered protocol and transparent abort/correction
in WILLOW03/35-files/run.md. Only necessary arithmetic, not real cycle generation.
"""
from fractions import Fraction
from math import comb
import json

U, Z = 137_528_045_312, 80_448_749_305
LOWER = Fraction(145_893_750, 17)
SPLIT = Fraction(1_095_633, 12_800)


def ceildiv(a: int, b: int) -> int:
    return -(-a // b)


def count_N(L: int, Q: int) -> int:
    return sum(comb(min(Q, L - 2 * j + 1) + j - 1, j - 1)
               for j in range(ceildiv(L - Q, 2), (L + 1) // 2 + 1))


def row(ell: int) -> dict:
    rmin = max(1, ceildiv(2 * ell - 29, 3))
    P = sum(1 + (3 * r + 29 - 2 * ell) // 5 for r in range(rmin, 48))
    T = int(LOWER // (SPLIT * P)) + 1
    survivors = []
    removed_stop = removed_word = removed_height = 0
    captured = uncaptured = skipped_high_excess_inventory = candidate_labels = 0
    for r in range(rmin, 48):
        qmax = (3 * r + 29 - 2 * ell) // 5
        for Q in range(qmax + 1):
            E = r + 2 * ell + Q
            R = r + ell
            cmax = ceildiv(R * Z, U)
            for h in range(10):
                if h + cmax - ell - Q < 0:
                    removed_height += 1
                    continue
                candidate_labels += 1
                words = comb(ell + Q - 1, Q)
                wcap = words * (1 << max(0, h + 68 - E))
                if E >= h + 70 and Q < h + 70 - r:
                    captured += 1
                    scap = count_N(h + 70 - r, Q)
                    physical_upper = min(wcap, scap)
                else:
                    if E < h + 70:
                        uncaptured += 1
                    else:
                        skipped_high_excess_inventory += 1
                    scap = None
                    physical_upper = wcap
                if physical_upper >= T:
                    survivors.append([r, h, Q, physical_upper, wcap, scap, E >= h + 70])
                elif wcap < T:
                    removed_word += 1
                else:
                    removed_stop += 1
    survivors.sort(key=lambda x: (x[2], x[3], x[0], x[1]))
    if ell >= 33:
        assert uncaptured == 0 and skipped_high_excess_inventory == 0, (
            'Uncaptured/unsupported stopped-code case', ell,
            uncaptured, skipped_high_excess_inventory)
    if ell == 44:
        assert count_N(53, 2) == 352
        assert int(T) == 403
        assert [23, 6, 2] not in [x[:3] for x in survivors]
    return dict(
        ell=ell, mandatory_label_sources=T, rQ_types=P,
        captured_labels=captured, uncaptured_labels=uncaptured,
        unsupported_high_excess_code_labels=skipped_high_excess_inventory,
        excluded_by_height=removed_height,
        excluded_by_word=removed_word,
        excluded_by_stopped_prefix_only=removed_stop,
        surviving_arithmetic_label_count=len(survivors),
        first_surviving_arithmetic_label=survivors[0] if survivors else None,
        minimum_surviving_Q=survivors[0][2] if survivors else None,
        first_5_survivors=survivors[:5] if ell in
        [1, 20, 30, 31, 32, 33, 38, 40, 41, 42, 43, 44] else None)


def main() -> None:
    rows = [row(ell) for ell in range(1, 45)]
    assert count_N(41, 8) == 843944
    print(json.dumps(dict(
        source='WILLOW03/35 original ARR same-source full-word/stopped-code bounds',
        scope='genuine-target necessary label counts; no actual cycle generated',
        lower_selected_weight=str(LOWER), rows=rows),
        sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
