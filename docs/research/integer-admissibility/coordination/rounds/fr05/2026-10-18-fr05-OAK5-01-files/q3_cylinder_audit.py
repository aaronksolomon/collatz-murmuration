#!/usr/bin/env python3
"""OAK5/01 preregistered exact reset-cylinder audit, ell 35..44, Q=3.

Pure integer finite enumeration.  Inference limited to necessary source-cylinder
conditions, not original ARR membership, one root/head or cycle closure.
"""

from itertools import combinations_with_replacement
from math import comb

LOWER = 2**71
UPPER = 2**85 + 2**45
Q = 3


def exact_C_word(word):
    """Forward-recurrence independent expression for 2**E*y - 3**R*x."""
    E = 0
    C = 0
    for exponent in word:
        C = 3 * C + (1 << E)
        E += exponent
    return C, E


def direct_C_word(word):
    """Separate explicit prefix-power formula, for regression checks."""
    E = 0
    total = 0
    for i, exponent in enumerate(word):
        total += 3 ** (len(word) - 1 - i) * (1 << E)
        E += exponent
    return total, E


def forward_exact(x, word):
    """Verify all true odd valuations and final reset marker independently."""
    assert (x & 1) == 1 and x > 0
    for exponent in word:
        m = 3 * x + 1
        q = 1 << exponent
        if m % q or (m // q) % 2 == 0:
            raise AssertionError(f"nonattained step exponent={exponent}, x={x}")
        x = m // q
        if x <= 0:
            raise AssertionError("nonpositive intermediate")
    if x % 4 != 3:
        raise AssertionError("terminal image not 3 mod4")
    return x


def audit():
    # Independent synthetic regressions comparing the two coefficient formulas.
    for word in [(1, 2), (1, 1, 5), (1, 1, 2, 3), (2, 5, 2), (1, 1, 1, 2, 2, 5)]:
        assert direct_C_word(word) == exact_C_word(word), word

    total = 0
    found = 0
    for ell in range(35, 45):
        r0 = (2 * ell - 14 + 2) // 3
        rs = list(range(r0, 48))
        expected = (48 - r0) * comb(ell + 2, Q)
        observed = survivors = 0
        examples = []
        # Reuse the r-specific odd inverses and constant parts across tail words.
        configs = []
        pow3ell = 3**ell
        for r in rs:
            R = r + ell
            E = r + 2 * ell + Q
            mod = 1 << (E + 2)
            assert mod > UPPER and E >= 92
            inv = pow(3**R, -1, mod)
            fixed = (3 << E) - pow3ell * (3**r - (1 << r))
            configs.append((r, E, mod - 1, inv, fixed))

        for positions in combinations_with_replacement(range(ell), Q):
            increments = [0] * ell
            for i in positions:
                increments[i] += 1
            tail = tuple(2 + v for v in increments)
            Ctail, Etail = exact_C_word(tail)
            assert Etail == 2 * ell + Q
            for r, E, mask, inv, fixed in configs:
                observed += 1
                C = pow3ell * (3**r - (1 << r)) + (1 << r) * Ctail
                # Unique residue for final image = 3 (mod 4).
                X = (fixed - (1 << r) * Ctail) * inv & mask
                if not (LOWER < X < UPPER):
                    continue
                # Independent coefficient and exact-trajectory audit of EVERY hit.
                word = (1,) * r + tail
                C_direct, E_direct = direct_C_word(word)
                assert E_direct == E and C_direct == C
                assert (3**(r+ell) * X + C - (3 << E)) & mask == 0
                Y = forward_exact(X, word)
                survivors += 1
                if len(examples) < 5:
                    examples.append((r, positions, X, Y))
        assert observed == expected, (ell, observed, expected)
        total += observed
        found += survivors
        print(f"ell={ell} rmin={r0} templates={observed} hits={survivors} examples={examples}", flush=True)

    assert total == 2875911, total
    print(f"TOTAL templates={total} hits={found} COMPLETE=True", flush=True)


if __name__ == "__main__":
    audit()
