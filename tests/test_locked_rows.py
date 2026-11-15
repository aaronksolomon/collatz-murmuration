from collections import Counter
from itertools import combinations

import pytest

from collatz.locked_rows import CompletionBounds, LockedRow


def test_previous_65_row_complete_certificate():
    row = LockedRow(65, 41, 19, 12)
    bounds = CompletionBounds(row)
    records = [bounds.trace(m, 28) for m in row.carrier()]
    assert row.minimum_cap == 1152 and len(records) == 192
    assert Counter(r["reason"] for r in records)["survivor"] == 0
    assert sum(r["j"] == 0 for r in records) == 62
    assert [(r["m"], r["j"], r["s"], r["x"]) for r in records if r["j"] == 28] == [(223, 28, 18, 325)]
    assert bounds.trace(703)["reason"] == "upper"


def test_small_row_suffix_extrema_against_all_completions():
    row = LockedRow(8, 5, 3, 2)
    bounds = CompletionBounds(row)
    for j in range(8):
        for s in range(6):
            check = bounds.check(7, j, s, 11)
            if not check["feasible"]:
                continue
            v = row.u - s
            offsets = []
            for sites in combinations(range(j, row.n), v):
                if all(p <= bounds.caps[s + t] for t, p in enumerate(sites)):
                    offsets.append(sum(3 ** (v - 1 - t) * 2 ** (p - j) for t, p in enumerate(sites)))
            assert offsets
            assert min(offsets) == check["lower"]
            assert max(offsets) == check["upper"]


def test_full_sr_row_does_not_pass_locking_guard():
    with pytest.raises(ValueError, match="not one"):
        LockedRow(10456, 6597, 1054, 665).validate()
