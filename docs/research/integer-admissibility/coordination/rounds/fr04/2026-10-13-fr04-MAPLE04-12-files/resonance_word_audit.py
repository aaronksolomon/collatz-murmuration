"""Bounded MAPLE04/12 audit. Standard-library exact arithmetic; no root search."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import comb
from pathlib import Path

U = 137528045312
Z = 80448749305
LOW = 2**71
HIGH = 2**85 + 2**45  # exclusive adopted physical upper
P = (1,) * 33 + (2,) * 31 + (8,)
B = (1,) * 17 + (2,) * 24


def numerator(word: tuple[int, ...]) -> tuple[int, int]:
    """Return exponent total and exact affine numerator."""
    total, c = 0, 0
    for e in word:
        assert e >= 1
        c = 3 * c + 2**total
        total += e
    return total, c


def cylinder(word: tuple[int, ...], terminal_bits: int) -> dict[str, int]:
    """All positive starts for the word with odd/reset terminal marker."""
    assert terminal_bits in (1, 2)
    e_total, c = numerator(word)
    terminal = 1 if terminal_bits == 1 else 3
    modulus = 2 ** (e_total + terminal_bits)
    residue = (pow(3 ** len(word), -1, modulus) * (terminal * 2**e_total - c)) % modulus
    # Separately formulated modular backwards pullback, not another reviewer.
    back, mod = terminal, 2**terminal_bits
    for e in reversed(word):
        mod *= 2**e
        back = ((2**e * back - 1) * pow(3, -1, mod)) % mod
    assert (back, mod) == (residue, modulus)
    assert residue > 0 and residue % 2 == 1
    first_k = max(0, (LOW - residue + modulus - 1) // modulus)
    last_k = (HIGH - 1 - residue) // modulus
    count = max(0, last_k - first_k + 1)
    return dict(length=len(word), exponent_total=e_total, numerator=c,
                terminal_bits=terminal_bits, modulus=modulus, residue=residue,
                source_bit_length=residue.bit_length(), in_band_lift_count=count)


def forward(word: tuple[int, ...], start: int) -> dict[str, int]:
    value = start
    peak = value
    at65 = 0
    for i, e in enumerate(word, 1):
        a = 3 * value + 1
        actual = (a & -a).bit_length() - 1
        assert actual == e
        value = a >> e
        assert value > 0 and value % 2 == 1
        peak = max(peak, value)
        if i == 65:
            at65 = value
    return dict(start=start, after65=at65, end=value, maximum_bit_length=peak.bit_length())


def main() -> None:
    a = 53 * Z - 31 * U
    d = 12 * Z - 7 * U
    b = 24 * U - 41 * Z
    assert (a, d, b) == (414308493, 2688674476, 2274365983)
    assert 53 * d + 144 * a == 202160170220 < 2 * U
    near, other = [], []
    checks = 0
    for r in range(2, 92):
        floor_g = r * Z // U
        for g in range(floor_g - 1, floor_g + 3):
            residual = abs(g * U - r * Z)
            checks += 1
            if residual <= d:
                near.append([r, g, residual])
            else:
                other.append([residual, r, g])
    assert [row[:2] for row in near] == [[12, 7], [41, 24], [53, 31]]
    assert min(other) == [d + a, 65, 38]

    l25 = Fraction(7529450987, 8704)
    l26 = Fraction(8467384893, 4352)
    lall = Fraction(3440044857, 1088)
    table = []
    for ell, expected in [(25, 243), (26, 1610), (27, 1713), (28, 1734), (29, 1738), (32, 2824)]:
        n = comb(30, 31 - ell) if ell <= 28 else 0
        l = l25 if ell == 25 else (lall if ell == 32 else l26)
        near_lower = l - n
        k = near_lower / 1120
        count = k.numerator // k.denominator + 1
        assert count == expected
        table.append(dict(ell=ell, exception_count=n, near_lower=str(near_lower),
                          matching_lower=str(k), minimum_pairs=count))

    cuts = sorted({(-Z) % U} | {(i * Z) % U for i in range(55)})
    assert cuts.index(2 * d) == cuts.index(d) + 1
    q = d + 1
    s = (q * pow(Z, -1, U)) % U
    phase_check = dict(q=q, s=s, nonwrapping=(900 <= s < U - 106))
    assert d < q < 2 * d - 2 * a
    if phase_check['nonwrapping']:
        heights = [9]
        for j, e in enumerate(P + B):
            heights.append(heights[-1] + ((s+j+1)*Z//U - (s+j)*Z//U) - (e-1))
        assert min(heights) >= 9 and heights[65] == heights[106] == 9
        assert d < ((s+106)*Z % U) < 2*d
        phase_check.update(min_height=min(heights), max_height=max(heights),
                           height65=heights[65], height106=heights[106])

    cylinders = []
    for name, word in [('P', P), ('PB', P+B)]:
        for bits in (1, 2):
            row = cylinder(word, bits)
            row['word_name'] = name
            replay = forward(word, row['residue'])
            assert replay['end'] % (2**bits) == (1 if bits == 1 else 3)
            row['replay'] = replay
            cylinders.append(row)

    prefix_rows = []
    first_empty = None
    for j in range(1, len(P+B)+1):
        row = cylinder((P+B)[:j], 1)
        prefix_rows.append(dict(length=j, exponent_total=row['exponent_total'],
                                residue=row['residue'], modulus=row['modulus'],
                                in_band_lift_count=row['in_band_lift_count']))
        if first_empty is None and row['in_band_lift_count'] == 0:
            first_empty = row
    # Check the closed form for every prescribed prefix 1^33,2^k.
    prefix_formula_checks = 0
    for k in range(1, 32):
        expected_residue = 2**34 * pow(3**33, -1, 2**(2*k)) - 1
        assert cylinder((1,)*33 + (2,)*k, 1)['residue'] == expected_residue
        prefix_formula_checks += 1

    result = dict(schema='MAPLE04-12-fixed-audit-v1',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope='Four fixed cylinders; 106 fixed odd-terminal prefixes; exact RNC constants and six rows. No ARR/cycle or root/head licensing assertion.',
                  source_band=dict(lower=LOW, upper_exclusive=HIGH),
                  resonance=dict(checked_pairs=checks, near=near, minimum_outside=min(other)),
                  rnc_table=table, formal_phase=phase_check,
                  cylinders=cylinders, first_empty_prefix=first_empty,
                  prefix_closed_form_checks=prefix_formula_checks, prefix_rows=prefix_rows,
                  assertions='PASS')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
