#!/usr/bin/env python3
"""Classify exact CBR span-pin gaps, CRT pins, and unit skeletons."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter, defaultdict
from decimal import ROUND_CEILING, ROUND_FLOOR, Decimal, localcontext
from functools import lru_cache
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_multi_chord import circuit_amplitudes  # noqa: E402

UNIT_MOTIFS = {(2, 1, 1), (1, 1, -1), (3, 2, -1)}

BRIDGE_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "M_height",
    "K",
    "mu_eq_1",
    "mu_ge_2",
    "mu_ge_3",
    "pin_score",
    "mu_min",
    "mu_max",
    "unit_motif_edges",
    "unit_motif_211",
    "unit_motif_11m1",
    "unit_motif_32m1",
    "max_cyclic_unit_run",
    "proper_neutral_segments",
    "minimum_neutral_length",
    "maximum_neutral_length",
    "target_gap_sign",
    "target_gap_lower",
    "target_gap_upper",
    "target_gap_midpoint",
    "target_rhs",
    "normalized_target_gap",
    "cost_order_certified",
    "all_checks_ok",
)

EDGE_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "M_height",
    "K",
    "edge",
    "alpha_prev",
    "m_i",
    "q_prev",
    "alpha_i",
    "m_next",
    "q_i",
    "source_type",
    "sigma_i",
    "mu_i",
    "unit_motif",
)

TYPE_FIELDS = (
    "M_height",
    "alpha_prev",
    "m_i",
    "q_prev",
    "alpha_i",
    "m_next",
    "q_i",
    "mu_i",
    "unit_motif",
    "count",
)


def crt_minimum_amplitude(
    *,
    alpha_prev: int,
    m_i: int,
    q_prev: int,
    alpha_i: int,
    m_next: int,
    q_i: int,
) -> int:
    """Return the least positive integer satisfying the two CBR-R14 pins."""
    modulus_2 = 1 << alpha_prev
    modulus_3 = 3**m_next
    residue_2 = (-pow(3**m_i, -1, modulus_2) * q_prev) % modulus_2
    residue_3 = (pow(1 << alpha_i, -1, modulus_3) * q_i) % modulus_3
    correction = ((residue_3 - residue_2) * pow(modulus_2, -1, modulus_3)) % modulus_3
    value = residue_2 + modulus_2 * correction
    modulus = modulus_2 * modulus_3
    return value if value else modulus


def longest_cyclic_true_run(values: tuple[bool, ...]) -> int:
    """Return the longest cyclic run of true values."""
    if not values or not any(values):
        return 0
    if all(values):
        return len(values)
    doubled = values + values
    longest = current = 0
    for value in doubled:
        current = current + 1 if value else 0
        longest = max(longest, current)
    return min(longest, len(values))


def add_reduced_term(coefficients: dict[int, int], *, coefficient: int, exponent: int, u: int) -> None:
    """Add coefficient times alpha^exponent using alpha^u=2."""
    quotient, residue = divmod(exponent, u)
    coefficients[residue] = coefficients.get(residue, 0) + coefficient * (1 << quotient)
    if coefficients[residue] == 0:
        del coefficients[residue]


def cost_polynomial(*, mu: int, m: int, n: int, u: int) -> dict[int, int]:
    """Return mu*(alpha^(n*m)-3^m), reduced modulo alpha^u-2."""
    coefficients: dict[int, int] = defaultdict(int)
    add_reduced_term(coefficients, coefficient=mu, exponent=n * m, u=u)
    add_reduced_term(coefficients, coefficient=-mu * 3**m, exponent=0, u=u)
    return dict(coefficients)


def subtract_polynomials(left: dict[int, int], right: dict[int, int]) -> dict[int, int]:
    """Return left minus right."""
    result: dict[int, int] = defaultdict(int, left)
    for exponent, coefficient in right.items():
        result[exponent] -= coefficient
        if result[exponent] == 0:
            del result[exponent]
    return dict(result)


@lru_cache(maxsize=None)
def alpha_bracket(u: int, digits: int) -> tuple[Decimal, Decimal]:
    """Return an exact decimal bracket for the positive root alpha^u=2."""
    if u < 1 or digits < 10:
        raise ValueError("u and digits must be positive, with at least ten digits")
    scale = 10**digits
    with localcontext() as context:
        context.prec = digits + 25
        approximation = Decimal(2) ** (Decimal(1) / Decimal(u))
        candidate = int(approximation * Decimal(scale))
    target = 2 * scale**u
    while candidate**u > target:
        candidate -= 1
    while (candidate + 1) ** u <= target:
        candidate += 1
    with localcontext() as context:
        context.prec = digits + 5
        lower = Decimal(candidate).scaleb(-digits)
        upper = Decimal(candidate + 1).scaleb(-digits)
    return lower, upper


def polynomial_interval(
    coefficients: dict[int, int], *, lower_alpha: Decimal, upper_alpha: Decimal, precision: int
) -> tuple[Decimal, Decimal]:
    """Evaluate rigorous directed-rounding bounds on a sparse polynomial."""
    with localcontext() as context:
        context.prec = precision
        context.rounding = ROUND_FLOOR
        lower = Decimal(0)
        for exponent, coefficient in coefficients.items():
            base = lower_alpha if coefficient > 0 else upper_alpha
            lower += Decimal(coefficient) * base**exponent
    with localcontext() as context:
        context.prec = precision
        context.rounding = ROUND_CEILING
        upper = Decimal(0)
        for exponent, coefficient in coefficients.items():
            base = upper_alpha if coefficient > 0 else lower_alpha
            upper += Decimal(coefficient) * base**exponent
    return lower, upper


def certify_polynomial_sign(
    coefficients: dict[int, int], *, u: int, digit_steps: tuple[int, ...] = (40, 80, 140)
) -> tuple[str, Decimal, Decimal]:
    """Certify a polynomial's sign at alpha=2^(1/u)."""
    if not coefficients:
        return "zero", Decimal(0), Decimal(0)
    lower = upper = Decimal(0)
    for digits in digit_steps:
        lower_alpha, upper_alpha = alpha_bracket(u, digits)
        lower, upper = polynomial_interval(
            coefficients,
            lower_alpha=lower_alpha,
            upper_alpha=upper_alpha,
            precision=digits + 25,
        )
        if lower > 0:
            return "positive", lower, upper
        if upper < 0:
            return "negative", lower, upper
    return "uncertain", lower, upper


def ordered_costs(pins: tuple[int, ...], spans: tuple[int, ...], *, n: int, u: int) -> tuple[tuple[int, ...], bool]:
    """Sort pinned span costs decreasingly and certify adjacent ordering."""
    with localcontext() as context:
        context.prec = 90
        alpha = Decimal(2) ** (Decimal(1) / Decimal(u))
        approximations = [Decimal(mu) * (alpha ** (n * m) - Decimal(3) ** m) for mu, m in zip(pins, spans, strict=True)]
    order = tuple(sorted(range(len(pins)), key=lambda index: approximations[index], reverse=True))
    polynomials = {
        (pins[index], spans[index]): cost_polynomial(mu=pins[index], m=spans[index], n=n, u=u)
        for index in range(len(pins))
    }
    certified = True
    for left_index, right_index in zip(order, order[1:]):
        left_key = (pins[left_index], spans[left_index])
        right_key = (pins[right_index], spans[right_index])
        difference = subtract_polynomials(polynomials[left_key], polynomials[right_key])
        sign, _, _ = certify_polynomial_sign(difference, u=u)
        if sign not in {"positive", "zero"}:
            certified = False
            break
    return order, certified


def target_gap_polynomial(
    *,
    pins: tuple[int, ...],
    spans: tuple[int, ...],
    order: tuple[int, ...],
    heights: tuple[int, ...],
    n: int,
    u: int,
    M: int,
) -> dict[int, int]:
    """Build the exact reduced polynomial for the Section 17 target gap."""
    coefficients: dict[int, int] = defaultdict(int)
    for rank, index in enumerate(order):
        mu = pins[index]
        span = spans[index]
        add_reduced_term(coefficients, coefficient=mu, exponent=rank + n * span, u=u)
        add_reduced_term(coefficients, coefficient=-mu * 3**span, exponent=rank, u=u)
    add_reduced_term(coefficients, coefficient=-(1 << M), exponent=0, u=u)
    for r, height in enumerate(heights):
        if height == 0:
            continue
        area_coefficient = (1 << M) - (1 << (M - height))
        add_reduced_term(coefficients, coefficient=area_coefficient, exponent=u - r, u=u)
        add_reduced_term(coefficients, coefficient=-area_coefficient, exponent=u - 1 - r, u=u)
    return dict(coefficients)


def actual_orientation_gap_polynomial(
    *,
    pins: tuple[int, ...],
    spans: tuple[int, ...],
    sigmas: tuple[int, ...],
    heights: tuple[int, ...],
    n: int,
    u: int,
    M: int,
) -> dict[int, int]:
    """Build the exact target gap with every pin at its actual Knight exponent."""
    coefficients: dict[int, int] = defaultdict(int)
    for mu, span, sigma in zip(pins, spans, sigmas, strict=True):
        add_reduced_term(coefficients, coefficient=mu, exponent=sigma + n * span, u=u)
        add_reduced_term(coefficients, coefficient=-mu * 3**span, exponent=sigma, u=u)
    add_reduced_term(coefficients, coefficient=-(1 << M), exponent=0, u=u)
    for r, height in enumerate(heights):
        if height == 0:
            continue
        area_coefficient = (1 << M) - (1 << (M - height))
        add_reduced_term(coefficients, coefficient=area_coefficient, exponent=u - r, u=u)
        add_reduced_term(coefficients, coefficient=-area_coefficient, exponent=u - 1 - r, u=u)
    return dict(coefficients)


def reconstruct_heights(chords: list[dict[str, object]], *, u: int) -> tuple[int, ...]:
    """Reconstruct the low-height Knight profile from exact layer intervals."""
    heights = [0] * u
    for chord in chords:
        layer = int(chord["layer"])
        for residue in range(int(chord["start"]), int(chord["end"]) + 1):
            heights[residue] = max(heights[residue], layer)
    return tuple(heights)


def exact_neutral_segments(edges: list[dict[str, object]], amplitudes: tuple[int, ...]) -> list[dict[str, object]]:
    """Return all exact nonempty proper neutral contracted segments."""
    count = len(edges)
    witnesses: list[dict[str, object]] = []
    for start in range(count):
        dyadic = 1
        ternary = 1
        for length in range(1, count):
            edge_index = (start + length - 1) % count
            edge = edges[edge_index]
            dyadic *= 1 << int(edge["alpha_i"])
            ternary *= 3 ** int(edge["m_next"])
            end = (start + length) % count
            if dyadic * amplitudes[start] != ternary * amplitudes[end]:
                continue
            sources = [edges[(start + offset) % count] for offset in range(length)]
            canonical_two_internal = False
            if length == 2 and all(source["source_type"] != "anchor" for source in sources):
                first, second = sources
                canonical_two_internal = (
                    int(second["alpha_i"]) == 1
                    and int(first["m_next"]) == 1
                    and (int(first["source_q"]), int(second["source_q"])) in {(3, -2), (-3, 2)}
                )
            witnesses.append(
                {
                    "start": start,
                    "length": length,
                    "end": end,
                    "source_values": [int(source["source_q"]) for source in sources],
                    "source_types": [str(source["source_type"]) for source in sources],
                    "canonical_two_internal": canonical_two_internal,
                }
            )
    return witnesses


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_types_atomic(path: Path, transition_counts: Counter[tuple[object, ...]]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=TYPE_FIELDS)
        writer.writeheader()
        for key, count in sorted(transition_counts.items()):
            writer.writerow(dict(zip(TYPE_FIELDS[:-1], key, strict=True)) | {"count": count})
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    signs = dict(metadata.get("target_gap_sign_counts", {}))
    return rf"""# CBR Span–Pin Gap And Unit-Skeleton Summary

Date: 2026-07-20  
Status: {metadata["status"]}

- bridges: `{metadata["bridges"]}`
- edges: `{metadata["edges"]}`
- target gap positive: `{signs.get("positive", 0)}`
- target gap zero: `{signs.get("zero", 0)}`
- target gap negative: `{signs.get("negative", 0)}`
- target gap uncertain: `{signs.get("uncertain", 0)}`
- exact proper neutral segments: `{metadata["neutral_segments"]}`
- verification failures: `{metadata["failures"]}`
- bridge rows: [`{Path(str(metadata["bridge_path"])).name}`]({Path(str(metadata["bridge_path"])).name})
- edge rows: [`{Path(str(metadata["edge_path"])).name}`]({Path(str(metadata["edge_path"])).name})
- transition types: [`{Path(str(metadata["type_path"])).name}`]({Path(str(metadata["type_path"])).name})
- witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`
- status check: `screen -ls | rg {metadata["session_name"]}`

Target-gap signs use exact reduction modulo $\alpha^u-2$ and certified
directed-rounding intervals around the exact positive root.  The input is the
deterministic sampled positive-response population from CBR-E2; it is not an
enumeration of all legal bridges.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    structure_prefix: Path,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Run the exact span-pin and unit-skeleton census."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    edge_path = output_prefix.with_name(output_prefix.name + "_edges.csv")
    type_path = output_prefix.with_name(output_prefix.name + "_transition_types.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    paths = (bridge_path, edge_path, type_path, witness_path, metadata_path, summary_path)
    for path in paths:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    circuit_path = structure_prefix.with_name(structure_prefix.name + "_circuits.jsonl")
    chord_path = structure_prefix.with_name(structure_prefix.name + "_chords.jsonl")
    metadata: dict[str, object] = {
        "status": "running",
        "structure_prefix": str(structure_prefix),
        "bridges": 0,
        "edges": 0,
        "neutral_segments": 0,
        "failures": 0,
        "bridge_path": str(bridge_path),
        "edge_path": str(edge_path),
        "type_path": str(type_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    sign_counts: Counter[str] = Counter()
    height_counts: Counter[int] = Counter()
    pin_counts: Counter[str] = Counter()
    unit_run_counts: Counter[int] = Counter()
    transition_counts: Counter[tuple[object, ...]] = Counter()

    def checkpoint() -> None:
        metadata["target_gap_sign_counts"] = dict(sign_counts)
        metadata["height_counts"] = dict(height_counts)
        metadata["pin_counts"] = dict(pin_counts)
        metadata["unit_run_counts"] = dict(unit_run_counts)
        metadata["transition_type_count"] = len(transition_counts)
        _write_json_atomic(metadata_path, metadata)
        _write_types_atomic(type_path, transition_counts)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    with (
        bridge_path.open("w", newline="", encoding="utf-8") as bridge_handle,
        edge_path.open("w", newline="", encoding="utf-8") as edge_handle,
        witness_path.open("w", encoding="utf-8") as witness_handle,
        circuit_path.open(encoding="utf-8") as circuit_handle,
        chord_path.open(encoding="utf-8") as chord_handle,
    ):
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        edge_writer = csv.DictWriter(edge_handle, fieldnames=EDGE_FIELDS)
        bridge_writer.writeheader()
        edge_writer.writeheader()
        checkpoint()
        last_progress = time.monotonic()
        try:
            for circuit_line, chord_line in zip(circuit_handle, chord_handle, strict=True):
                circuit = json.loads(circuit_line)
                chord_record = json.loads(chord_line)
                key = (circuit["panel"], int(circuit["ordinal"]))
                if key != (chord_record["panel"], int(chord_record["ordinal"])):
                    raise ValueError("circuit and chord streams are misaligned")
                edges = list(circuit["edges"])
                chords = list(chord_record["chords"])
                n = int(circuit["n"])
                u = int(circuit["u"])
                K = len(edges)
                heights = reconstruct_heights(chords, u=u)
                M = max(heights)
                amplitudes, amplitude_ok = circuit_amplitudes(edges)
                pins: list[int] = []
                spans: list[int] = []
                unit_flags: list[bool] = []
                motif_counts: Counter[tuple[int, int, int]] = Counter()
                for index, edge in enumerate(edges):
                    previous = edges[(index - 1) % K]
                    alpha_prev = int(previous["alpha_i"])
                    m_i = int(edge["m_i"])
                    q_prev = int(previous["source_q"])
                    alpha_i = int(edge["alpha_i"])
                    m_next = int(edge["m_next"])
                    q_i = int(edge["source_q"])
                    mu = crt_minimum_amplitude(
                        alpha_prev=alpha_prev,
                        m_i=m_i,
                        q_prev=q_prev,
                        alpha_i=alpha_i,
                        m_next=m_next,
                        q_i=q_i,
                    )
                    motif = (alpha_i, m_next, q_i)
                    is_unit = motif in UNIT_MOTIFS
                    if is_unit:
                        motif_counts[motif] += 1
                    pins.append(mu)
                    spans.append(m_i)
                    unit_flags.append(is_unit)
                    type_key = (M, alpha_prev, m_i, q_prev, alpha_i, m_next, q_i, mu, int(is_unit))
                    transition_counts[type_key] += 1
                    edge_writer.writerow(
                        {
                            "panel": key[0],
                            "ordinal": key[1],
                            "n": n,
                            "u": u,
                            "M_height": M,
                            "K": K,
                            "edge": index,
                            "alpha_prev": alpha_prev,
                            "m_i": m_i,
                            "q_prev": q_prev,
                            "alpha_i": alpha_i,
                            "m_next": m_next,
                            "q_i": q_i,
                            "source_type": edge["source_type"],
                            "sigma_i": (int(edge["s_i"]) * (n - u)) % u,
                            "mu_i": mu,
                            "unit_motif": int(is_unit),
                        }
                    )
                pin_tuple = tuple(pins)
                span_tuple = tuple(spans)
                order, order_ok = ordered_costs(pin_tuple, span_tuple, n=n, u=u)
                gap_polynomial = target_gap_polynomial(
                    pins=pin_tuple,
                    spans=span_tuple,
                    order=order,
                    heights=heights,
                    n=n,
                    u=u,
                    M=M,
                )
                sign, lower, upper = certify_polynomial_sign(gap_polynomial, u=u)
                with localcontext() as context:
                    context.prec = 70
                    alpha = Decimal(2) ** (Decimal(1) / Decimal(u))
                    area = sum(
                        (Decimal(1) - Decimal(2) ** Decimal(-height)) * alpha ** (u - 1 - residue)
                        for residue, height in enumerate(heights)
                    )
                    rhs = Decimal(2) ** M * (Decimal(1) - (alpha - 1) * area)
                    midpoint = (lower + upper) / 2
                    normalized_gap = midpoint / rhs
                neutrals = exact_neutral_segments(edges, amplitudes)
                max_unit_run = longest_cyclic_true_run(tuple(unit_flags))
                checks_ok = amplitude_ok and order_ok and sign != "uncertain"
                for neutral in neutrals:
                    neutral_failure = M == 1 or (
                        neutral["length"] == 2
                        and all(source_type != "anchor" for source_type in neutral["source_types"])
                        and not neutral["canonical_two_internal"]
                    )
                    checks_ok = checks_ok and not neutral_failure
                    witness_handle.write(
                        json.dumps(
                            {
                                "kind": "neutral_segment",
                                "panel": key[0],
                                "ordinal": key[1],
                                "n": n,
                                "u": u,
                                "M_height": M,
                                "failure": neutral_failure,
                            }
                            | neutral,
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                if sign in {"negative", "zero", "uncertain"} or not checks_ok:
                    witness_handle.write(
                        json.dumps(
                            {
                                "kind": "target_gap_or_check",
                                "panel": key[0],
                                "ordinal": key[1],
                                "n": n,
                                "u": u,
                                "M_height": M,
                                "K": K,
                                "target_gap_sign": sign,
                                "target_gap_lower": str(lower),
                                "target_gap_upper": str(upper),
                                "cost_order_certified": order_ok,
                                "all_checks_ok": checks_ok,
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                row = {
                    "panel": key[0],
                    "ordinal": key[1],
                    "n": n,
                    "u": u,
                    "M_height": M,
                    "K": K,
                    "mu_eq_1": pins.count(1),
                    "mu_ge_2": sum(mu >= 2 for mu in pins),
                    "mu_ge_3": sum(mu >= 3 for mu in pins),
                    "pin_score": sum(mu >= 2 for mu in pins) + 2 * sum(mu >= 3 for mu in pins),
                    "mu_min": min(pins),
                    "mu_max": max(pins),
                    "unit_motif_edges": sum(unit_flags),
                    "unit_motif_211": motif_counts[(2, 1, 1)],
                    "unit_motif_11m1": motif_counts[(1, 1, -1)],
                    "unit_motif_32m1": motif_counts[(3, 2, -1)],
                    "max_cyclic_unit_run": max_unit_run,
                    "proper_neutral_segments": len(neutrals),
                    "minimum_neutral_length": min((int(item["length"]) for item in neutrals), default=0),
                    "maximum_neutral_length": max((int(item["length"]) for item in neutrals), default=0),
                    "target_gap_sign": sign,
                    "target_gap_lower": str(lower),
                    "target_gap_upper": str(upper),
                    "target_gap_midpoint": str(midpoint),
                    "target_rhs": str(rhs),
                    "normalized_target_gap": str(normalized_gap),
                    "cost_order_certified": int(order_ok),
                    "all_checks_ok": int(checks_ok),
                }
                bridge_writer.writerow(row)
                bridge_handle.flush()
                edge_handle.flush()
                witness_handle.flush()
                metadata["bridges"] = int(metadata["bridges"]) + 1
                metadata["edges"] = int(metadata["edges"]) + K
                metadata["neutral_segments"] = int(metadata["neutral_segments"]) + len(neutrals)
                sign_counts[sign] += 1
                height_counts[M] += 1
                pin_counts["eq_1"] += pins.count(1)
                pin_counts["ge_2"] += sum(mu >= 2 for mu in pins)
                pin_counts["ge_3"] += sum(mu >= 3 for mu in pins)
                unit_run_counts[max_unit_run] += 1
                if not checks_ok:
                    metadata["failures"] = int(metadata["failures"]) + 1
                bridges = int(metadata["bridges"])
                if bridges % checkpoint_every == 0:
                    checkpoint()
                now = time.monotonic()
                if now - last_progress >= 3 or bridges % 250 == 0:
                    elapsed = time.time() - float(metadata["started_unix"])
                    print(
                        f"[progress] bridges={bridges} edges={metadata['edges']} signs={dict(sign_counts)} "
                        f"neutrals={metadata['neutral_segments']} failures={metadata['failures']} "
                        f"elapsed={elapsed:.1f}s",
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
        f"[summary] bridges={metadata['bridges']} edges={metadata['edges']} signs={dict(sign_counts)} "
        f"neutrals={metadata['neutral_segments']} types={len(transition_counts)} "
        f"failures={metadata['failures']} elapsed={metadata['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return metadata


def main() -> None:
    """Run the exact derived census."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-prefix", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=50)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_cbr_span_pin.py "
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
