"""Tests for adversarial local-ladder geometric sampling probe."""

import io

from tools.probe_local_ladder_adversarial_sampling import collect_samples


def test_adversarial_sampler_collects_streaming_samples() -> None:
    output = io.StringIO()
    records, attempts = collect_samples(
        sample_count=5,
        seed=1234,
        min_u=4,
        max_u=18,
        max_z_ratio=2.0,
        max_attempts_factor=200,
        progress_interval=2,
        heartbeat_seconds=1000.0,
        output=output,
    )

    assert len(records) == 5
    assert attempts >= len(records)
    assert "PROGRESS accepted=" in output.getvalue()
    assert all(record.geo_margin > 0 for record in records)
    assert all(len(record.zero_returns) > 2 for record in records)
