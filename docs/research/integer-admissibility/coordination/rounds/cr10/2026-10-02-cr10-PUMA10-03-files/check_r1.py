#!/usr/bin/env python3
"""PUMA10/03 R1. Bounded exact checks of the shared early-defect chain."""
from __future__ import annotations
import hashlib
import json
import math
from decimal import Decimal, localcontext
from pathlib import Path
from time import process_time

START = process_time()
records = 0


def tick() -> None:
    global records
    records += 1
    if records > 100_000 or process_time() - START > 35:
        raise RuntimeError('Registered record/process-time cap reached')


def rho(word: list[int]) -> int:
    p, two = 0, 1
    for bit in word:
        if bit:
            p = 3 * p + two
        two <<= 1
    return p


def heights(word: list[int]) -> list[int]:
    n, u = len(word), sum(word)
    pos = [j for j, bit in enumerate(word) if bit]
    H = [n * t // u - j for t, j in enumerate(pos)] + [0]
    assert H[0] == H[-1] == 0 and min(H) >= 0
    for t in range(u):
        a = (t + 1) * (n - u) // u - t * (n - u) // u
        gap = a + H[t] - H[t + 1]
        assert gap >= 0
        assert gap == (pos[t + 1] if t + 1 < u else n) - pos[t] - 1
    return H


def windows(word: list[int], k: int) -> tuple[int, ...]:
    count, out, n = sum(word[:k]), [], len(word)
    for i in range(n):
        out.append(count)
        count += word[(i + k) % n] - word[i]
    return tuple(out)


def main() -> None:
    rows = []
    total_words = 0
    with localcontext() as ctx:
        ctx.prec = 90
        ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
        for u in range(25, 402, 2):
            tick()
            n = 2 * int((Decimal(u) * ln3 / (2 * ln2)).to_integral_value(rounding='ROUND_CEILING'))
            if n > 2000 or n * u > 400_000:
                raise RuntimeError('Registered size cap reached')
            if math.gcd(n, u) != 1:
                continue
            d, r = n // 2, (u - 1) // 2
            if not (3 * r < 2 * d and 3 * d < 5 * r):
                continue
            eps = n * ln2 - u * ln3
            if not (0 < u * eps < 6 * ln2):
                continue
            assert (1 << (n * u)) < 64 * 3 ** (u * u)
            A, B = 3 ** r, 1 << d
            D = B * B - 3 * A * A
            assert D > 1 and A < B < 2 * A
            transcript = None
            previous = None
            first = last = None
            residues = set()
            max_height = 0
            Rmax = 0
            words_checked = 0
            for h in range(3, r):
                tick()
                Hbase = [int(4 <= t <= h) for t in range(r)] + [0]
                pos = [d * t // r - Hbase[t] for t in range(r)]
                v = [0] * d
                for j in pos:
                    assert v[j] == 0
                    v[j] = 1
                assert heights(v) == Hbase
                assert v[:3] == [1, 1, 0]
                W = v + v
                W[2] = 1
                assert sum(W) == u and len(W) == n
                H = heights(W)
                max_height = max(max_height, max(H))
                assert max(H) <= 4
                observed = windows(W, d)
                if transcript is None:
                    transcript = observed
                else:
                    assert observed == transcript
                assert set(windows(W, n)) == {u}
                beta, p = rho(v), rho(W)
                assert p == beta * (A + B) + 14 * A * A // 9
                R = 9 * beta + 7 * (B - A)
                assert 9 * (B - A) * p == 9 * beta * D + 2 * A * A * R
                assert math.gcd(D, p) == math.gcd(D, R)
                assert 0 < R < D
                assert p % D != 0
                Rmax = max(Rmax, R)
                residues.add(p % D)
                if previous is not None:
                    old_H, old_p = previous
                    diff = [a - b for a, b in zip(H, old_H)]
                    assert set(diff) <= {0, 1} and sum(diff) == 2
                    assert old_p > p and (old_p - p) % 4 == 0
                    assert math.gcd(D, (old_p - p) // 4) == 1
                current = (H, p, hashlib.sha256(bytes(W)).hexdigest())
                if first is None:
                    first = current
                last = current
                previous = (H, p)
                words_checked += 1
            assert first is not None and last is not None
            child_H, child_p, child_hash = first
            parent_H, parent_p, parent_hash = last
            diff = [a - b for a, b in zip(parent_H, child_H)]
            assert set(diff) <= {0, 1} and sum(diff) == 2 * (r - 4)
            assert max(child_H) > 0
            assert (child_p - parent_p) % 4 == 0
            mass = (child_p - parent_p) // 4
            assert 24 * mass >= (r - 4) * A * A
            assert len(residues) == words_checked == r - 3
            total_words += words_checked
            rows.append({
                'n': n, 'u': u, 'd': d, 'r': r,
                'max_parent_or_child_height': max_height,
                'distinct_nonzero_phases': len(residues),
                'all_neighbor_removal_gcds_D': 1,
                'macro_support': sum(diff), 'support_over_u': str(Decimal(sum(diff)) / u),
                'macro_mass_over_D': str(Decimal(mass) / D),
                'Lambda_minus_one': str(eps.exp() - 1), 'u_log_Lambda': str(u * eps),
                'exact_criticality_check': '2^(n*u) < 64*3^(u*u)',
                'nonzero_test_Rmax_below_D': Rmax < D,
                'parent_word_sha256': parent_hash, 'child_word_sha256': child_hash,
            })
    result = {
        'status': 'all asserted checks passed',
        'registration_commit': '65f7356d9db40bfdb5d8c8bb76351452ba613f50',
        'candidate_records': records, 'cpu_seconds': process_time() - START,
        'rows_checked': len(rows), 'chain_words_checked': total_words, 'rows': rows,
        'scope': 'Finite exact calibration. No zero parent, integer orbit, J2, source population or full-lattice neutral-freeness asserted.'
    }
    data = json.dumps(result, indent=2) + '\n'
    assert len(data.encode()) <= 200_000
    Path(__file__).with_name('output_r1.json').write_text(data)
    print(data)

if __name__ == '__main__':
    main()
