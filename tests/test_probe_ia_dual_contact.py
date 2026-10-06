from tools.probe_ia_dual_contact import (
    compressed_record,
    expanded_row_records,
    least_ternary_exponent,
    ternary_digit_length,
)


def test_exact_ternary_size_helpers() -> None:
    for exponent in range(80):
        c = least_ternary_exponent(exponent)
        assert 3**c >= 2**exponent
        if c:
            assert 3 ** (c - 1) < 2**exponent

    for value in range(500):
        length = ternary_digit_length(value)
        if value == 0:
            assert length == 0
        else:
            assert 3 ** (length - 1) <= value < 3**length


def test_dual_recurrence_zero_run_and_double_pin_on_small_rows() -> None:
    for n, u in ((13, 8), (29, 18), (65, 41)):
        records = expanded_row_records(n, u, catalog_family="test")
        assert records
        for record in records:
            assert record.q_k in (0, 1, 2)
            assert record.q_matches_ternary_address
            if record.cap_valid:
                assert record.forced_zero_run_holds
                assert record.endpoint_equality
            if record.forced_zero_run_holds and record.interval_length_l > 0:
                assert record.zero_run_congruence_valid
            if record.forced_zero_run_holds and record.ternary_modulus_dominates:
                assert record.cross_radix_exact_agreement
            assert record.suffix_length_t == -(-record.c_k * n // u)


def test_compressed_record_matches_expanded_record() -> None:
    expanded = {record.k: record for record in expanded_row_records(29, 18, catalog_family="test")}
    k = min(expanded)
    compressed = compressed_record(29, 18, k, catalog_family="test")

    assert compressed == expanded[k]
