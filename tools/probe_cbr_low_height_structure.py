#!/usr/bin/env python3
"""Enrich positive CBR low-height residuals with span and chord structure."""

from __future__ import annotations

import argparse
import csv
import json
import math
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

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_central_bridge_falsification import boundary_polynomial  # noqa: E402

BRIDGE_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "z",
    "class",
    "M_height",
    "K",
    "repayment_content_gcd_D",
    "edge_count",
    "short_pair_edges",
    "max_span",
    "layer_intervals",
    "resonant_layer_intervals",
    "shared_prime_count",
    "shared_primes_all_explained",
    "min_increment_ratio_numerator",
    "min_increment_ratio_denominator",
    "min_increment_log_discrepancy",
    "max_increment_ratio_numerator",
    "max_increment_ratio_denominator",
    "max_increment_log_discrepancy",
    "max_abs_increment_log_discrepancy",
    "closure_log_error",
    "all_checks_ok",
)

EDGE_TYPE_FIELDS = (
    "m_i",
    "m_next",
    "nu_i",
    "alpha_i",
    "source_q",
    "source_type",
    "edge_count",
    "bridge_count",
)

PRIME_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "prime",
    "explained_by_actual_chord",
    "matching_lengths",
    "matching_layers",
)


@dataclass(frozen=True)
class InputPanel:
    """One completed CBR-R7 panel and its durable artifacts."""

    label: str
    prefix: Path


def distinct_prime_factors(value: int) -> tuple[int, ...]:
    """Return the distinct prime factors of a positive integer."""
    if value < 1:
        raise ValueError("value must be positive")
    factors: list[int] = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        factors.append(value)
    return tuple(factors)


def linear_intervals(indicator: tuple[bool, ...]) -> tuple[tuple[int, int], ...]:
    """Return maximal ordinary-order true intervals; index zero must be false."""
    if not indicator or indicator[0]:
        raise ValueError("a bridge layer must be nonempty in width and false at index zero")
    intervals: list[tuple[int, int]] = []
    start: int | None = None
    for index, active in enumerate(indicator):
        if active and start is None:
            start = index
        elif not active and start is not None:
            intervals.append((start, index - 1))
            start = None
    if start is not None:
        intervals.append((start, len(indicator) - 1))
    return tuple(intervals)


def source_type(*, exponent: int, heights: tuple[int, ...]) -> str:
    """Classify one canonical boundary source by its height transition."""
    if exponent == 0:
        return "anchor"
    boundary_index = len(heights) - exponent
    return f"h{heights[boundary_index - 1]}_to_h{heights[boundary_index]}"


def contracted_circuit(
    *,
    coefficients: tuple[int, ...],
    response_product: tuple[int, ...],
    heights: tuple[int, ...],
    n: int,
    u: int,
    z: int,
) -> tuple[list[dict[str, object]], bool]:
    """Return the exact CBR-R9 circuit scaled by D and its validation flag."""
    if len(coefficients) != u or len(response_product) != u or len(heights) != u:
        raise ValueError("coefficient, response, and height vectors must have length u")
    denominator = (1 << n) - 3**u
    increments = mechanical_increments(u, z)
    ordered_q = tuple(coefficients[(time * z) % u] for time in range(u))
    ordered_response = tuple(response_product[(time * z) % u] for time in range(u))
    positions = tuple(index for index, value in enumerate(ordered_q) if value)
    if not positions:
        raise ValueError("contracted circuit needs at least one source")

    spans = tuple((positions[(i + 1) % len(positions)] - positions[i]) % u for i in range(len(positions)))
    if any(span <= 0 for span in spans) or sum(spans) != u:
        raise ValueError("invalid cyclic source spans")

    amplitudes: list[int] = []
    valid = True
    for position, span in zip(positions, spans, strict=True):
        divisor = 3 ** (span - 1)
        value = ordered_response[position]
        if value % divisor:
            valid = False
        amplitudes.append(value // divisor)

    edges: list[dict[str, object]] = []
    for index, position in enumerate(positions):
        next_index = (index + 1) % len(positions)
        next_position = positions[next_index]
        span = spans[index]
        next_span = spans[next_index]
        nu = sum(increments[(position + offset) % u] for offset in range(span))
        alpha = span + nu
        source_q = ordered_q[next_position]
        left = (1 << alpha) * amplitudes[index]
        factor_denominator = 3**next_span * amplitudes[next_index]
        factor_numerator = factor_denominator + denominator * source_q
        identity_ok = left - factor_denominator == denominator * source_q
        factor_ok = factor_numerator == left and factor_numerator > 0 and factor_denominator > 0
        valid = valid and identity_ok and factor_ok
        exponent = (next_position * z) % u
        edges.append(
            {
                "s_i": position,
                "s_next": next_position,
                "m_i": span,
                "m_next": next_span,
                "nu_i": nu,
                "alpha_i": alpha,
                "source_exponent": exponent,
                "source_q": source_q,
                "source_type": source_type(exponent=exponent, heights=heights),
                "short_pair": int(span <= 3 and next_span <= 3),
                "factor_numerator": factor_numerator,
                "factor_denominator": factor_denominator,
                "identity_ok": int(identity_ok and factor_ok),
            }
        )

    valid = valid and sum(edge["alpha_i"] for edge in edges) == n
    valid = valid and sum(edge["m_i"] for edge in edges) == u
    closure_log = math.fsum(
        math.log2(int(edge["factor_numerator"])) - math.log2(int(edge["factor_denominator"])) for edge in edges
    )
    closure_error = closure_log - (n - u * math.log2(3))
    valid = valid and abs(closure_error) < 1e-10
    return edges, valid


def layer_chords(*, heights: tuple[int, ...], n: int, u: int, z: int) -> tuple[list[dict[str, object]], bool]:
    """Return exact CBR-R10 data for every low-height layer interval."""
    denominator = (1 << n) - 3**u
    inverse_z = pow(z, -1, u)
    chords: list[dict[str, object]] = []
    valid = True
    for layer in range(1, max(heights) + 1):
        indicator = tuple(height >= layer for height in heights)
        weight = 1 << (max(heights) - layer)
        for start, end in linear_intervals(indicator):
            length = end - start + 1
            knight_steps = (length * inverse_z) % u
            exponent = (n * knight_steps - length) // u
            chord_determinant = (1 << exponent) - 3**knight_steps
            chord_gcd = math.gcd(denominator, chord_determinant)
            resonance_bound = math.gcd((1 << length) - 1, 3**length - 1)
            resonance_ok = resonance_bound % chord_gcd == 0
            valid = valid and resonance_ok
            chords.append(
                {
                    "layer": layer,
                    "weight": weight,
                    "start": start,
                    "end": end,
                    "length": length,
                    "j_ch": knight_steps,
                    "N_ch": exponent,
                    "D_ch": chord_determinant,
                    "gcd_D_D_ch": chord_gcd,
                    "resonance_bound": resonance_bound,
                    "resonance_ok": int(resonance_ok),
                }
            )
    return chords, valid


def increment_summary(scaled_u: tuple[int, ...], *, n: int, u: int) -> dict[str, object]:
    """Return exact adjacent-ratio extrema and floating log discrepancies."""
    if len(scaled_u) != u or any(value <= 0 for value in scaled_u):
        raise ValueError("positive scaled inverse-boundary vector required")
    epsilon = n - u * math.log2(3)
    candidates: list[tuple[int, int, float]] = []
    for index, value in enumerate(scaled_u):
        next_value = scaled_u[index + 1] if index + 1 < u else 2 * scaled_u[0]
        delta = next_value - value
        discrepancy = math.log2(next_value / value) - 1 / u
        candidates.append((delta, value, discrepancy))
    minimum = min(candidates, key=lambda item: item[0] / item[1])
    maximum = max(candidates, key=lambda item: item[0] / item[1])
    max_abs = max(abs(item[2]) for item in candidates)
    return {
        "min_numerator": minimum[0],
        "min_denominator": minimum[1],
        "min_discrepancy": minimum[2],
        "max_numerator": maximum[0],
        "max_denominator": maximum[1],
        "max_discrepancy": maximum[2],
        "max_abs_discrepancy": max_abs,
        "bound_ok": max_abs < epsilon,
    }


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_edge_types(path: Path, counts: Counter[tuple[object, ...]], bridges: Counter[tuple[object, ...]]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=EDGE_TYPE_FIELDS)
        writer.writeheader()
        for key, count in counts.most_common():
            writer.writerow(
                dict(zip(EDGE_TYPE_FIELDS[:6], key, strict=True)) | {"edge_count": count, "bridge_count": bridges[key]}
            )
    temporary.replace(path)


def _summary_text(metadata: dict[str, object], edge_counts: Counter[tuple[object, ...]]) -> str:
    circuit_name = Path(str(metadata["circuit_path"])).name
    chord_name = Path(str(metadata["chord_path"])).name
    edge_type_name = Path(str(metadata["edge_type_path"])).name
    prime_name = Path(str(metadata["prime_path"])).name
    lines = [
        "# CBR Low-Height Structural Enrichment",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {metadata['status']}",
        "",
        f"- positive bridges processed: `{metadata['bridges_processed']}`",
        f"- contracted edges: `{metadata['edges']}`",
        f"- short edge pairs: `{metadata['short_pair_edges']}`",
        f"- layer intervals: `{metadata['layer_intervals']}`",
        f"- resonant layer intervals: `{metadata['resonant_layer_intervals']}`",
        f"- shared prime checks: `{metadata['shared_prime_checks']}`",
        f"- unexplained shared primes: `{metadata['unexplained_shared_primes']}`",
        f"- identity failures: `{metadata['failures']}`",
        f"- bridge summary: [`{Path(str(metadata['bridge_path'])).name}`]({Path(str(metadata['bridge_path'])).name})",
        f"- exact circuits: [`{circuit_name}`]({circuit_name})",
        f"- exact layer chords: [`{chord_name}`]({chord_name})",
        f"- edge-type counts: [`{edge_type_name}`]({edge_type_name})",
        f"- shared-prime checks: [`{prime_name}`]({prime_name})",
        f"- witnesses: [`{Path(str(metadata['witness_path'])).name}`]({Path(str(metadata['witness_path'])).name})",
        f"- metadata: [`{Path(str(metadata['metadata_path'])).name}`]({Path(str(metadata['metadata_path'])).name})",
        f"- command: `{metadata['command']}`",
        f"- detached session: `{metadata['session_name']}`",
        f"- status check: `screen -ls | rg {metadata['session_name']}`",
        "",
        "## Most Frequent Transition Types",
        "",
        "| $m_i$ | $m_{i+1}$ | $\\nu_i$ | $\\alpha_i$ | source | type | edges | bridges |",
        "|---:|---:|---:|---:|---:|---|---:|---:|",
    ]
    bridge_counts = metadata.get("edge_type_bridge_counts", {})
    for key, count in edge_counts.most_common(20):
        key_text = "|".join(str(value) for value in key)
        bridge_count = bridge_counts.get(key_text, 0)
        lines.append(f"| {key[0]} | {key[1]} | {key[2]} | {key[3]} | {key[4]} | {key[5]} | {count} | {bridge_count} |")
    lines.extend(
        [
            "",
            "All bridge, boundary, repayment, contraction, chord, gcd, and",
            "divisibility calculations are exact integer arithmetic.  Displayed",
            "logarithmic discrepancies are floating renderings of exact retained",
            "ratios.  The source panels are deterministic samples, not enumerations.",
            "A shared-prime localization count is an empirical classification of",
            "these records, not a theorem beyond the stated population.",
        ]
    )
    return "\n".join(lines) + "\n"


def run_enrichment(  # noqa: C901
    *,
    panels: tuple[InputPanel, ...],
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Process all positive records from completed panels with streaming output."""
    if not panels or checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("panels and positive checkpoint/progress settings required")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    circuit_path = output_prefix.with_name(output_prefix.name + "_circuits.jsonl")
    chord_path = output_prefix.with_name(output_prefix.name + "_chords.jsonl")
    edge_type_path = output_prefix.with_name(output_prefix.name + "_edge_types.csv")
    prime_path = output_prefix.with_name(output_prefix.name + "_shared_primes.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (
        bridge_path,
        circuit_path,
        chord_path,
        edge_type_path,
        prime_path,
        witness_path,
        metadata_path,
        summary_path,
    ):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    positive_records: dict[tuple[str, int], dict[str, str]] = {}
    for panel in panels:
        records_path = panel.prefix.with_name(panel.prefix.name + "_records.csv")
        with records_path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if row["response_positive"] == "1":
                    positive_records[(panel.label, int(row["ordinal"]))] = row

    metadata: dict[str, object] = {
        "status": "running",
        "panels": [{"label": panel.label, "prefix": str(panel.prefix)} for panel in panels],
        "positive_targets": len(positive_records),
        "bridges_processed": 0,
        "details_scanned": 0,
        "edges": 0,
        "short_pair_edges": 0,
        "layer_intervals": 0,
        "resonant_layer_intervals": 0,
        "shared_prime_checks": 0,
        "unexplained_shared_primes": 0,
        "failures": 0,
        "bridge_path": str(bridge_path),
        "circuit_path": str(circuit_path),
        "chord_path": str(chord_path),
        "edge_type_path": str(edge_type_path),
        "prime_path": str(prime_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    edge_counts: Counter[tuple[object, ...]] = Counter()
    edge_bridge_counts: Counter[tuple[object, ...]] = Counter()
    last_progress = time.monotonic()

    def checkpoint() -> None:
        metadata["edge_type_bridge_counts"] = {
            "|".join(map(str, key)): value for key, value in edge_bridge_counts.items()
        }
        _write_edge_types(edge_type_path, edge_counts, edge_bridge_counts)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata, edge_counts), encoding="utf-8")

    with (
        bridge_path.open("w", newline="", encoding="utf-8") as bridge_handle,
        circuit_path.open("w", encoding="utf-8") as circuit_handle,
        chord_path.open("w", encoding="utf-8") as chord_handle,
        prime_path.open("w", newline="", encoding="utf-8") as prime_handle,
        witness_path.open("w", encoding="utf-8") as witness_handle,
    ):
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        prime_writer = csv.DictWriter(prime_handle, fieldnames=PRIME_FIELDS)
        bridge_writer.writeheader()
        prime_writer.writeheader()
        checkpoint()

        try:
            for panel in panels:
                details_path = panel.prefix.with_name(panel.prefix.name + "_details.jsonl")
                with details_path.open(encoding="utf-8") as details_handle:
                    for line in details_handle:
                        metadata["details_scanned"] = int(metadata["details_scanned"]) + 1
                        detail = json.loads(line)
                        key = (panel.label, int(detail["ordinal"]))
                        record = positive_records.get(key)
                        if record is None:
                            continue
                        n = int(record["n"])
                        u = int(record["u"])
                        z = int(record["z"])
                        bridge = tuple(json.loads(record["bridge"]))
                        boundary = boundary_polynomial(bridge, u=u, z=z)
                        response = tuple(detail["response_product"])
                        scaled_u = tuple(detail["scaled_U"])
                        edges, circuit_ok = contracted_circuit(
                            coefficients=boundary.coefficients,
                            response_product=response,
                            heights=boundary.knight_heights,
                            n=n,
                            u=u,
                            z=z,
                        )
                        chords, chord_ok = layer_chords(heights=boundary.knight_heights, n=n, u=u, z=z)
                        increments = increment_summary(scaled_u, n=n, u=u)
                        gcd_d = int(record["repayment_content_gcd_D"])
                        primes = distinct_prime_factors(gcd_d)
                        all_explained = True
                        for prime in primes:
                            matches = [chord for chord in chords if int(chord["gcd_D_D_ch"]) % prime == 0]
                            explained = bool(matches)
                            all_explained = all_explained and explained
                            prime_writer.writerow(
                                {
                                    "panel": panel.label,
                                    "ordinal": record["ordinal"],
                                    "n": n,
                                    "u": u,
                                    "prime": prime,
                                    "explained_by_actual_chord": int(explained),
                                    "matching_lengths": json.dumps(sorted({int(item["length"]) for item in matches})),
                                    "matching_layers": json.dumps(sorted({int(item["layer"]) for item in matches})),
                                }
                            )
                            metadata["shared_prime_checks"] = int(metadata["shared_prime_checks"]) + 1
                            metadata["unexplained_shared_primes"] = int(metadata["unexplained_shared_primes"]) + int(
                                not explained
                            )

                        seen_types: set[tuple[object, ...]] = set()
                        for edge in edges:
                            edge_key = (
                                edge["m_i"],
                                edge["m_next"],
                                edge["nu_i"],
                                edge["alpha_i"],
                                edge["source_q"],
                                edge["source_type"],
                            )
                            edge_counts[edge_key] += 1
                            seen_types.add(edge_key)
                        for edge_key in seen_types:
                            edge_bridge_counts[edge_key] += 1

                        closure_error = math.fsum(
                            math.log2(int(edge["factor_numerator"])) - math.log2(int(edge["factor_denominator"]))
                            for edge in edges
                        ) - (n - u * math.log2(3))
                        checks_ok = circuit_ok and chord_ok and bool(increments["bound_ok"])
                        if not checks_ok:
                            metadata["failures"] = int(metadata["failures"]) + 1
                            witness_handle.write(
                                json.dumps(
                                    {
                                        "panel": panel.label,
                                        "ordinal": int(record["ordinal"]),
                                        "circuit_ok": circuit_ok,
                                        "chord_ok": chord_ok,
                                        "octave_bound_ok": increments["bound_ok"],
                                    },
                                    sort_keys=True,
                                )
                                + "\n"
                            )

                        circuit_handle.write(
                            json.dumps(
                                {
                                    "panel": panel.label,
                                    "ordinal": int(record["ordinal"]),
                                    "n": n,
                                    "u": u,
                                    "M": boundary.max_height,
                                    "K": boundary.plateau_count,
                                    "edges": edges,
                                },
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                        chord_handle.write(
                            json.dumps(
                                {
                                    "panel": panel.label,
                                    "ordinal": int(record["ordinal"]),
                                    "n": n,
                                    "u": u,
                                    "M": boundary.max_height,
                                    "chords": chords,
                                },
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                        bridge_writer.writerow(
                            {
                                "panel": panel.label,
                                "ordinal": record["ordinal"],
                                "n": n,
                                "u": u,
                                "z": z,
                                "class": record["class"],
                                "M_height": boundary.max_height,
                                "K": boundary.plateau_count,
                                "repayment_content_gcd_D": gcd_d,
                                "edge_count": len(edges),
                                "short_pair_edges": sum(int(edge["short_pair"]) for edge in edges),
                                "max_span": max(int(edge["m_i"]) for edge in edges),
                                "layer_intervals": len(chords),
                                "resonant_layer_intervals": sum(int(chord["gcd_D_D_ch"]) > 1 for chord in chords),
                                "shared_prime_count": len(primes),
                                "shared_primes_all_explained": int(all_explained),
                                "min_increment_ratio_numerator": increments["min_numerator"],
                                "min_increment_ratio_denominator": increments["min_denominator"],
                                "min_increment_log_discrepancy": f"{float(increments['min_discrepancy']):.17g}",
                                "max_increment_ratio_numerator": increments["max_numerator"],
                                "max_increment_ratio_denominator": increments["max_denominator"],
                                "max_increment_log_discrepancy": f"{float(increments['max_discrepancy']):.17g}",
                                "max_abs_increment_log_discrepancy": f"{float(increments['max_abs_discrepancy']):.17g}",
                                "closure_log_error": f"{closure_error:.17g}",
                                "all_checks_ok": int(checks_ok),
                            }
                        )
                        metadata["bridges_processed"] = int(metadata["bridges_processed"]) + 1
                        metadata["edges"] = int(metadata["edges"]) + len(edges)
                        metadata["short_pair_edges"] = int(metadata["short_pair_edges"]) + sum(
                            int(edge["short_pair"]) for edge in edges
                        )
                        metadata["layer_intervals"] = int(metadata["layer_intervals"]) + len(chords)
                        metadata["resonant_layer_intervals"] = int(metadata["resonant_layer_intervals"]) + sum(
                            int(chord["gcd_D_D_ch"]) > 1 for chord in chords
                        )
                        bridge_handle.flush()
                        circuit_handle.flush()
                        chord_handle.flush()
                        prime_handle.flush()
                        witness_handle.flush()

                        now = time.monotonic()
                        processed = int(metadata["bridges_processed"])
                        if processed % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                            checkpoint()
                            elapsed = time.time() - float(metadata["started_unix"])
                            print(
                                f"[progress] bridges={processed}/{len(positive_records)} edges={metadata['edges']} "
                                f"chords={metadata['layer_intervals']} "
                                f"unexplained={metadata['unexplained_shared_primes']} "
                                f"failures={metadata['failures']} elapsed={elapsed:.1f}s",
                                flush=True,
                            )
                            last_progress = now
        except BaseException:
            metadata["status"] = "partial interrupted"
            metadata["finished_unix"] = time.time()
            checkpoint()
            raise

    metadata["status"] = "complete exact derived computation"
    metadata["finished_unix"] = time.time()
    metadata["elapsed_seconds"] = float(metadata["finished_unix"]) - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[summary] status={metadata['status']} bridges={metadata['bridges_processed']} edges={metadata['edges']} "
        f"chords={metadata['layer_intervals']} unexplained={metadata['unexplained_shared_primes']} "
        f"failures={metadata['failures']} elapsed={metadata['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return metadata


def parse_panel(value: str) -> InputPanel:
    """Parse ``LABEL=PREFIX`` input syntax."""
    label, separator, prefix = value.partition("=")
    if not separator or not label or not prefix:
        raise argparse.ArgumentTypeError("panel must have LABEL=PREFIX form")
    return InputPanel(label=label, prefix=Path(prefix))


def main() -> None:
    """Run the structural enrichment from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", action="append", required=True, type=parse_panel)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = "tools/probe_cbr_low_height_structure.py " + " ".join(
        [
            *(f"--panel {panel.label}={panel.prefix}" for panel in args.panel),
            f"--output-prefix {args.output_prefix}",
            f"--checkpoint-every {args.checkpoint_every}",
            f"--progress-seconds {args.progress_seconds}",
            f"--session-name {args.session_name}",
        ]
    )
    run_enrichment(
        panels=tuple(args.panel),
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
