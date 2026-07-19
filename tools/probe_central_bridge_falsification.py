#!/usr/bin/env python3
"""Falsify central plateau-boundary and repayment hypotheses on small IA rows.

The probe enumerates cyclic gap necklaces in coprime positive-D IA rows and
checks every maximum-walk root, hence every nonnegative canonical AB bridge
root in that finite domain.  It streams one exact record per nonzero bridge,
immediate failure witnesses to JSONL, and atomic progress metadata plus a
Markdown summary throughout the run.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Iterator

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    bridge_from_rooted,
    canonical_rotation,
    is_primitive,
    mechanical_weights,
    rotate,
    walk_height_numerators,
)
from tools.probe_rll_exchange_convexity import all_compositions, rho_profile_gap  # noqa: E402
from tools.probe_singleton_knight_census import knight_unit  # noqa: E402

RECORD_FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "D",
    "necklace",
    "root_index",
    "rooted_gaps",
    "primitive_necklace",
    "bridge",
    "K",
    "M_height",
    "boundary_coefficients",
    "boundary_support",
    "boundary_height",
    "content_v3",
    "reduced_coefficients",
    "reduced_support",
    "primitive_impulses",
    "primitive_fraction",
    "all_nonzero_primitive",
    "support_bound_ok",
    "height_bound_ok",
    "integer_admissible",
    "boundary_evaluation_mod_D",
    "boundary_evaluation_gcd_D",
    "repayment_product_content",
    "repayment_content_gcd_D",
    "admissibility_deficit",
    "admissibility_deficit_bits",
    "content_gcd_equivalence_ok",
    "admissible_boundary_ok",
    "quotient_integral",
    "quotient_equivalence_ok",
    "repayment_quotient",
    "repayment_l1",
    "primitive_zero_spans",
    "packing_rhs",
    "packing_margin",
    "packing_tested",
    "packing_ok",
    "rooted_loss",
    "rotation_loss",
    "total_loss",
    "mechanical_mass",
    "c2_ratio",
    "c3_ratio",
    "complexity_ratio",
)

FAILURE_KINDS = (
    "a1_support",
    "a1_height",
    "a1_admissible_boundary",
    "content_gcd_equivalence",
    "quotient_equivalence",
    "b3_packing",
)


@dataclass(frozen=True)
class BoundaryPolynomial:
    """Plateau endpoint polynomial and its exact complexity data."""

    knight_heights: tuple[int, ...]
    plateau_heads: tuple[int, ...]
    coefficients: tuple[int, ...]
    plateau_count: int
    max_height: int


def v3(value: int) -> int:
    """Return the 3-adic valuation of a nonzero integer."""
    if value == 0:
        raise ValueError("v3 is undefined at zero")
    value = abs(value)
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent


def boundary_polynomial(bridge: tuple[int, ...], *, u: int, z: int) -> BoundaryPolynomial:
    """Return RBN-R11's exact plateau-endpoint polynomial for one bridge."""
    if len(bridge) != u + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge must have u phases and zero endpoints")
    if any(height < 0 for height in bridge):
        raise ValueError("bridge heights must be nonnegative")
    if math.gcd(u, z) != 1:
        raise ValueError("Knight ordering requires a coprime row")

    heights = [0] * u
    for phase, height in enumerate(bridge[:-1]):
        heights[(phase * z) % u] = height
    plateau_heads = (0, *(index for index in range(1, u) if heights[index] != heights[index - 1]))
    maximum = max(heights)
    scaled = tuple(1 << (maximum - heights[head]) for head in plateau_heads)
    coefficients = [0] * u
    coefficients[0] = 2 * scaled[0] - scaled[-1]
    for index in range(1, len(plateau_heads)):
        coefficients[u - plateau_heads[index]] += scaled[index] - scaled[index - 1]
    return BoundaryPolynomial(
        knight_heights=tuple(heights),
        plateau_heads=tuple(plateau_heads),
        coefficients=tuple(coefficients),
        plateau_count=len(plateau_heads),
        max_height=maximum,
    )


def remove_global_three_content(coefficients: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    """Remove the largest common power of three from nonzero coefficients."""
    nonzero = tuple(value for value in coefficients if value)
    if not nonzero:
        raise ValueError("boundary polynomial must be nonzero")
    exponent = min(v3(value) for value in nonzero)
    divisor = 3**exponent
    return exponent, tuple(value // divisor for value in coefficients)


def polynomial_evaluation_mod(coefficients: tuple[int, ...], value: int, modulus: int) -> int:
    """Evaluate a coefficient vector modulo ``modulus``."""
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * value + coefficient) % modulus
    return result


def multiply_mod_xu_minus_two(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Multiply two degree-<u polynomials in Z[X]/(X^u-2)."""
    if len(left) != len(right) or not left:
        raise ValueError("polynomial vectors must have the same positive length")
    u = len(left)
    result = [0] * u
    for left_index, left_value in enumerate(left):
        if not left_value:
            continue
        for right_index, right_value in enumerate(right):
            if not right_value:
                continue
            exponent = left_index + right_index
            if exponent >= u:
                result[exponent - u] += 2 * left_value * right_value
            else:
                result[exponent] += left_value * right_value
    return tuple(result)


def repayment_green_polynomial(u: int, z: int) -> tuple[int, ...]:
    """Return RBN-R7's W_2 reduced modulo X^u-2."""
    coefficients = [0] * u
    for t in range(u):
        wraps, exponent = divmod(t * z, u)
        coefficients[exponent] += 3 ** (u - 1 - t) * 2 ** (t + wraps)
    return tuple(coefficients)


def repayment_product(coefficients: tuple[int, ...], *, u: int, z: int) -> tuple[int, ...]:
    """Return ``[QW_2]`` in ``Z[X]/(X^u-2)``."""
    if len(coefficients) != u:
        raise ValueError("coefficient vector must have length u")
    return multiply_mod_xu_minus_two(coefficients, repayment_green_polynomial(u, z))


def integral_repayment_quotient(
    coefficients: tuple[int, ...], *, u: int, z: int, denominator: int
) -> tuple[int, ...] | None:
    """Return B_Q when QW_2/D is integral coefficientwise, else ``None``."""
    product = repayment_product(coefficients, u=u, z=z)
    if any(value % denominator for value in product):
        return None
    return tuple(value // denominator for value in product)


def primitive_zero_spans(coefficients: tuple[int, ...], *, z: int) -> tuple[int, ...]:
    """Return positive zero gaps ending at 3-adic-unit impulses in Knight order."""
    u = len(coefficients)
    ordered = tuple(coefficients[(t * z) % u] for t in range(u))
    nonzero_positions = tuple(index for index, value in enumerate(ordered) if value)
    if not nonzero_positions:
        return ()
    spans: list[int] = []
    for position_index, position in enumerate(nonzero_positions):
        if ordered[position] % 3 == 0:
            continue
        previous = nonzero_positions[position_index - 1]
        gap = (position - previous - 1) % u
        if gap:
            spans.append(gap)
    return tuple(spans)


def exact_ratio_text(value: Fraction | None) -> str:
    """Render a rational as a stable decimal, leaving inapplicable values blank."""
    if value is None:
        return ""
    return f"{float(value):.17g}"


def c2_ratio(*, rooted_loss: int, mass: int, k: int, height: int, u: int) -> Fraction | None:
    """Return the exact ratio against IA-02/C2's displayed lower-bound scale."""
    scale = min(Fraction(k, u), Fraction(height * height, u * u))
    if not scale:
        return None
    return Fraction(rooted_loss, mass) / scale


def c3_ratio(*, total_loss: int, mass: int, k: int, height: int, u: int) -> Fraction:
    """Return the exact ratio against IA-02/C3's displayed lower-bound scale."""
    scale = min(Fraction(1), Fraction(k * (height + 1), u))
    return Fraction(total_loss, mass) / scale


def iter_legal_roots(max_n: int) -> Iterator[tuple[int, int, tuple[int, ...], int]]:
    """Yield every maximum-walk root of each gap necklace in the finite domain."""
    if max_n < 3:
        raise ValueError("max_n must be at least 3")
    for n in range(3, max_n + 1):
        for u in range(1, n):
            z = n - u
            if not (z <= u < 2 * z):
                continue
            if math.gcd(n, u) != 1 or (1 << n) - 3**u <= 1:
                continue
            for gaps in all_compositions(z, u):
                if gaps != canonical_rotation(gaps):
                    continue
                heights = walk_height_numerators(gaps)
                maximum = max(heights)
                for root_index, value in enumerate(heights):
                    if value == maximum:
                        yield n, u, gaps, root_index


def bridge_record(  # noqa: C901
    *, ordinal: int, n: int, u: int, necklace: tuple[int, ...], root_index: int
) -> tuple[dict[str, object], tuple[str, ...]]:
    """Return one exact bridge record and any falsification witness kinds."""
    z = n - u
    denominator = (1 << n) - 3**u
    rooted = rotate(necklace, root_index)
    bridge = bridge_from_rooted(rooted)
    if any(height < 0 for height in bridge):
        raise ArithmeticError("maximum-walk root produced a negative bridge")
    boundary = boundary_polynomial(bridge, u=u, z=z)
    content, reduced = remove_global_three_content(boundary.coefficients)
    support = sum(value != 0 for value in boundary.coefficients)
    reduced_nonzero = tuple(value for value in reduced if value)
    primitive_count = sum(value % 3 != 0 for value in reduced_nonzero)
    all_primitive = primitive_count == len(reduced_nonzero)
    support_ok = support <= boundary.plateau_count
    height_ok = max(abs(value) for value in boundary.coefficients) <= 1 << (boundary.max_height + 1)

    _, _, gamma = knight_unit(n, u, denominator)
    evaluation = polynomial_evaluation_mod(reduced, gamma, denominator)
    product = repayment_product(reduced, u=u, z=z)
    product_content = 0
    for value in product:
        product_content = math.gcd(product_content, abs(value))
    content_gcd = math.gcd(denominator, product_content)
    evaluation_gcd = math.gcd(denominator, evaluation)
    admissibility_deficit = denominator // content_gcd
    content_gcd_equivalence_ok = content_gcd == evaluation_gcd
    quotient = tuple(value // denominator for value in product) if admissibility_deficit == 1 else None
    quotient_integral = quotient is not None
    quotient_equivalence_ok = (evaluation == 0) == quotient_integral

    weights = mechanical_weights(u, z)
    mass = sum(weights)
    profile = rho_profile_gap(necklace)
    rooted_value = profile[root_index]
    rho_min = min(profile)
    rooted_loss = mass - rooted_value
    rotation_loss = rooted_value - rho_min
    total_loss = rooted_loss + rotation_loss
    modulus = 2 * denominator
    required = (mass - denominator) % modulus
    integer_admissible = rooted_loss % modulus == required
    admissible_boundary_ok = not integer_admissible or evaluation == 0

    spans: tuple[int, ...] = ()
    packing_rhs = 0
    packing_margin: int | str = ""
    packing_tested = bool(quotient_integral and all_primitive)
    packing_ok = True
    repayment_l1: int | str = ""
    if quotient is not None:
        repayment_l1 = sum(abs(value) for value in quotient)
    if packing_tested:
        spans = primitive_zero_spans(reduced, z=z)
        packing_rhs = sum(3**length for length in spans)
        packing_margin = int(repayment_l1) - packing_rhs
        packing_ok = int(repayment_l1) >= packing_rhs

    failures: list[str] = []
    if not support_ok:
        failures.append("a1_support")
    if not height_ok:
        failures.append("a1_height")
    if not admissible_boundary_ok:
        failures.append("a1_admissible_boundary")
    if not content_gcd_equivalence_ok:
        failures.append("content_gcd_equivalence")
    if not quotient_equivalence_ok:
        failures.append("quotient_equivalence")
    if packing_tested and not packing_ok:
        failures.append("b3_packing")

    ratio_c2 = c2_ratio(
        rooted_loss=rooted_loss,
        mass=mass,
        k=boundary.plateau_count,
        height=boundary.max_height,
        u=u,
    )
    ratio_c3 = c3_ratio(
        total_loss=total_loss,
        mass=mass,
        k=boundary.plateau_count,
        height=boundary.max_height,
        u=u,
    )
    complexity = boundary.plateau_count * (boundary.max_height + math.log(u)) / u
    record: dict[str, object] = {
        "ordinal": ordinal,
        "n": n,
        "u": u,
        "z": z,
        "D": denominator,
        "necklace": json.dumps(necklace),
        "root_index": root_index,
        "rooted_gaps": json.dumps(rooted),
        "primitive_necklace": int(is_primitive(necklace)),
        "bridge": json.dumps(bridge),
        "K": boundary.plateau_count,
        "M_height": boundary.max_height,
        "boundary_coefficients": json.dumps(boundary.coefficients),
        "boundary_support": support,
        "boundary_height": max(abs(value) for value in boundary.coefficients),
        "content_v3": content,
        "reduced_coefficients": json.dumps(reduced),
        "reduced_support": len(reduced_nonzero),
        "primitive_impulses": primitive_count,
        "primitive_fraction": f"{primitive_count}/{len(reduced_nonzero)}",
        "all_nonzero_primitive": int(all_primitive),
        "support_bound_ok": int(support_ok),
        "height_bound_ok": int(height_ok),
        "integer_admissible": int(integer_admissible),
        "boundary_evaluation_mod_D": evaluation,
        "boundary_evaluation_gcd_D": evaluation_gcd,
        "repayment_product_content": product_content,
        "repayment_content_gcd_D": content_gcd,
        "admissibility_deficit": admissibility_deficit,
        "admissibility_deficit_bits": f"{math.log2(admissibility_deficit):.17g}",
        "content_gcd_equivalence_ok": int(content_gcd_equivalence_ok),
        "admissible_boundary_ok": int(admissible_boundary_ok),
        "quotient_integral": int(quotient_integral),
        "quotient_equivalence_ok": int(quotient_equivalence_ok),
        "repayment_quotient": json.dumps(quotient) if quotient is not None else "",
        "repayment_l1": repayment_l1,
        "primitive_zero_spans": json.dumps(spans),
        "packing_rhs": packing_rhs if packing_tested else "",
        "packing_margin": packing_margin,
        "packing_tested": int(packing_tested),
        "packing_ok": int(packing_ok),
        "rooted_loss": rooted_loss,
        "rotation_loss": rotation_loss,
        "total_loss": total_loss,
        "mechanical_mass": mass,
        "c2_ratio": exact_ratio_text(ratio_c2),
        "c3_ratio": exact_ratio_text(ratio_c3),
        "complexity_ratio": f"{complexity:.17g}" if integer_admissible else "",
    }
    return record, tuple(failures)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    records_name = Path(str(metadata["records_path"])).name
    witnesses_name = Path(str(metadata["witnesses_path"])).name
    metadata_name = Path(str(metadata["metadata_path"])).name
    lines = [
        "# Central Bridge Falsification Census",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {metadata['status']}",
        "",
        f"- maximum $n$: `{metadata['max_n']}`",
        f"- rows completed: `{metadata['rows_completed']}`",
        f"- nonzero legal roots recorded: `{metadata['records']}`",
        f"- exactly integer-admissible roots: `{metadata['admissible_records']}`",
        f"- repayment-packing tests: `{metadata['packing_tests']}`",
        f"- failure witnesses: `{metadata['failure_witnesses']}`",
        f"- records CSV: [`{records_name}`]({records_name})",
        f"- witnesses JSONL: [`{witnesses_name}`]({witnesses_name})",
        f"- metadata: [`{metadata_name}`]({metadata_name})",
        f"- command: `{metadata['command']}`",
        f"- detached session: `{metadata['session_name']}`",
        f"- status check: `screen -ls | rg {metadata['session_name']}`",
        "",
        "## Falsification status",
        "",
    ]
    failures = dict(metadata["failures"])
    for kind in FAILURE_KINDS:
        lines.append(f"- `{kind}`: `{failures.get(kind, 0)}` witnesses")
    lines.extend(
        [
            "",
            "The B3 test uses maximal positive zero spans in Knight order whose",
            "exit coefficient is a $3$-adic unit, and is applied only when every",
            "nonzero reduced coefficient is a $3$-adic unit and the exact repayment",
            "quotient is integral.",
            "",
            "## Current lower envelopes",
            "",
            f"- minimum primitive fraction: `{metadata.get('min_primitive_fraction')}`",
            f"- minimum IA-02/C2 displayed ratio: `{metadata.get('min_c2_ratio')}`",
            f"- minimum IA-02/C3 displayed ratio: `{metadata.get('min_c3_ratio')}`",
            f"- minimum admissible complexity ratio: `{metadata.get('min_complexity_ratio')}`",
            f"- minimum tested repayment-packing margin: `{metadata.get('min_packing_margin')}`",
            f"- minimum positive admissibility-deficit bits: `{metadata.get('min_deficit_bits')}`",
            "",
            "## Scope",
            "",
            "This exact finite census covers every maximum-walk root of each gap",
            "necklace in the declared coprime positive-$D$ IA rows.  An exact",
            "witness can falsify the corresponding universal statement; survival",
            "on this finite domain is not theorem evidence and does not establish",
            "a positive asymptotic lower bound.",
            "",
        ]
    )
    return "\n".join(lines)


def _update_extrema(  # noqa: C901
    metadata: dict[str, object], record: dict[str, object]
) -> None:
    numerator, denominator = (int(value) for value in str(record["primitive_fraction"]).split("/"))
    primitive_fraction = Fraction(numerator, denominator)
    current_fraction = metadata.get("min_primitive_fraction_exact")
    if current_fraction is None or primitive_fraction < Fraction(str(current_fraction)):
        metadata["min_primitive_fraction_exact"] = str(primitive_fraction)
        metadata["min_primitive_fraction"] = f"{float(primitive_fraction):.17g} at ordinal {record['ordinal']}"

    for field, key in (("c2_ratio", "min_c2_ratio"), ("c3_ratio", "min_c3_ratio")):
        if record[field] == "":
            continue
        value = float(record[field])
        current = metadata.get(key + "_value")
        if current is None or value < float(current):
            metadata[key + "_value"] = value
            metadata[key] = f"{value:.17g} at ordinal {record['ordinal']}"

    if record["complexity_ratio"] != "":
        value = float(record["complexity_ratio"])
        current = metadata.get("min_complexity_ratio_value")
        if current is None or value < float(current):
            metadata["min_complexity_ratio_value"] = value
            metadata["min_complexity_ratio"] = f"{value:.17g} at ordinal {record['ordinal']}"

    if record["packing_tested"]:
        margin = int(record["packing_margin"])
        current = metadata.get("min_packing_margin_value")
        if current is None or margin < int(current):
            metadata["min_packing_margin_value"] = margin
            metadata["min_packing_margin"] = f"{margin} at ordinal {record['ordinal']}"

    deficit = int(record["admissibility_deficit"])
    if deficit > 1:
        bits = float(record["admissibility_deficit_bits"])
        current = metadata.get("min_deficit_bits_value")
        if current is None or bits < float(current):
            metadata["min_deficit_bits_value"] = bits
            metadata["min_deficit_bits"] = f"{bits:.17g} (deficit {deficit}) at ordinal {record['ordinal']}"


def run_census(  # noqa: C901
    *,
    max_n: int,
    output_prefix: Path,
    progress_seconds: float = 2.0,
    checkpoint_every: int = 100,
    session_name: str = "central_bridge_falsification",
) -> dict[str, object]:
    """Run the streaming finite census and return final durable metadata."""
    if progress_seconds <= 0:
        raise ValueError("progress_seconds must be positive")
    if checkpoint_every <= 0:
        raise ValueError("checkpoint_every must be positive")
    records_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    witnesses_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (records_path, witnesses_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    command = " ".join(sys.argv)
    started = time.time()
    failures = {kind: 0 for kind in FAILURE_KINDS}
    metadata: dict[str, object] = {
        "status": "running / partial",
        "max_n": max_n,
        "rows_completed": 0,
        "records": 0,
        "admissible_records": 0,
        "packing_tests": 0,
        "failure_witnesses": 0,
        "failures": failures,
        "records_path": str(records_path),
        "witnesses_path": str(witnesses_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
        "min_primitive_fraction": None,
        "min_c2_ratio": None,
        "min_c3_ratio": None,
        "min_complexity_ratio": None,
        "min_packing_margin": None,
        "min_deficit_bits": None,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    checkpoint()
    last_progress = started
    last_row: tuple[int, int] | None = None
    ordinal = 0
    status = "interrupted / partial"
    try:
        with (
            records_path.open("x", newline="", encoding="utf-8") as records_file,
            witnesses_path.open("x", encoding="utf-8") as witnesses_file,
        ):
            writer = csv.DictWriter(records_file, fieldnames=RECORD_FIELDS)
            writer.writeheader()
            records_file.flush()
            for n, u, necklace, root_index in iter_legal_roots(max_n):
                row = (n, u)
                if last_row is not None and row != last_row:
                    metadata["rows_completed"] = int(metadata["rows_completed"]) + 1
                    checkpoint()
                    print(
                        f"[row] n={last_row[0]} u={last_row[1]} records={metadata['records']} "
                        f"admissible={metadata['admissible_records']} failures={metadata['failure_witnesses']}",
                        flush=True,
                    )
                last_row = row
                rooted = rotate(necklace, root_index)
                if max(bridge_from_rooted(rooted)) == 0:
                    continue
                ordinal += 1
                record, witness_kinds = bridge_record(
                    ordinal=ordinal,
                    n=n,
                    u=u,
                    necklace=necklace,
                    root_index=root_index,
                )
                writer.writerow(record)
                records_file.flush()
                metadata["records"] = ordinal
                metadata["admissible_records"] = int(metadata["admissible_records"]) + int(record["integer_admissible"])
                metadata["packing_tests"] = int(metadata["packing_tests"]) + int(record["packing_tested"])
                _update_extrema(metadata, record)
                for kind in witness_kinds:
                    failures[kind] += 1
                    metadata["failure_witnesses"] = int(metadata["failure_witnesses"]) + 1
                    witnesses_file.write(json.dumps({"kind": kind, **record}, sort_keys=True) + "\n")
                    witnesses_file.flush()

                now = time.time()
                if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    checkpoint()
                    print(
                        f"[progress] n={n} u={u} records={ordinal} "
                        f"admissible={metadata['admissible_records']} packing={metadata['packing_tests']} "
                        f"failures={metadata['failure_witnesses']} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
            if last_row is not None:
                metadata["rows_completed"] = int(metadata["rows_completed"]) + 1
            status = "complete exact computation"
    finally:
        metadata["status"] = status
        metadata["finished_unix"] = time.time()
        checkpoint()
        print(
            f"[summary] status={status} rows={metadata['rows_completed']} records={metadata['records']} "
            f"admissible={metadata['admissible_records']} packing={metadata['packing_tests']} "
            f"failures={metadata['failure_witnesses']} elapsed={metadata['elapsed_seconds']:.1f}s",
            flush=True,
        )
    return metadata


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=18)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="central_bridge_falsification")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    run_census(
        max_n=args.max_n,
        output_prefix=args.output_prefix,
        progress_seconds=args.progress_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
    )


if __name__ == "__main__":
    main()
