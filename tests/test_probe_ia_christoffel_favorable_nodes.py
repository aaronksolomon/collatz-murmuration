from fractions import Fraction

from collatz.christoffel import ordered_christoffel_grammar_trace
from tools.probe_ia_christoffel_favorable_nodes import (
    classify_case,
    compare_three_two,
    forced_cap_shape,
    least_ternary_exponent,
)


def catalog_row(n: int, u: int) -> dict[str, str]:
    return {
        "row_type": "test",
        "k": "1",
        "j": "0",
        "n": str(n),
        "u": str(u),
        "ab_envelope_est": "test",
    }


def test_rigorous_power_comparison_and_ternary_ceiling() -> None:
    assert compare_three_two(2, 3) > 0
    assert compare_three_two(1, 2) < 0
    assert compare_three_two(0, 0) == 0
    assert least_ternary_exponent(0) == 0
    assert least_ternary_exponent(3) == 2
    assert least_ternary_exponent(4) == 3


def test_forced_cap_shape_partitions_the_suffix() -> None:
    shape = forced_cap_shape(233, 147, Fraction(1, 4))

    assert shape.contact_phase == 38
    assert shape.contact_cut == 60
    assert shape.segment_ones + shape.tail_ones == 147 - 38
    assert shape.segment_length + shape.tail_length == 233 - 60


def test_case_classification_records_only_metadata_alignment() -> None:
    row = catalog_row(233, 147)
    trace = ordered_christoffel_grammar_trace(147, 86)
    shape = forced_cap_shape(233, 147, Fraction(1, 4))

    case, nodes = classify_case(row, shape, trace, set())

    assert case.grammar_steps == len(trace)
    assert len(nodes) == 2 * len(trace)
    assert all(not node.factor_alignment_certified for node in nodes)
    assert case.disposition in {
        "dimension_aligned_favorable",
        "dimension_aligned_not_favorable",
        "abstract_favorable_unaligned",
        "no_abstract_favorable_node",
    }
