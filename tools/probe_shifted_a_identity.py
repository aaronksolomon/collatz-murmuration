#!/usr/bin/env python3
"""Verify shifted-root A-difference identities mechanically.

This probe checks the displayed formula for

    A_i - 2^p A_{i+a},  p = P_i(a),

against direct computation over small gap necklaces.  It also checks the
natural coefficient correction produced by reindexing:

    1 - (3/2)^a

instead of the displayed

    1 - 3^a / 4^a.

The output is intentionally small and streaming; any formula failure is printed
immediately and recorded in the markdown summary.
"""

from __future__ import annotations

import argparse
import csv
import random
import time
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_local_ladder_chain_charging import all_A_values, all_necklaces  # noqa: E402


@dataclass(frozen=True)
class IdentityCheck:
    u: int
    z: int
    g: tuple[int, ...]
    root: int
    shift: int
    direct: int
    displayed: Fraction
    corrected: Fraction

    @property
    def displayed_ok(self) -> bool:
        return self.displayed == self.direct

    @property
    def corrected_ok(self) -> bool:
        return self.corrected == self.direct


def rotated_prefixes(g: tuple[int, ...], root: int) -> list[int]:
    u = len(g)
    prefixes = [0] * (u + 1)
    for t in range(u):
        prefixes[t + 1] = prefixes[t] + g[(root + t) % u]
    return prefixes


def shifted_a_direct(g: tuple[int, ...], root: int, shift: int) -> int:
    values = all_A_values(g)
    p = rotated_prefixes(g, root)[shift]
    return values[root] - (2**p) * values[(root + shift) % len(g)]


def shifted_a_displayed_formula(g: tuple[int, ...], root: int, shift: int) -> Fraction:
    """Formula as currently displayed in the note."""
    u = len(g)
    z = sum(g)
    prefixes = rotated_prefixes(g, root)
    first = sum(2 ** (t + prefixes[t]) * 3 ** (u - 1 - t) for t in range(1, shift + 1))
    coeff = Fraction(1, 1) - Fraction(3**shift, 2 ** (2 * shift))
    middle = sum(Fraction(2 ** (t + prefixes[t]) * 3 ** (u - 1 - t)) * coeff for t in range(shift + 1, u))
    endpoint = 2 ** (u - shift + z) * 3 ** (shift - 1)
    wrap = (2 ** (u - shift + z)) * sum(2 ** (t + prefixes[t]) * 3 ** (shift - 1 - t) for t in range(1, shift))
    return Fraction(first, 1) + middle - endpoint - wrap


def shifted_a_corrected_formula(g: tuple[int, ...], root: int, shift: int) -> Fraction:
    """Same formula with the reindexed coefficient 1 - (3/2)^a."""
    u = len(g)
    z = sum(g)
    prefixes = rotated_prefixes(g, root)
    first = sum(2 ** (t + prefixes[t]) * 3 ** (u - 1 - t) for t in range(1, shift + 1))
    coeff = Fraction(1, 1) - Fraction(3**shift, 2**shift)
    middle = sum(Fraction(2 ** (t + prefixes[t]) * 3 ** (u - 1 - t)) * coeff for t in range(shift + 1, u))
    endpoint = 2 ** (u - shift + z) * 3 ** (shift - 1)
    wrap = (2 ** (u - shift + z)) * sum(2 ** (t + prefixes[t]) * 3 ** (shift - 1 - t) for t in range(1, shift))
    return Fraction(first, 1) + middle - endpoint - wrap


def check_identity(g: tuple[int, ...], root: int, shift: int) -> IdentityCheck:
    return IdentityCheck(
        u=len(g),
        z=sum(g),
        g=g,
        root=root,
        shift=shift,
        direct=shifted_a_direct(g, root, shift),
        displayed=shifted_a_displayed_formula(g, root, shift),
        corrected=shifted_a_corrected_formula(g, root, shift),
    )


def iter_cases(max_uz: int, samples: int, seed: int) -> Iterable[tuple[int, int, tuple[int, ...], int, int]]:
    rng = random.Random(seed)
    emitted = 0
    for uz in range(4, max_uz + 1):
        for u in range(2, uz):
            z = uz - u
            if z <= 0 or 2 ** (u + z) <= 3**u:
                continue
            for g in all_necklaces(u, z):
                for root in range(u):
                    for shift in range(1, u):
                        if samples and emitted >= samples:
                            return
                        if samples and rng.random() > 0.35:
                            continue
                        emitted += 1
                        yield u, z, g, root, shift


def _fmt(value: Fraction | int) -> str:
    if isinstance(value, int) or value.denominator == 1:
        return str(int(value))
    return f"{value.numerator}/{value.denominator}"


def write_failures_csv(failures: list[IdentityCheck], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "u",
                "z",
                "g",
                "root",
                "shift",
                "direct",
                "displayed",
                "corrected",
                "displayed_ok",
                "corrected_ok",
            ],
        )
        writer.writeheader()
        for item in failures:
            writer.writerow(
                {
                    "u": item.u,
                    "z": item.z,
                    "g": list(item.g),
                    "root": item.root,
                    "shift": item.shift,
                    "direct": item.direct,
                    "displayed": _fmt(item.displayed),
                    "corrected": _fmt(item.corrected),
                    "displayed_ok": int(item.displayed_ok),
                    "corrected_ok": int(item.corrected_ok),
                }
            )


def write_markdown(
    *,
    path: Path,
    max_uz: int,
    samples: int,
    checked: int,
    displayed_failures: int,
    corrected_failures: int,
    first_displayed_failure: IdentityCheck | None,
    first_corrected_failure: IdentityCheck | None,
    elapsed: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Shifted A Identity Verification",
        "",
        f"Generated: {date.today()}",
        "",
        f"- `max_uz`: `{max_uz}`",
        f"- `samples`: `{samples}` (`0` means exhaustive over this range)",
        f"- cases checked: `{checked}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- displayed formula failures: `{displayed_failures}`",
        f"- corrected coefficient failures: `{corrected_failures}`",
        "",
    ]
    if first_displayed_failure is not None:
        item = first_displayed_failure
        lines.extend(
            [
                "## First Displayed-Formula Failure",
                "",
                f"- row: `({item.u},{item.z})`",
                f"- gap necklace: `{list(item.g)}`",
                f"- root: `{item.root}`",
                f"- shift: `{item.shift}`",
                f"- direct: `{item.direct}`",
                f"- displayed: `{_fmt(item.displayed)}`",
                f"- corrected: `{_fmt(item.corrected)}`",
                "",
            ]
        )
    if first_corrected_failure is not None:
        item = first_corrected_failure
        lines.extend(
            [
                "## First Corrected-Formula Failure",
                "",
                f"- row: `({item.u},{item.z})`",
                f"- gap necklace: `{list(item.g)}`",
                f"- root: `{item.root}`",
                f"- shift: `{item.shift}`",
                f"- direct: `{item.direct}`",
                f"- corrected: `{_fmt(item.corrected)}`",
                "",
            ]
        )
    lines.extend(
        [
            "## Interpretation",
            "",
            "The displayed formula is expected to be fragile around the reindexed "
            "middle coefficient.  A displayed failure paired with no corrected "
            "failure indicates that the coefficient should be `1-(3/2)^a` in "
            "the middle term.",
        ]
    )
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Verify shifted A-difference identity")
    parser.add_argument("--max-uz", type=int, default=10)
    parser.add_argument("--samples", type=int, default=0, help="0 means exhaustive")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--progress-interval", type=int, default=1000)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/shifted_a_identity_failures_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/shifted_a_identity_{today}.md"),
    )
    args = parser.parse_args()

    start = time.monotonic()
    print(
        f"Shifted-A identity verification: max_uz={args.max_uz} samples={args.samples}",
        flush=True,
    )
    checked = 0
    displayed_failures = 0
    corrected_failures = 0
    first_displayed_failure: IdentityCheck | None = None
    first_corrected_failure: IdentityCheck | None = None
    failure_rows: list[IdentityCheck] = []

    for _u, _z, g, root, shift in iter_cases(args.max_uz, args.samples, args.seed):
        checked += 1
        item = check_identity(g, root, shift)
        if not item.displayed_ok:
            displayed_failures += 1
            first_displayed_failure = first_displayed_failure or item
            failure_rows.append(item)
        if not item.corrected_ok:
            corrected_failures += 1
            first_corrected_failure = first_corrected_failure or item
            if item.displayed_ok:
                failure_rows.append(item)
        if checked % args.progress_interval == 0:
            print(
                f"PROGRESS checked={checked} displayed_failures={displayed_failures} "
                f"corrected_failures={corrected_failures}",
                flush=True,
            )

    elapsed = time.monotonic() - start
    write_failures_csv(failure_rows, args.output_csv)
    write_markdown(
        path=args.output_md,
        max_uz=args.max_uz,
        samples=args.samples,
        checked=checked,
        displayed_failures=displayed_failures,
        corrected_failures=corrected_failures,
        first_displayed_failure=first_displayed_failure,
        first_corrected_failure=first_corrected_failure,
        elapsed=elapsed,
    )
    print("=" * 72, flush=True)
    print(f"Cases checked:              {checked}", flush=True)
    print(f"Displayed formula failures: {displayed_failures}", flush=True)
    print(f"Corrected formula failures: {corrected_failures}", flush=True)
    print(f"Elapsed seconds:            {elapsed:.3f}", flush=True)
    print(f"Wrote CSV:                  {args.output_csv}", flush=True)
    print(f"Wrote markdown:             {args.output_md}", flush=True)


if __name__ == "__main__":
    main()
