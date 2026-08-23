"""Focused tests for the RWZ displayed-row certificate."""

from __future__ import annotations

import itertools
import math

import gmpy2

from tools.verify_rwz_bounds import (
    Interval,
    certify_filter_repair,
    certify_last_cap_closure,
    certify_record_row,
    certify_three_cap_closure,
    cyclic_factor_count,
    mechanical_envelope_certificate,
    mechanical_rank_floor_certificate,
    mechanical_word,
    translation_numerator,
)


def test_adjacent_rotation_is_an_exact_zero_projector_on_small_rows() -> None:
    for length in range(2, 11):
        for odd_steps in range(1, length):
            determinant = 2**length - 3**odd_steps
            if abs(determinant) <= 1:
                continue
            for one_positions in itertools.combinations(range(length), odd_steps):
                word = tuple(int(index in one_positions) for index in range(length))
                rotated = word[1:] + word[:1]
                numerator = translation_numerator(word)
                rotated_numerator = translation_numerator(rotated)
                if word[0] == 0:
                    assert rotated_numerator == numerator // 2
                else:
                    assert rotated_numerator == (3 * numerator + determinant) // 2
                assert ((rotated_numerator - numerator) % determinant == 0) == (numerator % determinant == 0)


def test_rational_mechanical_factor_complexity_is_at_most_s_plus_one() -> None:
    for odd_steps in range(2, 26):
        for zero_steps in range(1, odd_steps):
            if math.gcd(odd_steps, zero_steps) != 1:
                continue
            word = mechanical_word(odd_steps, zero_steps)
            for length in range(1, 2 * odd_steps + 1):
                assert cyclic_factor_count(word, length) <= length + 1


def test_record_row_certificate_isolated_by_directed_intervals() -> None:
    certificate = certify_record_row()
    expansion = certificate["expansion"]
    low_raw = certificate["low_raw"]
    assert isinstance(expansion, Interval)
    assert isinstance(low_raw, Interval)
    assert expansion.lower > 0
    assert 6_183_983_785 < low_raw.lower <= low_raw.upper < 6_183_983_786
    assert certificate["low_count"] == 6_183_983_786
    assert certificate["separation_margin"] == 78_211_485_708_910_263_207_475
    assert certificate["defect_rank"] == 116_678_940
    assert certificate["change_count"] == 116_678_939
    assert certificate["support_floor"] == 58_339_470
    assert certificate["rise_floor"] == 58_339_470
    assert certificate["coarea_floor"] == 116_678_940
    assert certificate["rung_floor"] == 1_352_472_082_896_411_196
    assert certificate["state_upper"] < gmpy2.mpfr("3.679237078e22")


def test_filter_repair_constants_are_isolated_by_directed_intervals() -> None:
    certificate = certify_filter_repair()
    budget_all = certificate["budget_all"]
    budget_one = certificate["budget_one"]
    budget_two = certificate["budget_two"]
    assert isinstance(budget_all, Interval)
    assert isinstance(budget_one, Interval)
    assert isinstance(budget_two, Interval)
    assert budget_all.upper < gmpy2.mpfr("76.245")
    assert gmpy2.mpfr("40.0172980796") < budget_one.lower
    assert budget_one.upper < gmpy2.mpfr("40.0172980797")
    assert gmpy2.mpfr("41.0172980796") < budget_two.lower
    assert budget_two.upper < gmpy2.mpfr("41.0172980797")
    assert certificate["binary_edge_all"] == 76
    assert certificate["ternary_edge_all"] == 46
    assert certificate["first_generator_all"] == 44
    assert certificate["principal_rank_continuous"] < gmpy2.mpfr("25.157")
    assert certificate["principal_rank_exact"] == 24
    assert certificate["principal_generator_max"] == 23
    assert certificate["principal_tail_max"] == 23
    assert certificate["low_four_upper"] == 70
    assert certificate["low_three_upper"] == 68
    assert certificate["binary_edge_two"] == 41
    assert certificate["ternary_edge_two"] == 24
    assert certificate["first_generator_two"] == 23
    assert certificate["late_generator_min"] == 1_971_810_682
    assert certificate["late_phase_min"] == 88_014_609_702
    assert certificate["two_generator_multiplier_upper"] < 2**40


def test_mechanical_envelope_constants_are_isolated_by_directed_intervals() -> None:
    certificate = mechanical_envelope_certificate()
    log_r = certificate["log2_r_mechanical"]
    log_x = certificate["log2_x_mechanical"]
    assert isinstance(log_r, Interval)
    assert isinstance(log_x, Interval)
    assert log_r.upper < gmpy2.mpfr("36.530")
    assert log_x.upper < gmpy2.mpfr("74.963")
    assert certificate["binary_edge"] == 74
    assert certificate["ternary_edge_with_dyadic_floor"] == 46
    assert certificate["first_cap_upper"] < gmpy2.mpfr("80.817")
    assert certificate["first_cap_integer"] == 80


def test_mechanical_rank_floor_recurrence_is_exact() -> None:
    certificate = mechanical_rank_floor_certificate()
    assert certificate["rank_majorants"] == (
        74,
        385,
        1_181,
        3_219,
        8_436,
        21_792,
        55_983,
        143_512,
        367_586,
        941_216,
        2_409_708,
        6_169_048,
        15_792_958,
        40_430_168,
        103_501_426,
        264_963_846,
        678_307_641,
        1_736_467_756,
        4_445_357_651,
        11_380_115_782,
        29_133_096_597,
        74_580_727_484,
    )
    assert certificate["rank_22_upper"] == 74_580_727_484
    assert certificate["terminal_strict_lower_numerator"] == 687_640_225_955
    assert certificate["terminal_strict_lower_denominator"] == 8
    assert certificate["terminal_integer_floor"] == 85_955_028_245
    assert certificate["contradiction_margin"] == 11_374_300_761
    assert certificate["generator_rank_floor"] == 23


def test_last_cap_closure_constants_are_exact() -> None:
    certificate = certify_last_cap_closure()
    assert certificate["last_cap_delay"] == 57_079_295_983
    assert certificate["principal_contact_edge_upper"] == 40
    assert certificate["binary_edge_two"] == 41
    assert certificate["ternary_edge_two_coarse"] == 39
    assert certificate["first_generator_two"] == 23
    assert certificate["slope_margin"] == 2_274_365_983
    assert certificate["head_log_ceiling"] == 68
    assert certificate["head_displacement_exclusive"] == 1_140_850_688
    assert certificate["second_contact_upper"] == 1_140_850_728
    assert certificate["two_cap_contact_edge_upper"] == 1_140_850_767
    assert certificate["closure_margin"] == 55_938_445_216


def test_three_cap_closure_constants_are_exact() -> None:
    certificate = certify_three_cap_closure()
    assert certificate["run_cap"] == 50_759_329_944
    assert certificate["run_exponent_remainder"] == 42
    assert certificate["slope_three_margin"] == 10_340_389_411
    assert certificate["ternary_edge_three_coarse"] == 39
    assert certificate["second_block_endpoint_plus_one"] == 51_900_180_672
    assert certificate["third_contact_lower"] == 86_768_715_329
    assert certificate["middle_final_separation"] == 34_868_534_657
    assert certificate["gap_margin"] == 188_837_040_571
    assert certificate["residue_margin"] == 18_642_131_054
