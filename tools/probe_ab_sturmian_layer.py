"""Layer 1.5 AB/Sturmian reports for carry-exhaustion work.

This tool builds the report surface proposed in
`docs/research/integer-admissibility/ab-sturmian-layer-directions.md`.

Current implementation choices:

- AB support and gap data come from the balanced support `q_j = floor(j n / u)`.
- Terminal descriptors come from the existing floor-phase carry core.
- The active-phase report now enumerates exact centered active cells for the AB
  word using the existing L5 interval machinery, parameterized by entrance.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import bisect
import csv
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_bounds import convergents_and_semiconvergents
from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_floor_phase_selector import (
    TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
    ab_support_positions,
    build_branch_repel_core,
    compute_row,
    compute_terminal_carry_core,
)

CATALOG_PATH = Path("data/convergents_log2_3.csv")
DEFAULT_REPORT_PREFIX = "working_data/ab_sturmian"
DEFAULT_RADIUS_LIST = (4, 6, 8, 12)
DEFAULT_MAX_N_LIST = (5_000, 10_000, 20_000, 40_000, 80_000)
DEFAULT_STATE_BITS = 12
DEFAULT_FLOOR_GATE = Fraction(3, 20)
DEFAULT_CENTERED_GATE = Fraction(10, 1)


@dataclass(frozen=True)
class RowBundle:
    """Shared exact row data reused across Layer 1.5 reports."""

    summary: dict[str, object]
    rec: object
    word: tuple[int, ...]
    ab_values: tuple[Fraction, ...]
    ab_floor: Fraction
    support: tuple[int, ...]
    support_gaps: tuple[int, ...]


def jsonish(value: object) -> str:
    """Return a compact JSON string suitable for CSV fields."""
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write rows to CSV, creating parents as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def parse_int_list(spec: str) -> tuple[int, ...]:
    """Parse a comma-separated positive integer list."""
    values: list[int] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        value = int(item)
        if value <= 0:
            raise ValueError("expected positive integers")
        values.append(value)
    if not values:
        raise ValueError("expected at least one value")
    return tuple(values)


def continued_fraction_of_fraction(value: Fraction) -> tuple[int, ...]:
    """Return the finite continued-fraction expansion of a positive rational."""
    if value <= 0:
        raise ValueError("value must be positive")
    partials: list[int] = []
    current = value
    while True:
        quotient = current.numerator // current.denominator
        partials.append(quotient)
        remainder = current - quotient
        if remainder == 0:
            return tuple(partials)
        current = 1 / remainder


def convergents_only(partials: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    """Return only true convergents from a CF expansion."""
    return tuple(
        (numerator, denominator)
        for numerator, denominator, is_convergent in convergents_and_semiconvergents(partials)
        if is_convergent
    )


def ostrowski_digits(index: int, *, convergent_denominators: tuple[int, ...]) -> tuple[int, ...]:
    """Return a simple greedy Ostrowski-style digit vector for `index`."""
    if index < 0:
        raise ValueError("index must be non-negative")
    if not convergent_denominators:
        raise ValueError("convergent_denominators must be non-empty")
    remaining = index
    digits = [0] * len(convergent_denominators)
    for pos in range(len(convergent_denominators) - 1, -1, -1):
        denominator = convergent_denominators[pos]
        if denominator <= 0:
            raise ValueError("convergent denominators must be positive")
        digit, remaining = divmod(remaining, denominator)
        digits[pos] = digit
    return tuple(digits)


def factor_windows(word: tuple[int, ...], *, radius: int) -> tuple[tuple[int, ...], ...]:
    """Return all contiguous length-`radius` windows of `word`."""
    if radius <= 0:
        raise ValueError("radius must be positive")
    if radius > len(word):
        return ()
    return tuple(tuple(word[start : start + radius]) for start in range(0, len(word) - radius + 1))


def format_factor(word: Iterable[int]) -> str:
    """Format an integer factor as `1-2-1`."""
    return "-".join(str(value) for value in word)


def slope_interval_label(n: int, u: int) -> str:
    """Return a coarse theorem-slope label."""
    return f"{n / u:.12f}"


def load_catalog_rows(*, max_n: int, positive_d_only: bool) -> list[dict[str, str]]:
    """Load convergent/semiconvergent catalog rows up to `max_n`."""
    if not CATALOG_PATH.exists():
        raise FileNotFoundError(f"missing canonical convergents table: {CATALOG_PATH}")
    rows: list[dict[str, str]] = []
    with CATALOG_PATH.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            n = int(row["n"])
            if n > max_n:
                continue
            if positive_d_only and row["D_positive"] != "True":
                continue
            rows.append(row)
    return rows


def row_ids_by_max_n(*, max_n_list: tuple[int, ...], positive_d_only: bool) -> dict[int, list[dict[str, str]]]:
    """Return catalog rows grouped by cutoff."""
    catalog = load_catalog_rows(max_n=max(max_n_list), positive_d_only=positive_d_only)
    grouped: dict[int, list[dict[str, str]]] = {}
    for cutoff in max_n_list:
        grouped[cutoff] = [row for row in catalog if int(row["n"]) <= cutoff]
    return grouped


def support_gap_word(n: int, u: int) -> tuple[int, ...]:
    """Return the AB support gap word for `(n,u)`."""
    support = ab_support_positions(n, u)
    return tuple(right - left for left, right in zip(support, support[1:]))


def terminal_factor_context(
    core: dict[str, object],
    *,
    radius: int,
) -> tuple[int, ...]:
    """Return the terminal gap-factor context around the terminal index `J`."""
    gaps = tuple(int(value) for value in core["g_values"])
    if not gaps:
        return ()
    J = int(core["J"])
    start = max(0, J - radius + 1)
    stop = min(len(gaps), J + radius)
    return gaps[start:stop]


def gap_factor_counts(gaps: tuple[int, ...], *, radii: tuple[int, ...]) -> dict[str, dict[str, int]]:
    """Return factor counts indexed by radius then factor string."""
    counts: dict[str, dict[str, int]] = {}
    for radius in radii:
        windows = factor_windows(gaps, radius=radius)
        counts[str(radius)] = dict(Counter(format_factor(window) for window in windows))
    return counts


def source_family(source: str | None) -> str:
    """Return the coarse inequality family name from an endpoint source string."""
    if not source:
        return "unknown"
    labels = {item.split(":", 1)[0] for item in source.split(";")}
    if len(labels) == 1:
        return next(iter(labels))
    return "+".join(sorted(labels))


def active_window_type(*, width: int, lower_source: str | None, upper_source: str | None) -> str:
    """Return a coarse exact-window classification for one active cell."""
    if width <= 0:
        return "empty"
    if width == 1:
        return "point-cell"
    return f"{source_family(lower_source)}-to-{source_family(upper_source)}"


def expected_corridor_type(*, q_count: int, width: int, odd_steps: int) -> str:
    """Return a coarse corridor type derived from harmful-middle residue geometry."""
    if odd_steps == 0:
        return "dyadic-trivial"
    if q_count <= 1:
        return "singleton-residue"
    if q_count >= width:
        return "full-period-cover"
    return "sparse-residue-corridor"


def cyclic_distance(a: int, b: int, modulus: int) -> int:
    """Return cyclic distance on `Z/modulus Z`."""
    direct = abs(a - b)
    return min(direct, modulus - direct)


def local_gap_context_for_phase(
    *,
    phase: int,
    support: tuple[int, ...],
    support_gaps: tuple[int, ...],
    radius: int = 3,
) -> str:
    """Return the local support-gap factor surrounding one phase index."""
    support_index = max(0, bisect.bisect_right(support, phase) - 1)
    start = max(0, support_index - radius)
    stop = min(len(support_gaps), support_index + radius + 1)
    return format_factor(support_gaps[start:stop])


def residue_interval_count(
    *,
    first: int,
    last: int,
    residue: int,
    modulus: int,
) -> tuple[int, int | None, int | None]:
    """Return count/first/last values in `[first,last]` congruent to one residue."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    residue %= modulus
    if first > last:
        return 0, None, None
    first_value = residue if residue >= first else residue + ceil_div(first - residue, modulus) * modulus
    if first_value > last:
        return 0, None, None
    count = 1 + (last - first_value) // modulus
    return count, first_value, first_value + (count - 1) * modulus


def ceil_fraction(value: Fraction) -> int:
    """Return `ceil(value)`."""
    return -((-value.numerator) // value.denominator)


def ceil_div(numerator: int, denominator: int) -> int:
    """Return `ceil(numerator / denominator)` for positive denominator."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -((-numerator) // denominator)


def transport_data_to_entrance(
    word: tuple[int, ...],
    *,
    start: int,
    entrance: int,
) -> tuple[int, int, int]:
    """Return `(ell, odd, offset)` for transport from `start` to `entrance`."""
    length = len(word)
    ell = (entrance - start) % length
    odd = 0
    offset = 0
    for step in range(ell):
        bit = word[(start + step) % length]
        if bit:
            offset = 3 * offset + (1 << step)
            odd += 1
    return ell, odd, offset


def apply_affine_bound_with_source(
    *,
    lower: int | None,
    upper: int | None,
    lower_source: str | None,
    upper_source: str | None,
    slope: Fraction,
    intercept: Fraction,
    source: str,
) -> tuple[int | None, int | None, str | None, str | None, bool]:
    """Apply one affine inequality and remember the active endpoint source."""
    if slope == 0:
        return lower, upper, lower_source, upper_source, intercept >= 0
    threshold = -intercept / slope
    if slope > 0:
        new_lower = ceil_fraction(threshold)
        if lower is None or new_lower > lower:
            lower = new_lower
            lower_source = source
        elif new_lower == lower:
            lower_source = source if lower_source is None else f"{lower_source};{source}"
    else:
        new_upper = threshold.numerator // threshold.denominator
        if upper is None or new_upper < upper:
            upper = new_upper
            upper_source = source
        elif new_upper == upper:
            upper_source = source if upper_source is None else f"{upper_source};{source}"
    if lower is not None and upper is not None and lower > upper:
        return lower, upper, lower_source, upper_source, False
    return lower, upper, lower_source, upper_source, True


def active_cell_inequalities(
    *,
    minimizer: int,
    affine: tuple[tuple[Fraction, Fraction], ...],
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> tuple[tuple[str, Fraction, Fraction], ...]:
    """Return exact active-cell inequalities as `(source, slope, intercept)` rows."""
    p_slope, p_intercept = affine[minimizer]
    checks: list[tuple[str, Fraction, Fraction]] = [
        (f"floor:p{minimizer}", p_slope, p_intercept - floor_gate * ab_floor),
        (f"cap:p{minimizer}", -p_slope, ab_floor - p_intercept),
    ]
    for index, (slope, intercept) in enumerate(affine):
        checks.append(
            (
                f"order:p{minimizer}:t{index}",
                slope - p_slope,
                intercept - p_intercept,
            )
        )
        threshold = (ab_values[index] - ab_floor) - epsilon * ab_floor
        checks.append(
            (
                f"center:p{minimizer}:t{index}",
                slope - p_slope,
                intercept - p_intercept - threshold,
            )
        )
    return tuple(checks)


def active_cell_intervals(
    word: tuple[int, ...],
    *,
    entrance: int,
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> tuple[dict[str, object], ...]:
    """Return exact active-cell intervals for one entrance."""
    length = len(word)
    affine: list[tuple[Fraction, Fraction]] = []
    for index in range(length):
        ell, odd, offset = transport_data_to_entrance(word, start=index, entrance=entrance)
        affine.append((Fraction(1 << ell, 3**odd), Fraction(-offset, 3**odd)))

    intervals: list[dict[str, object]] = []
    affine_tuple = tuple(affine)
    for minimizer in range(length):
        lower: int | None = None
        upper: int | None = None
        lower_source: str | None = None
        upper_source: str | None = None
        valid = True
        for source, slope, intercept in active_cell_inequalities(
            minimizer=minimizer,
            affine=affine_tuple,
            ab_values=ab_values,
            ab_floor=ab_floor,
            floor_gate=floor_gate,
            epsilon=epsilon,
        ):
            lower, upper, lower_source, upper_source, valid = apply_affine_bound_with_source(
                lower=lower,
                upper=upper,
                lower_source=lower_source,
                upper_source=upper_source,
                slope=slope,
                intercept=intercept,
                source=source,
            )
            if not valid:
                break
        if not valid or lower is None or upper is None or lower > upper:
            continue
        intervals.append(
            {
                "index": minimizer,
                "first": lower,
                "last": upper,
                "lower_source": lower_source,
                "upper_source": upper_source,
            }
        )
    return tuple(intervals)


def harmful_middle_shape(
    *,
    interval_first: int,
    interval_last: int,
    ell: int,
    odd: int,
    offset: int,
) -> dict[str, int]:
    """Return residue-geometry data for one active interval."""
    q_modulus = 3**odd
    if q_modulus == 1:
        q_residue = 0
    else:
        q_residue = (offset * pow(1 << ell, -1, q_modulus)) % q_modulus
    q_count, _q_first, _q_last = residue_interval_count(
        first=interval_first,
        last=interval_last,
        residue=q_residue,
        modulus=q_modulus,
    )

    t_modulus = 1 << ell
    if t_modulus == 1:
        t_residue = 0
    else:
        t_residue = (-offset * pow(pow(3, odd, t_modulus), -1, t_modulus)) % t_modulus
    odd_scale = 3**odd
    t_min = ceil_div((1 << ell) * interval_first - offset, odd_scale)
    t_max = ((1 << ell) * interval_last - offset) // odd_scale
    t_count, _t_first, _t_last = residue_interval_count(
        first=t_min,
        last=t_max,
        residue=t_residue,
        modulus=t_modulus,
    )
    return {
        "q_modulus": q_modulus,
        "q_residue": q_residue,
        "q_count": q_count,
        "t_modulus": t_modulus,
        "t_residue": t_residue,
        "t_count": t_count,
    }


def selector_metrics(
    *,
    interval_first: int,
    interval_last: int,
    q_residue: int,
    q_modulus: int,
) -> dict[str, object]:
    """Return exact selector-gap metrics for one active cell."""
    width = interval_last - interval_first + 1
    tau = (interval_last - q_residue) % q_modulus
    gap = tau - width
    ratio = None if width <= 0 else tau / width
    no_wrap_gap = q_residue - interval_last
    harmful_nonempty = int(q_residue >= interval_first and q_residue <= interval_last)
    return {
        "tau_p": tau,
        "W_p": width,
        "selector_gap": gap,
        "selector_ratio": ratio,
        "harmful_middle_nonempty": harmful_nonempty,
        "signed_right_gap": no_wrap_gap,
    }


def catalog_row_summary(row: dict[str, str]) -> dict[str, object]:
    """Return immutable catalog metadata for one row."""
    n = int(row["n"])
    u = int(row["u"])
    value = Fraction(n, u)
    partials = continued_fraction_of_fraction(value)
    convergents = convergents_only(partials)
    denominators = tuple(denominator for _, denominator in convergents)
    return {
        "n": n,
        "u": u,
        "row_type": row["row_type"],
        "k": int(row["k"]),
        "j": int(row["j"]),
        "epsilon": row["epsilon"],
        "continued_fraction": partials,
        "convergents": convergents,
        "convergent_denominators": denominators,
        "semiconvergent_status": row["row_type"],
        "catalog_notes": row["notes"],
    }


def catalog_summaries(*, max_n: int, positive_d_only: bool) -> list[dict[str, object]]:
    """Return parsed catalog summaries once per report invocation."""
    return [
        catalog_row_summary(catalog_row)
        for catalog_row in load_catalog_rows(max_n=max_n, positive_d_only=positive_d_only)
    ]


def build_row_bundles(
    *,
    catalog_items: list[dict[str, object]],
) -> list[RowBundle]:
    """Build reusable exact row bundles from parsed catalog summaries."""
    bundles: list[RowBundle] = []
    for summary in catalog_items:
        n = int(summary["n"])
        u = int(summary["u"])
        rec = compute_row(n, u)
        word = uniform_ab_parity_vector(n, u)
        profile = cyclic_cocycle_profile(word)
        support = ab_support_positions(n, u)
        bundles.append(
            RowBundle(
                summary=summary,
                rec=rec,
                word=word,
                ab_values=profile.fixed_points,
                ab_floor=profile.floor_coordinate,
                support=support,
                support_gaps=tuple(right - left for left, right in zip(support, support[1:])),
            )
        )
    return bundles


def build_active_phase_support_rows_from_bundles(
    *,
    bundles: list[RowBundle],
    entrance_stride: int,
    warn_large: bool = False,
) -> list[dict[str, object]]:
    """Build exact active-cell detail rows from shared row bundles."""
    if entrance_stride <= 0:
        raise ValueError("entrance_stride must be positive")
    rows: list[dict[str, object]] = []
    for bundle in bundles:
        summary = bundle.summary
        rec = bundle.rec
        n = int(summary["n"])
        u = int(summary["u"])
        epsilon = DEFAULT_CENTERED_GATE / n
        convergent_denominators = summary["convergent_denominators"]
        if warn_large and n > 1000 and entrance_stride == 1:
            print(
                f"[ab-active-phase-support] row ({n},{u}) may be expensive with entrance_stride=1",
                file=sys.stderr,
            )
        for entrance in range(0, n, entrance_stride):
            intervals = active_cell_intervals(
                bundle.word,
                entrance=entrance,
                ab_values=bundle.ab_values,
                ab_floor=bundle.ab_floor,
                floor_gate=DEFAULT_FLOOR_GATE,
                epsilon=epsilon,
            )
            for interval in intervals:
                phase = int(interval["index"])
                ell, odd, offset = transport_data_to_entrance(bundle.word, start=phase, entrance=entrance)
                width = int(interval["last"]) - int(interval["first"]) + 1
                audit = harmful_middle_shape(
                    interval_first=int(interval["first"]),
                    interval_last=int(interval["last"]),
                    ell=ell,
                    odd=odd,
                    offset=offset,
                )
                selector = selector_metrics(
                    interval_first=int(interval["first"]),
                    interval_last=int(interval["last"]),
                    q_residue=audit["q_residue"],
                    q_modulus=audit["q_modulus"],
                )
                cap_width_over_ab_floor = float(Fraction(width, 1) / bundle.ab_floor)
                pi_p = 3**odd
                hat_u = (pi_p * bundle.ab_floor + offset) / (1 << ell)
                theta_p = hat_u - int(interval["last"])
                rows.append(
                    {
                        "n": rec.n,
                        "u": rec.u,
                        "entrance": entrance,
                        "p": phase,
                        "phase_offset_from_p_star": (phase - rec.p_star) % n,
                        "rotation_coordinate": f"{phase}/{n}",
                        "ostrowski_digits": jsonish(
                            ostrowski_digits(phase, convergent_denominators=convergent_denominators)
                        ),
                        "entrance_ostrowski_digits": jsonish(
                            ostrowski_digits(entrance, convergent_denominators=convergent_denominators)
                        ),
                        "valley_rank": cyclic_distance(phase, rec.p_star, n),
                        "distance_to_nearest_ab_valley": cyclic_distance(phase, rec.p_star, n),
                        "local_gap_context": local_gap_context_for_phase(
                            phase=phase,
                            support=bundle.support,
                            support_gaps=bundle.support_gaps,
                        ),
                        "window_type": active_window_type(
                            width=width,
                            lower_source=str(interval["lower_source"]) if interval["lower_source"] is not None else None,
                            upper_source=str(interval["upper_source"]) if interval["upper_source"] is not None else None,
                        ),
                        "expected_corridor_type": expected_corridor_type(
                            q_count=audit["q_count"],
                            width=width,
                            odd_steps=odd,
                        ),
                        "alpha_p": interval["first"],
                        "beta_p": interval["last"],
                        "W_p": width,
                        "r_Q": audit["q_residue"],
                        "B_p": pi_p,
                        "tau_p": selector["tau_p"],
                        "selector_gap": selector["selector_gap"],
                        "selector_ratio": selector["selector_ratio"],
                        "harmful_middle_nonempty": selector["harmful_middle_nonempty"],
                        "signed_right_gap": selector["signed_right_gap"],
                        "cap_width_over_ab_floor": cap_width_over_ab_floor,
                        "theta_p": float(theta_p),
                        "ell_p": ell,
                        "o_p": odd,
                        "c_p": offset,
                        "Pi_p": pi_p,
                        "lower_source": interval["lower_source"] or "",
                        "upper_source": interval["upper_source"] or "",
                        "q_modulus": audit["q_modulus"],
                        "q_residue": audit["q_residue"],
                        "q_count": audit["q_count"],
                        "t_modulus": audit["t_modulus"],
                        "t_residue": audit["t_residue"],
                        "t_count": audit["t_count"],
                    }
                )
    return rows


def build_foundation_rows(
    *,
    max_n: int,
    positive_d_only: bool,
    radius_list: tuple[int, ...],
) -> list[dict[str, object]]:
    """Build the `ab-sturmian-foundation` rows."""
    rows: list[dict[str, object]] = []
    for catalog_row in load_catalog_rows(max_n=max_n, positive_d_only=positive_d_only):
        summary = catalog_row_summary(catalog_row)
        n = int(summary["n"])
        u = int(summary["u"])
        rec = compute_row(n, u)
        core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
        support = ab_support_positions(n, u)
        gaps = support_gap_word(n, u)
        gap_counts = dict(Counter(gaps))
        factor_counts = gap_factor_counts(gaps, radii=radius_list)
        active_rows = [flag for flag in core["active_flags"] if int(flag) == 1]
        rows.append(
            {
                "n": n,
                "u": u,
                "slope": slope_interval_label(n, u),
                "positive_D": int(rec.D > 0),
                "continued_fraction": jsonish(summary["continued_fraction"]),
                "convergents": jsonish(summary["convergents"]),
                "semiconvergent_status": summary["semiconvergent_status"],
                "AB_word_convention": "support_q_j=floor(j*n/u); gaps=q_{j+1}-q_j",
                "support_q": jsonish(support),
                "support_gap_alphabet": jsonish(sorted(set(gaps))),
                "gap_counts": jsonish(gap_counts),
                "factor_counts_by_radius": jsonish(factor_counts),
                "terminal_J": int(core["J"]),
                "terminal_d0": int(core["d0"]),
                "terminal_gap_context": format_factor(terminal_factor_context(core, radius=max(radius_list))),
                "active_phase_count": len(active_rows),
                "active_phase_summary": jsonish(
                    {
                        "i0": int(core["i0"]),
                        "q_i0": int(core["q_i0"]),
                        "active_support_count": len(active_rows),
                    }
                ),
                "row_type": summary["row_type"],
                "catalog_notes": summary["catalog_notes"],
            }
        )
    return rows


def build_local_factor_language_rows(
    *,
    max_n: int,
    positive_d_only: bool,
    radius_list: tuple[int, ...],
    state_bits: int,
) -> list[dict[str, object]]:
    """Build the aggregate local-factor language rows."""
    aggregates: dict[tuple[int, str, str], dict[str, object]] = {}
    for catalog_row in load_catalog_rows(max_n=max_n, positive_d_only=positive_d_only):
        summary = catalog_row_summary(catalog_row)
        n = int(summary["n"])
        u = int(summary["u"])
        rec = compute_row(n, u)
        gaps = support_gap_word(n, u)
        core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
        analysis = build_branch_repel_core(
            rec,
            state_bits=state_bits,
            terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
        )
        terminal_contexts = {
            radius: format_factor(terminal_factor_context(core, radius=radius))
            for radius in radius_list
        }
        carry_bad_by_factor = defaultdict(int)
        for node in analysis["node_rows"]:
            g_to_next = node["g_to_next"]
            if g_to_next == "":
                continue
            factor = str(g_to_next)
            if int(node["bad_cylinder_full_flag"]) == 1:
                carry_bad_by_factor[factor] = 1

        ostrowski_class = jsonish(
            ostrowski_digits(int(core["J"]), convergent_denominators=summary["convergent_denominators"])
        )
        for radius in radius_list:
            for window in factor_windows(gaps, radius=radius):
                factor = format_factor(window)
                key = (radius, factor, ostrowski_class)
                aggregate = aggregates.get(key)
                if aggregate is None:
                    aggregate = {
                        "radius": radius,
                        "factor": factor,
                        "count": 0,
                        "first_seen_row": f"{n},{u}",
                        "last_seen_row": f"{n},{u}",
                        "slope_interval_min": n / u,
                        "slope_interval_max": n / u,
                        "ostrowski_class": ostrowski_class,
                        "terminal_seen": 0,
                        "active_seen": 0,
                        "carry_bad_seen": 0,
                    }
                    aggregates[key] = aggregate
                aggregate["count"] = int(aggregate["count"]) + 1
                aggregate["last_seen_row"] = f"{n},{u}"
                aggregate["slope_interval_min"] = min(float(aggregate["slope_interval_min"]), n / u)
                aggregate["slope_interval_max"] = max(float(aggregate["slope_interval_max"]), n / u)
                aggregate["terminal_seen"] = int(
                    int(aggregate["terminal_seen"]) == 1 or terminal_contexts[radius] == factor
                )
                aggregate["active_seen"] = 1
                aggregate["carry_bad_seen"] = int(
                    int(aggregate["carry_bad_seen"]) == 1 or carry_bad_by_factor.get(factor, 0) == 1
                )

    rows: list[dict[str, object]] = []
    for _, aggregate in sorted(aggregates.items()):
        rows.append(
            {
                "radius": aggregate["radius"],
                "factor": aggregate["factor"],
                "count": aggregate["count"],
                "first_seen_row": aggregate["first_seen_row"],
                "last_seen_row": aggregate["last_seen_row"],
                "slope_interval": (
                    f"[{aggregate['slope_interval_min']:.12f},{aggregate['slope_interval_max']:.12f}]"
                ),
                "ostrowski_class": aggregate["ostrowski_class"],
                "terminal_seen": aggregate["terminal_seen"],
                "active_seen": aggregate["active_seen"],
                "carry_bad_seen": aggregate["carry_bad_seen"],
            }
        )
    return rows


def build_terminal_factor_exhaustion_rows(
    *,
    max_n_list: tuple[int, ...],
    positive_d_only: bool,
    radius_list: tuple[int, ...],
    state_bits: int,
) -> list[dict[str, object]]:
    """Build stabilization rows for terminal factors across cutoffs."""
    grouped = row_ids_by_max_n(max_n_list=max_n_list, positive_d_only=positive_d_only)
    rows: list[dict[str, object]] = []
    prior_seen: dict[int, set[str]] = {radius: set() for radius in radius_list}
    for cutoff in max_n_list:
        terminal_sets: dict[int, set[str]] = {radius: set() for radius in radius_list}
        beta_sets: dict[int, set[str]] = {radius: set() for radius in radius_list}
        d0_sets: dict[int, set[str]] = {radius: set() for radius in radius_list}
        carry_bad_sets: dict[int, set[str]] = {radius: set() for radius in radius_list}
        for catalog_row in grouped[cutoff]:
            summary = catalog_row_summary(catalog_row)
            rec = compute_row(int(summary["n"]), int(summary["u"]))
            core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
            analysis = build_branch_repel_core(
                rec,
                state_bits=state_bits,
                terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
            )
            for radius in radius_list:
                factor = format_factor(terminal_factor_context(core, radius=radius))
                terminal_sets[radius].add(factor)
                beta_sets[radius].add(str(int(core["J"]) % max(1, radius)))
                d0_sets[radius].add(str(int(core["d0"])))
                if any(int(node["bad_cylinder_full_flag"]) == 1 for node in analysis["node_rows"]):
                    carry_bad_sets[radius].add(factor)

        for radius in radius_list:
            new_factors = terminal_sets[radius] - prior_seen[radius]
            stabilized = terminal_sets[radius] & prior_seen[radius]
            rows.append(
                {
                    "max_n": cutoff,
                    "radius": radius,
                    "terminal_factor_count": len(terminal_sets[radius]),
                    "new_terminal_factors": jsonish(sorted(new_factors)),
                    "new_terminal_factor_classes": len(new_factors),
                    "new_beta_period_classes": len(beta_sets[radius]),
                    "new_d0_classes": len(d0_sets[radius]),
                    "stabilized_factor_count": len(stabilized),
                    "carry_bad_factor_count": len(carry_bad_sets[radius]),
                }
            )
            prior_seen[radius] |= terminal_sets[radius]
    return rows


def build_active_phase_support_rows(
    *,
    max_n: int,
    positive_d_only: bool,
    entrance_stride: int,
) -> list[dict[str, object]]:
    """Build one exact active-cell row per `(row, entrance, phase)` triple."""
    items = catalog_summaries(max_n=max_n, positive_d_only=positive_d_only)
    bundles = build_row_bundles(catalog_items=items)
    return build_active_phase_support_rows_from_bundles(
        bundles=bundles,
        entrance_stride=entrance_stride,
        warn_large=max_n > 1000,
    )


def build_active_phase_summary_rows(
    *,
    max_n: int,
    positive_d_only: bool,
    entrance_stride: int,
) -> list[dict[str, object]]:
    """Build compressed row/entrance summaries on top of exact active-cell rows."""
    items = catalog_summaries(max_n=max_n, positive_d_only=positive_d_only)
    bundles = build_row_bundles(catalog_items=items)
    detail_rows = build_active_phase_support_rows_from_bundles(
        bundles=bundles,
        entrance_stride=entrance_stride,
    )
    grouped: dict[tuple[int, int, int], list[dict[str, object]]] = defaultdict(list)
    for row in detail_rows:
        grouped[(int(row["n"]), int(row["u"]), int(row["entrance"]))].append(row)

    rows: list[dict[str, object]] = []
    for (n, u, entrance), items in sorted(grouped.items()):
        min_gap_row = min(items, key=lambda item: float(item["selector_gap"]))
        min_ratio_row = min(items, key=lambda item: float(item["selector_ratio"]))
        rows.append(
            {
                "n": n,
                "u": u,
                "entrance": entrance,
                "entrance_family": str(items[0]["entrance_ostrowski_digits"]),
                "active_cell_count": len(items),
                "phase_family_count": len({str(item["ostrowski_digits"]) for item in items}),
                "window_type_hist": jsonish(dict(Counter(str(item["window_type"]) for item in items))),
                "corridor_type_hist": jsonish(dict(Counter(str(item["expected_corridor_type"]) for item in items))),
                "local_gap_hist": jsonish(dict(Counter(str(item["local_gap_context"]) for item in items))),
                "harmful_middle_nonempty_count": sum(int(item["harmful_middle_nonempty"]) for item in items),
                "min_selector_gap": min(float(item["selector_gap"]) for item in items),
                "min_selector_ratio": min(float(item["selector_ratio"]) for item in items),
                "max_W_p": max(int(item["W_p"]) for item in items),
                "worst_gap_phase": int(min_gap_row["p"]),
                "worst_gap_phase_family": str(min_gap_row["ostrowski_digits"]),
                "worst_ratio_phase": int(min_ratio_row["p"]),
                "worst_ratio_phase_family": str(min_ratio_row["ostrowski_digits"]),
            }
        )
    return rows


def build_factor_carry_interface_rows(
    *,
    max_n: int,
    positive_d_only: bool,
    radius: int,
    state_bits: int,
    entrance_stride: int,
) -> list[dict[str, object]]:
    """Join AB local/terminal factors to observed carry-state families."""
    items = catalog_summaries(max_n=max_n, positive_d_only=positive_d_only)
    bundles = build_row_bundles(catalog_items=items)
    aggregates: dict[tuple[str, str, str], dict[str, object]] = {}
    row_carry_states: dict[tuple[int, int], set[str]] = defaultdict(set)
    row_bad_states: dict[tuple[int, int], int] = defaultdict(int)
    row_bad_edges: dict[tuple[int, int], int] = defaultdict(int)
    for bundle in bundles:
        summary = bundle.summary
        rec = bundle.rec
        core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)
        analysis = build_branch_repel_core(
            rec,
            state_bits=state_bits,
            terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
        )
        terminal_factor = format_factor(terminal_factor_context(core, radius=radius))
        ostrowski_class = jsonish(
            ostrowski_digits(int(core["J"]), convergent_denominators=summary["convergent_denominators"])
        )
        carry_states: set[str] = set()
        bad_state_seen = 0
        bad_edge_seen = 0
        exit_families: set[str] = set()
        beta_phase_classes: set[str] = set()
        for node in analysis["node_rows"]:
            if node["g_to_next"] == "":
                continue
            carry_states.add(
                f"{node['branch_type']}|{node['s_i']}|{node['g_to_next']}|{node['active_flag']}|"
                f"{node['beta_i_mod']}|{node['Delta_i_mod_b']}"
            )
            beta_phase_classes.add(str(int(node["beta_i_mod"]) % (1 << min(state_bits, 4))))
            if int(node["bad_cylinder_full_flag"]) == 1:
                bad_state_seen = 1
                exit_families.add("full-bad")
            elif int(node["bad_cylinder_flag"]) == 1:
                exit_families.add("clipped-bad")
            else:
                exit_families.add("separating")
        for edge in analysis["edge_rows"]:
            if int(edge["extends_bad"]) == 1:
                bad_edge_seen = 1
        key = (terminal_factor, "terminal", ostrowski_class)
        aggregate = aggregates.get(key)
        if aggregate is None:
            aggregate = {
                "local_factor_id": f"terminal|r{radius}|{terminal_factor}",
                "factor_word": terminal_factor,
                "terminal_or_active": "terminal",
                "ostrowski_class": ostrowski_class,
                "beta_phase_classes": set(),
                "d0_classes": set(),
                "possible_carry_states": set(),
                "bad_state_seen": 0,
                "bad_edge_seen": 0,
                "exit_family": set(),
            }
            aggregates[key] = aggregate
        aggregate["beta_phase_classes"].update(beta_phase_classes)
        aggregate["d0_classes"].add(str(int(core["d0"])))
        aggregate["possible_carry_states"].update(carry_states)
        aggregate["bad_state_seen"] = int(int(aggregate["bad_state_seen"]) == 1 or bad_state_seen == 1)
        aggregate["bad_edge_seen"] = int(int(aggregate["bad_edge_seen"]) == 1 or bad_edge_seen == 1)
        aggregate["exit_family"].update(exit_families)
        n = int(summary["n"])
        u = int(summary["u"])
        for node in analysis["node_rows"]:
            if node["g_to_next"] == "":
                continue
            row_carry_states[(n, u)].add(
                f"{node['branch_type']}|{node['s_i']}|{node['g_to_next']}|{node['active_flag']}|"
                f"{node['beta_i_mod']}|{node['Delta_i_mod_b']}"
            )
            if int(node["bad_cylinder_full_flag"]) == 1:
                row_bad_states[(n, u)] = 1
        for edge in analysis["edge_rows"]:
            if int(edge["extends_bad"]) == 1:
                row_bad_edges[(n, u)] = 1
    active_rows = build_active_phase_support_rows_from_bundles(
        bundles=bundles,
        entrance_stride=entrance_stride,
    )

    for row in active_rows:
        n = int(row["n"])
        u = int(row["u"])
        factor_word = str(row["local_gap_context"])
        ostrowski_class = str(row["ostrowski_digits"])
        key = (factor_word, "active", ostrowski_class)
        aggregate = aggregates.get(key)
        if aggregate is None:
            aggregate = {
                "local_factor_id": f"active|r{radius}|{factor_word}",
                "factor_word": factor_word,
                "terminal_or_active": "active",
                "ostrowski_class": ostrowski_class,
                "beta_phase_classes": set(),
                "d0_classes": set(),
                "possible_carry_states": set(),
                "bad_state_seen": 0,
                "bad_edge_seen": 0,
                "exit_family": set(),
            }
            aggregates[key] = aggregate
        aggregate["beta_phase_classes"].add(str(row["entrance_ostrowski_digits"]))
        aggregate["d0_classes"].add(str(row["window_type"]))
        aggregate["possible_carry_states"].update(row_carry_states[(n, u)])
        aggregate["bad_state_seen"] = int(
            int(aggregate["bad_state_seen"]) == 1 or row_bad_states[(n, u)] == 1
        )
        aggregate["bad_edge_seen"] = int(
            int(aggregate["bad_edge_seen"]) == 1 or row_bad_edges[(n, u)] == 1
        )
        aggregate["exit_family"].add(str(row["expected_corridor_type"]))
        if int(row["harmful_middle_nonempty"]) == 1:
            aggregate["exit_family"].add("harmful-middle-nonempty")

    rows: list[dict[str, object]] = []
    for _, aggregate in sorted(aggregates.items()):
        rows.append(
            {
                "local_factor_id": aggregate["local_factor_id"],
                "factor_word": aggregate["factor_word"],
                "terminal_or_active": aggregate["terminal_or_active"],
                "ostrowski_class": aggregate["ostrowski_class"],
                "beta_phase_class": jsonish(sorted(aggregate["beta_phase_classes"])),
                "d0_class": jsonish(sorted(aggregate["d0_classes"])),
                "possible_carry_states": jsonish(sorted(aggregate["possible_carry_states"])),
                "bad_state_seen": aggregate["bad_state_seen"],
                "bad_edge_seen": aggregate["bad_edge_seen"],
                "exit_family": jsonish(sorted(aggregate["exit_family"])),
            }
        )
    return rows


def parse_args() -> argparse.Namespace:
    """Parse CLI args."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--report",
        required=True,
        choices=[
            "ab-sturmian-foundation",
            "ab-local-factor-language",
            "ab-terminal-factor-exhaustion",
            "ab-active-phase-support",
            "ab-active-phase-summary",
            "ab-factor-carry-interface",
        ],
    )
    parser.add_argument("--max-n", type=int, default=20_000)
    parser.add_argument("--max-n-list", default="5000,10000,20000,40000,80000")
    parser.add_argument("--radius-list", default="4,6,8,12")
    parser.add_argument("--radius", type=int, default=8)
    parser.add_argument("--entrance-stride", type=int, default=1)
    parser.add_argument("--state-bits", type=int, default=DEFAULT_STATE_BITS)
    parser.add_argument("--positive-d-only", action="store_true")
    parser.add_argument("--report-prefix", default=DEFAULT_REPORT_PREFIX)
    return parser.parse_args()


def main() -> None:
    """Run the selected Layer 1.5 report."""
    args = parse_args()
    radius_list = parse_int_list(args.radius_list)
    prefix = Path(args.report_prefix)

    if args.report == "ab-sturmian-foundation":
        rows = build_foundation_rows(
            max_n=args.max_n,
            positive_d_only=args.positive_d_only,
            radius_list=radius_list,
        )
        path = prefix.parent / f"{prefix.name}_foundation_n{args.max_n}.csv"
    elif args.report == "ab-local-factor-language":
        rows = build_local_factor_language_rows(
            max_n=args.max_n,
            positive_d_only=args.positive_d_only,
            radius_list=radius_list,
            state_bits=args.state_bits,
        )
        path = prefix.parent / f"{prefix.name}_local_factor_language_n{args.max_n}.csv"
    elif args.report == "ab-terminal-factor-exhaustion":
        rows = build_terminal_factor_exhaustion_rows(
            max_n_list=parse_int_list(args.max_n_list),
            positive_d_only=args.positive_d_only,
            radius_list=radius_list,
            state_bits=args.state_bits,
        )
        path = prefix.parent / f"{prefix.name}_terminal_factor_exhaustion.csv"
    elif args.report == "ab-active-phase-support":
        rows = build_active_phase_support_rows(
            max_n=args.max_n,
            positive_d_only=args.positive_d_only,
            entrance_stride=args.entrance_stride,
        )
        path = prefix.parent / f"{prefix.name}_active_phase_support_n{args.max_n}_e{args.entrance_stride}.csv"
    elif args.report == "ab-active-phase-summary":
        rows = build_active_phase_summary_rows(
            max_n=args.max_n,
            positive_d_only=args.positive_d_only,
            entrance_stride=args.entrance_stride,
        )
        path = prefix.parent / f"{prefix.name}_active_phase_summary_n{args.max_n}_e{args.entrance_stride}.csv"
    else:
        rows = build_factor_carry_interface_rows(
            max_n=args.max_n,
            positive_d_only=args.positive_d_only,
            radius=args.radius,
            state_bits=args.state_bits,
            entrance_stride=args.entrance_stride,
        )
        path = prefix.parent / f"{prefix.name}_factor_carry_interface_n{args.max_n}_r{args.radius}_e{args.entrance_stride}.csv"

    write_csv(path, rows)
    print(f"wrote {len(rows)} rows -> {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
