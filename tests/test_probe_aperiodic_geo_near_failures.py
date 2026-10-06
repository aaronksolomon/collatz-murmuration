"""Tests for aperiodic geometric near-failure collector."""

from pathlib import Path

from tools.probe_aperiodic_geo_near_failures import (
    build_record,
    nearest_period_signature,
    run_probe,
)
from tools.probe_plateau_realizable_k_polytope import enumerate_case_candidates


def test_near_failure_record_contains_path_sets() -> None:
    record = build_record(
        source="test",
        mode="fixture",
        ordinal=1,
        attempts=1,
        g=(0, 1, 2, 0, 2, 1, 0, 2),
    )

    assert record is not None
    assert record.geo_margin > 0
    assert record.g_at_1 == -2
    assert record.g_derivative_at_1 == -2
    assert record.delta_path == (0, 2, 0, 0, 2, 0, 2, 2)
    assert record.d_path == (2, -2, 0, 2, -2, 2, 0, -2)
    assert record.c_skeleton == (1, -1, 0, 1, -1, 1, 0, -1)
    assert record.e_defect == (1, -1, 0, 1, -1, 1, 0, -1)
    assert record.e_cumulative == (0, 1, 0, 0, 1, 0, 1, 1)
    assert record.e_positive_set == (1, 4, 6, 7)
    assert record.e_max == 1
    assert record.is_binary_e
    assert record.active_intervals == ((1, 2), (4, 5), (6, 8))
    assert record.active_interval_lengths == (1, 1, 2)
    assert record.active_start_offsets == (1, 1, 1)
    assert record.active_end_offsets == (0, 0, 0)
    assert record.n_active_intervals == 3
    assert record.n_isolated_spikes == 2
    assert record.n_terminal_intervals == 3
    assert record.n_initial_intervals == 3
    assert record.endpoint_jump_lhs > record.endpoint_debt_rhs
    assert record.corridor_lengths == (2, 1, 2, 3)
    assert record.corridor_occupancies == ((1,), (), (1,), (1, 2))
    assert record.active_corridor_lengths == (2, 2, 3)
    assert record.n_active_corridors == 3
    assert record.n_terminal_full_active_corridors == 3
    assert record.all_active_corridors_terminal_full
    assert record.n_nonempty_corridors == 3
    assert record.terminal_full_all_active
    assert record.short_corridor_deficit > 0
    assert record.long_corridor_surplus > record.short_corridor_deficit
    assert record.rooted_suffix_min > 0
    assert record.rooted_suffix_argmin == 1
    assert record.rooted_suffix_negative_count == 0
    assert record.rooted_suffix_all_positive
    assert record.tau == 4
    assert record.tau_gcd == 4
    assert record.orbit_base_constants == (0, 1, 2, 0)
    assert record.orbit_constant_sum == 3
    assert record.orbit_constant_min == 0
    assert record.orbit_constant_max == 2
    assert record.orbit_constant_spread == 2
    assert record.orbit_constant_nearest_period == 1
    assert record.orbit_constant_nearest_period_distance == 2
    assert record.orbit_c_sums == (0, 0, 0, 0)
    assert record.orbit_constants_all_equal is False
    assert record.cohomology_residual_max == 0
    assert record.c_nearest_period == 4
    assert record.c_nearest_period_distance == 3
    assert record.orbit_minimal_k == (0, 1, 0, 0)
    assert record.orbit_minimal_sum_k == 1
    assert record.orbit_minimal_z0 == 6
    assert record.orbit_minimal_theta0 < record.theta
    assert record.orbit_minimal_theta_from_k == record.theta
    assert record.min_primitive_sum_k == 0
    assert record.min_primitive_theta == record.orbit_minimal_theta0
    assert record.min_primitive_g_theta is not None
    assert record.min_primitive_g_theta < 0
    assert record.smaller_k_total == 1
    assert record.smaller_k_primitive_positive_count == 1
    assert record.k_simplex_enumeration_skipped is False
    assert record.zero_set == (2, 3, 5)
    assert record.active_set == (1, 4, 6, 7)


def test_nearest_period_signature_detects_near_repeat() -> None:
    assert nearest_period_signature((0, 2, 0, 2, 0, 1, 1, 2)) == (2, 2)


def test_near_failure_probe_streams_to_disk(tmp_path: Path) -> None:
    csv_path = tmp_path / "near.csv"
    best_path = tmp_path / "best.jsonl"
    md_path = tmp_path / "near.md"

    class Args:
        mode = "sample"
        max_uz = 18
        samples = 8
        seed = 1234
        min_u = 4
        max_u = 18
        max_z_ratio = 2.0
        max_attempts_factor = 200
        keep_top = 4
        progress_interval = 2
        heartbeat_seconds = 1000.0
        output_csv = csv_path
        best_jsonl = best_path
        output_md = md_path

    run_probe(Args(), None)

    assert csv_path.exists()
    assert best_path.exists()
    assert md_path.exists()
    assert "G_theta" in csv_path.read_text()
    assert "active_interval_lengths" in csv_path.read_text()
    assert "corridor_weighted_B_terms" in csv_path.read_text()
    assert "rooted_suffix_min" in csv_path.read_text()
    assert "orbit_base_constants" in csv_path.read_text()
    assert "orbit_constant_spread" in csv_path.read_text()
    assert "orbit_minimal_sum_K" in csv_path.read_text()
    assert "K_simplex_enumeration_skipped" in csv_path.read_text()
    assert best_path.read_text().strip()


def test_plateau_k_polytope_filters_smaller_model_lift() -> None:
    record = build_record(
        source="test",
        mode="fixture",
        ordinal=1,
        attempts=1,
        g=(0, 1, 2, 0, 2, 1, 0, 2),
    )

    assert record is not None
    candidates = list(
        enumerate_case_candidates(
            case_id=1,
            source="test",
            mode="fixture",
            original_ordinal=1,
            original=record,
            max_simplex_size=1000,
        )
    )

    legal = [item for item in candidates if item.classification == "plateau_realizable_primitive_mixed"]
    smaller = [item for item in candidates if item.candidate_k == (0, 0, 0, 0)]

    assert len(candidates) == 5
    assert len(legal) == 1
    assert legal[0].candidate_g == record.g
    assert legal[0].g_theta > 0
    assert smaller
    assert smaller[0].primitive
    assert smaller[0].positive_multiplier
    assert smaller[0].classification == "fails_zero_return_equalities"
    assert not smaller[0].plateau_equalities_ok
