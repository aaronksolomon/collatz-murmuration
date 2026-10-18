"""Twenty closed source-formula strata and four fixed matching substitutions."""
from fractions import Fraction as F
from math import comb
import json
import sys

u, z = 137528045312, 80448749305
mass, tau, cell_charge = F(145893750, 17), 524318, F(7161, 64)

def ceildiv(a, b):
    return (a + b - 1) // b

rows = []
for ell in range(35, 45):
    deletion, strata = F(0), []
    for Q in (3, 4):
        r0 = max(1, 47 - ell, ceildiv(2 * ell + 5 * Q - 29, 3))
        m = ell + r0
        H = 9 + ceildiv((47 + ell) * z, u) - ell - Q
        image_mult = ceildiv(2 ** (H + 76), 4 * 3 ** m)
        count = min(48 - r0, image_mult)
        per_tail = sum((F(1, 2 ** max(0, ell + Q - ceildiv((r + ell) * z, u)))
                        for r in range(48 - count, 48)), F(0))
        cap = comb(ell + Q - 1, Q) * per_tail
        deletion += cap
        strata.append(dict(Q=Q, r0=r0, m=m, H=H, image_mult=image_mult,
                           retained_runs=count, per_tail_weight=str(per_tail),
                           source_weight_cap=str(cap)))
    r3 = max(1, 47 - ell, ceildiv(2 * ell - 14, 3))
    mu = max(ell + r3, 1 + ((ell + 2) * u) // z)
    C9 = mass - 991 - F(80940545457 // (62 + ell), 256)
    V = C9 - 37351 - 268161 - 1 - F(8000000, mu)
    lower = (V - deletion - 1528090) / 2
    rows.append(dict(ell=ell, strata=strata, mu=mu, C9=str(C9),
                     combined_weight_cap=str(deletion), matching_lower=str(lower),
                     minimum_pairs=lower.numerator // lower.denominator + 1))

assert len(rows) == 10 and sum(len(r["strata"]) for r in rows) == 20
cap35 = F(963480)  # Uniform raw M1 allowance; stronger weighted values stay below it.
assert F(rows[0]["combined_weight_cap"]) <= cap35
assert all(F(r["combined_weight_cap"]) <= cap35 for r in rows)
assert all(F(r["combined_weight_cap"]) <= 193545 for r in rows[2:])
uniform35 = (F(rows[0]["C9"]) - 37351 - 268161 - 125001 - cap35 - 1528090) / 2
uniform37 = (F(rows[2]["C9"]) - 37351 - 268161 - 1 - F(8000000, 67)
             - 193545 - 1528090) / 2
assert uniform35 > 870510 and uniform37 > F(4049212059, 4352)
assert all(F(r["matching_lower"]) >= uniform35 for r in rows)
assert all(F(r["matching_lower"]) >= uniform37 for r in rows[2:])

short = []
for ell, T, per_word, expected_num, expected_count in (
    (21, 40000000, 1793, 29754696957, 138),
    (22, 40000000, 1793, 103786949757, 479),
    (22, 20000000, 1793, 29288288289, 136),
    (20, 40000000, 282, None, None),
):
    N, q = per_word * comb(23, ell - 1), (u - 1) // T
    lower = (F(25, 178) * (mass - N - 3 * tau - 1 - 7 * cell_charge)
             - cell_charge * q) / 1120
    numerator = 190624320025 - 27200 * N - 21669186 * q
    assert lower == F(numerator, 216903680) and lower > 0
    count = lower.numerator // lower.denominator + 1
    if expected_num is not None:
        assert numerator == expected_num and count == expected_count
    short.append(dict(ell=ell, span=T, cap_per_word=per_word,
                      exceptional_weight_cap=N, matching_lower=str(lower),
                      unreduced_numerator=numerator,
                      unreduced_denominator=216903680, minimum_pairs=count))

print(json.dumps(dict(python=sys.version.split()[0],
                     domain="20 source-formula strata; 4 short matching substitutions",
                     uniform_Q5_35_44=str(uniform35), uniform_Q5_37_44=str(uniform37),
                     long_rows=rows, short_rows=short, status="PASS"), indent=2))
