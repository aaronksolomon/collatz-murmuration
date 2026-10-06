import sqlite3

import pytest

from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_exchange_incidence import (
    _class_totals,
    _initialize_database,
    _upsert_class,
    cyclic_support_span,
    exchange_response,
)


def test_cyclic_support_span_uses_shortest_wrapping_interval() -> None:
    assert cyclic_support_span((), period=8) == 0
    assert cyclic_support_span((3,), period=8) == 1
    assert cyclic_support_span((7, 0, 1), period=8) == 3
    assert cyclic_support_span((1, 5), period=8) == 5


def test_exchange_response_recovers_integral_cyclic_difference() -> None:
    increments = (0, 1, 1)
    response = (2, -1, 3)
    source_difference = tuple(
        (1 << (increments[index] + 1)) * response[(index + 1) % 3] - 3 * response[index] for index in range(3)
    )
    recovered = exchange_response(
        increments=increments,
        source_difference=source_difference,
        weights=mechanical_weights(3, 2),
        denominator=5,
    )
    assert recovered == response


def test_exchange_response_rejects_nonintegral_class_difference() -> None:
    with pytest.raises(ValueError, match="not in the integral bridge image"):
        exchange_response(
            increments=(0, 1, 1),
            source_difference=(1, 0, 0),
            weights=mechanical_weights(3, 2),
            denominator=5,
        )


def test_class_index_retains_lexicographic_minimum_at_lowest_height() -> None:
    connection = sqlite3.connect(":memory:")
    _initialize_database(connection)
    _upsert_class(
        connection,
        n=5,
        u=3,
        residue=2,
        height=3,
        bridge_text="[0,2,3,0]",
        has_proper_zero=False,
    )
    _upsert_class(
        connection,
        n=5,
        u=3,
        residue=2,
        height=2,
        bridge_text="[0,2,1,0]",
        has_proper_zero=False,
    )
    _upsert_class(
        connection,
        n=5,
        u=3,
        residue=2,
        height=2,
        bridge_text="[0,1,2,0]",
        has_proper_zero=True,
    )
    row = connection.execute(
        """
        SELECT count, min_height, max_height, min_bridge,
               min_proper_height, min_proper_bridge
        FROM classes
        """
    ).fetchone()
    assert row == (3, 2, 3, "[0,1,2,0]", 2, "[0,1,2,0]")
    assert _class_totals(connection) == {
        "obstruction_classes": 1,
        "singleton_classes": 0,
        "multi_vertex_classes": 1,
        "mixed_height_classes": 1,
    }
