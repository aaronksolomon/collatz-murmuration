#!/usr/bin/env python3
"""Extract and factor the lowest-loss primitive canonical AB bridges.

Input is the streaming necklace census produced by
``probe_constrained_rho_floor_loss.py``.  The extractor writes the lowest
positive primitive losses in each row as soon as that row is complete, with
exact monomial terms, bridge templates, gap perturbations, and residue
distance.  A second CSV groups the emitted templates.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

TOP_FIELDS = (
    "n",
    "u",
    "z",
    "D",
    "rank",
    "necklace",
    "rooted_g",
    "bridge_L",
    "template_shape",
    "support_phases",
    "support_offsets",
    "excursion_shapes",
    "bridge_support",
    "bridge_area",
    "bridge_max_height",
    "bridge_excursions",
    "single_unit_spike",
    "mechanical_g",
    "gap_delta",
    "loss",
    "loss_terms",
    "loss_terms_match",
    "loss_v2",
    "loss_v3",
    "loss_core",
    "M",
    "loss_over_M",
    "loss_residue_2D",
    "required_residue_2D",
    "residue_distance",
    "residue_distance_over_D",
    "ab_strip",
    "root_competition_loss",
)

FAMILY_FIELDS = (
    "scope",
    "template_shape",
    "emitted_records",
    "row_count",
    "rank1_count",
    "min_n",
    "max_n",
    "bridge_support",
    "bridge_area",
    "bridge_max_height",
    "bridge_excursions",
    "single_unit_spike",
)


def valuation(value: int, prime: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def mechanical_gaps(u: int, z: int) -> tuple[int, ...]:
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def positive_excursions(bridge: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    excursions: list[tuple[int, ...]] = []
    current: list[int] = []
    for height in bridge[1:-1]:
        if height > 0:
            current.append(height)
        elif current:
            excursions.append(tuple(current))
            current = []
    if current:
        excursions.append(tuple(current))
    return tuple(excursions)


def exact_loss_terms(bridge: tuple[int, ...], u: int, z: int) -> tuple[dict[str, int], ...]:
    """Return monomial terms ``(2^h-1) 2^a 3^b`` in the exact loss."""
    terms: list[dict[str, int]] = []
    for phase, height in enumerate(bridge[:-1]):
        if height == 0:
            continue
        two_exponent = phase + (phase * z) // u - height
        if two_exponent < 0:
            raise ArithmeticError("legal bridge produced a negative power of two")
        odd_factor = 2**height - 1
        three_exponent = u - 1 - phase
        value = odd_factor * 2**two_exponent * 3**three_exponent
        terms.append(
            {
                "phase": phase,
                "height": height,
                "odd_factor": odd_factor,
                "two_exponent": two_exponent,
                "three_exponent": three_exponent,
                "value": value,
            }
        )
    return tuple(terms)


def enrich(row: dict[str, str], rank: int) -> dict[str, object]:
    u = int(row["u"])
    z = int(row["z"])
    bridge = tuple(json.loads(row["bridge_L"]))
    rooted = tuple(json.loads(row["rooted_g"]))
    support = tuple(index for index, height in enumerate(bridge[:-1]) if height > 0)
    if not support:
        raise ValueError("low-loss extractor requires positive loss support")
    first = support[0]
    last = support[-1]
    shape = bridge[first : last + 1]
    terms = exact_loss_terms(bridge, u, z)
    loss = int(row["floor_loss"])
    v2 = valuation(loss, 2)
    v3 = valuation(loss, 3)
    mechanical = mechanical_gaps(u, z)
    delta = tuple(value - baseline for value, baseline in zip(rooted, mechanical, strict=True))
    endpoint = int(row["M"])
    denominator = int(row["D"])
    return {
        "n": row["n"],
        "u": u,
        "z": z,
        "D": denominator,
        "rank": rank,
        "necklace": row["necklace"],
        "rooted_g": row["rooted_g"],
        "bridge_L": row["bridge_L"],
        "template_shape": json.dumps(shape),
        "support_phases": json.dumps(support),
        "support_offsets": json.dumps(tuple(index - first for index in support)),
        "excursion_shapes": json.dumps(positive_excursions(bridge)),
        "bridge_support": len(support),
        "bridge_area": sum(bridge),
        "bridge_max_height": max(bridge),
        "bridge_excursions": len(positive_excursions(bridge)),
        "single_unit_spike": len(support) == 1 and bridge[first] == 1,
        "mechanical_g": json.dumps(mechanical),
        "gap_delta": json.dumps(delta),
        "loss": loss,
        "loss_terms": json.dumps(terms, sort_keys=True),
        "loss_terms_match": sum(term["value"] for term in terms) == loss,
        "loss_v2": v2,
        "loss_v3": v3,
        "loss_core": loss // (2**v2 * 3**v3),
        "M": endpoint,
        "loss_over_M": f"{loss}/{endpoint}",
        "loss_residue_2D": row["loss_residue_2D"],
        "required_residue_2D": row["required_residue_2D"],
        "residue_distance": row["residue_distance"],
        "residue_distance_over_D": f"{row['residue_distance']}/{denominator}",
        "ab_strip": z <= u < 2 * z,
        "root_competition_loss": row["root_competition_loss"],
    }


def row_key(row: dict[str, str]) -> tuple[int, int, int]:
    return int(row["n"]), int(row["u"]), int(row["z"])


def summarize_families(records: list[dict[str, object]]) -> list[dict[str, object]]:
    output: list[dict[str, object]] = []
    scopes = {
        "all_positive_D": records,
        "ab_strip": [row for row in records if row["ab_strip"]],
        "ab_strip_n_ge_12": [row for row in records if row["ab_strip"] and int(row["n"]) >= 12],
    }
    for scope, scoped in scopes.items():
        groups: dict[str, list[dict[str, object]]] = defaultdict(list)
        for row in scoped:
            groups[str(row["template_shape"])].append(row)
        for shape, family in groups.items():
            sample = family[0]
            output.append(
                {
                    "scope": scope,
                    "template_shape": shape,
                    "emitted_records": len(family),
                    "row_count": len({(row["n"], row["u"], row["z"]) for row in family}),
                    "rank1_count": sum(int(row["rank"]) == 1 for row in family),
                    "min_n": min(int(row["n"]) for row in family),
                    "max_n": max(int(row["n"]) for row in family),
                    "bridge_support": sample["bridge_support"],
                    "bridge_area": sample["bridge_area"],
                    "bridge_max_height": sample["bridge_max_height"],
                    "bridge_excursions": sample["bridge_excursions"],
                    "single_unit_spike": sample["single_unit_spike"],
                }
            )
    return sorted(
        output,
        key=lambda row: (str(row["scope"]), -int(row["emitted_records"]), str(row["template_shape"])),
    )


def _scope_lines(name: str, records: list[dict[str, object]]) -> list[str]:
    if not records:
        return [f"- {name}: no records"]
    rank_one = [row for row in records if int(row["rank"]) == 1]
    return [
        f"- {name}: `{len(records)}` emitted records",
        "- rank-one rows with a single unit spike: "
        f"`{sum(bool(row['single_unit_spike']) for row in rank_one)}/{len(rank_one)}`",
        f"- single unit spikes: `{sum(bool(row['single_unit_spike']) for row in records)}/{len(records)}`",
        f"- binary-height bridges: `{sum(int(row['bridge_max_height']) == 1 for row in records)}/{len(records)}`",
        f"- one-excursion bridges: `{sum(int(row['bridge_excursions']) == 1 for row in records)}/{len(records)}`",
    ]


def summary_text(
    *,
    status: str,
    source: Path,
    top_path: Path,
    family_path: Path,
    log_path: Path,
    session_name: str,
    top_k: int,
    completed_rows: int,
    records: list[dict[str, object]],
) -> str:
    ab = [row for row in records if row["ab_strip"]]
    ab_large = [row for row in ab if int(row["n"]) >= 12]
    lines = [
        "# Constrained canonical $\\rho$ low-loss templates",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {status}",
        "",
        f"- source: [`{source.name}`]({source.name})",
        f"- top records: [`{top_path.name}`]({top_path.name})",
        f"- family summary: [`{family_path.name}`]({family_path.name})",
        f"- detached log: [`{log_path.name}`]({log_path.name})",
        f"- detached session: `{session_name}`",
        f"- status check: `screen -ls | rg {session_name}`",
        f"- lowest positive primitive records retained per row: `{top_k}`",
        f"- completed rows with a positive primitive loss: `{completed_rows}`",
        f"- durable top records: `{len(records)}`",
        "",
        "Every emitted loss equals the sum of its exact factored monomial terms.",
        "",
        "## Template concentration",
        "",
    ]
    lines.extend(_scope_lines("all positive-$D$ rows", records))
    lines.append("")
    lines.extend(_scope_lines("IA AB strip", ab))
    lines.append("")
    lines.extend(_scope_lines("IA AB strip with $n\\ge12$", ab_large))
    if records:
        shape_counts = Counter(str(row["template_shape"]) for row in ab_large)
        lines.extend(
            [
                "",
                "## Leading AB-strip shapes for $n\\ge12$",
                "",
                "| trimmed bridge shape | top-five occurrences |",
                "|---|---:|",
            ]
        )
        for shape, count in shape_counts.most_common(12):
            lines.append(f"| `{shape}` | {count} |")
        lines.extend(
            [
                "",
                "A single unit spike at phase $p$ has the exact formula",
                "",
                "```math",
                "\\mathcal D_{\\mathrm{AB}}=\\frac{c_p}{2}",
                "=2^{p+\\lfloor pz/u\\rfloor-1}3^{u-1-p}.",
                "```",
                "",
                "Its rooted gap word differs from the mechanical increments only by",
                "moving one unit across the boundary of phase $p$.",
                "",
                "## Scope",
                "",
                "This panel ranks by absolute loss within each row.  Template",
                "concentration is certified only over the stated finite range;",
                "the monomial formulas themselves are exact for every emitted bridge.",
                "",
            ]
        )
    return "\n".join(lines)


def run(args: argparse.Namespace) -> None:
    source = Path(args.input)
    top_path = Path(args.output_top)
    family_path = Path(args.output_families)
    summary_path = Path(args.summary)
    log_path = Path(args.log_path)
    session_name = args.session_name
    for path in (top_path, family_path, summary_path, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)

    emitted: list[dict[str, object]] = []
    completed_rows = 0
    started = time.monotonic()
    summary_path.write_text(
        summary_text(
            status="running / partial",
            source=source,
            top_path=top_path,
            family_path=family_path,
            log_path=log_path,
            session_name=session_name,
            top_k=args.top_k,
            completed_rows=completed_rows,
            records=emitted,
        )
    )

    with source.open(newline="") as input_handle, top_path.open("w", newline="") as top_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(top_handle, fieldnames=TOP_FIELDS)
        writer.writeheader()
        top_handle.flush()
        current_key: tuple[int, int, int] | None = None
        current: list[dict[str, str]] = []

        def flush_row() -> None:
            nonlocal completed_rows
            candidates = [row for row in current if row["primitive"] == "True" and int(row["floor_loss"]) > 0]
            if not candidates:
                return
            selected = sorted(candidates, key=lambda row: int(row["floor_loss"]))[: args.top_k]
            for rank, row in enumerate(selected, start=1):
                enriched = enrich(row, rank)
                if not enriched["loss_terms_match"]:
                    raise ArithmeticError("factored loss terms did not reproduce exact loss")
                writer.writerow(enriched)
                top_handle.flush()
                emitted.append(enriched)
            completed_rows += 1
            summary_path.write_text(
                summary_text(
                    status="running / partial",
                    source=source,
                    top_path=top_path,
                    family_path=family_path,
                    log_path=log_path,
                    session_name=session_name,
                    top_k=args.top_k,
                    completed_rows=completed_rows,
                    records=emitted,
                )
            )
            print(
                f"[progress] row={current_key} selected={len(selected)} "
                f"rows={completed_rows} emitted={len(emitted)} "
                f"elapsed={time.monotonic() - started:.2f}s",
                flush=True,
            )

        for row in reader:
            key = row_key(row)
            if current_key is not None and key != current_key:
                flush_row()
                current = []
            current_key = key
            current.append(row)
        if current_key is not None:
            flush_row()

    families = summarize_families(emitted)
    with family_path.open("w", newline="") as family_handle:
        writer = csv.DictWriter(family_handle, fieldnames=FAMILY_FIELDS)
        writer.writeheader()
        for family in families:
            writer.writerow(family)
            family_handle.flush()
    summary_path.write_text(
        summary_text(
            status="complete exact computation",
            source=source,
            top_path=top_path,
            family_path=family_path,
            log_path=log_path,
            session_name=session_name,
            top_k=args.top_k,
            completed_rows=completed_rows,
            records=emitted,
        )
    )
    print(
        f"[complete] rows={completed_rows} emitted={len(emitted)} families={len(families)} summary={summary_path}",
        flush=True,
    )


def parse_args() -> argparse.Namespace:
    stamp = date.today().strftime("%Y%m%d")
    root = Path("working_data/constrained_rho_families")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default=root / f"canonical_floor_loss_records_n18_{stamp}.csv")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--output-top", default=root / f"low_loss_top5_n18_{stamp}.csv")
    parser.add_argument("--output-families", default=root / f"low_loss_families_n18_{stamp}.csv")
    parser.add_argument("--summary", default=root / f"low_loss_templates_n18_{stamp}.md")
    parser.add_argument("--log-path", default=root / f"low_loss_templates_n18_{stamp}.log")
    parser.add_argument("--session-name", default="constrained_rho_low_loss_n18")
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
