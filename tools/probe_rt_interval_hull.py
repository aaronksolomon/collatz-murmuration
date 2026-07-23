#!/usr/bin/env python3
"""Evaluate the exact RT-R10 interval-transfer hull on CBR pin circuits."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from decimal import localcontext
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_span_pin import (  # noqa: E402
    actual_orientation_gap_polynomial,
    certify_polynomial_sign,
    reconstruct_heights,
)


def _ceil_div(numerator: int, denominator: int) -> int:
    if numerator < 0 or denominator <= 0:
        raise ValueError("ceil division requires nonnegative/positive arguments")
    return (numerator + denominator - 1) // denominator


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def interval_hulls(
    *, a: tuple[int, ...], b: tuple[int, ...], defects: tuple[int, ...], max_radius: int
) -> tuple[dict[str, object], ...]:
    """Return cumulative RT-R10 endpoint hulls through each proper radius."""
    count = len(defects)
    if not count or len(a) != count or len(b) != count or not 1 <= max_radius < count:
        raise ValueError("invalid circuit vectors or radius")
    a_products = [1] * count
    b_products = [1] * count
    residuals = [0] * count
    bounds = [0] * count
    witnesses: list[dict[str, int] | None] = [None] * count
    results: list[dict[str, object]] = []
    for length in range(1, max_radius + 1):
        for start in range(count):
            edge = (start + length - 1) % count
            residuals[start] = a[edge] * residuals[start] + b_products[start] * defects[edge]
            a_products[start] *= a[edge]
            b_products[start] *= b[edge]
            residual = residuals[start]
            if residual > 0:
                endpoint = start
                bound = _ceil_div(residual, a_products[start])
                side = 1
            elif residual < 0:
                endpoint = (start + length) % count
                bound = _ceil_div(-residual, b_products[start])
                side = -1
            else:
                continue
            if bound > bounds[endpoint]:
                bounds[endpoint] = bound
                witnesses[endpoint] = {
                    "start": start,
                    "length": length,
                    "endpoint": endpoint,
                    "side": side,
                    "residual": residual,
                    "a_product": a_products[start],
                    "b_product": b_products[start],
                    "bound": bound,
                }
        results.append(
            {
                "radius": length,
                "bounds": tuple(bounds),
                "witnesses": tuple(witnesses),
            }
        )
    return tuple(results)


def _summary_text(metadata: dict[str, object]) -> str:
    return rf"""# RT-R10 Full Interval-Hull Pass

Date: 2026-07-22  
Status: {metadata["status"]}

- input circuits: `{metadata["records"]}`
- positive base gaps: `{metadata["base_excluded"]}`
- negative base gaps tested: `{metadata["negative_base"]}`
- interval-hull exclusions: `{metadata["hull_excluded"]}`
- proper-interval survivors: `{metadata["survivors"]}`
- minimum-radius counts: `{json.dumps(metadata.get("radius_counts", {}), sort_keys=True)}`
- verification failures: `{metadata["failures"]}`
- classifications: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- hull certificates: [`{Path(str(metadata["certificate_path"])).name}`]({Path(str(metadata["certificate_path"])).name})
- failures: [`{Path(str(metadata["failure_path"])).name}`]({Path(str(metadata["failure_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For every negative-base-gap CBR-E2 circuit, this pass forms all proper cyclic
interval residuals $\Theta_I(\mathbf d)$, takes their simultaneous endpoint
hull $\ell_i^{{(R)}}$, and certifies the sign of
$\mathfrak G_0+\sum_iW_i^{{\mathrm{{lift}}}}\ell_i^{{(R)}}$ at
$\alpha=2^{{1/u}}$.  The first positive radius is retained with every exact
endpoint bound and its maximizing interval witness.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    structure_prefix: Path,
    pin_prefix: Path,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Run the proper-interval hull over the exact CBR pin population."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    record_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    certificate_path = output_prefix.with_name(output_prefix.name + "_certificates.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (record_path, certificate_path, failure_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    circuit_path = structure_prefix.with_name(structure_prefix.name + "_circuits.jsonl")
    chord_path = structure_prefix.with_name(structure_prefix.name + "_chords.jsonl")
    pin_path = pin_prefix.with_name(pin_prefix.name + "_records.jsonl")
    metadata: dict[str, object] = {
        "status": "running",
        "records": 0,
        "base_excluded": 0,
        "negative_base": 0,
        "hull_excluded": 0,
        "survivors": 0,
        "failures": 0,
        "record_path": str(record_path),
        "certificate_path": str(certificate_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    radius_counts: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["radius_counts"] = dict(radius_counts)
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    fields = (
        "panel",
        "ordinal",
        "n",
        "u",
        "M",
        "K",
        "g0_sign",
        "minimum_exclusion_radius",
        "final_sign",
        "final_lower",
        "final_upper",
        "maximum_bound",
        "positive_bound_coordinates",
    )
    with (
        circuit_path.open(encoding="utf-8") as circuit_handle,
        chord_path.open(encoding="utf-8") as chord_handle,
        pin_path.open(encoding="utf-8") as pin_handle,
        record_path.open("x", newline="", encoding="utf-8") as record_handle,
        certificate_path.open("x", encoding="utf-8") as certificate_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        writer = csv.DictWriter(record_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        streams = zip(circuit_handle, chord_handle, pin_handle, strict=True)
        for record_index, (circuit_line, chord_line, pin_line) in enumerate(streams, start=1):
            try:
                circuit = json.loads(circuit_line)
                chord = json.loads(chord_line)
                pin = json.loads(pin_line)
                keys = {(str(item["panel"]), int(item["ordinal"])) for item in (circuit, chord, pin)}
                if len(keys) != 1:
                    raise ValueError("circuit, chord, and pin streams are misaligned")
                metadata["records"] = record_index
                g0_sign = str(pin["g0_sign"])
                n = int(circuit["n"])
                u = int(circuit["u"])
                edges = tuple(circuit["edges"])
                count = len(edges)
                heights = reconstruct_heights(list(chord["chords"]), u=u)
                bridge_height = max(heights)
                minimum_radius: int | None = 0 if g0_sign == "positive" else None
                final_sign = g0_sign
                final_lower = ""
                final_upper = ""
                final_bounds = tuple(0 for _ in range(count))
                final_witnesses: tuple[object, ...] = tuple(None for _ in range(count))
                if g0_sign == "positive":
                    metadata["base_excluded"] = int(metadata["base_excluded"]) + 1
                    radius_counts["0"] += 1
                else:
                    metadata["negative_base"] = int(metadata["negative_base"]) + 1
                    original_a = tuple(1 << int(edge["alpha_i"]) for edge in edges)
                    original_b = tuple(3 ** int(edge["m_next"]) for edge in edges)
                    correction_a = tuple(original_a[(index - 1) % count] for index in range(count))
                    correction_b = tuple(original_b[(index + 1) % count] for index in range(count))
                    defects = tuple(int(value) for value in pin["defects"])
                    pins = tuple(int(value) for value in pin["pins"])
                    pin_moduli = tuple(
                        original_a[(index - 1) % count] * original_b[index] for index in range(count)
                    )
                    spans = tuple(int(edge["m_i"]) for edge in edges)
                    sigmas = tuple((int(edge["s_i"]) * (n - u)) % u for edge in edges)
                    hulls = interval_hulls(
                        a=correction_a,
                        b=correction_b,
                        defects=defects,
                        max_radius=count - 1,
                    )
                    for hull in hulls:
                        radius = int(hull["radius"])
                        bounds = tuple(int(value) for value in hull["bounds"])
                        amplitudes = tuple(
                            pins[index] + pin_moduli[index] * bounds[index] for index in range(count)
                        )
                        polynomial = actual_orientation_gap_polynomial(
                            pins=amplitudes,
                            spans=spans,
                            sigmas=sigmas,
                            heights=heights,
                            n=n,
                            u=u,
                            M=bridge_height,
                        )
                        sign, lower, upper = certify_polynomial_sign(polynomial, u=u)
                        final_sign = sign
                        final_lower = str(lower)
                        final_upper = str(upper)
                        final_bounds = bounds
                        final_witnesses = tuple(hull["witnesses"])
                        if sign == "uncertain":
                            raise ArithmeticError(f"uncertain interval-hull sign at radius {radius}")
                        if sign == "positive":
                            minimum_radius = radius
                            metadata["hull_excluded"] = int(metadata["hull_excluded"]) + 1
                            radius_counts[str(radius)] += 1
                            break
                    if minimum_radius is None:
                        metadata["survivors"] = int(metadata["survivors"]) + 1
                        radius_counts["survives"] += 1
                    certificate_handle.write(
                        json.dumps(
                            {
                                "panel": pin["panel"],
                                "ordinal": int(pin["ordinal"]),
                                "n": n,
                                "u": u,
                                "M": bridge_height,
                                "K": count,
                                "minimum_exclusion_radius": minimum_radius,
                                "final_sign": final_sign,
                                "bounds": final_bounds,
                                "witnesses": final_witnesses,
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                with localcontext() as context:
                    context.prec = 20
                    writer.writerow(
                        {
                            "panel": pin["panel"],
                            "ordinal": int(pin["ordinal"]),
                            "n": n,
                            "u": u,
                            "M": bridge_height,
                            "K": count,
                            "g0_sign": g0_sign,
                            "minimum_exclusion_radius": minimum_radius if minimum_radius is not None else "",
                            "final_sign": final_sign,
                            "final_lower": final_lower,
                            "final_upper": final_upper,
                            "maximum_bound": max(final_bounds),
                            "positive_bound_coordinates": sum(value > 0 for value in final_bounds),
                        }
                    )
            except Exception as error:  # noqa: BLE001 - preserve failed circuit
                metadata["failures"] = int(metadata["failures"]) + 1
                failure_handle.write(
                    json.dumps(
                        {"record_index": record_index, "error": f"{type(error).__name__}: {error}"},
                        separators=(",", ":"),
                    )
                    + "\n"
                )
            if record_index % checkpoint_every == 0:
                record_handle.flush()
                certificate_handle.flush()
                failure_handle.flush()
                checkpoint()
                print(
                    f"[progress] records={record_index} negative={metadata['negative_base']} "
                    f"hull_excluded={metadata['hull_excluded']} survivors={metadata['survivors']} "
                    f"failures={metadata['failures']}",
                    flush=True,
                )
    metadata["status"] = "complete exact RT-R10 interval-hull pass"
    checkpoint()
    print(
        f"[summary] records={metadata['records']} negative={metadata['negative_base']} "
        f"hull_excluded={metadata['hull_excluded']} survivors={metadata['survivors']} "
        f"failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-prefix", required=True, type=Path)
    parser.add_argument("--pin-prefix", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=50)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_interval_hull.py "
        f"--structure-prefix {args.structure_prefix} --pin-prefix {args.pin_prefix} "
        f"--output-prefix {args.output_prefix} --checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        structure_prefix=args.structure_prefix,
        pin_prefix=args.pin_prefix,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
