from tools.probe_abc_layer2_reflected_ab_boundary import (
    a_to_b_phases,
    block_context,
    build_case_rows,
    local_bits,
)


def test_local_bits_and_ab_boundary_detection() -> None:
    bits = (1, 0, 1, 1, 0)

    assert local_bits(bits, 2) == "10110"
    assert a_to_b_phases(bits) == (2,)
    assert block_context(bits, 2) == ("A", "B", "A->B")


def test_build_case_rows_records_reflected_ab_boundary() -> None:
    rows, aggregate = build_case_rows(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
    )

    assert len(rows) == 1
    assert rows[0]["local_bits_at_s_h"] == "10110"
    assert rows[0]["transition_type_at_s_h"] == "A->B"
    assert int(rows[0]["kappa_in_A_to_B_kappas"]) == 1
    assert aggregate["unique_kappa_values"]
