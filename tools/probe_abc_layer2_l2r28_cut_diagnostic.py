"""L2-R28 reflected-root global-minimum cut diagnostic."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import deque
from fractions import Fraction
from pathlib import Path
from typing import Any

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_christoffel_run_extremal_search import RHO_STAR
from tools.probe_abc_layer2_forward_interval_gap import choose_common_chi
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_CASES = (
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53,"
    "14177:8943:1054:665,"
    "22619:14270:1054:665,"
    "28373:17898:1054:665,"
    "45807:28899:1054:665"
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_cut_diagnostic_20260705")
LAMBDA_STAR = RHO_STAR - 2
TOL = 1e-12
WORD_PREVIEW = 64


class StreamingCsvWriter:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.handle: Any = None
        self.writer: csv.DictWriter[str] | None = None

    def __enter__(self) -> "StreamingCsvWriter":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("w", newline="")
        return self

    def write_row(self, row: dict[str, object]) -> None:
        if self.writer is None:
            self.writer = csv.DictWriter(self.handle, fieldnames=list(row))
            self.writer.writeheader()
        self.writer.writerow(row)
        self.handle.flush()

    def __exit__(self, *args: object) -> None:
        if self.handle is not None:
            self.handle.close()


def primitive_period(values: tuple[int, ...]) -> int:
    length = len(values)
    for period in range(1, length + 1):
        if length % period == 0 and all(values[index] == values[index % period] for index in range(length)):
            return period
    return length


def cyclic_distance(first: int, second: int, modulus: int) -> int:
    forward = (second - first) % modulus
    backward = (first - second) % modulus
    return min(forward, backward)


def binary_window(values: tuple[int, ...], center: int, *, radius: int) -> str:
    length = len(values)
    return "".join(str(values[(center + offset) % length]) for offset in range(-radius, radius + 1))


def suffix_word(values: tuple[int, ...], endpoint: int, suffix_length: int) -> str:
    length = len(values)
    word = "".join(str(values[(endpoint - suffix_length + offset) % length]) for offset in range(suffix_length))
    if len(word) <= WORD_PREVIEW:
        return word
    return f"{word[:32]}...{word[-32:]}:len{suffix_length}"


def lifted_centered_values(c_values: tuple[int, ...]) -> list[float]:
    values = [0.0]
    for index in range(2 * len(c_values)):
        values.append(values[-1] + c_values[index % len(c_values)] - LAMBDA_STAR)
    return values


def endpoint_condition(c_lift: list[float], root: int, period: int) -> bool:
    terminal = c_lift[root + period]
    return all(terminal < c_lift[root + offset] - TOL for offset in range(1, period))


def endpoint_margin(c_lift: list[float], root: int, period: int) -> tuple[float, int]:
    terminal = c_lift[root + period]
    margins = [(c_lift[root + offset] - terminal, offset) for offset in range(1, period)]
    return min(margins)


def margin_text(value: float) -> str:
    if value == math.inf:
        return "inf"
    return f"{value:.12g}"


def ladder_margins(c_lift: list[float], root: int, period: int, drift: float) -> tuple[float, float]:
    past = min((c_lift[index] - c_lift[root] for index in range(root)), default=math.inf)
    future = min(
        (c_lift[index] - c_lift[root] - drift for index in range(root + 1, period)),
        default=math.inf,
    )
    return past, future


def descending_ladder_epochs(c_lift: list[float], period: int) -> list[int]:
    epochs: list[int] = []
    running_min = math.inf
    for index in range(period):
        if c_lift[index] < running_min - TOL:
            epochs.append(index)
            running_min = c_lift[index]
    return epochs


def compact_ints(values: list[int], *, limit: int = 12) -> str:
    if len(values) <= limit:
        return ",".join(str(value) for value in values)
    return ",".join(str(value) for value in values[:limit]) + f",...;count={len(values)}"


def continued_fraction(value: Fraction) -> list[int]:
    terms: list[int] = []
    current = value
    while current.denominator != 1:
        quotient = current.numerator // current.denominator
        terms.append(quotient)
        current = Fraction(current.denominator, current.numerator - quotient * current.denominator)
    terms.append(current.numerator)
    return terms


def convergent_denominators(terms: list[int]) -> list[int]:
    prev_prev = 0
    prev = 1
    denominators: list[int] = []
    for term in terms:
        denom = term * prev + prev_prev
        denominators.append(denom)
        prev_prev, prev = prev, denom
    return denominators


def nearest_denominator(length: int, denominators: list[int]) -> tuple[int, int]:
    if not denominators:
        return 0, length
    nearest = min(denominators, key=lambda denom: (abs(length - denom), denom))
    return nearest, abs(length - nearest)


def continued_fraction_float(value: float, *, max_terms: int = 24) -> list[int]:
    terms: list[int] = []
    current = value
    for _ in range(max_terms):
        term = math.floor(current)
        terms.append(term)
        remainder = current - term
        if abs(remainder) <= 1e-15:
            break
        current = 1 / remainder
    return terms


def semiconvergent_denominators(terms: list[int]) -> list[int]:
    prev_prev = 0
    prev = 1
    semis: set[int] = set()
    for term in terms:
        for coefficient in range(1, term + 1):
            semis.add(coefficient * prev + prev_prev)
        denom = term * prev + prev_prev
        prev_prev, prev = prev, denom
    return sorted(semis)


def length_classification(lengths: list[int], denominators: list[int], semis: list[int]) -> str:
    classes = []
    denom_set = set(denominators)
    semi_set = set(semis)
    for length in lengths:
        if length in denom_set:
            label = "denominator"
        elif length in semi_set:
            label = "semiconvergent"
        elif any(length == left + right for left in denominators for right in denominators):
            label = "denominator_sum"
        else:
            label = "other"
        classes.append(f"{length}:{label}")
    return ";".join(classes)


def suffix_ones(c_values: tuple[int, ...], endpoint: int, suffix_length: int) -> int:
    return sum(c_values[(endpoint - suffix_length + offset) % len(c_values)] for offset in range(suffix_length))


def endpoint_suffix_min_lengths(c_values: tuple[int, ...], endpoint: int) -> tuple[float, list[int]]:
    best = math.inf
    lengths: list[int] = []
    ones = 0
    for suffix_length in range(1, len(c_values)):
        ones += c_values[(endpoint - suffix_length) % len(c_values)]
        deficit = LAMBDA_STAR * suffix_length - ones
        if deficit < best - TOL:
            best = deficit
            lengths = [suffix_length]
        elif abs(deficit - best) <= TOL:
            lengths.append(suffix_length)
    return best, lengths


def suffix_pairs_text(c_values: tuple[int, ...], endpoint: int, lengths: list[int]) -> str:
    return ";".join(f"{length}:{suffix_ones(c_values, endpoint, length)}" for length in lengths)


def suffix_words_text(c_values: tuple[int, ...], endpoint: int, lengths: list[int], *, limit: int = 4) -> str:
    shown = lengths[:limit]
    text = ";".join(f"{length}:{suffix_word(c_values, endpoint, length)}" for length in shown)
    if len(lengths) > limit:
        text += f";...;count={len(lengths)}"
    return text


def range_suffix_min(
    c_values: tuple[int, ...],
    endpoint: int,
    *,
    min_length: int,
    max_length: int,
) -> tuple[float, list[int], str]:
    if min_length > max_length:
        return math.inf, [], ""
    running_ones = 0
    best = math.inf
    lengths: list[int] = []
    for suffix_length in range(1, max_length + 1):
        running_ones += c_values[(endpoint - suffix_length) % len(c_values)]
        if suffix_length < min_length:
            continue
        deficit = LAMBDA_STAR * suffix_length - running_ones
        if deficit < best - TOL:
            best = deficit
            lengths = [suffix_length]
        elif abs(deficit - best) <= TOL:
            lengths.append(suffix_length)
    preview = suffix_word(c_values, endpoint, lengths[0]) if lengths else ""
    return best, lengths, preview


def all_cut_suffix_minima(c_lift: list[float], period: int) -> list[tuple[float, int]]:
    minima: list[tuple[float, int]] = []
    candidates: deque[int] = deque()
    right = 0
    for endpoint in range(period):
        left = endpoint + 1
        new_right = endpoint + period - 1
        while right < new_right:
            right += 1
            while candidates and c_lift[candidates[-1]] >= c_lift[right] - TOL:
                candidates.pop()
            candidates.append(right)
        while candidates and candidates[0] < left:
            candidates.popleft()
        start = candidates[0]
        minima.append((c_lift[start] - c_lift[endpoint + period], endpoint + period - start))
    return minima


def suffix_density_fields(c_values: tuple[int, ...], c_lift: list[float], endpoint: int) -> dict[str, object]:
    period = len(c_values)
    all_minima = all_cut_suffix_minima(c_lift, period)
    min_deficit, min_lengths = endpoint_suffix_min_lengths(c_values, endpoint)
    min_length = min_lengths[0]
    ordered = sorted(enumerate(all_minima), key=lambda item: (-item[1][0], item[0]))
    dense_rank = 1 + sum(1 for value, _ in all_minima if value > min_deficit + TOL)
    ordinal_rank = next(rank for rank, (index, _) in enumerate(ordered, start=1) if index == endpoint)
    tie_count = sum(1 for value, _ in all_minima if abs(value - min_deficit) <= TOL)
    max_deficit = ordered[0][1][0]
    gap_to_max = max_deficit - min_deficit
    near_tolerance = max(1e-9, 1e-9 * abs(max_deficit))
    if dense_rank == 1:
        category = "maximizer"
    elif gap_to_max <= near_tolerance:
        category = "near-maximizer"
    else:
        category = "positive" if min_deficit > TOL else "nonpositive"

    medium_limit = min(period - 1, max(16, int(4 * math.sqrt(period))))
    short_value, short_lengths, short_word = range_suffix_min(
        c_values, endpoint, min_length=1, max_length=min(16, period - 1)
    )
    medium_value, medium_lengths, medium_word = range_suffix_min(
        c_values, endpoint, min_length=17, max_length=medium_limit
    )
    long_value, long_lengths, long_word = range_suffix_min(
        c_values, endpoint, min_length=medium_limit + 1, max_length=period - 1
    )
    denominators = convergent_denominators(continued_fraction(Fraction(sum(c_values), period)))
    nearest_den, nearest_gap = nearest_denominator(min_length, denominators)
    slope_cf = continued_fraction(Fraction(sum(c_values), period))
    slope_semis = semiconvergent_denominators(slope_cf)
    lambda_cf = continued_fraction_float(LAMBDA_STAR)
    lambda_denominators = convergent_denominators(lambda_cf)
    lambda_semis = semiconvergent_denominators(lambda_cf)
    return {
        "suffix_min_deficit": f"{min_deficit:.17g}",
        "suffix_min_lengths": compact_ints(min_lengths),
        "suffix_min_pairs": suffix_pairs_text(c_values, endpoint, min_lengths),
        "suffix_min_words": suffix_words_text(c_values, endpoint, min_lengths),
        "suffix_min_word": suffix_word(c_values, endpoint, min_length),
        "suffix_density_endpoint_ok": int(min_deficit > TOL),
        "short_max_L": min(16, period - 1),
        "short_min_deficit": margin_text(short_value),
        "short_min_lengths": compact_ints(short_lengths),
        "short_min_word": short_word,
        "medium_max_L": medium_limit,
        "medium_min_deficit": margin_text(medium_value),
        "medium_min_lengths": compact_ints(medium_lengths),
        "medium_min_word": medium_word,
        "long_min_deficit": margin_text(long_value),
        "long_min_lengths": compact_ints(long_lengths),
        "long_min_word": long_word,
        "all_cut_max_min_deficit": f"{max_deficit:.12g}",
        "i_h_min_deficit_gap_to_max": f"{gap_to_max:.12g}",
        "i_h_min_deficit_dense_rank": dense_rank,
        "i_h_min_deficit_ordinal_rank": ordinal_rank,
        "i_h_min_deficit_tie_count": tie_count,
        "i_h_min_deficit_category": category,
        "slope_cf_terms": compact_ints(slope_cf, limit=20),
        "slope_cf_denominators": compact_ints(denominators, limit=20),
        "slope_semiconvergent_denominators": compact_ints(slope_semis, limit=24),
        "lambda_cf_terms": compact_ints(lambda_cf, limit=20),
        "lambda_cf_denominators": compact_ints(lambda_denominators, limit=20),
        "lambda_semiconvergent_denominators": compact_ints(lambda_semis, limit=24),
        "suffix_min_length_slope_cf_class": length_classification(min_lengths, denominators, slope_semis),
        "suffix_min_length_lambda_cf_class": length_classification(min_lengths, lambda_denominators, lambda_semis),
        "nearest_cf_denominator_to_min_L": nearest_den,
        "nearest_cf_denominator_gap": nearest_gap,
    }


def competitor_rows(
    *,
    n: int,
    u_delta: int,
    h: int,
    c_values: tuple[int, ...],
    all_minima: list[tuple[float, int]],
    i_h: int,
    mu_h: float,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    ordered = sorted(enumerate(all_minima), key=lambda item: (-item[1][0], item[0]))
    ordinal_rank = {index: rank for rank, (index, _) in enumerate(ordered, start=1)}
    for cut, (mu_cut, fail_length) in enumerate(all_minima):
        fail_ones = suffix_ones(c_values, cut, fail_length)
        rows.append(
            {
                "n": n,
                "u_delta": u_delta,
                "h": h,
                "m": len(c_values),
                "cut": cut,
                "is_reflected_cut": int(cut == i_h),
                "mu_cut": f"{mu_cut:.17g}",
                "mu_reflected": f"{mu_h:.17g}",
                "mu_gap_reflected_minus_cut": f"{mu_h - mu_cut:.17g}",
                "cut_dense_rank": 1 + sum(1 for value, _ in all_minima if value > mu_cut + TOL),
                "cut_ordinal_rank": ordinal_rank[cut],
                "failure_length": fail_length,
                "failure_ones": fail_ones,
                "failure_deficit": f"{LAMBDA_STAR * fail_length - fail_ones:.17g}",
                "failure_word": suffix_word(c_values, cut, fail_length),
            }
        )
    return rows


def analyze_case(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
    row_writer: StreamingCsvWriter,
    competitor_writer: StreamingCsvWriter | None = None,
) -> list[dict[str, object]]:
    n, u_delta, parent_p, parent_q = case
    p = parent_p + 2
    word = uniform_ab_parity_vector(n, u_delta)
    values = fast_cycle_coordinate_vector(word)
    chi_rab, operational_chi, common_chi_count, scratch = choose_common_chi(
        p=p,
        h_values=h_values,
        word=word,
        values=values,
    )
    print(f"case=({n},{u_delta}) h_count={len(h_values)} scratch={len(scratch)}", flush=True)
    rows: list[dict[str, object]] = []
    for item in scratch:
        h = int(item["h"])
        bits = item["bits"]
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(bits)
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        if q_h not in phase_to_index:
            raise ValueError(f"reflected phase {q_h} is not an A->B transition for ({n},{u_delta}) h={h}")
        i_h = phase_to_index[q_h]
        c_values = tuple(int(record["b_run"]) - 2 for record in records)
        m = len(c_values)
        ones = sum(c_values)
        drift = ones - LAMBDA_STAR * m
        c_lift = lifted_centered_values(c_values)
        i_min = min(range(m), key=lambda index: (c_lift[index], index))
        period = primitive_period(c_values)
        min_margin, min_t = endpoint_margin(c_lift, i_h, m)
        endpoint_ok = endpoint_condition(c_lift, i_h, m)
        past_margin, future_margin = ladder_margins(c_lift, i_h, m, drift)
        is_ladder = past_margin > TOL
        future_pass = future_margin > TOL
        endpoint_by_ladder = is_ladder and future_pass
        ladder_epochs = descending_ladder_epochs(c_lift, m)
        ladder_epoch_count = len(ladder_epochs)
        ladder_rank = ladder_epochs.index(i_h) + 1 if i_h in ladder_epochs else ""
        suffix_fields = suffix_density_fields(c_values, c_lift, i_h)
        all_minima = all_cut_suffix_minima(c_lift, m)
        if competitor_writer is not None:
            for competitor_row in competitor_rows(
                n=n,
                u_delta=u_delta,
                h=h,
                c_values=c_values,
                all_minima=all_minima,
                i_h=i_h,
                mu_h=float(suffix_fields["suffix_min_deficit"]),
            ):
                competitor_writer.write_row(competitor_row)
        eq_mod_m = i_h == i_min
        eq_mod_period = (i_h - i_min) % period == 0
        row = {
            "n": n,
            "u_delta": u_delta,
            "parent_P": parent_p,
            "parent_Q": parent_q,
            "h": h,
            "p": p,
            "Chi_rab": chi_rab,
            "operational_chi": operational_chi,
            "common_AtoB_chi_count": common_chi_count,
            "q_h": q_h,
            "m": m,
            "ones": ones,
            "drift": f"{drift:.12g}",
            "primitive_period": period,
            "is_primitive_skeleton": int(period == m),
            "i_min": i_min,
            "C_i_min": f"{c_lift[i_min]:.12g}",
            "i_h": i_h,
            "C_i_h": f"{c_lift[i_h]:.12g}",
            "i_h_eq_i_min_mod_m": int(eq_mod_m),
            "i_h_eq_i_min_mod_period": int(eq_mod_period),
            "cyclic_distance_i_h_to_i_min": cyclic_distance(i_h, i_min, m),
            "forward_distance_i_h_to_i_min": (i_min - i_h) % m,
            "endpoint_root_ok": int(endpoint_ok),
            "endpoint_min_margin": f"{min_margin:.12g}",
            "endpoint_min_t": min_t,
            "past_margin": margin_text(past_margin),
            "future_margin": margin_text(future_margin),
            "is_descending_ladder_epoch": int(is_ladder),
            "future_drift_window_pass": int(future_pass),
            "endpoint_root_by_ladder_formula": int(endpoint_by_ladder),
            "ladder_formula_matches_direct_endpoint": int(endpoint_by_ladder == endpoint_ok),
            "descending_ladder_epoch_count": ladder_epoch_count,
            "i_h_ladder_epoch_rank": ladder_rank,
            **suffix_fields,
            "suffix_density_matches_direct_endpoint": int(
                int(suffix_fields["suffix_density_endpoint_ok"]) == int(endpoint_ok)
            ),
            "i_h_window_c": binary_window(c_values, i_h, radius=7),
            "i_min_window_c": binary_window(c_values, i_min, radius=7),
        }
        rows.append(row)
        row_writer.write_row(row)
        print(
            "  "
            f"h={h} m={m} i_h={i_h} i_min={i_min} "
            f"eq_m={int(eq_mod_m)} eq_period={int(eq_mod_period)} "
            f"dist={row['cyclic_distance_i_h_to_i_min']} endpoint={int(endpoint_ok)} "
            f"ladder={int(is_ladder)} future={int(future_pass)} formula={int(endpoint_by_ladder)} "
            f"suffix={suffix_fields['suffix_min_deficit']} "
            f"rank={suffix_fields['i_h_min_deficit_dense_rank']}/{m}",
            flush=True,
        )
    return rows


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = {}
    for row in rows:
        by_row.setdefault((int(row["n"]), int(row["u_delta"])), []).append(row)
    lines = [
        "# L2-R28 Reflected-Root Cut Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- samples: `{len(rows)}`",
        f"- endpoint-root inequality passed: `{sum(int(row['endpoint_root_ok']) for row in rows)}/{len(rows)}`",
        f"- `i_h == i_min mod m`: `{sum(int(row['i_h_eq_i_min_mod_m']) for row in rows)}/{len(rows)}`",
        "- `i_h == i_min mod primitive_period`: "
        f"`{sum(int(row['i_h_eq_i_min_mod_period']) for row in rows)}/{len(rows)}`",
        "- ladder formula matches direct endpoint: "
        f"`{sum(int(row['ladder_formula_matches_direct_endpoint']) for row in rows)}/{len(rows)}`",
        "- descending ladder epoch: "
        f"`{sum(int(row['is_descending_ladder_epoch']) for row in rows)}/{len(rows)}`",
        "- future drift window passed: "
        f"`{sum(int(row['future_drift_window_pass']) for row in rows)}/{len(rows)}`",
        "- suffix-density condition passed: "
        f"`{sum(int(row['suffix_density_endpoint_ok']) for row in rows)}/{len(rows)}`",
        "- suffix-density check matches direct endpoint: "
        f"`{sum(int(row['suffix_density_matches_direct_endpoint']) for row in rows)}/{len(rows)}`",
        "",
        "| row | samples | endpoint | suffix | max/near/positive | eq min | dist min/med/max | rank min/med/max |",
        "|---|---:|---:|---:|---|---:|---|---|",
    ]
    for key in sorted(by_row):
        group = by_row[key]
        distances = sorted(int(row["cyclic_distance_i_h_to_i_min"]) for row in group)
        median = distances[len(distances) // 2]
        ranks = sorted(int(row["i_h_min_deficit_dense_rank"]) for row in group)
        rank_median = ranks[len(ranks) // 2]
        categories = {
            "max": sum(str(row["i_h_min_deficit_category"]) == "maximizer" for row in group),
            "near": sum(str(row["i_h_min_deficit_category"]) == "near-maximizer" for row in group),
            "positive": sum(str(row["i_h_min_deficit_category"]) == "positive" for row in group),
            "nonpos": sum(str(row["i_h_min_deficit_category"]) == "nonpositive" for row in group),
        }
        lines.append(
            f"| `{key}` | {len(group)} | "
            f"{sum(int(row['endpoint_root_ok']) for row in group)}/{len(group)} | "
            f"{sum(int(row['suffix_density_endpoint_ok']) for row in group)}/{len(group)} | "
            f"{categories['max']}/{categories['near']}/{categories['positive']} | "
            f"{sum(int(row['i_h_eq_i_min_mod_m']) for row in group)}/{len(group)} | "
            f"{distances[0]}/{median}/{distances[-1]} | "
            f"{ranks[0]}/{rank_median}/{ranks[-1]} |"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--max-h", type=int, default=8)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--write-competitors", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(args.max_h + 1))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    competitor_csv = args.output_prefix.parent / f"{args.output_prefix.name}_competitors.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    rows: list[dict[str, object]] = []
    with StreamingCsvWriter(output_csv) as writer:
        if args.write_competitors:
            with StreamingCsvWriter(competitor_csv) as competitor_writer:
                for case in parse_cases_spec(args.cases):
                    rows.extend(
                        analyze_case(
                            case=case,
                            h_values=h_values,
                            row_writer=writer,
                            competitor_writer=competitor_writer,
                        )
                    )
        else:
            for case in parse_cases_spec(args.cases):
                rows.extend(analyze_case(case=case, h_values=h_values, row_writer=writer))
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}", flush=True)
    if args.write_competitors:
        print(f"competitors_written={competitor_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
