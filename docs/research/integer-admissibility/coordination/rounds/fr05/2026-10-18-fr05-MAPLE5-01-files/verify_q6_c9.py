"""Fixed closed-form M9 audit; see the preceding prerecord in run.md."""

from fractions import Fraction
from math import comb
import json
import sys

u = 137528045312
z = 80448749305
F = Fraction(145893750, 17)
K = 80940545457
pair_span = 90000
join_cutoff = 196608


def ceil_div(a, b):
    return -(-a // b)


def strict_count(value):
    return value.numerator // value.denominator + 1


strata = []
raw = {}
for ell in range(36, 45):
    for Q in (3, 4, 5):
        r0 = max(1, 47 - ell, ceil_div(2 * ell + 5 * Q - 29, 3))
        m = ell + r0
        H = 9 + ceil_div((47 + ell) * z, u) - ell - Q
        assert r0 <= 47 and H >= 0
        images = ceil_div(2 ** (H + 76), 4 * 3**m)
        multiplicity = min(48 - r0, images)
        count = multiplicity * comb(ell + Q - 1, Q)
        raw[ell, Q] = count
        strata.append(dict(ell=ell, Q=Q, r0=r0, m=m, H=H,
                           image_upper=images, raw_count=count))

assert len(strata) == 27
assert 2**93 < 4 * 3**59
assert raw[36, 5] == comb(40, 5) == 658008
assert raw[37, 5] == comb(41, 5) == 749398

low36 = 811965 + comb(40, 5)
low37 = 7 * comb(39, 3) + comb(40, 4) + comb(41, 5)
assert low36 == 1469973
assert low37 == 904761
assert sum(raw[36, Q] for Q in (3, 4, 5)) <= low36
assert sum(raw[37, Q] for Q in (3, 4, 5)) <= low37

q_pair = (u - 1) // pair_span
q_join = (u - 1) // join_cutoff
assert q_pair == 1528089 and q_join == 699503
rows = []
source_lowers = {}
for ell in range(36, 45):
    low = (low36 if ell == 36 else low37 if ell == 37 else
           comb(ell + 2, 3) + comb(ell + 3, 4) + comb(ell + 4, 5))
    assert sum(raw[ell, Q] for Q in (3, 4, 5)) <= low
    C = F - 991 - Fraction(K // (62 + ell), 256)
    mu = max(ell + ceil_div(2 * ell - 14, 3),
             1 + (ell + 2) * u // z)
    source = C - 37351 - 268161 - 1 - Fraction(8000000, mu) - low
    later = (source - 1 - q_pair) / 2
    pairs = strict_count(later)
    min_run = ceil_div(2 * ell + 1, 3)
    assert min_run >= 25
    assert Fraction((join_cutoff - 1) * 2**9, 3 * 2**min_run) < 1
    assert later > 870510
    source_lowers[ell] = source
    rows.append(dict(ell=ell, low_Q_allowance=low, mu=mu, C=str(C),
                     source_lower=str(source), distinct_tail_min=strict_count(source),
                     later_weight_lower=str(later), minimum_pairs=pairs,
                     minimum_short_joins=pairs - 1 - q_join,
                     minimum_run=min_run))

assert all(source_lowers[ell] > source_lowers[ell + 1]
           for ell in range(37, 44))
assert source_lowers[36] > source_lowers[44]
assert Fraction(K, 99 * 100 * 256) + Fraction(1, 256) < 32000
assert Fraction(8000000, 67) - Fraction(8000000, 79) < 19000
assert (comb(40, 3) + comb(41, 4) + comb(42, 5)) - low37 == 57057
assert comb(40, 2) + comb(41, 3) + comb(42, 4) == 123370
assert K // 106 == 763590051
assert rows[-1]['mu'] == 79
assert rows[-1]['low_Q_allowance'] == 1905849

print(json.dumps(dict(status="PASS", python=sys.version.split()[0],
                      formula_strata=len(strata), pair_span=pair_span,
                      join_cutoff=join_cutoff, strata=strata, rows=rows,
                      uniform=rows[-1]), indent=2))
