#!/usr/bin/env python3
"""Evaluate exact CBR pin-lift defects and bounded-window refinements."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_span_pin import (  # noqa: E402
    actual_orientation_gap_polynomial,
    certify_polynomial_sign,
    crt_minimum_amplitude,
    reconstruct_heights,
)

BRIDGE_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "M_height",
    "K",
    "closest_row",
    "nonzero_defects",
    "zero_defects",
    "zero_defect_blocks",
    "maximum_zero_defect_edges",
    "pin_perfect",
    "g0_sign",
    "g0_lower",
    "g0_upper",
    "g0_midpoint",
    "first_lift_sign",
    "first_lift_lower",
    "first_lift_upper",
    "first_lift_midpoint",
    "excluded_by_g0",
    "excluded_by_first_lift",
    "survives_first_lift",
    "radius_2_sign",
    "radius_3_sign",
    "radius_4_sign",
    "radius_5_sign",
    "all_checks_ok",
)


def _ceil_div(numerator: int, denominator: int) -> int:
    """Return ceil(numerator / denominator) for nonnegative integers."""
    if numerator < 0 or denominator <= 0:
        raise ValueError("ceil division requires a nonnegative numerator and positive denominator")
    return (numerator + denominator - 1) // denominator


def pin_defects(
    *, a: tuple[int, ...], b: tuple[int, ...], q: tuple[int, ...], pins: tuple[int, ...]
) -> tuple[int, ...]:
    """Return the exact CBR-R16.2 defect vector."""
    count = len(a)
    if not count or not (len(b) == len(q) == len(pins) == count):
        raise ValueError("pin-lift vectors must have one common positive length")
    defects: list[int] = []
    for index in range(count):
        numerator = q[index] - a[index] * pins[index] + b[index] * pins[(index + 1) % count]
        denominator = a[index] * b[index]
        quotient, remainder = divmod(numerator, denominator)
        if remainder:
            raise ValueError(f"nonintegral pin defect at edge {index}")
        defects.append(quotient)
    return tuple(defects)


def zero_defect_blocks(
    *, a: tuple[int, ...], b: tuple[int, ...], defects: tuple[int, ...]
) -> tuple[dict[str, object], ...]:
    """Return maximal proper zero-defect blocks and CBR-R17.2 profiles."""
    count = len(defects)
    if not count or len(a) != count or len(b) != count:
        raise ValueError("block vectors must have one common positive length")
    nonzero = [index for index, defect in enumerate(defects) if defect]
    if not nonzero:
        return ()
    blocks: list[dict[str, object]] = []
    for incoming in nonzero:
        nodes = [(incoming + 1) % count]
        while defects[nodes[-1]] == 0:
            nodes.append((nodes[-1] + 1) % count)
        tau: list[int] = []
        for position in range(len(nodes)):
            value = 1
            for earlier in range(position):
                value *= a[(nodes[earlier] - 1) % count]
            for later in range(position, len(nodes) - 1):
                value *= b[(nodes[later] + 1) % count]
            tau.append(value)
        demands = [0]
        outgoing = nodes[-1]
        if defects[outgoing] > 0:
            demands.append(_ceil_div(defects[outgoing], a[(outgoing - 1) % count] * tau[-1]))
        if defects[incoming] < 0:
            demands.append(_ceil_div(-defects[incoming], b[(incoming + 1) % count] * tau[0]))
        block_lambda = max(demands)
        blocks.append(
            {
                "incoming_edge": incoming,
                "outgoing_edge": outgoing,
                "nodes": nodes,
                "zero_edges": max(0, len(nodes) - 1),
                "tau": tau,
                "lambda": block_lambda,
            }
        )
    return tuple(blocks)


def first_lift_multipliers(
    *, a: tuple[int, ...], b: tuple[int, ...], blocks: tuple[dict[str, object], ...]
) -> tuple[int, ...]:
    """Return the coefficient multiplying each span cost in the R17.3 bound."""
    multipliers = [0] * len(a)
    for block in blocks:
        block_lambda = int(block["lambda"])
        for node, tau in zip(block["nodes"], block["tau"], strict=True):
            index = int(node)
            pin_modulus = a[(index - 1) % len(a)] * b[index]
            multipliers[index] = pin_modulus * block_lambda * int(tau)
    return tuple(multipliers)


def composed_residual(
    *, start: int, length: int, a: tuple[int, ...], b: tuple[int, ...], q: tuple[int, ...]
) -> tuple[int, int, int]:
    """Return the two endpoint coefficients and residual in CBR-R17.5."""
    count = len(a)
    a_product = 1
    b_product = 1
    residual = 0
    for offset in range(length):
        index = (start + offset) % count
        residual = residual * b[index] + q[index] * a_product
        a_product *= a[index]
        b_product *= b[index]
    # The forward recurrence used above accumulates sources in reverse order.
    # Recompute directly in the theorem's displayed order for clarity.
    residual = 0
    for offset in range(length):
        index = (start + offset) % count
        left_b = 1
        right_a = 1
        for prior in range(offset):
            left_b *= b[(start + prior) % count]
        for later in range(offset + 1, length):
            right_a *= a[(start + later) % count]
        residual += q[index] * left_b * right_a
    return a_product, b_product, residual


def refined_pin_minimum(
    *, index: int, radius: int, a: tuple[int, ...], b: tuple[int, ...], q: tuple[int, ...]
) -> tuple[int, int]:
    """Return the least positive radius-(r,r) CRT representative and modulus."""
    count = len(a)
    forward_a, forward_b, forward_r = composed_residual(
        start=index, length=radius, a=a, b=b, q=q
    )
    backward_start = (index - radius) % count
    backward_a, backward_b, backward_r = composed_residual(
        start=backward_start, length=radius, a=a, b=b, q=q
    )
    residue_forward = (pow(forward_a, -1, forward_b) * forward_r) % forward_b
    residue_backward = (-pow(backward_b, -1, backward_a) * backward_r) % backward_a
    correction = (
        (residue_forward - residue_backward) * pow(backward_a, -1, forward_b)
    ) % forward_b
    value = residue_backward + backward_a * correction
    modulus = backward_a * forward_b
    return (value if value else modulus), modulus


def is_closest_positive_row(*, n: int, u: int) -> bool:
    """Return whether n=ceil(u*log_2(3)), using exact integer arithmetic."""
    return (1 << (n - 1)) < 3**u < (1 << n)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    return f"""# CBR Pin–Lift Diagnostic

Date: 2026-07-20  
Status: {metadata["status"]}

- bridges: `{metadata["bridges"]}`
- closest-row records: `{metadata["closest_rows"]}`
- pin-perfect records: `{metadata["pin_perfect"]}`
- excluded by positive base gap: `{metadata["excluded_by_g0"]}`
- newly excluded by signed first lift: `{metadata["excluded_by_first_lift"]}`
- first-lift survivors: `{metadata["survivors"]}`
- verification failures: `{metadata["failures"]}`
- bridge rows: [`{Path(str(metadata["bridge_path"])).name}`]({Path(str(metadata["bridge_path"])).name})
- exact records: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- survivors: [`{Path(str(metadata["survivor_path"])).name}`]({Path(str(metadata["survivor_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`
- status check: `screen -ls | rg {metadata["session_name"]}`

Every displayed gap sign uses exact reduction modulo $\alpha^u-2$ and
certified directed-rounding evaluation at $\alpha=2^{{1/u}}$.  This is a
derived diagnostic on the deterministic CBR-E2 sample, not an enumeration or
a population theorem.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    structure_prefix: Path,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Run the exact pin-lift diagnostic over the existing circuit stream."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    record_path = output_prefix.with_name(output_prefix.name + "_records.jsonl")
    survivor_path = output_prefix.with_name(output_prefix.name + "_survivors.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (bridge_path, record_path, survivor_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    circuit_path = structure_prefix.with_name(structure_prefix.name + "_circuits.jsonl")
    chord_path = structure_prefix.with_name(structure_prefix.name + "_chords.jsonl")
    metadata: dict[str, object] = {
        "status": "running",
        "structure_prefix": str(structure_prefix),
        "bridges": 0,
        "closest_rows": 0,
        "pin_perfect": 0,
        "excluded_by_g0": 0,
        "excluded_by_first_lift": 0,
        "survivors": 0,
        "failures": 0,
        "bridge_path": str(bridge_path),
        "record_path": str(record_path),
        "survivor_path": str(survivor_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    g0_signs: Counter[str] = Counter()
    first_signs: Counter[str] = Counter()
    survivor_rows: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["g0_sign_counts"] = dict(g0_signs)
        metadata["first_lift_sign_counts"] = dict(first_signs)
        metadata["survivor_row_counts"] = dict(survivor_rows)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    with (
        bridge_path.open("w", newline="", encoding="utf-8") as bridge_handle,
        record_path.open("w", encoding="utf-8") as record_handle,
        survivor_path.open("w", encoding="utf-8") as survivor_handle,
        circuit_path.open(encoding="utf-8") as circuit_handle,
        chord_path.open(encoding="utf-8") as chord_handle,
    ):
        writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        writer.writeheader()
        checkpoint()
        last_progress = time.monotonic()
        try:
            for circuit_line, chord_line in zip(circuit_handle, chord_handle, strict=True):
                circuit = json.loads(circuit_line)
                chord_record = json.loads(chord_line)
                key = (str(circuit["panel"]), int(circuit["ordinal"]))
                if key != (str(chord_record["panel"]), int(chord_record["ordinal"])):
                    raise ValueError("circuit and chord streams are misaligned")
                edges = list(circuit["edges"])
                count = len(edges)
                n = int(circuit["n"])
                u = int(circuit["u"])
                heights = reconstruct_heights(list(chord_record["chords"]), u=u)
                M = max(heights)
                a = tuple(1 << int(edge["alpha_i"]) for edge in edges)
                b = tuple(3 ** int(edge["m_next"]) for edge in edges)
                q = tuple(int(edge["source_q"]) for edge in edges)
                spans = tuple(int(edge["m_i"]) for edge in edges)
                sigmas = tuple((int(edge["s_i"]) * (n - u)) % u for edge in edges)
                pins = tuple(
                    crt_minimum_amplitude(
                        alpha_prev=int(edges[(index - 1) % count]["alpha_i"]),
                        m_i=int(edge["m_i"]),
                        q_prev=int(edges[(index - 1) % count]["source_q"]),
                        alpha_i=int(edge["alpha_i"]),
                        m_next=int(edge["m_next"]),
                        q_i=int(edge["source_q"]),
                    )
                    for index, edge in enumerate(edges)
                )
                defects = pin_defects(a=a, b=b, q=q, pins=pins)
                blocks = zero_defect_blocks(a=a, b=b, defects=defects)
                lift_multipliers = first_lift_multipliers(a=a, b=b, blocks=blocks)
                g0_polynomial = actual_orientation_gap_polynomial(
                    pins=pins, spans=spans, sigmas=sigmas, heights=heights, n=n, u=u, M=M
                )
                first_polynomial = actual_orientation_gap_polynomial(
                    pins=tuple(pin + lift for pin, lift in zip(pins, lift_multipliers, strict=True)),
                    spans=spans,
                    sigmas=sigmas,
                    heights=heights,
                    n=n,
                    u=u,
                    M=M,
                )
                g0_sign, g0_lower, g0_upper = certify_polynomial_sign(g0_polynomial, u=u)
                first_sign, first_lower, first_upper = certify_polynomial_sign(first_polynomial, u=u)
                pin_perfect = not any(defects)
                excluded_g0 = g0_sign == "positive"
                excluded_first = not excluded_g0 and first_sign == "positive"
                survives = not excluded_g0 and not excluded_first
                checks_ok = g0_sign != "uncertain" and first_sign != "uncertain"
                if pin_perfect:
                    checks_ok = checks_ok and g0_sign == "zero" and not blocks
                if blocks:
                    covered = sorted(int(node) for block in blocks for node in block["nodes"])
                    checks_ok = checks_ok and covered == list(range(count))
                    for block in blocks:
                        nodes = [int(node) for node in block["nodes"]]
                        tau = [int(value) for value in block["tau"]]
                        for position in range(len(nodes) - 1):
                            left = nodes[position]
                            right = nodes[position + 1]
                            checks_ok = checks_ok and defects[left] == 0
                            checks_ok = checks_ok and a[(left - 1) % count] * tau[position] == b[right] * tau[position + 1]

                radius_data: dict[str, object] = {}
                radius_signs = {radius: "not_run" for radius in range(2, 6)}
                if survives:
                    for radius in range(2, 6):
                        refined = tuple(
                            refined_pin_minimum(index=index, radius=radius, a=a, b=b, q=q)[0]
                            for index in range(count)
                        )
                        refined_polynomial = actual_orientation_gap_polynomial(
                            pins=refined,
                            spans=spans,
                            sigmas=sigmas,
                            heights=heights,
                            n=n,
                            u=u,
                            M=M,
                        )
                        sign, lower, upper = certify_polynomial_sign(refined_polynomial, u=u)
                        radius_signs[radius] = sign
                        radius_data[str(radius)] = {
                            "pins": refined,
                            "gap_polynomial": refined_polynomial,
                            "gap_sign": sign,
                            "gap_lower": str(lower),
                            "gap_upper": str(upper),
                        }
                        checks_ok = checks_ok and sign != "uncertain"

                with localcontext() as context:
                    context.prec = 70
                    g0_midpoint = (g0_lower + g0_upper) / 2
                    first_midpoint = (first_lower + first_upper) / 2
                closest = is_closest_positive_row(n=n, u=u)
                record = {
                    "panel": key[0],
                    "ordinal": key[1],
                    "n": n,
                    "u": u,
                    "M_height": M,
                    "K": count,
                    "closest_row": closest,
                    "pins": pins,
                    "defects": defects,
                    "blocks": blocks,
                    "lift_multipliers": lift_multipliers,
                    "g0_polynomial": g0_polynomial,
                    "g0_sign": g0_sign,
                    "first_lift_polynomial": first_polynomial,
                    "first_lift_sign": first_sign,
                    "pin_perfect": pin_perfect,
                    "survives_first_lift": survives,
                    "radius_refinements": radius_data,
                    "all_checks_ok": checks_ok,
                }
                record_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
                if survives:
                    survivor_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
                zero_lengths = [int(block["zero_edges"]) for block in blocks]
                writer.writerow(
                    {
                        "panel": key[0],
                        "ordinal": key[1],
                        "n": n,
                        "u": u,
                        "M_height": M,
                        "K": count,
                        "closest_row": int(closest),
                        "nonzero_defects": sum(defect != 0 for defect in defects),
                        "zero_defects": sum(defect == 0 for defect in defects),
                        "zero_defect_blocks": len(blocks),
                        "maximum_zero_defect_edges": max(zero_lengths, default=count if pin_perfect else 0),
                        "pin_perfect": int(pin_perfect),
                        "g0_sign": g0_sign,
                        "g0_lower": str(g0_lower),
                        "g0_upper": str(g0_upper),
                        "g0_midpoint": str(g0_midpoint),
                        "first_lift_sign": first_sign,
                        "first_lift_lower": str(first_lower),
                        "first_lift_upper": str(first_upper),
                        "first_lift_midpoint": str(first_midpoint),
                        "excluded_by_g0": int(excluded_g0),
                        "excluded_by_first_lift": int(excluded_first),
                        "survives_first_lift": int(survives),
                        "radius_2_sign": radius_signs[2],
                        "radius_3_sign": radius_signs[3],
                        "radius_4_sign": radius_signs[4],
                        "radius_5_sign": radius_signs[5],
                        "all_checks_ok": int(checks_ok),
                    }
                )
                bridge_handle.flush()
                record_handle.flush()
                survivor_handle.flush()
                metadata["bridges"] = int(metadata["bridges"]) + 1
                metadata["closest_rows"] = int(metadata["closest_rows"]) + int(closest)
                metadata["pin_perfect"] = int(metadata["pin_perfect"]) + int(pin_perfect)
                metadata["excluded_by_g0"] = int(metadata["excluded_by_g0"]) + int(excluded_g0)
                metadata["excluded_by_first_lift"] = int(metadata["excluded_by_first_lift"]) + int(excluded_first)
                metadata["survivors"] = int(metadata["survivors"]) + int(survives)
                metadata["failures"] = int(metadata["failures"]) + int(not checks_ok)
                g0_signs[g0_sign] += 1
                first_signs[first_sign] += 1
                if survives:
                    survivor_rows[f"({n},{u})"] += 1
                bridges = int(metadata["bridges"])
                if bridges % checkpoint_every == 0:
                    checkpoint()
                now = time.monotonic()
                if now - last_progress >= 3 or bridges % 250 == 0:
                    elapsed = time.time() - float(metadata["started_unix"])
                    print(
                        f"[progress] bridges={bridges} g0={dict(g0_signs)} first={dict(first_signs)} "
                        f"pin_perfect={metadata['pin_perfect']} survivors={metadata['survivors']} "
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
        f"[summary] bridges={metadata['bridges']} g0={dict(g0_signs)} first={dict(first_signs)} "
        f"pin_perfect={metadata['pin_perfect']} survivors={metadata['survivors']} "
        f"failures={metadata['failures']} elapsed={metadata['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return metadata


def main() -> None:
    """Run the pin-lift diagnostic."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-prefix", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=50)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_cbr_pin_lift.py "
        f"--structure-prefix {args.structure_prefix} "
        f"--output-prefix {args.output_prefix} "
        f"--checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        structure_prefix=args.structure_prefix,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
