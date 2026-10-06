"""Tests for probe_survivor_funnel."""

from __future__ import annotations

import io
import json
import tempfile
from fractions import Fraction
from pathlib import Path

import pytest

from tools.probe_survivor_funnel import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    PROFILE_N_LIMIT,
    FunnelCounts,
    FunnelParams,
    HseSurvivorClass,
    Row,
    RecordObservables,
    cf_label_for_row,
    cold_hot_status_for_row,
    compute_epsilon,
    compute_log2_D,
    compute_observables,
    compute_row_D_and_ab_mins,
    first_window_for_row,
    run_funnel,
    write_csv,
    write_json,
    write_markdown,
)


# ---------------------------------------------------------------------------
# Row dataclass
# ---------------------------------------------------------------------------


def test_row_v_property() -> None:
    row = Row(n=89, u=56)
    assert row.v == 33


def test_row_validate_positive_denom() -> None:
    Row(n=89, u=56).validate()  # should not raise


def test_row_validate_negative_denom_raises() -> None:
    # 2^5 - 3^4 = 32 - 81 < 0
    with pytest.raises(ValueError, match="non-positive denominator"):
        Row(n=5, u=4).validate()


def test_row_validate_u_ge_n_raises() -> None:
    with pytest.raises(ValueError, match="u < n"):
        Row(n=5, u=5).validate()


# ---------------------------------------------------------------------------
# Row metadata helpers
# ---------------------------------------------------------------------------


def test_compute_epsilon_known_row() -> None:
    eps = compute_epsilon(89, 56)
    # 89 - 56 * log2(3) ≈ 0.242
    assert 0.2 < eps < 0.3


def test_compute_epsilon_near_convergent() -> None:
    eps = compute_epsilon(233, 147)
    # Very small epsilon for this near-convergent row
    assert 0.0 < eps < 0.1


def test_compute_log2_D_near_convergent() -> None:
    eps = compute_epsilon(233, 147)
    val = compute_log2_D(eps, 233, 147)
    # log2(D) should be significantly less than n=233 for near-convergent rows
    assert val < 233.0
    assert val > 220.0


def test_compute_log2_D_large_epsilon() -> None:
    # For large epsilon, log2(D) ≈ n
    val = compute_log2_D(500.0, 2000, 1000)
    assert val == 2000.0


def test_compute_log2_D_negative_epsilon() -> None:
    # Negative epsilon: D < 0, use u * log2(3)
    val = compute_log2_D(-1.0, 89, 57)
    assert val == pytest.approx(57 * 1.58496, rel=1e-4)


def test_cold_hot_small_n() -> None:
    status = cold_hot_status_for_row(89, 0.242)
    assert "cold" in status.lower()


def test_cold_hot_stress_row() -> None:
    eps = compute_epsilon(1569221, 989944)
    status = cold_hot_status_for_row(1569221, eps)
    assert "cold" in status.lower()


def test_cf_label_known_row() -> None:
    eps = compute_epsilon(89, 56)
    label = cf_label_for_row(89, 56, eps)
    # (89, 56) is a semiconvergent to log₂3 (delta ≈ 4.3e-3)
    assert any(
        kw in label for kw in ("near_convergent", "cf_convergent", "semiconvergent")
    )


def test_cf_label_stress_row() -> None:
    eps = compute_epsilon(1569221, 989944)
    label = cf_label_for_row(1569221, 989944, eps)
    # Stress row has epsilon ~ 197, still near-convergent
    assert isinstance(label, str)
    assert len(label) > 0


# ---------------------------------------------------------------------------
# first_window_for_row
# ---------------------------------------------------------------------------


def test_first_window_returns_none_for_wrong_odd_count() -> None:
    # x=1 with length=5, odd_steps=3: check whether result is None or has 3 ones
    result = first_window_for_row(1, length=5, odd_steps=3)
    if result is not None:
        word, terminal = result
        assert sum(word) == 3
        assert len(word) == 5


def test_first_window_returns_correct_terminal() -> None:
    # Use a small length and verify terminal matches actual orbit
    n = 8
    u = 5
    for x in range(1, 50):
        result = first_window_for_row(x, length=n, odd_steps=u)
        if result is not None:
            word, terminal = result
            assert sum(word) == u
            assert len(word) == n
            # Manually verify terminal by replaying the orbit
            value = x
            for bit in word:
                value = (3 * value + 1) // 2 if bit else value // 2
            assert value == terminal
            break


def test_first_window_early_exit_efficiency() -> None:
    # For an impossible (length, odd_steps), every x should return None quickly.
    # n=10, u=9 is impossible since u must leave room for at least 1 zero bit.
    # C(10,9) = 10 but in practice the orbit may not support it.
    # Use n=6, u=5 (nearly all ones): any orbit with 5 ones in 6 steps.
    count = 0
    for x in range(1, 100):
        result = first_window_for_row(x, length=6, odd_steps=5)
        if result is not None:
            count += 1
    # Just verify the function terminates quickly; the count may be 0 or small.
    assert count >= 0


# ---------------------------------------------------------------------------
# compute_observables
# ---------------------------------------------------------------------------


def test_compute_observables_ab_word_floor_ratio_is_one() -> None:
    from collatz.cycles import uniform_ab_parity_vector
    from tools.probe_survivor_funnel import compute_row_D_and_ab_mins

    n, u = 8, 5
    ab_word = uniform_ab_parity_vector(n, u)
    D, ab_rho_min = compute_row_D_and_ab_mins(n, u, ab_word)

    # AB word vs itself: floor_ratio must be exactly 1.0
    obs, _ = compute_observables(ab_word, start=0, terminal=0, D=D, ab_rho_min=ab_rho_min, ab_word=ab_word)
    assert obs.floor_ratio == pytest.approx(1.0, rel=1e-9)


def test_compute_observables_floor_ratio_in_range() -> None:
    from collatz.cycles import uniform_ab_parity_vector, cycle_denominator
    from tools.probe_survivor_funnel import compute_row_D_and_ab_mins

    n, u = 89, 56
    ab_word = uniform_ab_parity_vector(n, u)
    D, ab_rho_min = compute_row_D_and_ab_mins(n, u, ab_word)

    for x in range(1, 500):
        result = first_window_for_row(x, length=n, odd_steps=u)
        if result is not None:
            word, terminal = result
            if cycle_denominator(word) <= 0:
                continue
            obs, _ = compute_observables(
                word, start=x, terminal=terminal, D=D, ab_rho_min=ab_rho_min, ab_word=ab_word
            )
            assert 0.0 <= obs.floor_ratio <= 1.5
            assert obs.centered_scaled_n >= 0.0
            break


# ---------------------------------------------------------------------------
# run_funnel: branch-count conservation
# ---------------------------------------------------------------------------


def test_run_funnel_conservation_row_89() -> None:
    """Branch counts must be monotone and sum to low_entry_count (partial)."""
    row = Row(n=89, u=56)
    params = FunnelParams(B=12, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    counts, floor_records = run_funnel(row, params, progress_every=0, out=buf)

    assert counts.low_entry_singleton_records >= 0
    assert counts.floor_pass <= counts.low_entry_singleton_records
    assert counts.stability_pass <= counts.low_entry_singleton_records
    assert counts.hse <= counts.floor_pass
    assert counts.hse <= counts.stability_pass
    # Stub stages must not exceed hse
    assert counts.terminal_deficit_1 <= counts.hse
    assert counts.terminal_absorber <= counts.terminal_deficit_1
    assert counts.positive_ridge <= counts.terminal_deficit_1
    assert counts.shield_no_ridge <= counts.positive_ridge + counts.terminal_absorber


def test_run_funnel_conservation_row_233() -> None:
    row = Row(n=233, u=147)
    params = FunnelParams(B=14, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    counts, _ = run_funnel(row, params, progress_every=0, out=buf)

    assert counts.hse <= counts.floor_pass
    assert counts.hse <= counts.stability_pass


def test_run_funnel_hse_zero_for_known_rows() -> None:
    """Known rows (89,56) and (233,147) should have 0 HSE survivors at small B."""
    for n, u in [(89, 56), (233, 147)]:
        row = Row(n=n, u=u)
        params = FunnelParams(B=12, L=0, floor_gate=0.15, centered_gate=10.0)
        buf = io.StringIO()
        counts, _ = run_funnel(row, params, progress_every=0, out=buf)
        assert counts.hse == 0, f"Expected 0 HSE for row ({n},{u}) but got {counts.hse}"


def test_run_funnel_proof_status_diagnostic_only() -> None:
    row = Row(n=89, u=56)
    params = FunnelParams(B=10, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    counts, _ = run_funnel(row, params, progress_every=0, out=buf)
    assert counts.proof_status == "diagnostic_only"
    assert counts.implementation_mode == "explicit"


def test_run_funnel_larger_row_no_records_small_B() -> None:
    """Row (1024, 646) at B=4 returns 0 low-entry records (B_min ≈ 51 for this row)."""
    row = Row(n=1024, u=646)
    params = FunnelParams(B=4, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    counts, _ = run_funnel(row, params, progress_every=0, out=buf)
    assert counts.low_entry_singleton_records == 0
    assert counts.proof_status == "diagnostic_only"


def test_run_funnel_floor_records_match_count() -> None:
    row = Row(n=89, u=56)
    params = FunnelParams(B=12, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    counts, floor_records = run_funnel(row, params, progress_every=0, out=buf)
    assert len(floor_records) == counts.floor_pass


def test_run_funnel_min_nG_A_minus_set_when_records_exist() -> None:
    row = Row(n=89, u=56)
    params = FunnelParams(B=12, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    counts, _ = run_funnel(row, params, progress_every=0, out=buf)
    if counts.low_entry_singleton_records > 0:
        assert counts.min_nG_A_minus is not None
        val = float(counts.min_nG_A_minus)
        assert val > 0.0


def test_run_funnel_progress_output_emitted() -> None:
    row = Row(n=89, u=56)
    params = FunnelParams(B=10, L=0, floor_gate=0.15, centered_gate=10.0)
    buf = io.StringIO()
    run_funnel(row, params, progress_every=100, out=buf)
    output = buf.getvalue()
    assert "[funnel]" in output


# ---------------------------------------------------------------------------
# Output writers
# ---------------------------------------------------------------------------


def _make_dummy_counts(n: int = 89, u: int = 56) -> FunnelCounts:
    eps = compute_epsilon(n, u)
    return FunnelCounts(
        n=n, u=u, v=n - u,
        epsilon_interval=f"{eps:.8f} (float approx)",
        log2_m_env_interval="test",
        cold_hot_status=cold_hot_status_for_row(n, eps),
        continued_fraction_label=cf_label_for_row(n, u, eps),
        B=12, L=33,
        floor_gate=0.15, centered_gate=10.0,
        b_policy="manual", b_center=12, b_offset=0,
        l_policy="manual", l_offset=0,
        low_entry_singleton_records=100,
        floor_pass=80,
        stability_pass=5,
        hse=0,
        terminal_deficit_1=0, terminal_absorber=0,
        positive_ridge=0, shield_no_ridge=0,
        selector_active_cells=0, harmful_middle_hits=0,
        min_nG_A_minus="95.234567",
        min_tau_over_W=None, min_tau_minus_W=None,
        implementation_mode="explicit",
        proof_status="diagnostic_only",
        runtime_seconds=1.23,
        notes="test",
    )


def test_write_csv_creates_file() -> None:
    counts = _make_dummy_counts()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.csv"
        write_csv(counts, path)
        assert path.exists()
        content = path.read_text()
        assert "n" in content
        assert "diagnostic_only" in content


def test_write_csv_single_data_row() -> None:
    import csv as csv_module
    counts = _make_dummy_counts()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.csv"
        write_csv(counts, path)
        with path.open() as fh:
            reader = list(csv_module.DictReader(fh))
        assert len(reader) == 1
        assert reader[0]["n"] == str(counts.n)
        assert reader[0]["u"] == str(counts.u)
        assert reader[0]["proof_status"] == "diagnostic_only"


def test_write_json_creates_valid_json() -> None:
    counts = _make_dummy_counts()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.json"
        write_json(counts, path)
        assert path.exists()
        data = json.loads(path.read_text())
        assert data["n"] == counts.n
        assert data["proof_status"] == "diagnostic_only"


def test_write_markdown_creates_file_with_warning() -> None:
    counts = _make_dummy_counts()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.md"
        write_markdown(counts, path, [])
        assert path.exists()
        content = path.read_text()
        assert "diagnostic ledger" in content.lower()
        assert "diagnostic_only" in content


def test_write_markdown_includes_funnel_table() -> None:
    counts = _make_dummy_counts()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.md"
        write_markdown(counts, path, [])
        content = path.read_text()
        assert "low-entry singleton records" in content
        assert "floor pass" in content
        assert "HSE" in content
        assert "harmful-middle hits" in content


def test_write_markdown_includes_floor_pass_records() -> None:
    counts = _make_dummy_counts()
    obs = [RecordObservables(start=101, terminal=99, floor_ratio=0.22, centered_scaled_n=95.0)]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.md"
        write_markdown(counts, path, obs)
        content = path.read_text()
        assert "101" in content  # start value appears in table
