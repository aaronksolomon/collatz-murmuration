from tools.probe_abc_layer2_valley_transition_audit import (
    build_case_rows,
    outgoing_block,
    transition_type,
    valley_phases,
)


def test_valley_blocks_match_ab_convention() -> None:
    bits = (1, 0, 1, 1, 0)
    valleys = valley_phases(bits)
    blocks = tuple(outgoing_block(bits, valley) for valley in valleys)

    assert valleys == (0, 2)
    assert blocks == ("A", "B")
    assert transition_type(blocks, 1) == "A->B"


def test_build_case_rows_reports_reflected_valley_and_argmin_reduction() -> None:
    rows, argmins = build_case_rows(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
    )

    assert len(rows) == 1
    assert argmins

    row = rows[0]
    assert int(row["valley_count"]) > 0
    assert int(row["s_h_is_valley"]) == 1
    assert row["reflected_transition_type"]
    assert row["min_y"]
    assert row["max_y"]
