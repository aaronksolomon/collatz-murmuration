#!/usr/bin/env python3
"""HERON13/10 finite falsification: corrected Dyck prefixes and local factor counts."""
from itertools import product
from collections import Counter
from math import comb, sqrt

PHI = (1 + sqrt(5)) / 2


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def histories(bits, initial):
    def rec(i, h):
        if i == len(bits):
            yield tuple(h)
            return
        for nxt in range(h[-1] + bits[i] + 1):
            h.append(nxt)
            yield from rec(i + 1, h)
            h.pop()
    yield from rec(0, [initial])


def prefix_code(heights):
    out = "U" * heights[0]
    for a, b in zip(heights, heights[1:]):
        d = a + 1 - b
        assert d >= 0
        out += "U" + "D" * d
    return out


def clean_count(bits):
    counts = {0: 1, 1: 1}
    for i, c in enumerate(bits):
        following = Counter()
        for h, ways in counts.items():
            for nxt in range(h + c + 1):
                b = c + h - nxt
                if b <= 1 and (i == len(bits) - 1 or nxt <= 1):
                    following[nxt] += ways
        counts = following
    return sum(counts.values())


def main():
    assert prefix_code((0, 0)) == "UD"
    assert prefix_code((0, 1)) == "U"
    assert prefix_code((0, 0)) + "D" * 0 == prefix_code((0, 1)) + "D" * 1
    assert 450000 * 169 ** 125 < 192 ** 125
    assert 168 * PHI < 300 and 336 * PHI < 600
    assert 17 ** 5 * 20 > 37 * 15 ** 5
    assert 37 ** 5 > 21 * 20 ** 5

    words = paths = rooted = path_defects = clean_words = 0
    max_paths = 0
    max_clean_ratio = 0.0
    for m in range(0, 8):
        for bits in product((0, 1), repeat=m):
            words += 1
            for start in (0, 1, 2):
                encodings = set()
                this_paths = 0
                for h in histories(bits, start):
                    this_paths += 1
                    code = prefix_code(h)
                    assert code not in encodings, ("encoding collision", bits, start, h)
                    encodings.add(code)
                    assert len(code) <= 2 * (m + start)
                    assert code.count("U") == m + start
                    balance = 0
                    for symbol in code:
                        balance += 1 if symbol == "U" else -1
                        assert balance >= 0
                    if start <= 1 and h[-1] <= 1:
                        rooted += 1
                        exc = sum(
                            hi >= 2 or c + hi - hn >= 2
                            for c, hi, hn in zip(bits, h, h[1:])
                        )
                        path_defects += exc
                assert this_paths < 2 * 4 ** (m + start), (bits, start, this_paths)
                paths += this_paths
                max_paths = max(max_paths, this_paths)

            # Independently count globally low-boundary paths by defect-mask.
            local_masks = Counter()
            for start in (0, 1):
                for h in histories(bits, start):
                    if h[-1] > 1:
                        continue
                    mask = sum(
                        (1 << i) for i, (c, hi, hn) in enumerate(zip(bits, h, h[1:]))
                        if hi >= 2 or c + hi - hn >= 2
                    )
                    local_masks[mask] += 1
            for mask, count in local_masks.items():
                j = mask.bit_count()
                assert count <= 2 * PHI ** (m + 2) * 600 ** j, (
                    "local defect factor count", bits, mask, count
                )
            for r in (0, 1, 2):
                actual = sum(n for mask, n in local_masks.items() if mask.bit_count() <= r)
                bound = 2 * PHI ** (m + 2) * sum(
                    comb(m, j) * 600 ** j for j in range(min(r, m) + 1)
                )
                assert actual <= bound, ("low-defect bound", bits, r, actual, bound)

    for m in range(0, 11):
        for bits in product((0, 1), repeat=m):
            clean_words += 1
            actual = clean_count(bits)
            bound = 2 * fibonacci(m + 3)
            assert actual <= bound, ("clean terminal-two bound", bits, actual, bound)
            max_clean_ratio = max(max_clean_ratio, actual / bound)

    print({
        "dyck_prefix_input_words": words,
        "all_legal_test_paths": paths,
        "max_paths_one_word_start": max_paths,
        "rooted_low_end_paths": rooted,
        "rooted_exception_sum": path_defects,
        "clean_input_words": clean_words,
        "max_clean_to_bound_ratio": max_clean_ratio,
        "old_balanced_encoding_collision": ((0, 0), (0, 1)),
        "corrected_prefix_collision_count": 0,
        "exact_450000_169pow125_below_192pow125": True,
        "observed_failures": 0,
    })


if __name__ == "__main__":
    main()
