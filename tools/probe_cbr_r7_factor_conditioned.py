#!/usr/bin/env python3
"""Select factor-rich larger rows and run the targeted CBR-R7 panel."""

from __future__ import annotations

import argparse
import csv
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import (  # noqa: E402
    select_near_critical_row,
)
from tools.probe_cbr_r7_low_height import run_panel  # noqa: E402

MANIFEST_FIELDS = (
    "n",
    "u",
    "z",
    "D_bits",
    "band_start",
    "small_prime_limit",
    "small_factorization",
    "small_factor_product",
    "small_factor_bits",
    "small_factor_fraction_log2",
    "unresolved_cofactor",
    "selected",
    "selection_rank_in_band",
)


@dataclass(frozen=True)
class RowFactorScreen:
    n: int
    u: int
    z: int
    D_bits: int
    band_start: int
    small_prime_limit: int
    small_factorization: str
    small_factor_product: int
    small_factor_bits: float
    small_factor_fraction_log2: float
    unresolved_cofactor: int
    selected: int = 0
    selection_rank_in_band: int | str = ""


def primes_up_to(limit: int) -> tuple[int, ...]:
    """Return every prime at most ``limit`` by an exact sieve."""
    if limit < 2:
        return ()
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for value in range(2, math.isqrt(limit) + 1):
        if sieve[value]:
            sieve[value * value : limit + 1 : value] = b"\x00" * ((limit - value * value) // value + 1)
    return tuple(index for index, is_prime in enumerate(sieve) if is_prime)


def bounded_factorization(value: int, primes: tuple[int, ...]) -> tuple[dict[int, int], int]:
    """Factor only over the declared bounded prime list."""
    if value <= 0:
        raise ValueError("factorization input must be positive")
    remaining = value
    factors: dict[int, int] = {}
    for prime in primes:
        exponent = 0
        while remaining % prime == 0:
            remaining //= prime
            exponent += 1
        if exponent:
            factors[prime] = exponent
    return factors, remaining


def select_factor_conditioned_rows(
    *,
    min_n: int,
    max_n: int,
    band_width: int,
    rows_per_band: int,
    prime_limit: int,
) -> tuple[tuple[RowFactorScreen, ...], tuple[int, ...]]:
    """Select factor-rich rows independently within fixed scale bands."""
    if min_n < 3 or max_n < min_n or band_width <= 0 or rows_per_band <= 0:
        raise ValueError("invalid row-selection range or band parameters")
    primes = primes_up_to(prime_limit)
    screens: list[RowFactorScreen] = []
    for n in range(min_n, max_n + 1):
        _, u = select_near_critical_row(n)
        z = n - u
        denominator = (1 << n) - 3**u
        factors, cofactor = bounded_factorization(denominator, primes)
        small_part = denominator // cofactor
        denominator_log2 = math.log2(denominator)
        small_bits = math.log2(small_part)
        band_start = min_n + ((n - min_n) // band_width) * band_width
        screens.append(
            RowFactorScreen(
                n=n,
                u=u,
                z=z,
                D_bits=denominator.bit_length(),
                band_start=band_start,
                small_prime_limit=prime_limit,
                small_factorization=json.dumps(factors, sort_keys=True),
                small_factor_product=small_part,
                small_factor_bits=small_bits,
                small_factor_fraction_log2=small_bits / denominator_log2,
                unresolved_cofactor=cofactor,
            )
        )

    selected_ranks: dict[int, int] = {}
    for band_start in range(min_n, max_n + 1, band_width):
        band = [screen for screen in screens if screen.band_start == band_start]
        ranked = sorted(
            band,
            key=lambda screen: (
                -screen.small_factor_fraction_log2,
                -screen.small_factor_bits,
                screen.n,
            ),
        )
        for rank, screen in enumerate(ranked[:rows_per_band], start=1):
            selected_ranks[screen.n] = rank

    final = tuple(
        RowFactorScreen(
            **{
                **asdict(screen),
                "selected": int(screen.n in selected_ranks),
                "selection_rank_in_band": selected_ranks.get(screen.n, ""),
            }
        )
        for screen in screens
    )
    targets = tuple(screen.n for screen in final if screen.selected)
    return final, targets


def write_manifest(path: Path, screens: tuple[RowFactorScreen, ...]) -> None:
    """Write the complete exact row screen before sampling begins."""
    if path.exists():
        raise FileExistsError(f"refusing to overwrite {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        for screen in screens:
            writer.writerow(asdict(screen))
            handle.flush()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=301)
    parser.add_argument("--max-n", type=int, default=600)
    parser.add_argument("--band-width", type=int, default=50)
    parser.add_argument("--rows-per-band", type=int, default=4)
    parser.add_argument("--prime-limit", type=int, default=10_000)
    parser.add_argument("--samples-per-class", type=int, default=1_000)
    parser.add_argument("--seed", type=int, default=20260720)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=500)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="cbr_r7_factor_conditioned")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    screens, targets = select_factor_conditioned_rows(
        min_n=args.min_n,
        max_n=args.max_n,
        band_width=args.band_width,
        rows_per_band=args.rows_per_band,
        prime_limit=args.prime_limit,
    )
    manifest_path = args.output_prefix.with_name(args.output_prefix.name + "_row_selection.csv")
    write_manifest(manifest_path, screens)
    for band_start in range(args.min_n, args.max_n + 1, args.band_width):
        chosen = tuple(screen.n for screen in screens if screen.band_start == band_start and screen.selected)
        print(f"[selection] band={band_start} targets={chosen}", flush=True)
    run_panel(
        min_n=args.min_n,
        max_n=args.max_n,
        samples_per_class=args.samples_per_class,
        seed=args.seed,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        targets=targets,
        extra_metadata={
            "selection_manifest": str(manifest_path),
            "selection_method": "top normalized D-part over primes <= limit within fixed bands",
            "selection_band_width": args.band_width,
            "selection_rows_per_band": args.rows_per_band,
            "selection_prime_limit": args.prime_limit,
        },
    )


if __name__ == "__main__":
    main()
