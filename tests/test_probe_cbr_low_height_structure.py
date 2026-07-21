import math

from tools.probe_cbr_low_height_structure import (
    contracted_circuit,
    distinct_prime_factors,
    increment_summary,
    layer_chords,
    linear_intervals,
)


def test_distinct_prime_factors_and_linear_intervals() -> None:
    assert distinct_prime_factors(1) == ()
    assert distinct_prime_factors(2 * 2 * 5 * 13) == (2, 5, 13)
    assert linear_intervals((False, True, True, False, True)) == ((1, 2), (4, 4))


def test_contracted_circuit_exact_scaled_identity() -> None:
    # u=3, z=2, n=5, D=5.  This positive response solves hP=DQ.
    coefficients = (3, 0, -1)
    response = (11, 12, 9)
    heights = (0, 1, 1)
    edges, valid = contracted_circuit(
        coefficients=coefficients,
        response_product=response,
        heights=heights,
        n=5,
        u=3,
        z=2,
    )

    assert valid
    assert len(edges) == 2
    assert all(edge["identity_ok"] == 1 for edge in edges)
    assert sum(int(edge["m_i"]) for edge in edges) == 3
    assert sum(int(edge["alpha_i"]) for edge in edges) == 5


def test_layer_chords_obey_resonance_and_increment_summary() -> None:
    chords, valid = layer_chords(heights=(0, 1, 1), n=5, u=3, z=2)
    assert valid
    assert [(chord["layer"], chord["length"]) for chord in chords] == [(1, 2)]
    assert chords[0]["gcd_D_D_ch"] == 1

    summary = increment_summary((10, 12, 15), n=5, u=3)
    assert summary["bound_ok"]
    assert summary["min_numerator"] == 2
    assert summary["min_denominator"] == 10
    assert math.isfinite(float(summary["max_abs_discrepancy"]))
