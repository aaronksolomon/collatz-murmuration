"""Certify the displayed-row bounds used by the RWZ theorem layer."""

from __future__ import annotations

from dataclasses import dataclass

import gmpy2

ROW_N = 217_976_794_617
ROW_U = 137_528_045_312
LOW_HEIGHT = 8
BLOCK_LENGTH = 53
ROW_Z = ROW_N - ROW_U
MULTIPLIER_FLOOR = 556_387_125_038


def translation_numerator(word: tuple[int, ...]) -> int:
    """Return the standard Collatz translation numerator of a binary word."""
    one_count = sum(word)
    seen = 0
    numerator = 0
    for position, bit in enumerate(word):
        if bit:
            numerator += 2**position * 3 ** (one_count - 1 - seen)
            seen += 1
    return numerator


def mechanical_word(odd_steps: int, zero_steps: int) -> tuple[int, ...]:
    """Return the lower mechanical zero-gap word of slope zero_steps/odd_steps."""
    return tuple(
        ((index + 1) * zero_steps) // odd_steps - (index * zero_steps) // odd_steps for index in range(odd_steps)
    )


def cyclic_factor_count(word: tuple[int, ...], length: int) -> int:
    """Count distinct cyclic factors of the requested positive length."""
    if not word or length < 1:
        raise ValueError("require a nonempty word and positive factor length")
    period = len(word)
    return len({tuple(word[(start + offset) % period] for offset in range(length)) for start in range(period)})


@dataclass(frozen=True)
class Interval:
    """Closed MPFR interval with outward-rounded endpoints."""

    lower: gmpy2.mpfr
    upper: gmpy2.mpfr


def _contexts(precision: int) -> tuple[gmpy2.context, gmpy2.context]:
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower = base.copy()
    lower.round = gmpy2.RoundDown
    upper = base.copy()
    upper.round = gmpy2.RoundUp
    return lower, upper


def log2_three_interval(precision: int = 384) -> Interval:
    """Enclose ``log2(3)`` with directed MPFR rounding."""
    lower_context, upper_context = _contexts(precision)
    with gmpy2.context(lower_context):
        log_three_lower = gmpy2.log(gmpy2.mpfr(3))
        log_two_lower = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(upper_context):
        log_three_upper = gmpy2.log(gmpy2.mpfr(3))
        log_two_upper = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(lower_context):
        lower = log_three_lower / log_two_upper
    with gmpy2.context(upper_context):
        upper = log_three_upper / log_two_lower
    return Interval(lower, upper)


def log2_interval(value: Interval, precision: int = 384) -> Interval:
    """Return an outward-rounded base-two logarithm of a positive interval."""
    if value.lower <= 0:
        raise ValueError("logarithm interval must be positive")
    lower_context, upper_context = _contexts(precision)
    with gmpy2.context(lower_context):
        numerator_lower = gmpy2.log(value.lower)
        denominator_lower = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(upper_context):
        numerator_upper = gmpy2.log(value.upper)
        denominator_upper = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(lower_context):
        lower = numerator_lower / denominator_upper
    with gmpy2.context(upper_context):
        upper = numerator_upper / denominator_lower
    return Interval(lower, upper)


def row_expansion_interval(precision: int = 384) -> Interval:
    """Enclose ``Lambda - 1 = 2**n / 3**u - 1`` on the displayed row."""
    lower_context, upper_context = _contexts(precision)
    slope = log2_three_interval(precision)
    with gmpy2.context(upper_context):
        upper_product = gmpy2.mpfr(ROW_U) * slope.upper
    with gmpy2.context(lower_context):
        lower_product = gmpy2.mpfr(ROW_U) * slope.lower
        epsilon_lower = gmpy2.mpfr(ROW_N) - upper_product
    with gmpy2.context(upper_context):
        epsilon_upper = gmpy2.mpfr(ROW_N) - lower_product
    with gmpy2.context(lower_context):
        lower = gmpy2.exp2(epsilon_lower) - 1
    with gmpy2.context(upper_context):
        upper = gmpy2.exp2(epsilon_upper) - 1
    return Interval(lower, upper)


def geometric_sum_interval(precision: int = 384) -> Interval:
    """Enclose ``1 / (2 * (1 - 2**(-1/u)))`` on the displayed row."""
    lower_context, upper_context = _contexts(precision)
    with gmpy2.context(lower_context):
        exponent_lower = -gmpy2.mpfr(1) / ROW_U
        power_lower = gmpy2.exp2(exponent_lower)
    with gmpy2.context(upper_context):
        exponent_upper = -gmpy2.mpfr(1) / ROW_U
        power_upper = gmpy2.exp2(exponent_upper)
    with gmpy2.context(lower_context):
        denominator_lower = 2 * (1 - power_upper)
    with gmpy2.context(upper_context):
        denominator_upper = 2 * (1 - power_lower)
    with gmpy2.context(lower_context):
        lower = 1 / denominator_upper
    with gmpy2.context(upper_context):
        upper = 1 / denominator_lower
    return Interval(lower, upper)


def mechanical_envelope_certificate(precision: int = 384) -> dict[str, object]:
    """Certify the mechanical state and first-cap bounds."""
    lower_context, upper_context = _contexts(precision)
    expansion = row_expansion_interval(precision)
    geometric = geometric_sum_interval(precision)
    slope = log2_three_interval(precision)

    with gmpy2.context(lower_context):
        lambda_lower = 1 + expansion.lower
        r_lower = lambda_lower * geometric.lower
    with gmpy2.context(upper_context):
        lambda_upper = 1 + expansion.upper
        r_upper = lambda_upper * geometric.upper
    r_interval = Interval(r_lower, r_upper)

    with gmpy2.context(lower_context):
        x_lower = r_lower / (3 * expansion.upper)
    with gmpy2.context(upper_context):
        x_upper = r_upper / (3 * expansion.lower)
    x_interval = Interval(x_lower, x_upper)
    log_r = log2_interval(r_interval, precision)
    log_x = log2_interval(x_interval, precision)

    with gmpy2.context(upper_context):
        first_cap_upper = 1 + log_r.upper + 74 * (slope.upper - 1)
    if log_r.upper >= gmpy2.mpfr("36.530"):
        raise ArithmeticError("precision does not certify log2 R_mech < 36.530")
    if log_x.upper >= gmpy2.mpfr("74.963"):
        raise ArithmeticError("precision does not certify log2 X_mech < 74.963")
    if first_cap_upper >= 81:
        raise ArithmeticError("precision does not certify the first-cap integer bound")

    return {
        "expansion": expansion,
        "r_mechanical": r_interval,
        "x_mechanical": x_interval,
        "log2_r_mechanical": log_r,
        "log2_x_mechanical": log_x,
        "binary_edge": _strict_integer_ceiling(log_x.upper),
        "ternary_edge_with_dyadic_floor": _strict_integer_ceiling((log_x.upper - 2) / slope.lower),
        "first_cap_upper": first_cap_upper,
        "first_cap_integer": _strict_integer_ceiling(first_cap_upper),
    }


def mechanical_rank_floor_certificate() -> dict[str, object]:
    """Certify the exact displayed-row RWZ-R30 rank recurrence."""
    recurrence_numerator = 64
    recurrence_denominator = 25
    recurrence_intercept = 196
    rank_majorants = [74]
    for _ in range(21):
        numerator = recurrence_numerator * rank_majorants[-1]
        next_majorant = _ceil_div(numerator, recurrence_denominator) + recurrence_intercept - 1
        rank_majorants.append(next_majorant)

    terminal_numerator = 5 * (ROW_U - 121)
    terminal_denominator = 8
    terminal_integer_floor = terminal_numerator // terminal_denominator + 1
    rank_22_upper = rank_majorants[21]
    if rank_22_upper >= terminal_integer_floor:
        raise ArithmeticError("rank-22 recurrence does not contradict the terminal floor")

    return {
        "rank_majorants": tuple(rank_majorants),
        "rank_22_upper": rank_22_upper,
        "terminal_strict_lower_numerator": terminal_numerator,
        "terminal_strict_lower_denominator": terminal_denominator,
        "terminal_integer_floor": terminal_integer_floor,
        "contradiction_margin": terminal_integer_floor - rank_22_upper,
        "generator_rank_floor": 23,
    }


def _ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def _strict_integer_ceiling(upper: gmpy2.mpfr) -> int:
    """Largest integer that can satisfy ``x < actual <= upper``."""
    return int(gmpy2.ceil(upper)) - 1


def edge_budget_interval(generator_count: int, precision: int = 384) -> Interval:
    """Enclose log2(k Lambda / (Lambda - 1)) on the displayed row."""
    if generator_count < 1:
        raise ValueError("generator_count must be positive")
    lower_context, upper_context = _contexts(precision)
    expansion = row_expansion_interval(precision)
    with gmpy2.context(lower_context):
        ratio_lower = generator_count * (1 + 1 / expansion.upper)
    with gmpy2.context(upper_context):
        ratio_upper = generator_count * (1 + 1 / expansion.lower)
    return log2_interval(Interval(ratio_lower, ratio_upper), precision)


def low_height_raw_interval(height: int, precision: int = 384) -> Interval:
    """Enclose the unrounded CCA-R11.6 lower bound at ``height``."""
    if height < 0:
        raise ValueError("height must be nonnegative")
    lower_context, upper_context = _contexts(precision)
    expansion = row_expansion_interval(precision)
    geometric = geometric_sum_interval(precision)
    with gmpy2.context(lower_context):
        lambda_lower = 1 + expansion.lower
        positive_lower = 3 * expansion.lower * 2**71
    with gmpy2.context(upper_context):
        lambda_upper = 1 + expansion.upper
        q_upper = gmpy2.mpfr(2) ** (-(height + 1))
        subtract_upper = q_upper * lambda_upper * geometric.upper
    with gmpy2.context(lower_context):
        denominator_lower = 1 - gmpy2.mpfr(2) ** (-(height + 1))
        raw_lower = (positive_lower - subtract_upper) / denominator_lower

    with gmpy2.context(upper_context):
        positive_upper = 3 * expansion.upper * 2**71
    with gmpy2.context(lower_context):
        q_lower = gmpy2.mpfr(2) ** (-(height + 1))
        subtract_lower = q_lower * lambda_lower * geometric.lower
    with gmpy2.context(upper_context):
        denominator_upper = 1 - gmpy2.mpfr(2) ** (-(height + 1))
        raw_upper = (positive_upper - subtract_lower) / denominator_upper
    return Interval(raw_lower, raw_upper)


def low_height_floor(height: int, precision: int = 384) -> tuple[int, Interval]:
    """Return the isolated integral CCA-R11.6 floor and its raw interval."""
    interval = low_height_raw_interval(height, precision)
    lower_context, upper_context = _contexts(precision)
    with gmpy2.context(lower_context):
        lower = max(0, int(gmpy2.ceil(interval.lower)))
    with gmpy2.context(upper_context):
        upper = max(0, int(gmpy2.ceil(interval.upper)))
    if lower != upper:
        raise ArithmeticError("precision does not isolate the low-height ceiling")
    return lower, interval


def certify_filter_repair(precision: int = 384) -> dict[str, object]:
    """Certify the displayed-row constants in RWZ-R7--RWZ-R9."""
    lower_context, upper_context = _contexts(precision)
    log_three = log2_three_interval(precision)
    budget_all = edge_budget_interval(ROW_Z - 1, precision)
    budget_one = edge_budget_interval(1, precision)
    budget_two = edge_budget_interval(2, precision)

    binary_edge_all = _strict_integer_ceiling(budget_all.upper)
    with gmpy2.context(upper_context):
        ternary_quotient_all = (budget_all.upper - 2) / log_three.lower
    ternary_edge_all = _strict_integer_ceiling(ternary_quotient_all)
    first_generator_all = (ROW_Z * binary_edge_all - 1) // ROW_U

    with gmpy2.context(upper_context):
        principal_rank_continuous = gmpy2.mpfr(2 * ROW_Z) / ROW_U + (budget_one.upper - 2) / log_three.lower

    principal_rank_exact = 0
    principal_ell_max = _strict_integer_ceiling(budget_one.upper)
    for binary_edge in range(2, principal_ell_max + 1):
        first_generator = (ROW_Z * binary_edge - 1) // ROW_U
        with gmpy2.context(upper_context):
            tail_quotient = (budget_one.upper - binary_edge) / log_three.lower
        ternary_tail = max(0, _strict_integer_ceiling(tail_quotient))
        principal_rank_exact = max(principal_rank_exact, first_generator + ternary_tail)

    principal_generator_max = (ROW_Z * principal_ell_max - 1) // ROW_U
    with gmpy2.context(upper_context):
        principal_tail_quotient = (budget_one.upper - 2) / log_three.lower
    principal_tail_max = _strict_integer_ceiling(principal_tail_quotient)
    low_four_upper = _ceil_div((principal_generator_max + 4) * ROW_U, ROW_Z) + principal_tail_max
    low_three_upper = _ceil_div((principal_generator_max + 3) * ROW_U, ROW_Z) + principal_tail_max

    binary_edge_two = _strict_integer_ceiling(budget_two.upper)
    with gmpy2.context(upper_context):
        ternary_quotient_two = (budget_two.upper - 2) / log_three.lower
    ternary_edge_two = _strict_integer_ceiling(ternary_quotient_two)
    first_generator_two = (ROW_Z * binary_edge_two - 1) // ROW_U

    low_four_floor = 3_370_832_656
    late_generator_min = 0
    target_before_tail = low_four_floor - ternary_edge_two
    approximate = target_before_tail * ROW_Z // ROW_U - 4
    for candidate in range(max(1, approximate - 4), approximate + 8):
        before_tail = _ceil_div((candidate + 4) * ROW_U, ROW_Z)
        if before_tail >= target_before_tail:
            late_generator_min = candidate
            break
    if late_generator_min == 0:
        raise ArithmeticError("failed to isolate the late-generator floor")

    late_phase_rhs = ROW_U + late_generator_min - 102
    late_phase_min = _ceil_div(late_phase_rhs * ROW_U, ROW_N)

    expansion = row_expansion_interval(precision)
    with gmpy2.context(upper_context):
        two_generator_multiplier_upper = (1 + expansion.upper) / (2 * expansion.lower)

    return {
        "budget_all": budget_all,
        "budget_one": budget_one,
        "budget_two": budget_two,
        "binary_edge_all": binary_edge_all,
        "ternary_edge_all": ternary_edge_all,
        "first_generator_all": first_generator_all,
        "principal_rank_continuous": principal_rank_continuous,
        "principal_rank_exact": principal_rank_exact,
        "principal_generator_max": principal_generator_max,
        "principal_tail_max": principal_tail_max,
        "low_four_upper": low_four_upper,
        "low_three_upper": low_three_upper,
        "binary_edge_two": binary_edge_two,
        "ternary_edge_two": ternary_edge_two,
        "first_generator_two": first_generator_two,
        "late_generator_min": late_generator_min,
        "late_phase_min": late_phase_min,
        "two_generator_multiplier_upper": two_generator_multiplier_upper,
    }


def certify_last_cap_closure(precision: int = 384) -> dict[str, int]:
    """Certify the exact displayed-row arithmetic in RWZ-R22."""
    budget_one = edge_budget_interval(1, precision)
    budget_two = edge_budget_interval(2, precision)
    if budget_one.upper >= 41 or budget_two.upper >= 42:
        raise ArithmeticError("precision does not certify the coarse edge budgets")

    binary_edge_two = 41
    first_generator_two = (ROW_Z * binary_edge_two - 1) // ROW_U
    slope_margin = 24 * ROW_U - binary_edge_two * ROW_Z
    if first_generator_two != 23 or slope_margin <= 0:
        raise ArithmeticError("displayed-row first-cap bound is not certified")

    principal_contact_edge_upper = 40
    ternary_edge_two_coarse = 39
    head_log_ceiling = 68
    head_displacement_exclusive = head_log_ceiling * 2**24
    second_contact_upper = head_displacement_exclusive - 1 + binary_edge_two
    two_cap_contact_edge_upper = second_contact_upper + ternary_edge_two_coarse
    last_cap_delay = ROW_U - ROW_Z - 24
    closure_margin = last_cap_delay - two_cap_contact_edge_upper
    if closure_margin <= 0:
        raise ArithmeticError("RWZ-R22 two-cap contradiction has no margin")

    return {
        "last_cap_delay": last_cap_delay,
        "principal_contact_edge_upper": principal_contact_edge_upper,
        "binary_edge_two": binary_edge_two,
        "ternary_edge_two_coarse": ternary_edge_two_coarse,
        "first_generator_two": first_generator_two,
        "slope_margin": slope_margin,
        "head_log_ceiling": head_log_ceiling,
        "head_displacement_exclusive": head_displacement_exclusive,
        "second_contact_upper": second_contact_upper,
        "two_cap_contact_edge_upper": two_cap_contact_edge_upper,
        "closure_margin": closure_margin,
    }


def certify_three_cap_closure(precision: int = 384) -> dict[str, int]:
    """Certify the exact displayed-row arithmetic in RWZ-R23."""
    budget_three = edge_budget_interval(3, precision)
    if budget_three.upper >= 42:
        raise ArithmeticError("precision does not certify the three-cap edge budget")
    if 2 * MULTIPLIER_FLOOR + 1 >= 2**41 or 3**53 <= 2**84 or 3**12 <= 2**19 or 3**5 >= 2**8:
        raise ArithmeticError("three-cap rational comparisons are not certified")

    slope_three_margin = 3 * ROW_U - 5 * ROW_Z
    if slope_three_margin <= 0:
        raise ArithmeticError("three-cap slope comparison is not certified")

    run_cap = _ceil_div(53 * (ROW_Z + 41), 84) - 1
    run_exponent_remainder = 53 * (ROW_Z + 41) - 84 * run_cap
    if not 0 < run_exponent_remainder < 84:
        raise ArithmeticError("one-run exponent rounding is not certified")
    closure = certify_last_cap_closure(precision)
    second_contact_upper = closure["second_contact_upper"]
    ternary_edge_three_coarse = 39
    second_block_endpoint_plus_one = second_contact_upper + run_cap
    third_contact_lower = ROW_U - run_cap - ternary_edge_three_coarse
    middle_final_separation = third_contact_lower - second_block_endpoint_plus_one
    gap_margin = 59 * middle_final_separation - 36 * second_block_endpoint_plus_one
    residue_margin = 5 * middle_final_separation - 3 * second_block_endpoint_plus_one - 215
    if min(middle_final_separation, gap_margin, residue_margin) <= 0:
        raise ArithmeticError("RWZ-R23 no-wrap comparison has no margin")

    return {
        "run_cap": run_cap,
        "run_exponent_remainder": run_exponent_remainder,
        "slope_three_margin": slope_three_margin,
        "ternary_edge_three_coarse": ternary_edge_three_coarse,
        "second_block_endpoint_plus_one": second_block_endpoint_plus_one,
        "third_contact_lower": third_contact_lower,
        "middle_final_separation": middle_final_separation,
        "gap_margin": gap_margin,
        "residue_margin": residue_margin,
    }


def certify_record_row(precision: int = 384) -> dict[str, object]:
    """Return an outward-rounded certificate for RWZ-R4."""
    lower_context, upper_context = _contexts(precision)
    expansion = row_expansion_interval(precision)
    geometric = geometric_sum_interval(precision)
    low_count, low_raw = low_height_floor(LOW_HEIGHT, precision)
    low_raw_lower = low_raw.lower
    low_raw_upper = low_raw.upper

    with gmpy2.context(upper_context):
        lambda_upper = 1 + expansion.upper

    defect_rank = _ceil_div(low_count - 1, BLOCK_LENGTH)
    change_count = _ceil_div(low_count - BLOCK_LENGTH - 1, BLOCK_LENGTH)
    support_floor = _ceil_div(change_count, 2)

    with gmpy2.context(upper_context):
        rung_denominator_upper = 48 * expansion.upper
    with gmpy2.context(lower_context):
        rung_lower = gmpy2.mpfr(support_floor) / rung_denominator_upper
        rung_denominator_lower = 48 * expansion.lower
    with gmpy2.context(upper_context):
        rung_upper = gmpy2.mpfr(support_floor) / rung_denominator_lower
    with gmpy2.context(lower_context):
        rung_floor_lower = int(gmpy2.floor(rung_lower))
    with gmpy2.context(upper_context):
        rung_floor_upper = int(gmpy2.floor(rung_upper))
    if rung_floor_lower != rung_floor_upper:
        raise ArithmeticError("precision does not isolate the rung floor")

    with gmpy2.context(upper_context):
        mechanical_upper = lambda_upper * geometric.upper / (3 * expansion.lower)
    with gmpy2.context(lower_context):
        support_loss_lower = gmpy2.mpfr(support_floor) / (12 * expansion.upper)
    with gmpy2.context(upper_context):
        state_upper = mechanical_upper - support_loss_lower

    return {
        "expansion": expansion,
        "low_raw": Interval(low_raw_lower, low_raw_upper),
        "low_count": low_count,
        "separation_margin": 3**BLOCK_LENGTH - (2 ** (LOW_HEIGHT + 1) - 1) * 2**75,
        "defect_rank": defect_rank,
        "change_count": change_count,
        "support_floor": support_floor,
        "rise_floor": support_floor,
        "coarea_floor": 2 * support_floor,
        "rung_floor": rung_floor_lower,
        "state_upper": state_upper,
    }


def main() -> None:
    certificate = certify_record_row()
    filter_certificate = certify_filter_repair()
    closure_certificate = certify_last_cap_closure()
    three_cap_certificate = certify_three_cap_closure()
    mechanical_certificate = mechanical_envelope_certificate()
    expansion = certificate["expansion"]
    low_raw = certificate["low_raw"]
    assert isinstance(expansion, Interval)
    assert isinstance(low_raw, Interval)
    print(f"Lambda - 1: [{expansion.lower}, {expansion.upper}]")
    print(f"low_8 raw: [{low_raw.lower}, {low_raw.upper}]")
    for key in (
        "low_count",
        "separation_margin",
        "defect_rank",
        "change_count",
        "support_floor",
        "rise_floor",
        "coarea_floor",
        "rung_floor",
        "state_upper",
    ):
        print(f"{key}: {certificate[key]}")
    for key in ("budget_all", "budget_one", "budget_two"):
        interval = filter_certificate[key]
        assert isinstance(interval, Interval)
        print(f"{key}: [{interval.lower}, {interval.upper}]")
    for key in (
        "binary_edge_all",
        "ternary_edge_all",
        "first_generator_all",
        "principal_rank_continuous",
        "principal_rank_exact",
        "principal_generator_max",
        "principal_tail_max",
        "low_four_upper",
        "low_three_upper",
        "binary_edge_two",
        "ternary_edge_two",
        "first_generator_two",
        "late_generator_min",
        "late_phase_min",
        "two_generator_multiplier_upper",
    ):
        print(f"{key}: {filter_certificate[key]}")
    for key, value in closure_certificate.items():
        print(f"{key}: {value}")
    for key, value in three_cap_certificate.items():
        print(f"{key}: {value}")
    for key, value in mechanical_certificate.items():
        if isinstance(value, Interval):
            print(f"{key}: [{value.lower}, {value.upper}]")
        else:
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
