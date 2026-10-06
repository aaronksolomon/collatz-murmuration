import math

import mpmath as mp

from tools.probe_wall_closure_budget import closure_budget_records
from tools.probe_wall_forced_address import mechanical_rooted_word


def _row(n: int, u: int) -> dict[str, str]:
    return {"row_type": "test", "k": "", "j": "", "n": str(n), "u": str(u)}


def test_closure_budget_record_uses_exact_integer_sign() -> None:
    n, u = 20, 12
    [record] = closure_budget_records(
        word=mechanical_rooted_word(n, u),
        row=_row(n, u),
        alphas=(0.25,),
    )
    cap = int(record["B"])
    prefix_ones = int(record["prefix_ones"])
    word = mechanical_rooted_word(n, u)
    rho = 0
    for index, bit in enumerate(word[:cap]):
        if bit:
            rho = 3 * rho + (1 << index)
    modulus = 1 << cap
    residue = int(record["R_mod_2_64"])
    endpoint = (pow(3, prefix_ones) * residue + rho) // modulus
    difference = pow(3, u - prefix_ones) * endpoint - (1 << (n - cap)) * residue
    assert int(record["closure_comparison"]) == (difference > 0) - (difference < 0)
    assert int(record["closure_difference_mod_2_64"]) == (
        ((difference > 0) - (difference < 0)) * (abs(difference) % (1 << 64))
    )


def test_closure_budget_log_identity_matches_exact_sign() -> None:
    n, u = 27, 17
    [record] = closure_budget_records(
        word=mechanical_rooted_word(n, u),
        row=_row(n, u),
        alphas=(0.25,),
    )
    log_ratio = mp.mpf(str(record["log2_closure_ratio"]))
    assert (log_ratio > 0) - (log_ratio < 0) == int(record["closure_comparison"])
    assert math.isfinite(float(record["log2_closure_budget_over_epsilon"]))


def test_quarter_cap_reproduces_first_catalog_forced_deficit() -> None:
    n, u = 1539, 971
    [record] = closure_budget_records(
        word=mechanical_rooted_word(n, u),
        row=_row(n, u),
        alphas=(0.25,),
    )
    assert int(record["quarter_forced_odd_count_delta"]) == -146
    assert int(record["closure_comparison"]) == -1
