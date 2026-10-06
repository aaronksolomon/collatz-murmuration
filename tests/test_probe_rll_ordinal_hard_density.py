"""Tests for exhaustive hard-pair weak-ordinal density auditing."""

import csv
import time

from tools.probe_rll_ordinal_adversarial import StreamWriter as AdversarialWriter
from tools.probe_rll_ordinal_hard_density import (
    StreamWriter,
    audit_density,
    load_hardest_pairs,
)
from tools.probe_rll_ordinal_large_n import LargeWord


def test_load_hardest_pair_selects_maximum_checkpoint(tmp_path) -> None:
    path = tmp_path / "hard.csv"
    writer = AdversarialWriter(path, seed=1, started=time.monotonic())
    common = {
        "event": "hard_case",
        "u": 5,
        "z": 5,
        "x": "[0, 0, 1, 3, 1]",
        "y": "[0, 1, 2, 1, 1]",
    }
    writer.emit(**common, exchanges_checked=2)
    writer.emit(**common, exchanges_checked=4)
    writer.close()

    pairs = load_hardest_pairs(path)

    assert len(pairs) == 1
    assert pairs[0].u == 5
    assert pairs[0].x.g == (0, 0, 1, 3, 1)


def test_density_audit_exhausts_known_weak_failure(tmp_path) -> None:
    pair = type("Pair", (), {})()
    pair.u = 5
    pair.z = 3
    pair.x = LargeWord((0, 1, 0, 1, 1), 319, 0, True, "test")
    pair.y = LargeWord((1, 0, 1, 0, 1), 319, 0, True, "test")
    writer = StreamWriter(tmp_path / "density.csv", started=time.monotonic())

    result = audit_density(
        pair,
        shift_offset=0,
        heartbeat_seconds=1000,
        writer=writer,
    )
    writer.close()

    assert result.eligible == 4
    assert result.successes == 0
    with (tmp_path / "density.csv").open(newline="") as handle:
        assert list(csv.DictReader(handle)) == []
