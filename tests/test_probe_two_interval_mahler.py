import csv
import itertools
import json
import math

import numpy as np

from tools.probe_two_interval_mahler import (
    Candidate,
    exact_log_mahler_from_roots,
    exhaustive_candidates,
    log_mahler_batch,
    phase_table,
    polynomial_coefficients,
    run_screen,
)


def test_polynomial_coefficients_match_r51_two_interval_form() -> None:
    candidate = Candidate(degree=11, c1=2, d1=5, c2=8)
    coefficients = polynomial_coefficients(candidate)
    nonzero = {11 - index: int(value) for index, value in enumerate(coefficients) if value != 0}
    assert nonzero == {11: 1, 9: -1, 6: 1, 3: -1, 0: 1}


def test_grid_mahler_agrees_with_low_degree_root_cross_check() -> None:
    candidates = [
        Candidate(7, 1, 3, 5),
        Candidate(9, 2, 5, 7),
        Candidate(12, 3, 4, 10),
    ]
    estimates = log_mahler_batch(candidates, phase_table(12, 32768))
    exact = np.asarray([exact_log_mahler_from_roots(candidate) for candidate in candidates])
    assert np.allclose(estimates, exact, atol=2e-5, rtol=0.0)


def test_exhaustive_candidate_count() -> None:
    candidates = list(exhaustive_candidates(9))
    assert len(candidates) == math.comb(9, 4)
    assert len({(item.degree, item.c1, item.d1, item.c2) for item in candidates}) == len(candidates)


def test_screen_streams_complete_small_run(tmp_path) -> None:
    metadata = run_screen(
        tmp_path / "screen",
        exhaustive_max_degree=7,
        sample_degrees=(10,),
        samples_per_degree=9,
        grid_size=256,
        batch_size=5,
        refine_top=4,
        seed=17,
        progress_seconds=0.001,
    )
    rows = list(csv.DictReader((tmp_path / "screen_candidates.csv").open(encoding="utf-8")))
    refinements = list(csv.DictReader((tmp_path / "screen_refinements.csv").open(encoding="utf-8")))
    saved = json.loads((tmp_path / "screen_metadata.json").read_text(encoding="utf-8"))

    assert metadata["status"] == "complete"
    assert saved["arguments"]["seed"] == 17
    assert len(rows) == math.comb(7, 4) + 9
    assert len(refinements) == 4 * 3
    endpoint_tuples = [(int(row["c1"]), int(row["d1"]), int(row["c2"])) for row in rows if row["degree"] == "10"]
    assert len(endpoint_tuples) == len(set(endpoint_tuples)) == 9
    assert sum(saved["degree_counts"].values()) == len(rows)


def test_endpoint_parameterization_matches_all_triples() -> None:
    observed = {(item.c1, item.d1, item.c2) for item in exhaustive_candidates(6) if item.degree == 6}
    assert observed == set(itertools.combinations(range(1, 6), 3))
