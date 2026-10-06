from __future__ import annotations

from fractions import Fraction

from tools.probe_l5_adversarial_cap_residue import (
    constraint_margin_audits,
    l5b_gate_certificate,
    selector_certificate,
)


def test_selector_certificate_certifies_finite_exception() -> None:
    route, status, missing, certified = selector_certificate(
        scope_status="theorem_scope_candidate",
        h_status="prefix_in_h",
        finite_exception_candidate=True,
        centered_damage_candidate=False,
        l5b_upper_gate_candidate=False,
    )

    assert route == "finite_exception"
    assert status == "certified_finite_exception"
    assert missing == ""
    assert certified


def test_selector_certificate_keeps_l5b_candidate_uncertified() -> None:
    route, status, missing, certified = selector_certificate(
        scope_status="theorem_scope_candidate",
        h_status="prefix_in_h",
        finite_exception_candidate=False,
        centered_damage_candidate=False,
        l5b_upper_gate_candidate=True,
    )

    assert route == "l5b_upper_gate"
    assert status == "missing_l5b_certificate"
    assert "J, K" in missing
    assert not certified


def test_selector_certificate_certifies_l5b_route_when_exact() -> None:
    route, status, missing, certified = selector_certificate(
        scope_status="theorem_scope_candidate",
        h_status="prefix_in_h",
        finite_exception_candidate=False,
        centered_damage_candidate=False,
        l5b_upper_gate_candidate=True,
        l5b_route_certified=True,
    )

    assert route == "l5b_upper_gate"
    assert status == "certified_l5b_upper_gate"
    assert missing == ""
    assert certified


def test_selector_certificate_certifies_centered_damage() -> None:
    route, status, missing, certified = selector_certificate(
        scope_status="theorem_scope_candidate",
        h_status="prefix_in_h",
        finite_exception_candidate=False,
        centered_damage_candidate=True,
        l5b_upper_gate_candidate=False,
    )

    assert route == "fixed_centered_damage"
    assert status == "certified_centered_damage"
    assert missing == ""
    assert certified


def test_l5b_gate_certificate_certifies_high_endpoint() -> None:
    certificate = l5b_gate_certificate(
        prefix_base_q=0,
        word=(1, 0),
        ab_word=(1, 0),
        ab_values=(Fraction(14), Fraction(10)),
        ab_floor=Fraction(10),
        suffix_start=0,
        suffix_stop=2,
        selected_endpoint=0,
        floor_gate=Fraction(0),
        band_upper=Fraction(1, 4),
        c0=Fraction(0),
    )

    assert certificate.certified
    assert certificate.branch == "high_endpoint"
    assert certificate.i_star == 0
    assert certificate.gamma == Fraction(3, 20)


def test_l5b_gate_certificate_rejects_endpoint_mismatch() -> None:
    certificate = l5b_gate_certificate(
        prefix_base_q=0,
        word=(1, 0),
        ab_word=(1, 0),
        ab_values=(Fraction(14), Fraction(10)),
        ab_floor=Fraction(10),
        suffix_start=0,
        suffix_stop=2,
        selected_endpoint=1,
        floor_gate=Fraction(0),
        band_upper=Fraction(1, 4),
        c0=Fraction(0),
    )

    assert not certificate.certified
    assert "differs from selected cap endpoint" in certificate.missing


def test_constraint_margin_audits_classify_bound_types() -> None:
    audits = constraint_margin_audits(
        minimizer=0,
        affine=((Fraction(1), Fraction(0)), (Fraction(1, 2), Fraction(1))),
        ab_values=(Fraction(1), Fraction(3, 2)),
        ab_floor=Fraction(1),
        floor_gate=Fraction(1, 2),
        epsilon=Fraction(1, 10),
        cap_floor=1,
    )
    by_source = {audit.source: audit for audit in audits}

    assert by_source["floor:p0"].bound_type == "lower"
    assert by_source["floor:p0"].margin_nonnegative
    assert by_source["cap:p0"].bound_type == "upper"
    assert by_source["cap:p0"].endpoint_floor_residual == 0
    assert by_source["order:p0:t0"].bound_type == "feasibility"
    assert by_source["order:p0:t1"].bound_type == "upper"
    assert by_source["order:p0:t1"].margin_numerator == 1
    assert by_source["order:p0:t1"].margin_denominator == 2
    assert by_source["center:p0:t1"].bound_type == "upper"
    assert by_source["center:p0:t1"].margin_numerator == 1
    assert by_source["center:p0:t1"].margin_denominator == 10
