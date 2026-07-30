"""Focused tests for the CTF Green/charged E15 probe."""

from __future__ import annotations

from tools.probe_ctf_closure_atoms import standard_word_tree
from tools.probe_ctf_green_charged import (
    analyze_returns,
    analyze_standard_tree,
    centered_residue,
    interval_coefficients,
    iter_standard_nodes,
)


def _source_from_response(response: tuple[int, ...], increments: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        (1 << (increments[index] + 1)) * response[(index + 1) % len(response)] - 3 * response[index]
        for index in range(len(response))
    )


def test_centered_residue_uses_canonical_odd_interval() -> None:
    assert centered_residue(0, 47) == 0
    assert centered_residue(23, 47) == 23
    assert centered_residue(24, 47) == -23
    assert centered_residue(-1, 47) == -1


def test_interval_coefficients_match_boundary_contraction() -> None:
    increments = (0, 1, 1)
    response = (1, 2, 2)
    source = _source_from_response(response, increments)
    dyadic, ternary, theta = interval_coefficients((0, 1), increments, source)
    assert (dyadic, ternary) == (8, 9)
    assert theta == dyadic * response[2] - ternary * response[0]


def test_standard_tree_records_exact_node_and_composition_identities() -> None:
    increments = (0, 1, 1)
    response = (1, 2, 2)
    source = _source_from_response(response, increments)
    tree = standard_word_tree(3, 2)

    rows, stats = analyze_standard_tree(
        pair_id="TEST-1",
        n=5,
        u=3,
        tree=tree,
        increments=increments,
        source=source,
        response=response,
        denominator=5,
    )

    assert len(rows) == len(tuple(iter_standard_nodes(tree))) == 5
    assert stats["internal"] == 2
    assert stats["all_contractions_valid"]
    assert stats["all_compositions_valid"]
    root = rows[0]
    assert root["theta"] == 5 * response[0]
    assert root["charge_residue"] == 0


def test_return_refinement_uses_union_of_endpoint_top_entrances() -> None:
    increments = (0, 1, 1, 1)
    response = (1, 2, 3, 4)
    source = _source_from_response(response, increments)
    result = analyze_returns(
        left_bridge=(0, 0, 1, 1, 0),
        right_bridge=(0, 0, 1, 2, 0),
        increments=increments,
        source=source,
        response=response,
    )

    assert result["left_return_boundaries"] == (1,)
    assert result["right_return_boundaries"] == (2,)
    assert result["common_boundaries"] == (1, 2)
    assert len(result["intervals"]) == 2
    assert result["all_contractions_valid"]
