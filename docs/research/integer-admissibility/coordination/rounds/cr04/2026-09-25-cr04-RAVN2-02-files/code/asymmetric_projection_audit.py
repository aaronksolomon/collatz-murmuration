#!/usr/bin/env python3
"""Exact, bounded audit of the local RAVN2-P1/P2 projection certificates.

This is not a search for roots, R1 witnesses, or Collatz cycles. It checks only
six-component exact-count configurations and the preregistered Green labels.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path

M_VALUES = (10, 14, 20, 28)
CHOICES = (-1, 0, 2)


def rational(value: Fraction | int) -> str:
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def innovation(choice: int, m: int) -> int:
    if choice == -1:
        return 9
    if choice == 0:
        return 0
    if choice == 2:
        return -m
    raise ValueError(f"Unexpected local choice: {choice}")


def audit() -> dict[str, object]:
    coefficient_table = []
    for c0, c1 in itertools.product((2, 4), repeat=2):
        # Clear the local Green denominator independently: successive weights
        # are 9, 3*c0, c0*c1. The two-extension innovation sums the last two.
        weights = (9, 3 * c0, c0 * c1)
        m = weights[1] + weights[2]
        assert Fraction(weights[1], weights[0]) == Fraction(c0, 3)
        assert Fraction(weights[2], weights[1]) == Fraction(c1, 3)
        assert m == c0 * (3 + c1)
        coefficient_table.append({"c0": c0, "c1": c1, "A": 9, "B": m})
    assert {row["B"] for row in coefficient_table} == set(M_VALUES)

    raw = list(itertools.product(CHOICES, repeat=6))
    legal = [epsilon for epsilon in raw if sum(epsilon) == 0]
    layer_counts: dict[str, int] = {}
    for epsilon in legal:
        p, q = epsilon.count(-1), epsilon.count(2)
        assert p == 2 * q
        key = f"P={p},Q={q}"
        layer_counts[key] = layer_counts.get(key, 0) + 1
    assert len(raw) == 729 and len(legal) == 76

    triples = list(itertools.product(M_VALUES, repeat=3))
    cut_checks = 0
    saturated_checks = 0
    for epsilon in legal:
        s_numerators = [
            sum(9 - innovation(epsilon[i], ms[i]) for i in range(3))
            for ms in triples
        ]
        u_values = [
            sum((Fraction(innovation(epsilon[j + 3], ms[j]) + ms[j], 9 + ms[j])
                 for j in range(3)), Fraction(0))
            for ms in triples
        ]
        for s_num in s_numerators:
            assert s_num >= 0
            for u in u_values:
                assert 9 - s_num <= 9 * u <= 9 + 2 * s_num, (epsilon, s_num, u)
                if s_num == 0:
                    assert u == 1, (epsilon, u)
                    saturated_checks += 1
                cut_checks += 1
    assert cut_checks == 76 * 4096

    # The weak target uses p_I=1, q_J=1/2 and a half-mixture of activation
    # codewords of weights three and six; the expected resource is exactly zero.
    assert -3 + 2 * Fraction(3, 2) == 0
    ordered_targets = []
    grouped: dict[tuple[int, ...], dict[str, object]] = {}
    for ms in triples:
        u = sum((Fraction(m, 2 * (9 + m)) for m in ms), Fraction(0))
        delta = u - 1
        assert delta != 0
        row = {"M_J": list(ms), "U": rational(u), "U_minus_1": rational(delta),
               "violated_cut": "lower" if delta < 0 else "upper"}
        ordered_targets.append(row)
        key = tuple(sorted(ms))
        if key not in grouped:
            grouped[key] = {**row, "M_J": list(key), "ordered_multiplicity": 0}
        grouped[key]["ordered_multiplicity"] += 1
    assert len(ordered_targets) == 64 and len(grouped) == 20
    assert sum(row["ordered_multiplicity"] for row in grouped.values()) == 64
    minimum = min(abs(Fraction(row["U_minus_1"])) for row in ordered_targets)
    closest = [row for row in grouped.values() if abs(Fraction(row["U_minus_1"])) == minimum]

    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "scope": "Six-component {-1,0,2} exact-count sector; no root, R1, or cycle search",
        "arithmetic": "Python standard-library exact integers and fractions.Fraction",
        "source_sha256": source_hash,
        "coefficient_table": coefficient_table,
        "raw_configurations": len(raw),
        "legal_configurations": len(legal),
        "layer_counts": layer_counts,
        "coefficient_patterns": 4096,
        "configuration_coefficient_cut_checks": cut_checks,
        "saturated_configuration_checks": saturated_checks,
        "ordered_target_patterns": len(ordered_targets),
        "unordered_target_patterns": len(grouped),
        "all_targets_rejected": True,
        "minimum_absolute_projected_residual": rational(minimum),
        "closest_unordered_patterns": closest,
        "target_certificate_table": [grouped[key] for key in sorted(grouped)],
        "failed_assertions": 0,
        "independent_mathematical_review": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in (
        "raw_configurations", "legal_configurations", "configuration_coefficient_cut_checks",
        "ordered_target_patterns", "minimum_absolute_projected_residual", "failed_assertions")}, indent=2))


if __name__ == "__main__":
    main()
