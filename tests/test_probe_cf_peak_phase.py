"""Tests for probe_cf_peak_phase."""

import io

import pytest

from tools.probe_cf_peak_phase import PeakPhaseResult, run_peak_phase


def test_result_fields_8_5() -> None:
    res = run_peak_phase(8, 5, output=io.StringIO())
    assert isinstance(res, PeakPhaseResult)
    assert res.n == 8 and res.u == 5 and res.d == 13


def test_zero_row_identified_8_5() -> None:
    res = run_peak_phase(8, 5, output=io.StringIO())
    assert res.is_zero_row is True
    assert res.exact_count == 0


def test_open_row_identified_6_3() -> None:
    res = run_peak_phase(6, 3, output=io.StringIO())
    assert res.is_zero_row is False
    assert res.exact_count == 2


def test_peak_k_in_range() -> None:
    res = run_peak_phase(8, 5, output=io.StringIO())
    assert 1 <= res.peak_k <= res.d - 1


def test_second_k_differs_from_peak_k() -> None:
    res = run_peak_phase(8, 5, output=io.StringIO())
    assert res.second_k != res.peak_k


def test_peak_mag_ge_second_mag() -> None:
    res = run_peak_phase(8, 5, output=io.StringIO())
    assert res.peak_mag >= res.second_mag - 1e-12


def test_peak_phase_in_range() -> None:
    """Phase/pi should be in (-1, 1]."""
    for row in [(8, 5), (6, 3), (11, 6)]:
        res = run_peak_phase(*row, output=io.StringIO())
        assert -1.0 - 1e-10 < res.peak_phase_over_pi <= 1.0 + 1e-10


def test_conjugate_symmetry() -> None:
    """Phase at D-peak_k should be -peak_phase (conjugate symmetry for real ρ)."""
    for row in [(8, 5), (6, 3)]:
        res = run_peak_phase(*row, output=io.StringIO())
        assert abs(res.conj_phase_over_pi + res.peak_phase_over_pi) < 1e-9


def test_invalid_row_raises() -> None:
    with pytest.raises(ValueError):
        run_peak_phase(3, 3, output=io.StringIO())
