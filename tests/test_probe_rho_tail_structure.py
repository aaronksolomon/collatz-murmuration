"""Tests for probe_rho_tail_structure."""

import io
import random

from tools.probe_rho_tail_structure import (
    TailBand,
    probe_row_tail,
)


def test_probe_row_tail_exact_small_row() -> None:
    res = probe_row_tail(
        8,
        5,
        max_exact=200,
        samples=10,
        rng=random.Random(1),
        progress_interval=10,
        output=io.StringIO(),
    )
    assert res.exact is True
    assert res.words_sampled == 56  # C(8,5)
    assert res.n == 8
    assert res.u == 5
    assert res.d == 2**8 - 3**5


def test_probe_row_tail_sampled_large_row() -> None:
    res = probe_row_tail(
        28,
        17,
        max_exact=100,
        samples=500,
        rng=random.Random(2),
        progress_interval=1000,
        output=io.StringIO(),
    )
    assert res.exact is False
    assert res.words_sampled == 500


def test_probe_row_tail_bands_monotone() -> None:
    res = probe_row_tail(
        8,
        5,
        max_exact=200,
        samples=10,
        rng=random.Random(1),
        progress_interval=1000,
        output=io.StringIO(),
    )
    counts = [b.count for b in res.bands]
    # K=1 <= K=2 <= K=5 <= K=10
    for i in range(len(counts) - 1):
        assert counts[i] <= counts[i + 1]


def test_probe_row_tail_mean_floor_in_range() -> None:
    res = probe_row_tail(
        8,
        5,
        max_exact=200,
        samples=10,
        rng=random.Random(1),
        progress_interval=1000,
        output=io.StringIO(),
    )
    assert 0.0 <= res.mean_floor <= 1.0


def test_probe_row_tail_progress_emitted() -> None:
    buf = io.StringIO()
    probe_row_tail(
        6,
        3,
        max_exact=50,
        samples=10,
        rng=random.Random(1),
        progress_interval=5,
        output=buf,
    )
    assert "PROGRESS" in buf.getvalue()


def test_probe_row_tail_band_record_fields() -> None:
    res = probe_row_tail(
        6,
        3,
        max_exact=50,
        samples=10,
        rng=random.Random(1),
        progress_interval=1000,
        output=io.StringIO(),
    )
    for band in res.bands:
        assert isinstance(band, TailBand)
        assert band.k in (1, 2, 5, 10)
        assert band.count >= 0
        assert 0.0 <= band.mean_floor <= 1.0


def test_probe_row_tail_low_mean_uses_widest_band_once() -> None:
    res = probe_row_tail(
        8,
        5,
        max_exact=200,
        samples=10,
        rng=random.Random(1),
        progress_interval=1000,
        output=io.StringIO(),
    )
    widest = next(b for b in res.bands if b.k == 10)
    assert res.low_rho_mean_floor == widest.mean_floor
