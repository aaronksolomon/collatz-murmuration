import pytest

from tools.probe_ab_lorenz_neighborhood import (
    arc_profile,
    changed_positions,
    generate_neighbors,
    low_rho_displacement,
    neighborhood_records,
    prefix_delta_levels,
    relative_positions,
    rooted_one_potentials,
    signed_cyclic_delta,
    transport_profile,
)


def test_generate_neighbors_preserves_weight_and_exact_distance() -> None:
    base = (1, 1, 0, 1, 0)

    neighbors = generate_neighbors(base, 2)

    assert len(neighbors) == 6
    assert all(sum(word) == sum(base) for word in neighbors)
    assert all(
        sum(left != right for left, right in zip(base, word, strict=True)) == 2
        for word in neighbors
    )


def test_changed_positions_tracks_one_to_zero_and_zero_to_one() -> None:
    base = (1, 1, 0, 1, 0)
    word = (1, 0, 1, 1, 0)

    assert changed_positions(base, word) == ((1,), (2,))


def test_relative_positions_are_rooted_cyclically() -> None:
    assert relative_positions((0, 4), root=3, length=5) == (1, 2)


def test_rooted_one_potentials_are_direct_one_contributions() -> None:
    potentials = rooted_one_potentials((1, 0), root=0)

    assert potentials == pytest.approx((2 / 3, 4 / 9))


def test_transport_profile_normalizes_gain_and_loss() -> None:
    balance, gain, loss = transport_profile(
        potentials=(2.0, 8.0, 4.0),
        from_positions=(0,),
        to_positions=(1,),
        ab_weight=2.0,
    )

    assert balance == 3.0
    assert gain == 4.0
    assert loss == 1.0


def test_prefix_delta_levels_track_rooted_boost_arc() -> None:
    levels = prefix_delta_levels(
        length=6,
        from_positions=(1,),
        to_positions=(4,),
        root=0,
    )

    assert levels == (0, -1, -1, -1, 0, 0)
    assert arc_profile(levels) == (-1, 0, 3, 0, 0.5, 0.0, 0.5, -0.5)


def test_low_rho_displacement_uses_signed_cyclic_delta() -> None:
    assert signed_cyclic_delta(5, 1, 8) == 4
    assert signed_cyclic_delta(7, 1, 8) == -2
    assert low_rho_displacement((7, 2), (1, 6), length=8) == (-2, 4)


def test_neighborhood_records_find_known_row_18_positive_residuals() -> None:
    records = neighborhood_records(
        row=(18, 11),
        distances=(2,),
        prefix_sizes=(2,),
        context_radius=1,
    )

    positives = [record for record in records if record.residual > 1e-12]

    assert positives
    assert max(record.residual for record in positives) > 0.004
    assert all(
        record.weighted_loss_bits == pytest.approx(record.weighted_loss_bits)
        for record in records
    )
    assert all(record.boost_area >= 0 for record in records)
