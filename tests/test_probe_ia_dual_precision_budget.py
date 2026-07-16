from tools.probe_ia_dual_precision_budget import (
    aligned_cap_cut,
    budget_record,
    ceil_div,
)


def test_aligned_quarter_cap_cut() -> None:
    target, phase, cut = aligned_cap_cut(233, 147, 1, 4)

    assert target == 59
    assert phase == 38
    assert cut == 60
    assert cut >= target
    assert (phase - 1) * 233 // 147 < target


def test_budget_records_exact_direct_precision_exponent() -> None:
    row = {
        "row_type": "convergent",
        "k": "9",
        "j": "0",
        "n": "24727",
        "u": "15601",
        "epsilon": "0.000026",
        "hercher_covered": "True",
        "ab_envelope_est": "cold_hercher",
    }
    record = budget_record(row, cap_numerator=1, cap_denominator=4)

    assert record.contact_phase_k == 3901
    assert record.direct_required_ternary_exponent == record.u - record.contact_phase_k
    assert record.rigorous_minimum_state_bits == ceil_div(
        3 * record.direct_required_ternary_exponent,
        2,
    )
    assert record.estimated_exact_state_bits >= record.rigorous_minimum_state_bits
