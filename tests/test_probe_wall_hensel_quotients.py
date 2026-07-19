from tools.probe_wall_forced_address import cylinder_state, mechanical_rooted_word
from tools.probe_wall_hensel_quotients import ProbeRow, hensel_record


def test_hensel_valuation_matches_first_lifted_address_bit() -> None:
    row = ProbeRow(
        panel="test",
        row_type="test",
        k="",
        j="",
        n=27,
        u=17,
        epsilon=27 - 17 * 1.584962500721156,
        next_partial_quotient="",
    )
    record = hensel_record(row, alpha=0.25)
    assert int(record["B"]) == 7
    word = mechanical_rooted_word(row.n, row.u)
    numerator = 0
    for index, bit in enumerate(word):
        if bit:
            numerator = 3 * numerator + (1 << index)
    cap = int(record["B"])
    residue = cylinder_state(word[:cap]).residue
    quotient = (numerator - ((1 << row.n) - 3**row.u) * residue) >> cap
    valuation = (abs(quotient) & -abs(quotient)).bit_length() - 1
    assert int(record["C_B"]) == valuation
    assert int(record["chi_odd_mod_2_16"]) == (quotient >> valuation) % (1 << 16)


def test_hensel_record_keeps_row_arithmetic_metadata() -> None:
    row = ProbeRow("test", "generic", "", "", 21, 12, 21 - 12 * 1.584962500721156, "")
    record = hensel_record(row, alpha=0.25)
    assert int(record["d"]) == 3
    assert int(record["B_mod_u_over_d"]) == int(record["B"]) % 4
