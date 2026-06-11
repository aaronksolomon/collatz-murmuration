"""Tests for probe_scale_cap_ab_h2_affine_cleanup."""

import io

import sympy as sp

from tools.probe_scale_cap_ab_h2_affine_cleanup import (
    K,
    R,
    S,
    cleanup_certificates,
    h2_b_first_split_certificate,
    h2_tail_intermediate_margin,
    h2_tail_intermediate_margin_at_y_one,
    h2_tail_transfer_certificate,
    print_report,
    split_cleanup_certificate,
    transported_cleanup_certificate,
    transported_gain_lower_bound_residual,
)


def test_cleanup_certificates_have_zero_residuals() -> None:
    certificates = cleanup_certificates()

    assert certificates
    assert all(certificate.verified for certificate in certificates)
    assert all(certificate.residual == 0 for certificate in certificates)


def test_split_cleanup_gain_is_exact() -> None:
    certificate = split_cleanup_certificate()

    assert certificate.expected == sp.Pow(2, -S - 1)
    assert certificate.expected.free_symbols == {S}


def test_transported_cleanup_gain_has_positive_lower_bound_factor() -> None:
    certificate = transported_cleanup_certificate()
    residual = transported_gain_lower_bound_residual()

    assert certificate.expected.free_symbols == {S, K}
    assert sp.simplify(certificate.residual) == 0
    assert sp.simplify(
        residual
        - 9 * sp.Pow(2, -2 * K - S - 3) * (sp.Pow(4, K) - sp.Pow(3, K))
    ) == 0


def test_h2_tail_transfer_gain_and_intermediate_margin_are_exact() -> None:
    certificate = h2_tail_transfer_certificate()
    margin = h2_tail_intermediate_margin()
    margin_at_one = h2_tail_intermediate_margin_at_y_one()

    assert certificate.expected == sp.Pow(2, -S - 2) * (sp.Pow(2, S) - 2)
    assert sp.simplify(certificate.residual) == 0
    assert sp.simplify(
        margin_at_one
        - sp.Pow(2, -2 * R - S) * (sp.Pow(6, R) - 3 * sp.Pow(4, R)) / 3
    ) == 0
    assert margin.has(R, S)


def test_h2_b_first_mixed_split_gain_is_exact() -> None:
    certificate = h2_b_first_split_certificate()

    assert certificate.expected == sp.Rational(3, 8) * (1 - sp.Pow(2, -S))
    assert certificate.expected.free_symbols == {S}
    assert sp.simplify(certificate.residual) == 0


def test_print_report_includes_identity_certificates() -> None:
    output = io.StringIO()

    print_report(output)

    text = output.getvalue()
    assert "# AB H2 Affine Cleanup Certificates" in text
    assert "mixed-block split" in text
    assert "H2 singleton-tail transfer" in text
    assert "H2 B-first mixed split" in text
    assert "transported zero defect" in text
    assert "verified" in text
