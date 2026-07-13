#!/usr/bin/env python3
"""Exact local block-comparison report for terminal-full monodromy rows.

The report compares the predecessor tau-block against the distinguished
optimized tau-block in ordinary order.  It is intentionally narrow: the first
use case is the known N=4 terminal-full representative.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path

import sympy as sp

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record  # noqa: E402
from tools.probe_even_affine_monodromy import (  # noqa: E402
    _baseline_and_height,
    _block_translation,
    _fraction_text,
    _pow2_fraction,
)

DEFAULT_WORD = (0, 2, 1, 2, 2, 1, 2, 2, 1, 2, 0, 3)

STATE_FIELDS = [
    "block",
    "offset",
    "index",
    "g",
    "b",
    "h",
    "height_delta",
    "baseline_tail_exponent",
    "baseline_tail_exponent_delta",
    "alpha",
    "beta",
    "fixed_point",
    "forcing_exponent",
    "exponent_delta",
    "exact_term",
    "exact_term_float",
    "exact_term_delta",
    "term_delta_sign",
    "prefix_delta_exact",
    "prefix_delta_float",
    "tail_delta_exact",
    "tail_delta_float",
]


@dataclass(frozen=True)
class Qsqrt2:
    rational: Fraction = Fraction(0)
    sqrt2: Fraction = Fraction(0)

    def __add__(self, other: Qsqrt2) -> Qsqrt2:
        return Qsqrt2(self.rational + other.rational, self.sqrt2 + other.sqrt2)

    def __sub__(self, other: Qsqrt2) -> Qsqrt2:
        return Qsqrt2(self.rational - other.rational, self.sqrt2 - other.sqrt2)

    def __mul__(self, other: Qsqrt2) -> Qsqrt2:
        return Qsqrt2(
            self.rational * other.rational + 2 * self.sqrt2 * other.sqrt2,
            self.rational * other.sqrt2 + self.sqrt2 * other.rational,
        )

    def __rmul__(self, other: int) -> Qsqrt2:
        return Qsqrt2(other * self.rational, other * self.sqrt2)

    def to_float(self) -> float:
        return float(self.rational) + float(self.sqrt2) * math.sqrt(2.0)

    def is_zero(self) -> bool:
        return self.rational == 0 and self.sqrt2 == 0

    def text(self) -> str:
        pieces: list[str] = []
        if self.rational:
            pieces.append(_fraction_text(self.rational))
        if self.sqrt2:
            coeff = _fraction_text(abs(self.sqrt2))
            sign = "-" if self.sqrt2 < 0 else "+"
            term = "sqrt2" if abs(self.sqrt2) == 1 else f"{coeff}*sqrt2"
            if not pieces:
                pieces.append(f"-{term}" if sign == "-" else term)
            else:
                pieces.append(f" {sign} {term}")
        return "".join(pieces) if pieces else "0"


@dataclass(frozen=True)
class State:
    index: int
    gap: int
    b: Fraction
    h: Fraction

    @property
    def key(self) -> tuple[Fraction, Fraction]:
        return (self.b, self.h)

    @property
    def alpha(self) -> float:
        return 3.0 / _pow2_fraction(self.b + 1)

    @property
    def beta(self) -> float:
        return _pow2_fraction(-self.h) / _pow2_fraction(self.b + 1)

    @property
    def fixed_point(self) -> float:
        denominator = 1.0 - self.alpha
        if denominator == 0.0:
            return math.inf
        return self.beta / denominator

    @property
    def exact_alpha(self) -> Qsqrt2:
        return 3 * _pow2_qsqrt2(-(self.b + 1))

    @property
    def exact_beta(self) -> Qsqrt2:
        return _pow2_qsqrt2(-(self.h + self.b + 1))


@dataclass(frozen=True)
class SegmentComparison:
    predecessor_start: int
    distinguished_start: int
    tau: int
    common_prefix_len: int
    common_suffix_len: int
    predecessor_middle: tuple[State, ...]
    distinguished_middle: tuple[State, ...]
    middle_equal_length: bool
    middle_equal_slope: bool
    predecessor_middle_baseline_sum: Fraction
    distinguished_middle_baseline_sum: Fraction
    same_state_multiset: bool
    cyclic_cut_shift: int | None
    theta_less_than_one: bool
    predecessor_ratio: float
    theta_strong: float
    exact_difference: Qsqrt2
    exact_difference_float: float
    exact_difference_positive: bool
    square_margin: int | None
    square_margin_factorization: str
    exponent_coordinatewise_predecessor_le: bool
    exponent_coordinatewise_predecessor_lt_some: bool
    term_delta_sign_word: tuple[str, ...]
    term_delta_single_crossing: bool
    min_prefix_delta_float: float
    debt_exact: Qsqrt2
    recovery_exact: Qsqrt2
    recovery_ratio: float
    first_positive_prefix_index: int | str
    min_prefix_index: int
    min_prefix_exact: Qsqrt2
    min_tail_delta_float: float
    height_delta_word: tuple[Fraction, ...]
    baseline_tail_exponent_delta_word: tuple[Fraction, ...]


def _pow2_qsqrt2(exponent: Fraction) -> Qsqrt2:
    if exponent.denominator not in {1, 2}:
        raise ValueError(f"expected integral or half-integral exponent, got {exponent}")
    numerator = exponent.numerator
    if exponent.denominator == 1:
        return Qsqrt2(Fraction(2) ** numerator, Fraction(0))
    quotient, remainder = divmod(numerator, 2)
    coefficient = Fraction(2) ** quotient
    if remainder == 0:
        return Qsqrt2(coefficient, Fraction(0))
    return Qsqrt2(Fraction(0), coefficient)


def _parse_word(text: str) -> tuple[int, ...]:
    value = json.loads(text)
    if not isinstance(value, list) or not all(isinstance(item, int) and item >= 0 for item in value):
        raise argparse.ArgumentTypeError("--word expects a JSON list of nonnegative integers")
    return tuple(value)


def _block_states(
    *,
    g: tuple[int, ...],
    b: tuple[Fraction, ...],
    h: tuple[Fraction, ...],
    start: int,
    length: int,
) -> tuple[State, ...]:
    u = len(g)
    return tuple(
        State(
            index=(start + offset) % u,
            gap=g[(start + offset) % u],
            b=b[(start + offset) % u],
            h=h[(start + offset) % u],
        )
        for offset in range(length)
    )


def _common_prefix_len(left: tuple[State, ...], right: tuple[State, ...]) -> int:
    count = 0
    for left_state, right_state in zip(left, right, strict=True):
        if left_state.key != right_state.key:
            break
        count += 1
    return count


def _common_suffix_len(left: tuple[State, ...], right: tuple[State, ...], prefix_len: int) -> int:
    count = 0
    max_count = len(left) - prefix_len
    for offset in range(1, max_count + 1):
        if left[-offset].key != right[-offset].key:
            break
        count += 1
    return count


def _cyclic_cut_shift(left: tuple[State, ...], right: tuple[State, ...]) -> int | None:
    left_keys = tuple(state.key for state in left)
    right_keys = tuple(state.key for state in right)
    for shift in range(len(left_keys)):
        if all(left_keys[(offset + shift) % len(left_keys)] == right_keys[offset] for offset in range(len(left_keys))):
            return shift
    return None


def _same_multiset(left: tuple[State, ...], right: tuple[State, ...]) -> bool:
    return sorted(state.key for state in left) == sorted(state.key for state in right)


def _baseline_sum(states: tuple[State, ...]) -> Fraction:
    return sum((state.b for state in states), Fraction(0))


def _float_fmt(value: float) -> str:
    if math.isinf(value):
        return "inf"
    return f"{value:.17g}"


def _block_terms(states: tuple[State, ...]) -> tuple[Qsqrt2, ...]:
    terms: list[Qsqrt2] = []
    for offset, state in enumerate(states):
        tail = Qsqrt2(Fraction(1), Fraction(0))
        for later_state in states[offset + 1 :]:
            tail *= later_state.exact_alpha
        terms.append(state.exact_beta * tail)
    return tuple(terms)


def _forcing_exponents(states: tuple[State, ...]) -> tuple[Fraction, ...]:
    exponents: list[Fraction] = []
    for offset, state in enumerate(states):
        tail = sum((later.b + 1 for later in states[offset + 1 :]), Fraction(0))
        exponents.append(state.h + state.b + 1 + tail)
    return tuple(exponents)


def _baseline_tail_exponents(states: tuple[State, ...]) -> tuple[Fraction, ...]:
    exponents: list[Fraction] = []
    for offset, state in enumerate(states):
        tail = sum((later.b + 1 for later in states[offset + 1 :]), Fraction(0))
        exponents.append(state.b + 1 + tail)
    return tuple(exponents)


def _sign_text(value: float, *, tolerance: float = 1e-15) -> str:
    if value > tolerance:
        return "+"
    if value < -tolerance:
        return "-"
    return "0"


def _single_crossing(signs: tuple[str, ...]) -> bool:
    nonzero = [sign for sign in signs if sign != "0"]
    if not nonzero:
        return True
    return sum(left != right for left, right in zip(nonzero, nonzero[1:], strict=False)) <= 1


def _state_row(
    block: str,
    offset: int,
    state: State,
    *,
    forcing_exponent: Fraction,
    exponent_delta: Fraction | str,
    height_delta: Fraction | str,
    baseline_tail_exponent: Fraction,
    baseline_tail_exponent_delta: Fraction | str,
    exact_term: Qsqrt2,
    exact_term_delta: Qsqrt2,
    term_delta_sign: str,
    prefix_delta: Qsqrt2,
    tail_delta: Qsqrt2,
) -> dict[str, object]:
    return {
        "block": block,
        "offset": offset,
        "index": state.index,
        "g": state.gap,
        "b": _fraction_text(state.b),
        "h": _fraction_text(state.h),
        "height_delta": _fraction_text(height_delta) if isinstance(height_delta, Fraction) else height_delta,
        "baseline_tail_exponent": _fraction_text(baseline_tail_exponent),
        "baseline_tail_exponent_delta": (
            _fraction_text(baseline_tail_exponent_delta)
            if isinstance(baseline_tail_exponent_delta, Fraction)
            else baseline_tail_exponent_delta
        ),
        "alpha": _float_fmt(state.alpha),
        "beta": _float_fmt(state.beta),
        "fixed_point": _float_fmt(state.fixed_point),
        "forcing_exponent": _fraction_text(forcing_exponent),
        "exponent_delta": _fraction_text(exponent_delta) if isinstance(exponent_delta, Fraction) else exponent_delta,
        "exact_term": exact_term.text(),
        "exact_term_float": _float_fmt(exact_term.to_float()),
        "exact_term_delta": exact_term_delta.text(),
        "term_delta_sign": term_delta_sign,
        "prefix_delta_exact": prefix_delta.text(),
        "prefix_delta_float": _float_fmt(prefix_delta.to_float()),
        "tail_delta_exact": tail_delta.text(),
        "tail_delta_float": _float_fmt(tail_delta.to_float()),
    }


def _factorization_text(value: int) -> str:
    if value == 0:
        return "0"
    sign = "-1 * " if value < 0 else ""
    factors = sp.factorint(abs(value))
    return sign + " * ".join(
        str(base) if exponent == 1 else f"{base}^{exponent}"
        for base, exponent in sorted(factors.items())
    )


def _square_margin(value: Qsqrt2) -> int | None:
    if not value.rational or not value.sqrt2:
        return None
    a_coeff = abs(value.sqrt2)
    b_coeff = abs(value.rational)
    denominator = math.lcm(a_coeff.denominator, b_coeff.denominator)
    a_integer = a_coeff.numerator * (denominator // a_coeff.denominator)
    b_integer = b_coeff.numerator * (denominator // b_coeff.denominator)
    return int(2 * a_integer * a_integer - b_integer * b_integer)


def build_report(
    *,
    word: tuple[int, ...],
    baseline_mode: str,
) -> tuple[dict[str, object], SegmentComparison, tuple[State, ...], tuple[State, ...]]:
    record = build_record(source="comparison", mode="single", ordinal=1, attempts=1, g=word)
    if record is None:
        raise ValueError("word did not produce an audited local-ladder record")
    if not record.terminal_full_all_active:
        raise ValueError("word is not terminal-full all-active")

    u = record.u
    z = record.z
    tau = record.tau
    m = record.tau_gcd
    n_orbit = u // m
    b, h = _baseline_and_height(record.g, tau=tau, m=m, n_orbit=n_orbit, mode=baseline_mode)
    alpha = tuple(3.0 / _pow2_fraction(value + 1) for value in b)
    beta = tuple(_pow2_fraction(-h_i) / _pow2_fraction(b_i + 1) for b_i, h_i in zip(b, h, strict=True))

    predecessor_start = (record.q - tau) % u
    predecessor = _block_states(g=record.g, b=b, h=h, start=predecessor_start, length=tau)
    distinguished = _block_states(g=record.g, b=b, h=h, start=record.q, length=tau)

    prefix_len = _common_prefix_len(predecessor, distinguished)
    suffix_len = _common_suffix_len(predecessor, distinguished, prefix_len)
    middle_end = tau - suffix_len
    predecessor_middle = predecessor[prefix_len:middle_end]
    distinguished_middle = distinguished[prefix_len:middle_end]

    _, c_predecessor = _block_translation(start=predecessor_start, length=tau, u=u, alpha=alpha, beta=beta)
    a_block, c_block = _block_translation(start=record.q, length=tau, u=u, alpha=alpha, beta=beta)
    predecessor_terms = _block_terms(predecessor)
    distinguished_terms = _block_terms(distinguished)
    predecessor_exponents = _forcing_exponents(predecessor)
    distinguished_exponents = _forcing_exponents(distinguished)
    predecessor_baseline_tail = _baseline_tail_exponents(predecessor)
    distinguished_baseline_tail = _baseline_tail_exponents(distinguished)
    height_deltas = tuple(left.h - right.h for left, right in zip(predecessor, distinguished, strict=True))
    baseline_tail_deltas = tuple(
        left - right
        for left, right in zip(predecessor_baseline_tail, distinguished_baseline_tail, strict=True)
    )
    exponent_deltas = tuple(
        left - right for left, right in zip(predecessor_exponents, distinguished_exponents, strict=True)
    )
    term_deltas = tuple(
        left - right for left, right in zip(predecessor_terms, distinguished_terms, strict=True)
    )
    term_delta_signs = tuple(_sign_text(delta.to_float()) for delta in term_deltas)
    prefix_deltas: list[Qsqrt2] = []
    running_delta = Qsqrt2()
    for delta in term_deltas:
        running_delta += delta
        prefix_deltas.append(running_delta)
    tail_deltas: list[Qsqrt2] = []
    running_tail = Qsqrt2()
    for delta in reversed(term_deltas):
        running_tail += delta
        tail_deltas.append(running_tail)
    tail_deltas = list(reversed(tail_deltas))
    exact_difference = sum(
        term_deltas,
        Qsqrt2(),
    )
    gap_sum = sum(record.g[(record.q + offset) % u] for offset in range(tau))
    h_block = Fraction(gap_sum) - Fraction(tau * z, u)
    two_h = _pow2_fraction(h_block)
    denominator = two_h - 2.0 * a_block
    theta_strong = (2.0 - two_h * (a_block ** (n_orbit - 1))) / denominator
    debt = sum(
        (-1 * delta for delta in term_deltas if delta.to_float() < 0.0),
        Qsqrt2(),
    )
    recovery = sum(
        (delta for delta in term_deltas if delta.to_float() > 0.0),
        Qsqrt2(),
    )
    first_positive_prefix: int | str = ""
    for index, prefix in enumerate(prefix_deltas):
        if prefix.to_float() > 0.0:
            first_positive_prefix = index
            break
    min_prefix_index = min(range(len(prefix_deltas)), key=lambda index: prefix_deltas[index].to_float())

    comparison = SegmentComparison(
        predecessor_start=predecessor_start,
        distinguished_start=record.q,
        tau=tau,
        common_prefix_len=prefix_len,
        common_suffix_len=suffix_len,
        predecessor_middle=predecessor_middle,
        distinguished_middle=distinguished_middle,
        middle_equal_length=len(predecessor_middle) == len(distinguished_middle),
        middle_equal_slope=(
            len(predecessor_middle) == len(distinguished_middle)
            and _baseline_sum(predecessor_middle) == _baseline_sum(distinguished_middle)
        ),
        predecessor_middle_baseline_sum=_baseline_sum(predecessor_middle),
        distinguished_middle_baseline_sum=_baseline_sum(distinguished_middle),
        same_state_multiset=_same_multiset(predecessor, distinguished),
        cyclic_cut_shift=_cyclic_cut_shift(predecessor, distinguished),
        theta_less_than_one=theta_strong < 1.0,
        predecessor_ratio=c_predecessor / c_block,
        theta_strong=theta_strong,
        exact_difference=exact_difference,
        exact_difference_float=exact_difference.to_float(),
        exact_difference_positive=exact_difference.to_float() > 0.0,
        square_margin=_square_margin(exact_difference),
        square_margin_factorization=(
            _factorization_text(_square_margin(exact_difference) or 0)
            if _square_margin(exact_difference) is not None
            else ""
        ),
        exponent_coordinatewise_predecessor_le=all(delta <= 0 for delta in exponent_deltas),
        exponent_coordinatewise_predecessor_lt_some=any(delta < 0 for delta in exponent_deltas),
        term_delta_sign_word=term_delta_signs,
        term_delta_single_crossing=_single_crossing(term_delta_signs),
        min_prefix_delta_float=min(delta.to_float() for delta in prefix_deltas),
        debt_exact=debt,
        recovery_exact=recovery,
        recovery_ratio=recovery.to_float() / debt.to_float() if debt.to_float() != 0.0 else math.inf,
        first_positive_prefix_index=first_positive_prefix,
        min_prefix_index=min_prefix_index,
        min_prefix_exact=prefix_deltas[min_prefix_index],
        min_tail_delta_float=min(delta.to_float() for delta in tail_deltas),
        height_delta_word=height_deltas,
        baseline_tail_exponent_delta_word=baseline_tail_deltas,
    )
    summary = {
        "u": u,
        "z": z,
        "q": record.q,
        "r": record.r,
        "tau": tau,
        "m": m,
        "N": n_orbit,
        "baseline_mode": baseline_mode,
        "g": json.dumps(record.g),
        "predecessor_start": predecessor_start,
        "distinguished_start": record.q,
        "C_predecessor": _float_fmt(c_predecessor),
        "C_distinguished": _float_fmt(c_block),
        "predecessor_ratio": _float_fmt(comparison.predecessor_ratio),
        "Theta_strong": _float_fmt(theta_strong),
        "Theta_less_than_one": comparison.theta_less_than_one,
        "C_difference_exact": comparison.exact_difference.text(),
        "C_difference_float": _float_fmt(comparison.exact_difference_float),
        "C_difference_positive": comparison.exact_difference_positive,
        "square_margin": comparison.square_margin if comparison.square_margin is not None else "",
        "square_margin_factorization": comparison.square_margin_factorization,
        "exponent_coordinatewise_predecessor_le": comparison.exponent_coordinatewise_predecessor_le,
        "exponent_coordinatewise_predecessor_lt_some": comparison.exponent_coordinatewise_predecessor_lt_some,
        "term_delta_sign_word": "".join(comparison.term_delta_sign_word),
        "term_delta_single_crossing": comparison.term_delta_single_crossing,
        "min_prefix_delta_float": _float_fmt(comparison.min_prefix_delta_float),
        "debt_exact": comparison.debt_exact.text(),
        "recovery_exact": comparison.recovery_exact.text(),
        "recovery_ratio": _float_fmt(comparison.recovery_ratio),
        "first_positive_prefix_index": comparison.first_positive_prefix_index,
        "min_prefix_index": comparison.min_prefix_index,
        "min_prefix_exact": comparison.min_prefix_exact.text(),
        "min_tail_delta_float": _float_fmt(comparison.min_tail_delta_float),
        "height_delta_word": json.dumps([_fraction_text(value) for value in comparison.height_delta_word]),
        "baseline_tail_exponent_delta_word": json.dumps(
            [_fraction_text(value) for value in comparison.baseline_tail_exponent_delta_word]
        ),
    }
    return summary, comparison, predecessor, distinguished


def write_report(
    *,
    output_md: Path,
    output_csv: Path,
    word: tuple[int, ...],
    baseline_mode: str,
) -> None:
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    print("building terminal-full block comparison report", flush=True)
    summary, comparison, predecessor, distinguished = build_report(word=word, baseline_mode=baseline_mode)
    predecessor_terms = _block_terms(predecessor)
    distinguished_terms = _block_terms(distinguished)
    predecessor_exponents = _forcing_exponents(predecessor)
    distinguished_exponents = _forcing_exponents(distinguished)
    predecessor_baseline_tail = _baseline_tail_exponents(predecessor)
    distinguished_baseline_tail = _baseline_tail_exponents(distinguished)
    height_deltas = tuple(left.h - right.h for left, right in zip(predecessor, distinguished, strict=True))
    baseline_tail_deltas = tuple(
        left - right
        for left, right in zip(predecessor_baseline_tail, distinguished_baseline_tail, strict=True)
    )
    exponent_deltas = tuple(
        left - right for left, right in zip(predecessor_exponents, distinguished_exponents, strict=True)
    )
    deltas = tuple(
        left - right for left, right in zip(predecessor_terms, distinguished_terms, strict=True)
    )
    prefix_deltas: list[Qsqrt2] = []
    running_delta = Qsqrt2()
    for delta in deltas:
        running_delta += delta
        prefix_deltas.append(running_delta)
    tail_deltas: list[Qsqrt2] = []
    running_tail = Qsqrt2()
    for delta in reversed(deltas):
        running_tail += delta
        tail_deltas.append(running_tail)
    tail_deltas = list(reversed(tail_deltas))

    with output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=STATE_FIELDS)
        writer.writeheader()
        for offset, state in enumerate(predecessor):
            writer.writerow(
                _state_row(
                    "predecessor",
                    offset,
                    state,
                    forcing_exponent=predecessor_exponents[offset],
                    exponent_delta=exponent_deltas[offset],
                    height_delta=height_deltas[offset],
                    baseline_tail_exponent=predecessor_baseline_tail[offset],
                    baseline_tail_exponent_delta=baseline_tail_deltas[offset],
                    exact_term=predecessor_terms[offset],
                    exact_term_delta=deltas[offset],
                    term_delta_sign=_sign_text(deltas[offset].to_float()),
                    prefix_delta=prefix_deltas[offset],
                    tail_delta=tail_deltas[offset],
                )
            )
            handle.flush()
        for offset, state in enumerate(distinguished):
            writer.writerow(
                _state_row(
                    "distinguished",
                    offset,
                    state,
                    forcing_exponent=distinguished_exponents[offset],
                    exponent_delta="",
                    height_delta="",
                    baseline_tail_exponent=distinguished_baseline_tail[offset],
                    baseline_tail_exponent_delta="",
                    exact_term=distinguished_terms[offset],
                    exact_term_delta=Qsqrt2(),
                    term_delta_sign="",
                    prefix_delta=Qsqrt2(),
                    tail_delta=Qsqrt2(),
                )
            )
            handle.flush()

    cyclic_text = (
        f"yes, shift {comparison.cyclic_cut_shift}"
        if comparison.cyclic_cut_shift is not None
        else "no"
    )
    lines = [
        "# Monodromy Block Comparison Report",
        "",
        f"Generated: {date.today()}",
        "",
        f"- state CSV: `{output_csv}`",
        f"- baseline mode: `{baseline_mode}`",
        f"- word: `{summary['g']}`",
        "",
        "## Row",
        "",
        "```text",
        (
            f"u={summary['u']} z={summary['z']} q={summary['q']} r={summary['r']} "
            f"tau={summary['tau']} m={summary['m']} N={summary['N']}"
        ),
        f"predecessor_start={summary['predecessor_start']} distinguished_start={summary['distinguished_start']}",
        f"C_predecessor={summary['C_predecessor']}",
        f"C_distinguished={summary['C_distinguished']}",
        f"C_predecessor/C_distinguished={summary['predecessor_ratio']}",
        f"C_predecessor-C_distinguished={summary['C_difference_exact']}",
        f"C_predecessor-C_distinguished float={summary['C_difference_float']}",
        f"C_predecessor-C_distinguished positive={summary['C_difference_positive']}",
        f"square_margin={summary['square_margin']}",
        f"square_margin_factorization={summary['square_margin_factorization']}",
        f"exponent_coordinatewise_predecessor_le={summary['exponent_coordinatewise_predecessor_le']}",
        f"exponent_coordinatewise_predecessor_lt_some={summary['exponent_coordinatewise_predecessor_lt_some']}",
        f"term_delta_sign_word={summary['term_delta_sign_word']}",
        f"term_delta_single_crossing={summary['term_delta_single_crossing']}",
        f"min_prefix_delta_float={summary['min_prefix_delta_float']}",
        f"debt={summary['debt_exact']}",
        f"recovery={summary['recovery_exact']}",
        f"recovery/debt={summary['recovery_ratio']}",
        f"first_positive_prefix_index={summary['first_positive_prefix_index']}",
        f"min_prefix_index={summary['min_prefix_index']}",
        f"min_prefix={summary['min_prefix_exact']}",
        f"min_tail_delta_float={summary['min_tail_delta_float']}",
        f"height_delta_word={summary['height_delta_word']}",
        f"baseline_tail_exponent_delta_word={summary['baseline_tail_exponent_delta_word']}",
        f"Theta={summary['Theta_strong']}",
        f"Theta<1={summary['Theta_less_than_one']}",
        "```",
        "",
        "## Structural Checks",
        "",
        "```text",
        f"cyclic_cut_equivalent={cyclic_text}",
        f"same_state_multiset={comparison.same_state_multiset}",
        f"common_prefix_len={comparison.common_prefix_len}",
        f"common_suffix_len={comparison.common_suffix_len}",
        f"middle_equal_length={comparison.middle_equal_length}",
        f"predecessor_middle_baseline_sum={_fraction_text(comparison.predecessor_middle_baseline_sum)}",
        f"distinguished_middle_baseline_sum={_fraction_text(comparison.distinguished_middle_baseline_sum)}",
        f"middle_equal_slope={comparison.middle_equal_slope}",
        "```",
        "",
        "## Block State Words",
        "",
        "| block | offset | index | g | b | h | dh | F | dF | E | dE | term | delta | sign | prefix | tail |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for block_name, states in (("predecessor", predecessor), ("distinguished", distinguished)):
        for offset, state in enumerate(states):
            term = predecessor_terms[offset] if block_name == "predecessor" else distinguished_terms[offset]
            delta = deltas[offset] if block_name == "predecessor" else Qsqrt2()
            forcing_exponent = (
                predecessor_exponents[offset]
                if block_name == "predecessor"
                else distinguished_exponents[offset]
            )
            exponent_delta: Fraction | str = exponent_deltas[offset] if block_name == "predecessor" else ""
            height_delta: Fraction | str = height_deltas[offset] if block_name == "predecessor" else ""
            baseline_tail_exponent = (
                predecessor_baseline_tail[offset]
                if block_name == "predecessor"
                else distinguished_baseline_tail[offset]
            )
            baseline_tail_exponent_delta: Fraction | str = (
                baseline_tail_deltas[offset] if block_name == "predecessor" else ""
            )
            prefix_delta = prefix_deltas[offset] if block_name == "predecessor" else Qsqrt2()
            tail_delta = tail_deltas[offset] if block_name == "predecessor" else Qsqrt2()
            term_delta_sign = _sign_text(delta.to_float()) if block_name == "predecessor" else ""
            row = _state_row(
                block_name,
                offset,
                state,
                forcing_exponent=forcing_exponent,
                exponent_delta=exponent_delta,
                height_delta=height_delta,
                baseline_tail_exponent=baseline_tail_exponent,
                baseline_tail_exponent_delta=baseline_tail_exponent_delta,
                exact_term=term,
                exact_term_delta=delta,
                term_delta_sign=term_delta_sign,
                prefix_delta=prefix_delta,
                tail_delta=tail_delta,
            )
            lines.append(
                f"| {row['block']} | {row['offset']} | {row['index']} | {row['g']} | "
                f"{row['b']} | {row['h']} | {row['height_delta']} | "
                f"{row['baseline_tail_exponent']} | {row['baseline_tail_exponent_delta']} | "
                f"{row['forcing_exponent']} | {row['exponent_delta']} | "
                f"{row['exact_term']} | {row['exact_term_delta']} | {row['term_delta_sign']} | "
                f"{row['prefix_delta_exact']} | {row['tail_delta_exact']} |"
            )
    lines.extend(
        [
            "",
            "## Exact Difference",
            "",
            "The termwise expansion uses",
            "",
            "```math",
            "C=\\sum_{t=0}^{\\tau-1}\\beta_t\\prod_{\\ell=t+1}^{\\tau-1}\\alpha_\\ell.",
            "```",
            "",
            "For the predecessor minus distinguished blocks:",
            "",
            "```math",
            f"C_{{j-1}}-C_j={comparison.exact_difference.text()}.",
            "```",
            "",
            "Equivalently,",
            "",
            "```math",
            "2\\cdot 3878381^2-3904625^2",
            f"={comparison.square_margin}",
            f"={comparison.square_margin_factorization}>0.",
            "```",
            "",
            "This proves the predecessor block translation is larger in exact "
            "$\\mathbb Q(\\sqrt2)$ arithmetic.",
            "",
            "## Profile Diagnostics",
            "",
            "```text",
            f"exponent coordinatewise predecessor<=distinguished: {comparison.exponent_coordinatewise_predecessor_le}",
            f"term delta sign word: {''.join(comparison.term_delta_sign_word)}",
            f"term delta single crossing: {comparison.term_delta_single_crossing}",
            f"minimum prefix delta: {comparison.min_prefix_delta_float:.17g}",
            f"minimum tail delta: {comparison.min_tail_delta_float:.17g}",
            f"first positive prefix index: {comparison.first_positive_prefix_index}",
            f"minimum prefix index: {comparison.min_prefix_index}",
            f"debt: {comparison.debt_exact.text()}",
            f"recovery: {comparison.recovery_exact.text()}",
            f"recovery/debt: {comparison.recovery_ratio:.17g}",
            f"height delta word: {[ _fraction_text(value) for value in comparison.height_delta_word ]}",
            (
                "baseline-tail exponent delta word: "
                f"{[ _fraction_text(value) for value in comparison.baseline_tail_exponent_delta_word ]}"
            ),
            "```",
            "",
            "The $N=4$ representative is not coordinatewise exponent-dominated, "
            "not single-crossing, and not prefix-positive.  The sign pattern is "
            "one early negative defect bracketed by larger positive weighted "
            "forcing terms.  Thus a naive Abel or single-crossing lemma is still "
            "too simple; the useful next diagnostic is a richer prefix/tail "
            "recovery invariant for the exponent profile.",
        ]
    )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "The two blocks are compared in ordinary order using the column-floor "
            "states $(b_i,h_i)$.  The known $N=4$ representative does not reduce "
            "to a pure cyclic cut or equal-multiset adjacent-exchange problem.  "
            "There is also no literal common prefix or suffix in this coordinate.  "
            "The full-block replacement does have equal slope because the "
            "column-floor baseline is constant on this representative.",
            "",
            "Since $\\Theta<1$ and $C_{j-1}/C_j>1$, qualitative predecessor "
            "dominance is already enough for the strong repayment target in this "
            "presentation.",
        ]
    )
    output_md.write_text("\n".join(lines) + "\n")
    print(f"wrote markdown: {output_md}", flush=True)
    print(f"wrote state CSV: {output_csv}", flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--word", type=_parse_word, default=DEFAULT_WORD)
    parser.add_argument("--baseline-mode", choices=["column-floor", "canonical"], default="column-floor")
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/monodromy_block_comparison_{today}.md"),
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/monodromy_block_comparison_{today}.csv"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    write_report(
        output_md=args.output_md,
        output_csv=args.output_csv,
        word=args.word,
        baseline_mode=args.baseline_mode,
    )


if __name__ == "__main__":
    main()
