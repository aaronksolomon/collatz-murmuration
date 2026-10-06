from fractions import Fraction
from math import isclose

from tools.probe_floor_cokernel import as_word
from tools.probe_hercher_affine_pressure import (
    local_minimum_values,
    pressure_cohorts,
    record_for_word,
    select_records,
)


def test_record_for_word_scores_local_minimum_affine_pressure() -> None:
    values = local_minimum_values((1, 1, 0, 1, 0))
    record = record_for_word((1, 1, 0, 1, 0))

    assert values == (Fraction(23, 5), Fraction(29, 5))
    assert as_word(record.word) == "11010"
    assert record.local_minima == 2
    assert record.max_one_run == 2
    assert record.max_zero_run == 1
    assert record.expansion_blocks == 1
    assert record.max_modulus_bits == 3
    assert isclose(record.local_minimum_load, 0.896551724137931, rel_tol=1e-12)
    assert isclose(record.local_profile_spread, 1.2608695652173914, rel_tol=1e-12)
    assert isclose(record.forcing_effective_ratio, 0.9152249134948097, rel_tol=1e-12)
    assert isclose(record.forcing_top_share, 0.6521739130434783, rel_tol=1e-12)
    assert isclose(record.additive_pressure, 0.19021739130434784, rel_tol=1e-12)
    assert not record.integral


def test_pressure_cohorts_split_diffuse_and_concentrated_profiles() -> None:
    _source, records = select_records(
        row=(8, 5),
        samples=0,
        seed=1,
        primitive_only=True,
    )
    cohorts, thresholds = pressure_cohorts(
        records,
        diffuse_quantile=0.5,
        concentrated_quantile=0.5,
    )

    assert thresholds == {
        "eff_min": 0.8838276142644708,
        "top_min": 0.6812749003984063,
        "high_m_min": 2,
    }
    assert [label for label, _records in cohorts] == [
        "all primitive",
        "diffuse E/m >= q0.5",
        "concentrated top >= q0.5",
        "high-m diffuse",
        "high-m concentrated",
    ]
    assert [as_word(record.word) for record in cohorts[3][1]] == [
        "11101100",
        "11100110",
        "11011010",
    ]
    assert [as_word(record.word) for record in cohorts[4][1]] == [
        "11110100",
        "11110010",
        "11101100",
    ]
