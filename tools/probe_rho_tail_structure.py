"""Structural fingerprint of the low-rho left tail for near-critical rows.

For each (n, u) row with D = 2^n - 3^u > 0, an integer cycle must pass the
necessary divisibility condition D | rho.  The quotient rho/D is then the
candidate coordinate scale at the chosen root, so small rho/D words are the
symbolic words nearest unit scale.  This probe identifies the structural
fingerprint of that left tail: run profile and AB floor_ratio.

This is not a symbolic Xi/R probe.  Formal candidate Xi/R is identically 1 for
positive-denominator words, so the useful question here is how much word mass
is near small candidate-coordinate scale and whether it has distinctive
AB-floor structure.

For rows with C(n, u) <= --max-exact (default 500k), all words are enumerated.
For larger rows, --samples random words are drawn per row.

Output per row:
  - P(rho <= K*D) for K = 1, 2, 5, 10  (fraction of word space)
  - Structural summary of low-rho words: mean floor_ratio, run profile,
    top-one-run, one-run count
  - Comparison: do low-rho words have higher or lower floor_ratio than average?

PROGRESS {done}/{total} emitted every --progress-interval completions.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import itertools
import random
import sys
from dataclasses import dataclass
from math import comb
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.correction_budget import one_runs_from_word
from collatz.cycles import cyclic_numerator, uniform_ab_parity_vector
from tools.classify_primitive_cycles import integral_parity_correct_coordinates

_K_THRESHOLDS = (1, 2, 5, 10)


@dataclass(frozen=True)
class WordScore:
    """Structural scores for one parity word."""

    rho: int
    rho_over_d: float
    floor_ratio: float
    one_run_count: int
    max_one_run: int
    one_run_profile: tuple[int, ...]
    cycle_candidate: bool
    positive_cycle: bool


@dataclass(frozen=True)
class TailBand:
    """Statistics for the cumulative band of words with rho <= K*D."""

    k: int
    count: int
    total_words: int
    mean_floor: float
    max_floor: float
    cycle_candidates: int


@dataclass(frozen=True)
class RowTailResult:
    """Left-tail structural summary for one (n, u) row."""

    n: int
    u: int
    d: int
    words_sampled: int
    exact: bool
    mean_floor: float
    bands: tuple[TailBand, ...]
    all_words_mean_floor: float
    low_rho_mean_floor: float
    floor_lift: float


def _ab_weight(n: int, u: int) -> float | None:
    try:
        ab_word = uniform_ab_parity_vector(n, u)
        return minimum_reciprocal_prefix_weight(ab_word)
    except ValueError:
        return None


def _score_word(
    word: tuple[int, ...],
    *,
    d: int,
    ab_w: float | None,
) -> WordScore:
    rho = cyclic_numerator(word)
    floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_w if ab_w is not None else 0.0
    is_candidate = rho % d == 0
    coords = integral_parity_correct_coordinates(word) if is_candidate else None
    is_positive = coords is not None and all(c > 0 for c in coords)
    one_runs = one_runs_from_word(word)
    return WordScore(
        rho=rho,
        rho_over_d=rho / d,
        floor_ratio=floor_ratio,
        one_run_count=len(one_runs),
        max_one_run=max(one_runs) if one_runs else 0,
        one_run_profile=one_runs,
        cycle_candidate=is_candidate,
        positive_cycle=is_positive,
    )


def _enum_words(n: int, u: int):
    for combo in itertools.combinations(range(n), u):
        bits = [0] * n
        for pos in combo:
            bits[pos] = 1
        yield tuple(bits)


def _sample_words(n: int, u: int, samples: int, rng: random.Random):
    positions = list(range(n))
    for _ in range(samples):
        chosen = sorted(rng.sample(positions, u))
        bits = [0] * n
        for pos in chosen:
            bits[pos] = 1
        yield tuple(bits)


def probe_row_tail(
    n: int,
    u: int,
    *,
    max_exact: int = 500_000,
    samples: int = 50_000,
    rng: random.Random,
    progress_interval: int = 10_000,
    output: TextIO = sys.stdout,
) -> RowTailResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")
    ab_w = _ab_weight(n, u)
    total = comb(n, u)
    exact = total <= max_exact

    source = _enum_words(n, u) if exact else _sample_words(n, u, samples, rng)
    n_to_process = total if exact else samples

    # Accumulators: all words and per-K-band
    all_floor: list[float] = []
    bands: dict[int, list[float]] = {k: [] for k in _K_THRESHOLDS}
    candidates_per_k: dict[int, int] = {k: 0 for k in _K_THRESHOLDS}
    max_floor_per_k: dict[int, float] = {k: 0.0 for k in _K_THRESHOLDS}

    for completed, word in enumerate(source):
        score = _score_word(word, d=d, ab_w=ab_w)
        all_floor.append(score.floor_ratio)

        for k in _K_THRESHOLDS:
            if score.rho <= k * d:
                bands[k].append(score.floor_ratio)
                if score.cycle_candidate:
                    candidates_per_k[k] += 1
                if score.floor_ratio > max_floor_per_k[k]:
                    max_floor_per_k[k] = score.floor_ratio

        if (completed + 1) % progress_interval == 0:
            print(
                f"PROGRESS {completed + 1}/{n_to_process}",
                file=output,
                flush=True,
            )

    print(f"PROGRESS {n_to_process}/{n_to_process}", file=output, flush=True)

    all_mean = sum(all_floor) / len(all_floor) if all_floor else 0.0
    low_floors = bands[max(_K_THRESHOLDS)]
    low_mean = sum(low_floors) / len(low_floors) if low_floors else 0.0

    band_results = tuple(
        TailBand(
            k=k,
            count=len(bands[k]),
            total_words=n_to_process,
            mean_floor=sum(bands[k]) / len(bands[k]) if bands[k] else 0.0,
            max_floor=max_floor_per_k[k],
            cycle_candidates=candidates_per_k[k],
        )
        for k in _K_THRESHOLDS
    )

    return RowTailResult(
        n=n,
        u=u,
        d=d,
        words_sampled=n_to_process,
        exact=exact,
        mean_floor=all_mean,
        bands=band_results,
        all_words_mean_floor=all_mean,
        low_rho_mean_floor=low_mean,
        floor_lift=low_mean / all_mean if all_mean > 0 else 0.0,
    )


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3),
        (8, 5),
        (11, 6),
        (13, 8),
        (16, 9),
        (16, 10),
        (19, 11),
        (21, 13),
        (24, 14),
        (24, 15),
        (27, 17),
        (28, 17),
    ]
    return [(n, u) for n, u in candidates if 2**n - 3**u > 0]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | exact | sampled | mean_floor | "
        "P(<=D) | P(<=2D) | P(<=5D) | P(<=10D) | floor_lift |",
        file=output,
    )
    print(
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
        file=output,
    )


def _print_result(res: RowTailResult, output: TextIO) -> None:
    def p(k: int) -> str:
        band = next(b for b in res.bands if b.k == k)
        frac = band.count / res.words_sampled if res.words_sampled else 0.0
        return f"{frac:.2e}"

    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {'Y' if res.exact else 'N'} "
        f"| {res.words_sampled:,} | {res.mean_floor:.4f} "
        f"| {p(1)} | {p(2)} | {p(5)} | {p(10)} | {res.floor_lift:.3f} |",
        file=output,
        flush=True,
    )


def _print_band_detail(res: RowTailResult, output: TextIO) -> None:
    print(f"\n### ({res.n},{res.u})  D={res.d:,}", file=output)
    print(
        "| K | count | P(<=K*D) | mean_floor | max_floor | cycle_cands |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|", file=output)
    for band in res.bands:
        frac = band.count / res.words_sampled if res.words_sampled else 0.0
        print(
            f"| {band.k} | {band.count} | {frac:.3e} "
            f"| {band.mean_floor:.4f} | {band.max_floor:.4f} "
            f"| {band.cycle_candidates} |",
            file=output,
            flush=True,
        )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rows",
        nargs="+",
        metavar="N,U",
        default=None,
        help="Rows as N,U pairs.  Default: near-critical set.",
    )
    parser.add_argument("--max-exact", type=int, default=500_000)
    parser.add_argument("--samples", type=int, default=50_000)
    parser.add_argument("--seed", type=int, default=20260608)
    parser.add_argument("--progress-interval", type=int, default=10_000)
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    rows = [parse_row(r) for r in args.rows] if args.rows else _default_rows()
    rows = [(n, u) for n, u in rows if 2**n - 3**u > 0]

    rng = random.Random(args.seed)

    print(
        f"# Rho Tail Structure Probe  rows={len(rows)}  seed={args.seed}",
        flush=True,
    )
    _print_header(sys.stdout)

    all_results: list[RowTailResult] = []
    for n, u in rows:
        print(f"PROGRESS starting ({n},{u}) ...", flush=True)
        res = probe_row_tail(
            n,
            u,
            max_exact=args.max_exact,
            samples=args.samples,
            rng=rng,
            progress_interval=args.progress_interval,
            output=sys.stdout,
        )
        _print_result(res, sys.stdout)
        all_results.append(res)

    print("\n## Band detail", flush=True)
    for res in all_results:
        _print_band_detail(res, sys.stdout)


if __name__ == "__main__":
    main()
