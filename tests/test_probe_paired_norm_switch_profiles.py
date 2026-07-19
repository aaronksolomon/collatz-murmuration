import json
from pathlib import Path

import sympy as sp

from tools.probe_paired_norm_switch_profiles import (
    X,
    classify_switch,
    factor_degrees,
    multiplicative_order_mod_factor,
    valuation,
)

SWITCH_PATH = Path("working_data/prime_local_coordination/two_knight_prime_local_n60_20260718_switches.jsonl")


def test_exact_valuation_and_factor_degrees() -> None:
    assert valuation(7**3 * 11, 7) == 3
    poly = sp.Poly((X - 1) * (X**2 + 1), X, modulus=3)
    assert factor_degrees(poly) == (1, 2)


def test_twist_order_in_an_irreducible_factor_field() -> None:
    factor = sp.Poly(X**2 + X + 1, X, modulus=5)
    assert multiplicative_order_mod_factor(factor, gamma=1, torsor_order=3) == 3


def test_known_prime_11_switch_has_two_disjoint_off_diagonal_hits() -> None:
    witness = json.loads(SWITCH_PATH.read_text().splitlines()[0])
    record = classify_switch(witness)
    assert (record["n"], record["u"], record["prime"]) == (32, 19, 11)
    assert record["tame"] == 1
    assert record["diagonal_flag"] == 0
    assert record["shared_gcd_degree"] == 0
    assert record["g2_degree"] > 0
    assert record["g3_degree"] > 0
    assert record["exact_off_two_valuation"] >= 1
    assert record["exact_off_three_valuation"] >= 1
    assert all(19 % int(order) == 0 for order in record["g2_off_twist_orders"].split(";"))
    assert all(32 % int(order) == 0 for order in record["g3_off_twist_orders"].split(";"))
