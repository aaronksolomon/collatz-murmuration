"""Focused verification of the manuscript height-one census."""

from __future__ import annotations

import math
import random
import sys
from pathlib import Path

MODULE_DIR = (
    Path(__file__).resolve().parents[1]
    / "docs/research/integer-admissibility/manuscript/empirical/height-one-census"
)
sys.path.insert(0, str(MODULE_DIR))

from analysis import (  # noqa: E402
    HeightOneContext,
    classify_candidate,
    classify_endpoints,
    plateau_strata,
    subset_run_count,
)
from model import (  # noqa: E402
    Row,
    boundary_coefficients,
    bridge_from_heights,
    gap_word_from_bridge,
    green_numerator,
    heights_from_mask,
    inverse_boundary,
    multiply_mod_xu_minus_two,
)
from run_partial_485 import mask_with_runs, masks_for_stratum  # noqa: E402


def test_row_hypotheses_are_explicit() -> None:
    row = Row(8, 5)
    assert (row.z, row.D, row.subset_width, row.population) == (3, 13, 2, 3)
    for bad in ((5, 5), (6, 4), (7, 5), (3, 2)):
        try:
            Row(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid row was accepted: {bad}")


def test_all_small_height_one_boundaries_reconstruct_and_are_legal() -> None:
    row = Row(8, 5)
    for mask in range(1, row.population + 1):
        heights = heights_from_mask(row, mask)
        bridge = bridge_from_heights(row, heights)
        gaps = gap_word_from_bridge(row, bridge)
        boundary = boundary_coefficients(heights)

        assert inverse_boundary(boundary) == tuple(1 << (1 - value) for value in heights)
        assert sum(gaps) == row.z
        assert all(value >= 0 for value in gaps)
        assert sum(value != 0 for value in boundary) == 2 * subset_run_count(mask, row.subset_width) + 1


def test_green_numerator_satisfies_manuscript_identity_independently() -> None:
    row = Row(8, 5)
    h = tuple(-3 if exponent == 0 else 2 if exponent == row.z else 0 for exponent in range(row.u))
    for mask in range(1, row.population + 1):
        boundary = boundary_coefficients(heights_from_mask(row, mask))
        green = green_numerator(row, boundary)
        left = multiply_mod_xu_minus_two(h, green)
        right = tuple(row.D * value for value in boundary)
        assert left == right


def test_optimized_classification_crosschecks_every_small_candidate() -> None:
    row = Row(8, 5)
    results = [classify_candidate(row, mask) for mask in range(1, row.population + 1)]
    assert all(result.crosscheck_ok for result in results)
    assert all(result.primitive_gap_word for result in results)
    assert all(result.K == 2 * result.run_count + 1 for result in results)
    assert not any(result.integer_admissible_hit for result in results)


def test_fixed_run_sampler_has_exact_requested_run_count() -> None:
    rng = random.Random(2026072001)
    for runs in (1, 2, 8, 44, 89):
        for _ in range(20):
            mask = mask_with_runs(178, runs, rng)
            assert subset_run_count(mask, 178) == runs


def test_small_fixed_run_stratum_is_enumerated_exhaustively() -> None:
    design, masks = masks_for_stratum(width=178, runs=89, requested=1000, rng=random.Random(1))
    values = tuple(masks)
    assert design == "exhaustive"
    assert len(values) == 179
    assert len(set(values)) == 179
    assert all(subset_run_count(mask, 178) == 89 for mask in values)


def test_row_485_plateau_certificate_partitions_population() -> None:
    row = Row(485, 306)
    strata = plateau_strata(row)
    assert sum(item.population for item in strata) == row.population
    assert [item.K for item in strata if item.envelope_excluded] == [3, 5, 7, 9, 11, 13, 15]
    certified = sum(item.population for item in strata if item.envelope_excluded)
    assert certified == 237_592_733_353_965_137_347
    assert strata[0].population == math.comb(179, 2)


def test_endpoint_classifier_matches_from_scratch_classifier() -> None:
    for row in (Row(8, 5), Row(89, 56)):
        context = HeightOneContext.build(row)
        endpoint_cases = ((0, 1), (0, row.subset_width), (1, 3))
        for endpoints in endpoint_cases:
            if endpoints[-1] > row.subset_width:
                continue
            fast = classify_endpoints(context, endpoints)
            slow = classify_candidate(row, fast.mask)
            assert fast == slow
