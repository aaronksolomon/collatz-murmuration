"""Focused tests for the CTF exceptional-skeleton probe."""

from __future__ import annotations

from tools.probe_ctf_closure_incidence import _row_context
from tools.probe_ctf_exceptional_skeleton import (
    analyze_bridge,
    compose_interval,
    cyclic_component_labels,
    rank_record,
)


def test_cyclic_component_labels_handle_wrapped_components() -> None:
    labels, count = cyclic_component_labels((1, 0, 1, 1), 1)
    assert count == 1
    assert labels[0] == labels[2] == labels[3] == 0
    assert labels[1] == -1


def test_standard_and_exceptional_arcs_are_classified_exactly() -> None:
    context = _row_context(8, 5)
    bridge = (0, 0, 1, 0, 1, 0)
    analysis = analyze_bridge(bridge, context)

    assert analysis.height == 1
    assert analysis.top_components == 2
    assert analysis.coarea_slack == 1
    assert analysis.exceptional_rank == 1
    standard = tuple(arc for arc in analysis.arcs if arc.standard)
    exceptional = tuple(arc for arc in analysis.arcs if not arc.standard)
    assert len(standard) == len(exceptional) == 1
    assert (standard[0].dyadic, standard[0].ternary, standard[0].source) == (8, 9, 5)
    assert exceptional[0].reason == "unused_one"
    assert not analysis.falsifiers


def test_interval_contraction_matches_direct_endpoint_equation() -> None:
    increments = (1, 0)
    source = (-1, 2)
    exponent, dyadic, ternary, residual = compose_interval(
        (0, 1),
        increments=increments,
        source=source,
    )
    assert (exponent, dyadic, ternary, residual) == (3, 8, 9, 5)
    assert dyadic * 4 - ternary * 3 == residual


def test_rank_one_record_retains_full_modulus_pin() -> None:
    context = _row_context(8, 5)
    analysis = analyze_bridge((0, 0, 1, 0, 1, 0), context)
    record = rank_record(None, analysis, context, pair_label="TEST")

    assert record["exceptional_skeleton_rank"] == 1
    assert record["rank_one_standard_count"] == 1
    shifted = int(record["rank_one_shifted_source"])
    assert record["rank_one_residue_mod_D"] == shifted % context.denominator
    assert record["rank_one_residue_mod_4D"] == shifted % (4 * context.denominator)
