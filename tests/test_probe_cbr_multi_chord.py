from tools.probe_cbr_multi_chord import (
    chord_contributions,
    circuit_amplitudes,
    minimum_subset_mod,
    normalized_circuit,
    valuation,
)


def test_minimum_subset_mod_and_valuation() -> None:
    assert valuation(5**3 * 7, 5) == 3
    assert minimum_subset_mod((2, 3, 4), target=5, modulus=7) == (0, 1)
    assert minimum_subset_mod((1, 1), target=3, modulus=5) is None


def test_chord_contribution_orientation() -> None:
    chords = [{"start": 1, "end": 2, "weight": 1}]
    # u=3: entrance exponent 2 and terminal exit exponent 0.
    assert chord_contributions(chords, gamma=2, modulus=5, u=3) == (2,)


def test_scaled_amplitudes_and_normalized_circuit() -> None:
    edges = [
        {
            "alpha_i": 1,
            "m_next": 2,
            "source_q": -1,
            "factor_numerator": 22,
            "factor_denominator": 27,
        },
        {
            "alpha_i": 4,
            "m_next": 1,
            "source_q": 3,
            "factor_numerator": 48,
            "factor_denominator": 33,
        },
    ]
    amplitudes, valid = circuit_amplitudes(edges)
    assert valid
    assert amplitudes == (11, 3)

    normalized, valid = normalized_circuit(edges, denominator=5, prime=5, shared_depth=0)
    assert valid
    assert normalized["residues"] == (1, 3)
    assert normalized["rhs_nonzero_edges"] == 0
