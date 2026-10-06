"""Focused tests for the targeted CTF Green-order sampler."""

from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

import pytest

from tools.probe_ctf_closure_atoms import is_legal_bridge
from tools.probe_ctf_green_sampler import (
    PINNED_DENOMINATOR,
    PINNED_LEGAL_PROFILES,
    PINNED_N,
    PINNED_U,
    PINNED_WEAK_COMPOSITIONS,
    PINNED_Z,
    StoredProfile,
    birthday_expected_pairs,
    pair_metrics,
    root_legal_bridge,
    row_math,
    run_probe,
)
from tools.probe_rll_exchange_convexity import all_compositions


@pytest.mark.parametrize("n,u", [(5, 3), (7, 4), (8, 5), (12, 7)])
def test_cycle_lemma_root_maps_all_compositions_to_rational_catalan_language(
    n: int,
    u: int,
) -> None:
    row = row_math(n, u)
    preimages: Counter[tuple[int, ...]] = Counter()

    for gap in all_compositions(row.z, row.u):
        shift, rooted_gap, bridge = root_legal_bridge(gap)
        assert 0 <= shift < row.u
        assert sum(rooted_gap) == row.z
        assert is_legal_bridge(bridge, row.increments)
        preimages[bridge] += 1

    expected = math.comb(n, u) // n
    assert row.weak_compositions == math.comb(n - 1, u - 1)
    assert row.legal_profiles == expected
    assert len(preimages) == expected
    assert set(preimages.values()) == {u}


def test_production_row_arithmetic_and_birthday_baseline_are_pinned() -> None:
    row = row_math(PINNED_N, PINNED_U)
    assert (row.z, row.denominator) == (PINNED_Z, PINNED_DENOMINATOR)
    assert row.weak_compositions == PINNED_WEAK_COMPOSITIONS
    assert row.legal_profiles == PINNED_LEGAL_PROFILES
    assert birthday_expected_pairs(1_000_000, row.denominator) == pytest.approx(507.4992317900321)


def test_pair_metrics_reconstruct_known_neutral_pair_and_reduce_ratio() -> None:
    row = row_math(21, 13)
    left = StoredProfile(
        profile_id=1,
        draw_count=1,
        bridge_bytes=bytes((0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0)),
    )
    right = StoredProfile(
        profile_id=2,
        draw_count=2,
        bridge_bytes=bytes((0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 0)),
    )

    metrics = pair_metrics(
        pair_id=1,
        row=row,
        residue=165_479,
        left=left,
        right=right,
    )

    assert metrics["integral_response_valid"] == 1
    assert metrics["numerator_identity_valid"] == 1
    assert metrics["recurrence_valid"] == 1
    assert metrics["green_order_valid"] == 1
    assert metrics["left_fixed_source"] == "[256,256,128,128,64,256,256,256,256,256,256,256,128]"
    assert metrics["right_fixed_source"] == "[256,256,256,256,128,128,128,64,64,64,32,32,16]"
    assert metrics["response_min_abs"] == 896
    assert metrics["response_max_abs"] == 1_728
    assert metrics["condition_ratio_numerator"] == 27
    assert metrics["condition_ratio_denominator"] == 14


def test_mini_run_streams_replayable_durable_artifacts_and_refuses_overwrite(
    tmp_path: Path,
) -> None:
    prefix = tmp_path / "green-mini"
    metadata = run_probe(
        output_prefix=prefix,
        n=7,
        u=4,
        seed=17,
        max_distinct_profiles=2,
        max_neutral_pairs=1,
        checkpoint_every=1,
        progress_seconds=3,
        session_name="green-mini-test",
        log_path=tmp_path / "green-mini.log",
        command="test green mini",
    )

    assert metadata["status"] == "complete / bounded no falsifier"
    assert metadata["stop_reason"] == "distinct-profile cap reached"
    assert metadata["distinct_profiles"] == 2
    assert metadata["neutral_pairs"] == 0
    assert metadata["draw_count"] >= 2

    profiles_path = tmp_path / "green-mini_profiles.csv"
    with profiles_path.open(newline="", encoding="utf-8") as handle:
        profiles = list(csv.DictReader(handle))
    assert len(profiles) == 2
    assert {int(row["profile_id"]) for row in profiles} == {1, 2}
    assert all(int(row["fixed_height"]) == 3 for row in profiles)

    checkpoint = json.loads((tmp_path / "green-mini_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["seed"] == 17
    assert checkpoint["draw_count"] == metadata["draw_count"]
    assert checkpoint["distinct_profiles"] == 2
    assert isinstance(checkpoint["random_state"], list)

    summary = (tmp_path / "green-mini_summary.md").read_text(encoding="utf-8")
    assert "uniformly by random separators" in summary
    assert "complete / bounded no falsifier" in summary
    assert (tmp_path / "green-mini_events.jsonl").stat().st_size > 0
    assert (tmp_path / "green-mini_pairs.csv").read_text(encoding="utf-8").count("\n") == 1
    assert (tmp_path / "green-mini_falsifiers.jsonl").read_text(encoding="utf-8") == ""
    assert (tmp_path / "green-mini_failures.jsonl").read_text(encoding="utf-8") == ""

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            output_prefix=prefix,
            n=7,
            u=4,
            seed=17,
            max_distinct_profiles=2,
            max_neutral_pairs=1,
            checkpoint_every=1,
            progress_seconds=3,
            session_name="green-mini-test",
            log_path=tmp_path / "green-mini.log",
            command="test green mini",
        )
