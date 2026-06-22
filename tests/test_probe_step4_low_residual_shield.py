from __future__ import annotations

from fractions import Fraction

from tools.probe_step4_low_residual_shield import adjacent_certificate_for_endpoint


def test_adjacent_certificate_successor_one_one() -> None:
    certificate = adjacent_certificate_for_endpoint(
        endpoint_local=1,
        suffix_length=4,
        endpoint_ridge=Fraction(1, 20),
        threshold=Fraction(11, 100),
        word=(0, 1, 0, 0),
        ab_word=(0, 1, 0, 0),
        cap_bits=0,
        band_upper=Fraction(1, 4),
    )

    assert certificate.label == "successor_one_one"
    assert certificate.passed
    assert certificate.witness_local == 2
    assert certificate.suffix_bit == 1
    assert certificate.ab_bit == 1


def test_adjacent_certificate_predecessor_zero_zero() -> None:
    certificate = adjacent_certificate_for_endpoint(
        endpoint_local=3,
        suffix_length=4,
        endpoint_ridge=Fraction(1, 20),
        threshold=Fraction(11, 100),
        word=(1, 1, 0, 1),
        ab_word=(1, 1, 0, 1),
        cap_bits=0,
        band_upper=Fraction(1, 4),
    )

    assert certificate.label == "predecessor_zero_zero"
    assert certificate.passed
    assert certificate.witness_local == 2
    assert certificate.suffix_bit == 0
    assert certificate.ab_bit == 0


def test_adjacent_certificate_singleton_is_not_theorem_scope() -> None:
    certificate = adjacent_certificate_for_endpoint(
        endpoint_local=0,
        suffix_length=1,
        endpoint_ridge=Fraction(1, 20),
        threshold=Fraction(11, 100),
        word=(1,),
        ab_word=(1,),
        cap_bits=0,
        band_upper=Fraction(1, 4),
    )

    assert certificate.label == "singleton_suffix"
    assert not certificate.passed
    assert certificate.witness_local is None


def test_adjacent_certificate_high_endpoint_needs_no_local_witness() -> None:
    certificate = adjacent_certificate_for_endpoint(
        endpoint_local=1,
        suffix_length=3,
        endpoint_ridge=Fraction(1, 5),
        threshold=Fraction(11, 100),
        word=(0, 0, 0),
        ab_word=(0, 0, 0),
        cap_bits=0,
        band_upper=Fraction(1, 4),
    )

    assert certificate.label == "not_low_endpoint"
    assert certificate.passed
    assert certificate.witness_local is None
