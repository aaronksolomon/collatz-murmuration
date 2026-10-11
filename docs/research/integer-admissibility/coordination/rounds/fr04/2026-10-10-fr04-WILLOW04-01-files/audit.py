"""Bounded exact support for WILLOW04/01. See run.md before execution.

No third-party dependencies, random sampling, or floating-point predicates.
The mathematical arguments remain analytic candidates; this checks the
declared finite family and exact arithmetic, not any complete cycle.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import time
from fractions import Fraction
from pathlib import Path
from typing import Any


N = 217976794617
U = 137528045312
Z = 80448749305
B_STAR = Fraction(21218888209, 10)
F = Fraction(145893750, 17)
MAX_ROOTS = 130
MAX_SECONDS = 30


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def fraction(value: Fraction | int) -> str:
    return str(value)


def mechanical(t: int) -> int:
    return t + t * Z // U


def valuation_two(value: int) -> int:
    require(value > 0, "valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def exact_edge(source: int, exponent: int) -> int:
    value = 3 * source + 1
    require(source > 0 and source % 2 == 1, "nonpositive or even source")
    require(exponent >= 1, "nonpositive exponent")
    require(valuation_two(value) == exponent, "incorrect actual exponent")
    target = value >> exponent
    require(target >= 2**71 and target % 2 == 1, "target floor or oddness")
    return target


def affine(word: list[int] | tuple[int, ...]) -> tuple[int, int]:
    constant = 0
    total = 0
    for exponent in word:
        require(exponent >= 1, "nonpositive word letter")
        constant = 3 * constant + 2**total
        total += exponent
    return total, constant


def factor(t: int, height: int) -> Fraction:
    return Fraction(3**t, 2 ** (mechanical(t) - height))


def clock(x: int, value: int, t: int, height: int) -> Fraction:
    return Fraction(value, 1) / factor(t, height) - x


def log_interval(argument: Fraction, terms: int = 160) -> tuple[Fraction, Fraction]:
    """ln((1+argument)/(1-argument)), with a rigorous positive tail bound."""
    require(0 < argument < 1 and terms <= 160, "log series outside prerecord")
    lower = 2 * sum(
        (argument ** (2 * j + 1) / (2 * j + 1) for j in range(terms)),
        Fraction(0),
    )
    tail = (
        2 * argument ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - argument * argument))
    )
    return lower, lower + tail


def row_constants() -> dict[str, Any]:
    ln2_lo, ln2_hi = log_interval(Fraction(1, 3))
    ln3_lo, ln3_hi = log_interval(Fraction(1, 2))
    ln_lambda_lo = N * ln2_lo - U * ln3_hi
    ln_lambda_hi = N * ln2_hi - U * ln3_lo
    require(0 < ln_lambda_lo < ln_lambda_hi < 1, "row log sign")
    delta_hi = ln_lambda_hi / (1 - ln_lambda_hi)
    require(delta_hi < Fraction(1, 2**40), "row delta upper")
    require(U * ln_lambda_hi / ln2_lo < Fraction(1, 4), "row phase width")
    root_clock_lower = ln_lambda_lo * (2**71 + 3)
    require(root_clock_lower > B_STAR, "uniform numerical root clock lower")
    require(ln2_lo > Fraction(56, 81), "elementary ln2 lower")

    a_gap = 53 * Z - 31 * U
    b_gap = 24 * U - 41 * Z
    require(a_gap == 414308493 and b_gap == 2274365983, "Farey row integers")
    expansion_certificate = 100000 * a_gap - 301 * U
    contraction_certificate = 2000 * b_gap - 33 * U
    require(expansion_certificate == 34907661088, "expansion certificate")
    require(contraction_certificate == 10306470704, "contraction certificate")
    require(Fraction(5300000, 4 * U) < 1, "lambda correction")
    caps = {
        "expanding": (1 + Fraction(8100000, 16856), 482),
        "contracting": (1 + Fraction(6750, 77), 89),
        "expanding_strong": (1 + Fraction(4293, 56), 78),
        "contracting_strong": (1 + Fraction(3321, 56), 61),
    }
    for bound, integer in caps.values():
        require(bound < integer, "geometric mass constant")
    count_bounds = {str(cap): F.numerator // (F.denominator * cap) + 1
                    for cap in (482, 89, 78)}
    require(count_bounds == {"482": 17805, "89": 96427, "78": 110026},
            "strict run count")

    # Bounded arithmetic cross-check only. The analytic Farey proof covers all G.
    beta_lo = ln3_lo / ln2_hi - 1
    beta_hi = ln3_hi / ln2_lo - 1
    require(Fraction(31, 53) < beta_lo < beta_hi < Fraction(24, 41),
            "Farey neighbors")
    checked_pairs = 0
    for length in range(1, 92):
        for excess in range(101):
            checked_pairs += 1
            ratio = Fraction(excess, length)
            require(not Fraction(31, 53) < ratio < Fraction(24, 41),
                    "unexpected denominator <=91 between neighbors")
            drift_lo = length * beta_lo - excess
            drift_hi = length * beta_hi - excess
            require(not drift_lo <= 0 <= drift_hi, "unresolved drift sign")
            if drift_lo > 0:
                require(drift_lo > Fraction(301, 100000), "expansion gap")
                if (length, excess) != (53, 31):
                    require(drift_lo > Fraction(1, 53), "strong expansion gap")
            else:
                require(-drift_hi > Fraction(33, 2000), "contraction gap")
                if (length, excess) != (41, 24):
                    require(-drift_hi > Fraction(1, 41), "strong contraction gap")
    return {
        "log_series_terms_each": 160,
        "delta_lower_root_gt_B_star": True,
        "delta_lt_2_neg_40": True,
        "u_log2_Lambda_lt_quarter": True,
        "log_lambda_lower": fraction(ln_lambda_lo),
        "log_lambda_upper": fraction(ln_lambda_hi),
        "root_clock_lower": fraction(root_clock_lower),
        "a": a_gap,
        "b": b_gap,
        "expansion_certificate": expansion_certificate,
        "contraction_certificate": contraction_certificate,
        "mass_caps": {name: {"rational_upper": fraction(bound), "integer_cap": cap}
                      for name, (bound, cap) in caps.items()},
        "minimum_intersecting_runs": count_bounds,
        "arithmetic_pairs_checked": checked_pairs,
    }


def gap_panel() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for second in range(1, 6):
        for third in range(1, 6):
            last = 7 - second - third
            if last < 2:
                continue
            word = [1, second, third, last]
            total, numerator = affine(word)
            require(total == 8, "gap total")
            height = 4
            heights = [height]
            for index, exponent in enumerate(word, start=35):
                height += mechanical(index + 1) - mechanical(index) - exponent
                heights.append(height)
                require(height >= 0, "illegal gap height")
            require(height == 2, "gap terminal height")
            records.append({"word": word, "numerator": numerator,
                            "heights": heights, "last_exactly_two": last == 2})
    require(len(records) == 10, "gap word count")
    numerators = sorted(record["numerator"] for record in records)
    conditioned = sorted(record["numerator"] for record in records
                         if record["last_exactly_two"])
    require(numerators == [65, 73, 85, 89, 101, 121, 125, 133, 157, 205],
            "reset-marker numerator set")
    require(conditioned == [121, 133, 157, 205], "conditioned numerator set")
    require(min(conditioned) < 169 < max(conditioned) and 169 not in numerators,
            "169 gap falsifier")
    require(min(numerators) < 77 < max(numerators) and 77 not in numerators,
            "77 weaker control")
    further_conditioned = [record["numerator"] for record in records
                           if record["last_exactly_two"] and record["word"][1] == 1]
    require(further_conditioned == [121], "actual second gap letter defeats envelope")
    return records


def check_root(x: int, heights: list[int], word: list[int]) -> tuple[dict[str, Any], dict[str, Any]]:
    require(2**71 + 3 <= x < 2**72 and x % 2 == 1, "root interval/parity")
    require(valuation_two(7153 * x + 1568693) == 2, "r=2 first-shift cylinder")
    states = [x]
    trace = [{"phase": 0, "state": x, "height": 0, "clock": "0"}]
    for phase, exponent in enumerate(word):
        value = exact_edge(states[-1], exponent)
        states.append(value)
        position = phase + 1
        price = clock(x, value, position, heights[position])
        require(factor(position, heights[position]) > 1, "prefix factor <=1")
        require(0 < price <= Fraction(position, 3) < B_STAR, "prefix clock")
        trace.append({"phase": position, "state": value, "height": heights[position],
                      "incoming_exponent": exponent, "clock": fraction(price)})

    source = states[35]
    require(source % 8192 == 3623, "exit residue")
    require(word[32:35] == [2, 1, 2], "first complete reset packet")
    require(states[33] % 4 == source % 4 == 3, "first packet reset markers")
    target_numerator = 81 * source + 169
    require(target_numerator % 256 == 0, "second source integrality")
    target = target_numerator // 256
    require(target % 32 == 27 and target % 9 == 4, "second source residue")
    predecessor = (4 * target - 1) // 3
    require(3 * predecessor == 4 * target - 1, "predecessor integrality")
    require(predecessor % 2 == 1 and predecessor % 3 != 0, "predecessor parity/unit")
    require(exact_edge(predecessor, 2) == target, "actual incoming edge")
    middle = exact_edge(target, 1)
    exit_value = exact_edge(middle, 2)
    require(exit_value == (9 * target + 5) // 8 and exit_value % 4 == 3,
            "actual complete outgoing block")

    A = factor(35, 4)
    require(A > 16, "exit scale")
    require(factor(38, 3) == Fraction(27, 64) * A, "predecessor phase")
    require(factor(39, 2) == Fraction(81, 256) * A, "source phase")
    require(factor(41, 2) == Fraction(9, 8) * factor(39, 2), "exit phase")
    P = clock(x, source, 35, 4)
    local = []
    for phase, height, value in ((38, 3, predecessor), (39, 2, target),
                                 (40, 3, middle), (41, 2, exit_value)):
        price = clock(x, value, phase, height)
        require(value >= 2**71 and 0 < price < 12 < B_STAR, "local floor/clock")
        require(factor(phase, height) > 1, "local factor")
        local.append({"phase": phase, "height": height, "state": value,
                      "clock": fraction(price)})
    require(clock(x, predecessor, 38, 3) == P + Fraction(35, 27) / A,
            "predecessor price formula")
    require(clock(x, target, 39, 2) == P + Fraction(169, 81) / A,
            "source price formula")
    require(256 * target - 81 * source == 169, "gap numerator identity")

    actual_gap = [source]
    actual_exponents = []
    for expected in (1, 1, 2):
        actual_exponents.append(valuation_two(3 * actual_gap[-1] + 1))
        actual_gap.append(exact_edge(actual_gap[-1], expected))
    require(actual_exponents == [1, 1, 2], "actual gap prefix")
    require(3 * actual_gap[2] + 1 != 16 * predecessor,
            "unexpected attachment to supplied incoming predecessor")
    require(35 + 3 + len(actual_exponents) <= 41, "per-root edge ceiling")
    summary = {
        "x": x, "unit_mod_3": x % 3 != 0, "first_support": 2,
        "head_phase": 24, "head_state": states[24],
        "first_packet_source": states[33], "X35": source,
        "J38": predecessor, "Y39": target, "V41": exit_value,
        "actual_gap_exponents": actual_exponents, "checked_edges": 41,
        "gap_attained": False, "conditioned_envelope_passes": True,
    }
    witness = {**summary, "prefix_trace": trace, "second_local_trace": local,
               "actual_gap_prefix_states": actual_gap}
    return summary, witness


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    output_paths = [args.out / name for name in
                    ("audit-events.jsonl", "root-audit.jsonl", "witness.json",
                     "audit-summary.json")]
    require(not any(path.exists() for path in output_paths),
            "preserve existing evidence; choose a fresh output directory")
    start = time.monotonic()
    with output_paths[0].open("x", encoding="utf-8") as events, \
         output_paths[1].open("x", encoding="utf-8") as roots:
        def emit(kind: str, **values: Any) -> None:
            event = {"event": kind, **values}
            events.write(json.dumps(event, sort_keys=True) + "\n")
            events.flush()
            print(json.dumps(event, sort_keys=True), flush=True)

        completed = 0
        unit_count = 0
        try:
            emit("started", python=platform.python_version(),
                 code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
            constants = row_constants()
            gaps = gap_panel()
            emit("fixed_panels_passed", gap_words=len(gaps),
                 arithmetic_pairs=constants["arithmetic_pairs_checked"])
            heights = [min(j * Z // U, 4) for j in range(36)]
            prefix_B = [mechanical(j) - heights[j] for j in range(36)]
            word = [prefix_B[j + 1] - prefix_B[j] for j in range(35)]
            total, constant = affine(word)
            require(total == 51, "head prefix total")
            require(next(j for j, value in enumerate(prefix_B) if value >= 34) == 24,
                    "head first crossing")
            require(next(j for j, value in enumerate(heights) if value > 0) == 2,
                    "first support")
            modulus = 2**64
            residue = ((3623 * 2**51 - constant) * pow(3**35, -1, modulus)) % modulus
            lower = 2**71 + 3
            first = lower + (residue - lower) % modulus
            root_values = range(first, 2**72, modulus)
            require(127 <= len(root_values) <= MAX_ROOTS, "root family count")
            chosen_witness = None
            for x in root_values:
                require(time.monotonic() - start < MAX_SECONDS, "time ceiling")
                summary, witness = check_root(x, heights, word)
                roots.write(json.dumps(summary, sort_keys=True) + "\n")
                roots.flush()
                completed += 1
                unit_count += summary["unit_mod_3"]
                if summary["unit_mod_3"] and chosen_witness is None:
                    chosen_witness = witness
                    output_paths[2].write_text(json.dumps(witness, indent=2) + "\n",
                                               encoding="utf-8")
                if completed % 16 == 0:
                    emit("root_checkpoint", completed=completed, unit_roots=unit_count)
            require(unit_count >= 84 and chosen_witness is not None, "unit root count")
            summary = {
                "status": "complete", "candidate": "A169/r1",
                "scope": "one numerical root progression; no ARR membership or cycle",
                "roots_checked": completed, "unit_roots": unit_count,
                "root_modulus": modulus, "root_residue": residue,
                "least_unit_root": chosen_witness["x"],
                "head_word": word, "head_total_exponent": total, "head_numerator": constant,
                "gap_words": gaps, "row_constants": constants,
                "artifacts": [path.name for path in output_paths],
            }
            output_paths[3].write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
            emit("completed", roots=completed, unit_roots=unit_count,
                 checked_edges=41 * completed, gap_words=len(gaps))
        except BaseException as exc:
            emit("failed", completed=completed, unit_roots=unit_count,
                 error_type=type(exc).__name__, error=str(exc))
            raise


if __name__ == "__main__":
    main()
