#!/usr/bin/env python3
"""ASH03 exact conditional matched reset cohort strengthening on ell42..49.

Prerecord: matching-run.md; source numerical triples: ASPEN03/05 capacity-results.csv.
This only postprocesses published source bounds; both mathematical source inputs
require independent review and no actual root/cycle is constructed.
"""
from fractions import Fraction

THRESHOLD = Fraction(583575000, 68)
# ell, UPWARD ceiling of unmatched canonical weight, actual joint label count,
# published original ASPEN minimum forced pair count. Literal source CSV rows.
ROWS = (
    (42, 1401776, 55612, 24),
    (43, 1401776, 51487, 24),
    (44, 1401776, 47648, 25),
    (45, 1401776, 43914, 26),
    (46, 1401776, 40306, 26),
    (47, 1401776, 36982, 27),
    (48, 1401776, 33612, 30),
    (49, 1401776, 30535, 31),
)


def main():
    assert len(ROWS) == 8 and [r[0] for r in ROWS] == list(range(42, 50))
    assert THRESHOLD > max(r[1] for r in ROWS)
    print("ell,unmatched_ceil,joint_labels,old_K,new_K,improvement,lower_ratio", flush=True)
    for ell, unmatched_ceil, nlabels, old_k in ROWS:
        assert 0 < nlabels and 0 <= unmatched_ceil < THRESHOLD
        floor_value = (THRESHOLD - unmatched_ceil) / (2 * nlabels)
        new_k = floor_value.numerator // floor_value.denominator + 1
        assert new_k >= old_k > 0
        print("%d,%d,%d,%d,%d,%d,%s" %
              (ell, unmatched_ceil, nlabels, old_k, new_k,
               new_k - old_k, str(floor_value)), flush=True)
    print("CONDITIONAL: one genuine original ARR matching label has"
          " at least new_K disjoint inversion pairs, assuming the"
          " independent ASH Q0..4 and ASPEN CP2 premises.", flush=True)


if __name__ == "__main__":
    main()
