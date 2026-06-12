"""Tests for probe_scale_cap_ab_h2_residual_green_factor."""

import io

import sympy as sp

from tools.probe_scale_cap_ab_h2_residual_green_factor import (
    D,
    G,
    T,
    X,
    bit_transition_certificates,
    block_transition_certificates,
    impulse_gap_for_block_word,
    print_report,
    product_transition_certificates,
    residual_bridge_certificate,
    rho_step,
    transfer,
)


def test_residual_bridge_certificate_is_exact() -> None:
    certificate = residual_bridge_certificate()

    assert certificate.verified
    assert certificate.removed_rho == 3 * X / 8 + D / 4
    assert certificate.bridge_transfer == sp.Rational(3, 8)
    assert sp.simplify(certificate.excess - 9 * D / (8 * (2 * X + D))) == 0
    assert sp.simplify(certificate.ratio_minus_one - 3 * D / (2 * X + D)) == 0
    assert certificate.impulse_gap == 9 * D / 16


def test_residual_bridge_recurrence_steps_match_local_bits() -> None:
    removed = rho_step(0, rho_step(1, rho_step(0, X)))

    assert sp.simplify(removed - (3 * X / 8 + D / 4)) == 0
    assert transfer((1, 0, 0)) == sp.Rational(3, 8)


def test_residual_bridge_report_mentions_green_dominance() -> None:
    output = io.StringIO()

    print_report(output)

    text = output.getvalue()
    assert "# AB H2 Residual Green Bridge Certificate" in text
    assert "delta=3" in text
    assert "Green dominance factor" in text
    assert "local impulse gap" in text
    assert "Recursive AB-block bridge certificate" in text
    assert "stronger bit-level certificate" in text
    assert "Zero-slack product monotonicity" in text


def test_ab_block_transitions_preserve_positive_impulse_gap() -> None:
    transitions = {
        certificate.block: certificate for certificate in block_transition_certificates()
    }

    assert set(transitions) == {"A", "B"}
    assert all(certificate.verified for certificate in transitions.values())
    assert transitions["A"].transfer == sp.Rational(3, 4)
    assert transitions["A"].increment == sp.Rational(3, 8)
    assert sp.simplify(transitions["A"].recurrence - (3 * G / 4 + sp.Rational(3, 8))) == 0
    assert transitions["B"].transfer == sp.Rational(9, 8)
    assert transitions["B"].increment == sp.Rational(9, 16)
    assert sp.simplify(transitions["B"].recurrence - (9 * G / 8 + sp.Rational(9, 16))) == 0


def test_impulse_gap_for_ab_block_words_has_expected_minimum() -> None:
    assert impulse_gap_for_block_word("") == sp.Rational(1, 4)
    assert impulse_gap_for_block_word("A") == sp.Rational(9, 16)
    assert impulse_gap_for_block_word("B") == sp.Rational(27, 32)
    assert impulse_gap_for_block_word("AA") > impulse_gap_for_block_word("A")
    assert impulse_gap_for_block_word("AB") > impulse_gap_for_block_word("A")


def test_bit_transitions_preserve_positive_impulse_gap() -> None:
    transitions = {certificate.bit: certificate for certificate in bit_transition_certificates()}

    assert set(transitions) == {0, 1}
    assert all(certificate.verified for certificate in transitions.values())
    assert transitions[0].transfer == sp.Rational(1, 2)
    assert transitions[0].increment == sp.Rational(1, 4)
    assert sp.simplify(transitions[0].recurrence - (G / 2 + sp.Rational(1, 4))) == 0
    assert transitions[1].transfer == sp.Rational(3, 2)
    assert transitions[1].increment == sp.Rational(1, 4)
    assert sp.simplify(transitions[1].recurrence - (3 * G / 2 + sp.Rational(1, 4))) == 0


def test_product_transition_extending_bridge_increases_zero_slack_margin() -> None:
    transitions = {
        certificate.bit: certificate for certificate in product_transition_certificates()
    }

    assert set(transitions) == {0, 1}
    assert all(certificate.verified for certificate in transitions.values())
    assert transitions[0].product_increment == T / 2
    assert transitions[1].product_increment == T / 6
    assert sp.simplify(transitions[0].new_product - (T * G + T / 2)) == 0
    assert sp.simplify(transitions[1].new_product - (T * G + T / 6)) == 0
