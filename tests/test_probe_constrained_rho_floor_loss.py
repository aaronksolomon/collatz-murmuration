import argparse
import csv
import itertools

from tools.probe_constrained_rho_floor_loss import (
    bridge_from_rooted,
    canonical_ab_bridge,
    loss_from_bridge,
    mechanical_weights,
    record_for_necklace,
    rho_profile_gap,
    rooted_from_bridge,
    run,
)


def test_canonical_bridge_is_rotation_invariant_and_invertible() -> None:
    g = (2, 1, 2, 2, 1, 2, 2, 1, 2, 0, 3, 0)
    expected = canonical_ab_bridge(g)

    for shift in range(len(g)):
        rotated = g[shift:] + g[:shift]
        observed = canonical_ab_bridge(rotated)
        assert observed.rooted_g == expected.rooted_g
        assert observed.bridge == expected.bridge
        assert rooted_from_bridge(observed.bridge, sum(g)) == observed.rooted_g
        assert bridge_from_rooted(observed.rooted_g) == observed.bridge


def test_exact_floor_loss_formula_matches_rooted_numerator() -> None:
    g = (2, 1, 2, 2, 1, 2, 2, 1, 2, 0, 3, 0)
    record = record_for_necklace(g, ordinal=1)
    canonical = canonical_ab_bridge(g)
    weights = mechanical_weights(len(g), sum(g))

    assert record["bridge_reconstructs"] is True
    assert record["loss_formula_matches"] is True
    assert loss_from_bridge(canonical.bridge, weights) == record["floor_loss"]
    assert sum(weights) - canonical.f_canonical == record["floor_loss"]


def test_small_census_finds_only_trivial_repetition_hits(tmp_path) -> None:
    records = tmp_path / "records.csv"
    rows = tmp_path / "rows.csv"
    summary = tmp_path / "summary.md"
    log = tmp_path / "run.log"
    run(
        argparse.Namespace(
            max_n=7,
            output_records=records,
            output_rows=rows,
            summary=summary,
            log_path=log,
        )
    )

    with records.open(newline="") as handle:
        emitted = list(csv.DictReader(handle))
    hits = [row for row in emitted if row["admissible_hit"] == "True"]
    assert hits
    assert all(row["trivial_repetition"] == "True" for row in hits)
    assert all(row["bridge_reconstructs"] == "True" for row in emitted)
    assert "Status: complete exact computation" in summary.read_text()


def test_mechanical_trough_and_rooted_rank_one_theorems_on_small_rows() -> None:
    for u in range(2, 7):
        for z in range(1, u):
            n = u + z
            if 2**n <= 3**u:
                continue

            increments = tuple(
                ((phase + 1) * z) // u - (phase * z) // u
                for phase in range(u)
            )
            weights = mechanical_weights(u, z)
            mechanical_numerator = sum(weights)
            assert rho_profile_gap(increments)[0] == mechanical_numerator
            assert min(rho_profile_gap(increments)) == mechanical_numerator

            legal_positive_losses = []
            for interior in itertools.product(range(z + 1), repeat=u - 1):
                bridge = (0, *interior, 0)
                if any(
                    bridge[phase + 1] > bridge[phase] + increments[phase]
                    for phase in range(u)
                ):
                    continue
                rooted = rooted_from_bridge(bridge, z)
                assert bridge_from_rooted(rooted) == bridge
                if any(bridge):
                    legal_positive_losses.append(loss_from_bridge(bridge, weights))

            expected = min(
                weights[phase] // 2
                for phase in range(1, u)
                if increments[phase - 1] == 1
            )
            assert min(legal_positive_losses) == expected
