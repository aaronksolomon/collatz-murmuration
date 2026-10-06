#!/usr/bin/env python3
"""Resolve shared CBR primes into multi-chord and contracted-circuit data."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_low_height_structure import distinct_prime_factors  # noqa: E402
from tools.probe_singleton_knight_census import knight_unit  # noqa: E402

CASE_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "M_height",
    "K",
    "prime",
    "prime_depth_G",
    "prime_depth_D",
    "depth_class",
    "chord_count",
    "zero_chord_count",
    "minimum_anchor_cancellation_size",
    "minimum_anchor_cancellation_fraction",
    "minimum_subset_lengths",
    "minimum_subset_layers",
    "minimum_subset_residues",
    "reduced_residue_distinct",
    "reduced_residue_zeros",
    "rhs_nonzero_edges",
    "full_chord_sum_ok",
    "subset_sum_ok",
    "circuit_congruence_ok",
    "all_checks_ok",
)


def valuation(value: int, prime: int) -> int:
    """Return the exponent of ``prime`` in nonzero ``value``."""
    if value == 0 or prime < 2:
        raise ValueError("valuation requires a nonzero value and prime >= 2")
    value = abs(value)
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def minimum_subset_mod(contributions: tuple[int, ...], *, target: int, modulus: int) -> tuple[int, ...] | None:
    """Return an exact minimum-cardinality subset summing to target modulo p."""
    if modulus < 2:
        raise ValueError("modulus must be at least two")
    target %= modulus
    states: dict[int, tuple[int, ...]] = {0: ()}
    for index, contribution in enumerate(contributions):
        updates: dict[int, tuple[int, ...]] = {}
        for residue, subset in states.items():
            new_residue = (residue + contribution) % modulus
            candidate = (*subset, index)
            current = states.get(new_residue)
            pending = updates.get(new_residue)
            best = current if pending is None or (current is not None and len(current) <= len(pending)) else pending
            if best is None or len(candidate) < len(best):
                updates[new_residue] = candidate
        for residue, subset in updates.items():
            current = states.get(residue)
            if current is None or len(subset) < len(current):
                states[residue] = subset
    return states.get(target)


def chord_contributions(chords: list[dict[str, object]], *, gamma: int, modulus: int, u: int) -> tuple[int, ...]:
    """Return each weighted layer contribution to Q(gamma) modulo p."""
    values: list[int] = []
    for chord in chords:
        start = int(chord["start"])
        end = int(chord["end"])
        weight = int(chord["weight"])
        entrance_exponent = u - start
        exit_exponent = 0 if end == u - 1 else u - (end + 1)
        contribution = weight * (pow(gamma, exit_exponent, modulus) - pow(gamma, entrance_exponent, modulus))
        values.append(contribution % modulus)
    return tuple(values)


def circuit_amplitudes(edges: list[dict[str, object]]) -> tuple[tuple[int, ...], bool]:
    """Recover scaled primitive amplitudes from exact CBR-R9 factor data."""
    amplitudes: list[int | None] = [None] * len(edges)
    valid = True
    for index, edge in enumerate(edges):
        alpha = int(edge["alpha_i"])
        next_span = int(edge["m_next"])
        numerator = int(edge["factor_numerator"])
        denominator = int(edge["factor_denominator"])
        left_divisor = 1 << alpha
        right_divisor = 3**next_span
        valid = valid and numerator % left_divisor == 0 and denominator % right_divisor == 0
        current = numerator // left_divisor
        following = denominator // right_divisor
        if amplitudes[index] is not None and amplitudes[index] != current:
            valid = False
        next_index = (index + 1) % len(edges)
        if amplitudes[next_index] is not None and amplitudes[next_index] != following:
            valid = False
        amplitudes[index] = current
        amplitudes[next_index] = following
    if any(value is None for value in amplitudes):
        raise ValueError("incomplete circuit amplitude recovery")
    return tuple(int(value) for value in amplitudes), valid


def normalized_circuit(
    edges: list[dict[str, object]],
    *,
    denominator: int,
    prime: int,
    shared_depth: int,
) -> tuple[dict[str, object], bool]:
    """Normalize the exact scaled circuit at its shared p-adic depth."""
    amplitudes, valid = circuit_amplitudes(edges)
    divisor = prime**shared_depth
    if any(value % divisor for value in amplitudes) or denominator % divisor:
        valid = False
    reduced = tuple(value // divisor for value in amplitudes)
    reduced_denominator = denominator // divisor
    residues = tuple(value % prime for value in reduced)
    transition_rows: list[dict[str, int]] = []
    for index, edge in enumerate(edges):
        following = (index + 1) % len(edges)
        alpha = int(edge["alpha_i"])
        next_span = int(edge["m_next"])
        source = int(edge["source_q"])
        lhs = ((1 << alpha) * reduced[index] - 3**next_span * reduced[following]) % prime
        rhs = (reduced_denominator * source) % prime
        transition_ok = lhs == rhs
        valid = valid and transition_ok
        transition_rows.append(
            {
                "edge": index,
                "residue_i": residues[index],
                "residue_next": residues[following],
                "lhs": lhs,
                "rhs": rhs,
                "ok": int(transition_ok),
            }
        )
    return (
        {
            "residues": residues,
            "distinct_residues": len(set(residues)),
            "zero_residues": sum(value == 0 for value in residues),
            "rhs_nonzero_edges": sum(row["rhs"] != 0 for row in transition_rows),
            "transitions": transition_rows,
        },
        valid,
    )


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object], size_counts: Counter[int], depth_counts: Counter[str]) -> str:
    lines = [
        "# CBR Multi-Chord And Prime-Local Circuit Summary",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {metadata['status']}",
        "",
        f"- prime cases: `{metadata['prime_cases']}`",
        f"- full local-depth cases: `{depth_counts.get('full', 0)}`",
        f"- partial-depth cases: `{depth_counts.get('partial', 0)}`",
        f"- verification failures: `{metadata['failures']}`",
        f"- cases: [`{Path(str(metadata['case_path'])).name}`]({Path(str(metadata['case_path'])).name})",
        f"- exact witnesses: [`{Path(str(metadata['detail_path'])).name}`]({Path(str(metadata['detail_path'])).name})",
        f"- failures: [`{Path(str(metadata['witness_path'])).name}`]({Path(str(metadata['witness_path'])).name})",
        f"- metadata: [`{Path(str(metadata['metadata_path'])).name}`]({Path(str(metadata['metadata_path'])).name})",
        f"- command: `{metadata['command']}`",
        f"- detached session: `{metadata['session_name']}`",
        f"- status check: `screen -ls | rg {metadata['session_name']}`",
        "",
        "## Minimum Anchor-Cancellation Size",
        "",
        "| chords | cases |",
        "|---:|---:|",
    ]
    for size, count in sorted(size_counts.items()):
        lines.append(f"| {size} | {count} |")
    lines.extend(
        [
            "",
            "Every subset sum, chord evaluation, p-adic depth, amplitude",
            "division, and reduced circuit congruence is exact integer arithmetic.",
            "The cases derive from deterministic sampled bridge panels and do not",
            "define a probability law.",
        ]
    )
    return "\n".join(lines) + "\n"


def run_probe(  # noqa: C901
    *,
    structure_prefix: Path,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Run exact multi-chord and normalized-circuit analysis."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    case_path = output_prefix.with_name(output_prefix.name + "_cases.csv")
    detail_path = output_prefix.with_name(output_prefix.name + "_details.jsonl")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (case_path, detail_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    bridge_path = structure_prefix.with_name(structure_prefix.name + "_bridges.csv")
    circuit_path = structure_prefix.with_name(structure_prefix.name + "_circuits.jsonl")
    chord_path = structure_prefix.with_name(structure_prefix.name + "_chords.jsonl")
    bridges: dict[tuple[str, int], dict[str, str]] = {}
    with bridge_path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if int(row["repayment_content_gcd_D"]) > 1:
                bridges[(row["panel"], int(row["ordinal"]))] = row

    metadata: dict[str, object] = {
        "status": "running",
        "structure_prefix": str(structure_prefix),
        "source_bridges": len(bridges),
        "prime_cases": 0,
        "failures": 0,
        "case_path": str(case_path),
        "detail_path": str(detail_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    size_counts: Counter[int] = Counter()
    depth_counts: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["minimum_subset_size_counts"] = dict(sorted(size_counts.items()))
        metadata["depth_class_counts"] = dict(depth_counts)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata, size_counts, depth_counts), encoding="utf-8")

    with (
        case_path.open("w", newline="", encoding="utf-8") as case_handle,
        detail_path.open("w", encoding="utf-8") as detail_handle,
        witness_path.open("w", encoding="utf-8") as witness_handle,
        circuit_path.open(encoding="utf-8") as circuit_handle,
        chord_path.open(encoding="utf-8") as chord_handle,
    ):
        writer = csv.DictWriter(case_handle, fieldnames=CASE_FIELDS)
        writer.writeheader()
        checkpoint()
        try:
            for circuit_line, chord_line in zip(circuit_handle, chord_handle, strict=True):
                circuit = json.loads(circuit_line)
                chord_record = json.loads(chord_line)
                key = (circuit["panel"], int(circuit["ordinal"]))
                if key != (chord_record["panel"], int(chord_record["ordinal"])):
                    raise ValueError("circuit and chord streams are misaligned")
                bridge = bridges.get(key)
                if bridge is None:
                    continue
                n = int(bridge["n"])
                u = int(bridge["u"])
                denominator = (1 << n) - 3**u
                gcd_d = int(bridge["repayment_content_gcd_D"])
                _, _, gamma_mod_d = knight_unit(n, u, denominator)
                chords = list(chord_record["chords"])
                edges = list(circuit["edges"])
                for prime in distinct_prime_factors(gcd_d):
                    gamma = gamma_mod_d % prime
                    contributions = chord_contributions(chords, gamma=gamma, modulus=prime, u=u)
                    anchor = (1 << int(bridge["M_height"])) % prime
                    target = (-anchor) % prime
                    full_sum_ok = (anchor + sum(contributions)) % prime == 0
                    subset = minimum_subset_mod(contributions, target=target, modulus=prime)
                    if subset is None:
                        subset = ()
                        subset_ok = False
                    else:
                        subset_ok = sum(contributions[index] for index in subset) % prime == target
                    depth_g = valuation(gcd_d, prime)
                    depth_d = valuation(denominator, prime)
                    depth_class = "full" if depth_g == depth_d else "partial"
                    normalized, circuit_ok = normalized_circuit(
                        edges,
                        denominator=denominator,
                        prime=prime,
                        shared_depth=depth_g,
                    )
                    if depth_class == "partial" and int(normalized["zero_residues"]) != 0:
                        circuit_ok = False
                    checks_ok = full_sum_ok and subset_ok and circuit_ok
                    selected = [chords[index] for index in subset]
                    row = {
                        "panel": key[0],
                        "ordinal": key[1],
                        "n": n,
                        "u": u,
                        "M_height": bridge["M_height"],
                        "K": bridge["K"],
                        "prime": prime,
                        "prime_depth_G": depth_g,
                        "prime_depth_D": depth_d,
                        "depth_class": depth_class,
                        "chord_count": len(chords),
                        "zero_chord_count": sum(value == 0 for value in contributions),
                        "minimum_anchor_cancellation_size": len(subset),
                        "minimum_anchor_cancellation_fraction": f"{len(subset) / len(chords):.17g}",
                        "minimum_subset_lengths": json.dumps([item["length"] for item in selected]),
                        "minimum_subset_layers": json.dumps([item["layer"] for item in selected]),
                        "minimum_subset_residues": json.dumps([contributions[index] for index in subset]),
                        "reduced_residue_distinct": normalized["distinct_residues"],
                        "reduced_residue_zeros": normalized["zero_residues"],
                        "rhs_nonzero_edges": normalized["rhs_nonzero_edges"],
                        "full_chord_sum_ok": int(full_sum_ok),
                        "subset_sum_ok": int(subset_ok),
                        "circuit_congruence_ok": int(circuit_ok),
                        "all_checks_ok": int(checks_ok),
                    }
                    writer.writerow(row)
                    detail_handle.write(
                        json.dumps(
                            row
                            | {
                                "anchor_residue": anchor,
                                "target_residue": target,
                                "all_chord_contributions": contributions,
                                "minimum_subset_indices": subset,
                                "minimum_subset_chords": selected,
                                "normalized_circuit": normalized,
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                    metadata["prime_cases"] = int(metadata["prime_cases"]) + 1
                    size_counts[len(subset)] += 1
                    depth_counts[depth_class] += 1
                    if not checks_ok:
                        metadata["failures"] = int(metadata["failures"]) + 1
                        witness_handle.write(json.dumps(row, sort_keys=True) + "\n")
                    case_handle.flush()
                    detail_handle.flush()
                    witness_handle.flush()
                    cases = int(metadata["prime_cases"])
                    if cases % checkpoint_every == 0:
                        checkpoint()
                        elapsed = time.time() - float(metadata["started_unix"])
                        print(
                            f"[progress] cases={cases} subsets={dict(size_counts)} "
                            f"depths={dict(depth_counts)} failures={metadata['failures']} elapsed={elapsed:.1f}s",
                            flush=True,
                        )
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
        f"[summary] status={metadata['status']} cases={metadata['prime_cases']} sizes={dict(size_counts)} "
        f"depths={dict(depth_counts)} failures={metadata['failures']} elapsed={metadata['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return metadata


def main() -> None:
    """Run the prime-local derived probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-prefix", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=10)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_cbr_multi_chord.py "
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
