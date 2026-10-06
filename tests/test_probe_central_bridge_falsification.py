import csv
import json
from fractions import Fraction

from tools.probe_central_bridge_falsification import (
    boundary_polynomial,
    bridge_record,
    c2_ratio,
    c3_ratio,
    integral_repayment_quotient,
    polynomial_evaluation_mod,
    primitive_zero_spans,
    remove_global_three_content,
    repayment_product,
    run_census,
)
from tools.probe_singleton_knight_census import knight_unit


def test_plateau_boundary_polynomial_matches_small_exact_profile() -> None:
    boundary = boundary_polynomial((0, 0, 1, 0), u=3, z=2)
    assert boundary.knight_heights == (0, 1, 0)
    assert boundary.plateau_heads == (0, 1, 2)
    assert boundary.coefficients == (2, 1, -1)
    assert boundary.plateau_count == 3
    assert boundary.max_height == 1


def test_three_content_and_primitive_spans_are_exact() -> None:
    exponent, reduced = remove_global_three_content((0, 9, -6, 0))
    assert exponent == 1
    assert reduced == (0, 3, -2, 0)
    assert primitive_zero_spans((1, 0, 0, 2, 0, 0, 0), z=1) == (3, 2)


def test_integral_repayment_quotient_recovers_the_operator_unit() -> None:
    u = 5
    z = 3
    n = u + z
    denominator = 2**n - 3**u
    coefficients = (-3, 0, 0, 2, 0)
    quotient = integral_repayment_quotient(coefficients, u=u, z=z, denominator=denominator)
    assert quotient == (1, 0, 0, 0, 0)
    product = repayment_product(coefficients, u=u, z=z)
    assert product == (denominator, 0, 0, 0, 0)
    _, _, gamma = knight_unit(n, u, denominator)
    assert polynomial_evaluation_mod(coefficients, gamma, denominator) == 0


def test_displayed_loss_scales_remain_exact_rationals() -> None:
    assert c2_ratio(rooted_loss=4, mass=23, k=3, height=1, u=3) == Fraction(36, 23)
    assert c3_ratio(total_loss=4, mass=23, k=3, height=1, u=3) == Fraction(4, 23)


def test_singleton_counterfamily_drives_both_displayed_loss_ratios_down() -> None:
    previous_c2 = None
    previous_c3 = None
    for u in range(6, 31):
        n = 2 * u - 1
        gaps = (0, 0, 2, *(1 for _ in range(u - 3)))
        record, failures = bridge_record(ordinal=u, n=n, u=u, necklace=gaps, root_index=0)
        assert not failures
        assert record["bridge"] == json.dumps((0, 0, 1, *(0 for _ in range(u - 2))))
        assert record["K"] == 3
        assert record["M_height"] == 1
        assert record["rooted_loss"] == 4 * 3 ** (u - 3)
        assert record["rotation_loss"] == 0
        ratio_c2 = float(record["c2_ratio"])
        ratio_c3 = float(record["c3_ratio"])
        if previous_c2 is not None:
            assert ratio_c2 < previous_c2
            assert ratio_c3 < previous_c3
        previous_c2 = ratio_c2
        previous_c3 = ratio_c3


def test_small_census_streams_complete_artifacts(tmp_path) -> None:
    prefix = tmp_path / "central"
    metadata = run_census(
        max_n=7,
        output_prefix=prefix,
        progress_seconds=0.001,
        checkpoint_every=2,
        session_name="central_test",
    )
    records_path = tmp_path / "central_records.csv"
    witnesses_path = tmp_path / "central_witnesses.jsonl"
    metadata_path = tmp_path / "central_metadata.json"
    summary_path = tmp_path / "central_summary.md"
    with records_path.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    durable_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    assert metadata["status"] == "complete exact computation"
    assert durable_metadata == metadata
    assert len(records) == metadata["records"] == 5
    assert all(int(row["support_bound_ok"]) for row in records)
    assert all(int(row["height_bound_ok"]) for row in records)
    assert all(int(row["content_gcd_equivalence_ok"]) for row in records)
    assert metadata["min_deficit_bits"] is not None
    assert witnesses_path.exists()
    assert summary_path.exists()
    summary = summary_path.read_text(encoding="utf-8")
    assert "survival" in summary
    assert "not theorem evidence" in summary
