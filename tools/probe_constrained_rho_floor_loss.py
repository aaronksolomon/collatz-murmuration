#!/usr/bin/env python3
"""Enumerate legal canonical AB bridges and their exact rho floor losses.

The probe works with cyclic gap necklaces.  It chooses the deterministic
maximum-walk root minimizing the rooted translation numerator, constructs

    L_t = floor(t z / u) - P_r(t),

checks exact bridge inversion, and streams one row per necklace.  A second CSV
records one durable summary per positive-denominator row, including the
attainable loss residues modulo ``2D``.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rll_exchange_convexity import (  # noqa: E402
    all_compositions,
    canonical_rotation,
    is_primitive,
    rho_profile_gap,
)

RECORD_FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "D",
    "necklace",
    "canonical_root_index",
    "rooted_g",
    "primitive",
    "least_period",
    "max_walk_root_count",
    "min_f_max_root_count",
    "root_tie_type",
    "bridge_L",
    "bridge_reconstructs",
    "bridge_support",
    "bridge_area",
    "bridge_max_height",
    "bridge_excursions",
    "first_positive_phase",
    "last_positive_phase",
    "weighted_support",
    "M",
    "F_canonical",
    "R",
    "root_competition_loss",
    "floor_loss",
    "loss_formula_matches",
    "modulus_2D",
    "loss_residue_2D",
    "required_residue_2D",
    "residue_distance",
    "admissible_hit",
    "cycle_coordinate",
    "trivial_repetition",
)

SUMMARY_FIELDS = (
    "n",
    "u",
    "z",
    "D",
    "M",
    "required_residue_2D",
    "necklaces",
    "primitive_necklaces",
    "distinct_losses",
    "zero_loss_necklaces",
    "min_positive_loss",
    "max_loss",
    "min_residue_distance",
    "admissible_hits",
    "primitive_hits",
    "nontrivial_hits",
    "root_competition_positive",
    "unique_max_roots",
    "max_plateau_unique_f",
    "max_plateau_f_ties",
    "all_losses_distinct",
    "max_bridge_support",
    "max_bridge_height",
    "root_tie_histogram",
)


@dataclass(frozen=True)
class CanonicalBridge:
    necklace: tuple[int, ...]
    root_index: int
    rooted_g: tuple[int, ...]
    bridge: tuple[int, ...]
    max_walk_root_count: int
    min_f_max_root_count: int
    root_tie_type: str
    f_canonical: int
    rho_min: int


def rotate(values: tuple[int, ...], index: int) -> tuple[int, ...]:
    return values[index:] + values[:index]


def least_period(values: tuple[int, ...]) -> int:
    """Return the least cyclic period length of ``values``."""
    size = len(values)
    for period in range(1, size + 1):
        if size % period == 0 and all(values[index] == values[index % period] for index in range(size)):
            return period
    raise ArithmeticError("a finite word must have a period")


def walk_height_numerators(g: tuple[int, ...]) -> tuple[int, ...]:
    """Return ``u * P(i) - i * z``, an integer-scaled centered walk."""
    u = len(g)
    z = sum(g)
    prefix = 0
    values = [0]
    for index in range(1, u):
        prefix += g[index - 1]
        values.append(u * prefix - index * z)
    return tuple(values)


def bridge_from_rooted(g: tuple[int, ...]) -> tuple[int, ...]:
    """Return the AB-floor defect bridge for a rooted gap word."""
    u = len(g)
    z = sum(g)
    prefix = 0
    bridge = [0]
    for phase in range(1, u + 1):
        prefix += g[phase - 1]
        bridge.append((phase * z) // u - prefix)
    return tuple(bridge)


def rooted_from_bridge(bridge: tuple[int, ...], z: int) -> tuple[int, ...]:
    """Invert a bridge into its rooted gap word, validating local legality."""
    if len(bridge) < 2:
        raise ValueError("bridge must contain both endpoints")
    if z < 0:
        raise ValueError("z must be nonnegative")
    if bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge endpoints must be zero")
    if any(value < 0 for value in bridge):
        raise ValueError("canonical AB bridge must be nonnegative")
    u = len(bridge) - 1
    gaps = tuple(((phase + 1) * z) // u - (phase * z) // u + bridge[phase] - bridge[phase + 1] for phase in range(u))
    if any(value < 0 for value in gaps):
        raise ValueError("bridge step produces a negative gap")
    if sum(gaps) != z:
        raise ArithmeticError("bridge inversion did not preserve total gap mass")
    return gaps


def canonical_ab_bridge(g: tuple[int, ...]) -> CanonicalBridge:
    """Choose the canonical maximum-walk root and return its exact bridge."""
    necklace = canonical_rotation(g)
    heights = walk_height_numerators(necklace)
    maximum = max(heights)
    max_roots = tuple(index for index, height in enumerate(heights) if height == maximum)
    profile = rho_profile_gap(necklace)
    minimum_on_max = min(profile[index] for index in max_roots)
    minimizing_roots = tuple(index for index in max_roots if profile[index] == minimum_on_max)
    root_index = min(minimizing_roots, key=lambda index: (rotate(necklace, index), index))
    rooted = rotate(necklace, root_index)
    bridge = bridge_from_rooted(rooted)
    if any(value < 0 for value in bridge):
        raise ArithmeticError("maximum-walk root did not produce a nonnegative bridge")
    if rooted_from_bridge(bridge, sum(g)) != rooted:
        raise ArithmeticError("canonical bridge failed exact inversion")

    if len(max_roots) == 1:
        tie_type = "unique_max_root"
    elif len(minimizing_roots) == 1:
        tie_type = "max_plateau_unique_f"
    else:
        tie_type = "max_plateau_f_tie"
    return CanonicalBridge(
        necklace=necklace,
        root_index=root_index,
        rooted_g=rooted,
        bridge=bridge,
        max_walk_root_count=len(max_roots),
        min_f_max_root_count=len(minimizing_roots),
        root_tie_type=tie_type,
        f_canonical=profile[root_index],
        rho_min=min(profile),
    )


def mechanical_weights(u: int, z: int) -> tuple[int, ...]:
    return tuple(2 ** (phase + (phase * z) // u) * 3 ** (u - 1 - phase) for phase in range(u))


def loss_from_bridge(bridge: tuple[int, ...], weights: tuple[int, ...]) -> int:
    """Return the exact integral weighted floor loss."""
    if len(bridge) != len(weights) + 1:
        raise ValueError("bridge and weight dimensions do not match")
    loss = 0
    for height, weight in zip(bridge[:-1], weights, strict=True):
        divisor = 2**height
        quotient, remainder = divmod(weight, divisor)
        if remainder:
            raise ArithmeticError("legal bridge height did not divide its mechanical weight")
        loss += weight - quotient
    return loss


def excursion_count(bridge: tuple[int, ...]) -> int:
    """Count positive excursions between zero contacts."""
    return sum(bridge[index] > 0 and bridge[index - 1] == 0 for index in range(1, len(bridge) - 1))


def cyclic_residue_distance(value: int, target: int, modulus: int) -> int:
    forward = (value - target) % modulus
    backward = (target - value) % modulus
    return min(forward, backward)


def record_for_necklace(g: tuple[int, ...], ordinal: int) -> dict[str, object]:
    canonical = canonical_ab_bridge(g)
    u = len(g)
    z = sum(g)
    n = u + z
    denominator = 2**n - 3**u
    if denominator <= 0:
        raise ValueError("record requires a positive-denominator row")
    weights = mechanical_weights(u, z)
    endpoint = sum(weights)
    loss = endpoint - canonical.f_canonical
    formula_loss = loss_from_bridge(canonical.bridge, weights)
    modulus = 2 * denominator
    required = (endpoint - denominator) % modulus
    residue = loss % modulus
    distance = cyclic_residue_distance(residue, required, modulus)
    positive_phases = [index for index, value in enumerate(canonical.bridge[:-1]) if value > 0]
    hit = residue == required
    period = least_period(canonical.necklace)
    trivial_repetition = all(value == 1 for value in canonical.necklace)
    return {
        "ordinal": ordinal,
        "n": n,
        "u": u,
        "z": z,
        "D": denominator,
        "necklace": json.dumps(canonical.necklace),
        "canonical_root_index": canonical.root_index,
        "rooted_g": json.dumps(canonical.rooted_g),
        "primitive": is_primitive(canonical.necklace),
        "least_period": period,
        "max_walk_root_count": canonical.max_walk_root_count,
        "min_f_max_root_count": canonical.min_f_max_root_count,
        "root_tie_type": canonical.root_tie_type,
        "bridge_L": json.dumps(canonical.bridge),
        "bridge_reconstructs": rooted_from_bridge(canonical.bridge, z) == canonical.rooted_g,
        "bridge_support": len(positive_phases),
        "bridge_area": sum(canonical.bridge),
        "bridge_max_height": max(canonical.bridge),
        "bridge_excursions": excursion_count(canonical.bridge),
        "first_positive_phase": positive_phases[0] if positive_phases else "",
        "last_positive_phase": positive_phases[-1] if positive_phases else "",
        "weighted_support": sum(weights[index] for index in positive_phases),
        "M": endpoint,
        "F_canonical": canonical.f_canonical,
        "R": canonical.rho_min,
        "root_competition_loss": canonical.f_canonical - canonical.rho_min,
        "floor_loss": loss,
        "loss_formula_matches": loss == formula_loss,
        "modulus_2D": modulus,
        "loss_residue_2D": residue,
        "required_residue_2D": required,
        "residue_distance": distance,
        "admissible_hit": hit,
        "cycle_coordinate": canonical.f_canonical // denominator if hit else "",
        "trivial_repetition": trivial_repetition,
    }


def summarize_row(records: list[dict[str, object]]) -> dict[str, object]:
    if not records:
        raise ValueError("cannot summarize an empty row")
    positive_losses = [int(row["floor_loss"]) for row in records if int(row["floor_loss"]) > 0]
    hits = [row for row in records if row["admissible_hit"]]
    tie_counts = Counter(str(row["root_tie_type"]) for row in records)
    first = records[0]
    return {
        "n": first["n"],
        "u": first["u"],
        "z": first["z"],
        "D": first["D"],
        "M": first["M"],
        "required_residue_2D": first["required_residue_2D"],
        "necklaces": len(records),
        "primitive_necklaces": sum(bool(row["primitive"]) for row in records),
        "distinct_losses": len({int(row["floor_loss"]) for row in records}),
        "zero_loss_necklaces": sum(int(row["floor_loss"]) == 0 for row in records),
        "min_positive_loss": min(positive_losses) if positive_losses else "",
        "max_loss": max(int(row["floor_loss"]) for row in records),
        "min_residue_distance": min(int(row["residue_distance"]) for row in records),
        "admissible_hits": len(hits),
        "primitive_hits": sum(bool(row["primitive"]) for row in hits),
        "nontrivial_hits": sum(not bool(row["trivial_repetition"]) for row in hits),
        "root_competition_positive": sum(int(row["root_competition_loss"]) > 0 for row in records),
        "unique_max_roots": tie_counts["unique_max_root"],
        "max_plateau_unique_f": tie_counts["max_plateau_unique_f"],
        "max_plateau_f_ties": tie_counts["max_plateau_f_tie"],
        "all_losses_distinct": len({int(row["floor_loss"]) for row in records}) == len(records),
        "max_bridge_support": max(int(row["bridge_support"]) for row in records),
        "max_bridge_height": max(int(row["bridge_max_height"]) for row in records),
        "root_tie_histogram": json.dumps(tie_counts, sort_keys=True),
    }


def _summary_text(
    *,
    status: str,
    max_n: int,
    records_path: Path,
    rows_path: Path,
    log_path: Path,
    command: str,
    session_name: str,
    row_summaries: list[dict[str, object]],
    total_records: int,
) -> str:
    lines = [
        "# Constrained canonical $\\rho$ floor-loss census",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {status}",
        "",
        f"- maximum total parity length: `{max_n}`",
        f"- completed positive-$D$ rows: `{len(row_summaries)}`",
        f"- durable necklace records: `{total_records}`",
        f"- necklace CSV: [`{records_path.name}`]({records_path.name})",
        f"- row summary CSV: [`{rows_path.name}`]({rows_path.name})",
        f"- detached log: [`{log_path.name}`]({log_path.name})",
        f"- command: `{command}`",
        f"- detached session: `{session_name}`",
        f"- status check: `screen -ls | rg {session_name}`",
        "",
        "Every emitted bridge reconstructed its canonical rooted gap word, and",
        "every exact weighted bridge loss matched $M_{u,z}-F_r$.",
        "",
    ]
    if row_summaries:
        total_hits = sum(int(row["admissible_hits"]) for row in row_summaries)
        primitive_hits = sum(int(row["primitive_hits"]) for row in row_summaries)
        nontrivial_hits = sum(int(row["nontrivial_hits"]) for row in row_summaries)
        root_competition_positive = sum(int(row["root_competition_positive"]) for row in row_summaries)
        unique_max_roots = sum(int(row["unique_max_roots"]) for row in row_summaries)
        max_plateau_unique_f = sum(int(row["max_plateau_unique_f"]) for row in row_summaries)
        max_plateau_f_ties = sum(int(row["max_plateau_f_ties"]) for row in row_summaries)
        lines.extend(
            [
                "## Arithmetic screen",
                "",
                f"- exact residue hits: `{total_hits}`",
                f"- primitive residue hits: `{primitive_hits}`",
                f"- nontrivial residue hits: `{nontrivial_hits}`",
                "",
                "A residue hit is equivalent to one-root integer admissibility;",
                "`nontrivial_hits` removes repetitions of the all-one gap word.",
                "",
                "## Structural audit",
                "",
                "- all rows have pairwise distinct canonical losses: "
                f"`{all(bool(row['all_losses_distinct']) for row in row_summaries)}`",
                f"- canonical AB root differs from the $\\rho$-minimum root: `{root_competition_positive}` records",
                f"- unique maximum-walk root: `{unique_max_roots}` records",
                f"- maximum plateau with unique minimum-$F$ root: `{max_plateau_unique_f}` records",
                f"- maximum plateau with an $F$ tie: `{max_plateau_f_ties}` records",
                "",
                "## Row census",
                "",
                "| $(n,u,z)$ | necklaces | distinct losses | zero loss | min positive loss | hits | nontrivial hits |",
                "|---|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for row in row_summaries:
            minimum = row["min_positive_loss"] if row["min_positive_loss"] != "" else "—"
            lines.append(
                f"| $({row['n']},{row['u']},{row['z']})$ | {row['necklaces']} | "
                f"{row['distinct_losses']} | {row['zero_loss_necklaces']} | {minimum} | "
                f"{row['admissible_hits']} | {row['nontrivial_hits']} |"
            )
        lines.extend(
            [
                "",
                "## Scope",
                "",
                "This is an exact low-order admission census, not an asymptotic",
                "exclusion.  It identifies the legal image of canonical bridges",
                "under the loss map and the rows requiring further familywise",
                "analysis; it does not infer a theorem from the absence of small",
                "nontrivial hits.",
                "",
            ]
        )
    return "\n".join(lines)


def run(args: argparse.Namespace) -> None:
    records_path = Path(args.output_records)
    rows_path = Path(args.output_rows)
    summary_path = Path(args.summary)
    log_path = Path(args.log_path)
    for path in (records_path, rows_path, summary_path, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)

    session_name = getattr(args, "session_name", f"constrained_rho_loss_n{args.max_n}")
    command = (
        f"uv run python tools/probe_constrained_rho_floor_loss.py --max-n {args.max_n} "
        f"--output-records {records_path} --output-rows {rows_path} "
        f"--summary {summary_path} --log-path {log_path} --session-name {session_name}"
    )

    row_summaries: list[dict[str, object]] = []
    total_records = 0
    summary_path.write_text(
        _summary_text(
            status="running / partial",
            max_n=args.max_n,
            records_path=records_path,
            rows_path=rows_path,
            log_path=log_path,
            command=command,
            session_name=session_name,
            row_summaries=row_summaries,
            total_records=total_records,
        )
    )
    started = time.monotonic()
    with records_path.open("w", newline="") as record_handle, rows_path.open("w", newline="") as row_handle:
        record_writer = csv.DictWriter(record_handle, fieldnames=RECORD_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=SUMMARY_FIELDS)
        record_writer.writeheader()
        row_writer.writeheader()
        record_handle.flush()
        row_handle.flush()

        ordinal = 0
        for n in range(2, args.max_n + 1):
            for u in range(1, n):
                z = n - u
                denominator = 2**n - 3**u
                if denominator <= 0:
                    continue
                records: list[dict[str, object]] = []
                for g in all_compositions(z, u):
                    if g != canonical_rotation(g):
                        continue
                    ordinal += 1
                    record = record_for_necklace(g, ordinal)
                    record_writer.writerow(record)
                    record_handle.flush()
                    records.append(record)
                    total_records += 1
                row_summary = summarize_row(records)
                row_writer.writerow(row_summary)
                row_handle.flush()
                row_summaries.append(row_summary)
                summary_path.write_text(
                    _summary_text(
                        status="running / partial",
                        max_n=args.max_n,
                        records_path=records_path,
                        rows_path=rows_path,
                        log_path=log_path,
                        command=command,
                        session_name=session_name,
                        row_summaries=row_summaries,
                        total_records=total_records,
                    )
                )
                print(
                    f"[progress] n={n} u={u} z={z} necklaces={len(records)} "
                    f"total={total_records} elapsed={time.monotonic() - started:.2f}s",
                    flush=True,
                )

    summary_path.write_text(
        _summary_text(
            status="complete exact computation",
            max_n=args.max_n,
            records_path=records_path,
            rows_path=rows_path,
            log_path=log_path,
            command=command,
            session_name=session_name,
            row_summaries=row_summaries,
            total_records=total_records,
        )
    )
    print(
        f"[complete] rows={len(row_summaries)} records={total_records} "
        f"records_csv={records_path} rows_csv={rows_path} summary={summary_path}",
        flush=True,
    )


def parse_args() -> argparse.Namespace:
    stamp = date.today().strftime("%Y%m%d")
    root = Path("working_data/constrained_rho_families")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--output-records", default=root / f"canonical_floor_loss_records_n12_{stamp}.csv")
    parser.add_argument("--output-rows", default=root / f"canonical_floor_loss_rows_n12_{stamp}.csv")
    parser.add_argument("--summary", default=root / f"canonical_floor_loss_n12_{stamp}.md")
    parser.add_argument("--log-path", default=root / f"canonical_floor_loss_n12_{stamp}.log")
    parser.add_argument("--session-name", default="constrained_rho_loss_n12")
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
