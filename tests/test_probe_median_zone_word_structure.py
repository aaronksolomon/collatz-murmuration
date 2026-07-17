from __future__ import annotations

import csv
import json
import math
import random
from itertools import combinations

import pytest

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_median_zone_word_structure import (
    canonical_word,
    decode_word_hex,
    encode_word_hex,
    green_profile,
    parse_args,
    run_probe,
)
from tools.probe_random_word_floor_distribution import (
    bridge_metrics,
    uniform_fixed_weight_word,
)
from tools.probe_random_word_floor_distribution import (
    parse_args as parse_baseline_args,
)
from tools.probe_random_word_floor_distribution import (
    run_probe as run_baseline_probe,
)


def test_word_encoding_and_canonical_bridge_match_baseline_metric() -> None:
    word = uniform_fixed_weight_word(65, 41, random.Random(19))
    encoded = encode_word_hex(word)

    assert decode_word_hex(encoded, 65) == word
    canonical = canonical_word(word)
    assert canonical.q2 == pytest.approx(bridge_metrics(word).q_min)
    assert canonical.bits[0] == 1
    assert len(canonical.bits) == 65
    assert sum(canonical.bits) == 41


def test_canonical_word_uses_minimum_f_plateau_tie_break() -> None:
    word = (1, 1, 0, 0, 1, 0)

    canonical = canonical_word(word)

    assert canonical.gaps == (1, 0, 2)
    assert canonical.bridge == (0, 0, 1, 0)


def test_green_profile_reconstructs_floor_ratio() -> None:
    word = uniform_fixed_weight_word(65, 41, random.Random(23))
    canonical = canonical_word(word)
    green = green_profile(canonical.bridge, 24)
    actual_coordinates = tuple(
        value * 2**height for value, height in zip(green.gauged, canonical.bridge[:-1], strict=True)
    )
    green_ratio = min(actual_coordinates) / min(green.alpha)
    direct_ratio = minimum_reciprocal_prefix_weight(word) / minimum_reciprocal_prefix_weight(
        uniform_ab_parity_vector(65, 41)
    )

    assert green_ratio == pytest.approx(direct_ratio, abs=2e-12)
    assert sum(green.pi_root) == pytest.approx(1.0)


def test_canonical_green_weights_and_plateau_compression() -> None:
    word = (1, 1, 0, 0, 1, 0)
    canonical = canonical_word(word)
    u = len(canonical.gaps)
    z = sum(canonical.gaps)
    green = green_profile(canonical.bridge, z)
    weights = tuple(2 ** (phase + (phase * z) // u) * 3 ** (u - 1 - phase) for phase in range(u))
    total_weight = sum(weights)
    expected_pi = tuple(weight / total_weight for weight in weights)

    assert green.pi_root == pytest.approx(expected_pi)

    plateau_heads = [0]
    plateau_heads.extend(phase for phase in range(1, u) if canonical.gaps[phase - 1] > 0)
    plateau_lengths = [
        (plateau_heads[(index + 1) % len(plateau_heads)] - head) % u or u for index, head in enumerate(plateau_heads)
    ]
    compressed = 3.0 * sum(
        green.pi_root[head] * 2 ** (-canonical.bridge[head]) * (1.0 - (2.0 / 3.0) ** length)
        for head, length in zip(plateau_heads, plateau_lengths, strict=True)
    )
    direct = sum(left * right for left, right in zip(green.pi_root, green.q_values, strict=True))

    assert compressed == pytest.approx(direct)


def test_q2_is_below_four_times_block_count_on_small_ab_rows() -> None:
    for n in range(4, 11):
        for u in range(math.ceil(n / 2), n):
            z = n - u
            if not (z <= u < 2 * z and 2**n > 3**u):
                continue
            for one_positions in combinations(range(n), u):
                one_position_set = set(one_positions)
                word = tuple(int(index in one_position_set) for index in range(n))
                canonical = canonical_word(word)
                block_count = sum(gap > 0 for gap in canonical.gaps)

                assert canonical.q2 < 4 * block_count


def test_probe_extracts_zone_and_streams_profiles(tmp_path) -> None:
    baseline_records = tmp_path / "baseline.csv"
    baseline_summary = tmp_path / "baseline_summary.csv"
    baseline_progress = tmp_path / "baseline_progress.json"
    baseline_args = parse_baseline_args(
        [
            "--length",
            "12",
            "--samples",
            "200",
            "--flush-every",
            "25",
            "--output-records",
            str(baseline_records),
            "--output-summary",
            str(baseline_summary),
            "--progress",
            str(baseline_progress),
        ]
    )
    run_baseline_probe(baseline_args)

    features = tmp_path / "features.csv"
    profiles = tmp_path / "profiles.csv"
    summary = tmp_path / "summary.csv"
    level_summary = tmp_path / "level_summary.csv"
    progress = tmp_path / "progress.json"
    args = parse_args(
        [
            "--input-records",
            str(baseline_records),
            "--row",
            "12",
            "--plot-words",
            "8",
            "--flush-every",
            "5",
            "--output-features",
            str(features),
            "--output-profiles",
            str(profiles),
            "--output-summary",
            str(summary),
            "--output-level-summary",
            str(level_summary),
            "--progress",
            str(progress),
        ]
    )
    run_probe(args)

    with features.open(newline="") as handle:
        feature_rows = list(csv.DictReader(handle))
    with profiles.open(newline="") as handle:
        profile_rows = list(csv.DictReader(handle))
    with summary.open(newline="") as handle:
        summary_rows = list(csv.DictReader(handle))
    with level_summary.open(newline="") as handle:
        level_rows = list(csv.DictReader(handle))

    assert 15 <= len(feature_rows) <= 25
    assert len(profile_rows) == 8 * 12
    assert len(summary_rows) == 1
    assert len(level_rows) == 15
    assert level_rows[0]["height"] == "1"
    assert int(summary_rows[0]["zone_samples"]) == len(feature_rows)
    assert all(float(row["green_floor_ratio"]) == pytest.approx(float(row["floor_ratio"])) for row in feature_rows)
    assert json.loads(progress.read_text())["status"] == "complete"
