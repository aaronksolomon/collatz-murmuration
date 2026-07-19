#!/usr/bin/env python3
"""Sample exact adversarial legal bridges and rank RBN-R7 divisor deficits."""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
import time
from datetime import date
from pathlib import Path
from typing import Iterator

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_central_bridge_falsification import (  # noqa: E402
    boundary_polynomial,
    polynomial_evaluation_mod,
    remove_global_three_content,
    repayment_product,
)
from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    loss_from_bridge,
    mechanical_weights,
)
from tools.probe_rll_exchange_convexity import rho_profile_gap  # noqa: E402
from tools.probe_singleton_knight_census import knight_unit  # noqa: E402

CLASSES = ("singleton", "interval", "sparse", "tall", "dense", "quantized")

FIELDS = (
    "ordinal",
    "target_n",
    "n",
    "u",
    "z",
    "D_bits",
    "denominator_log2",
    "class",
    "sample_index",
    "bridge",
    "rooted_gaps",
    "K",
    "M_height",
    "boundary_support",
    "reduced_support",
    "primitive_impulses",
    "primitive_fraction",
    "content_v3",
    "boundary_evaluation_gcd_D",
    "repayment_content_gcd_D",
    "content_gcd_equivalence_ok",
    "admissibility_deficit",
    "admissibility_deficit_bits",
    "deficit_fraction_log2",
    "boundary_congruence_survivor",
    "bridge_integer_admissible",
    "rooted_loss",
    "rotation_loss",
    "total_loss",
    "mechanical_mass",
    "normalized_total_loss",
)


def select_near_critical_row(target_n: int) -> tuple[int, int]:
    """Return the closest positive-D coprime IA row at exactly ``target_n``."""
    candidates: list[tuple[float, int]] = []
    for u in range(1, target_n):
        z = target_n - u
        if not (z <= u < 2 * z) or math.gcd(target_n, u) != 1:
            continue
        denominator = (1 << target_n) - 3**u
        if denominator <= 1:
            continue
        candidates.append((target_n * math.log(2) - u * math.log(3), u))
    if not candidates:
        raise ValueError(f"no coprime positive-D IA row at n={target_n}")
    _, u = min(candidates)
    return target_n, u


def mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the lower-mechanical binary gap increments."""
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def gaps_from_bridge(bridge: tuple[int, ...], *, z: int) -> tuple[int, ...]:
    """Invert a nonnegative legal bridge into its rooted gap word."""
    u = len(bridge) - 1
    if u <= 0 or bridge[0] != 0 or bridge[-1] != 0 or any(value < 0 for value in bridge):
        raise ValueError("bridge must be nonnegative with zero endpoints")
    increments = mechanical_increments(u, z)
    gaps = tuple(increments[t] + bridge[t] - bridge[t + 1] for t in range(u))
    if any(value < 0 for value in gaps):
        raise ValueError("bridge violates local legality")
    if sum(gaps) != z:
        raise ArithmeticError("bridge inversion changed total gap mass")
    return gaps


def singleton_bridges(u: int, z: int) -> tuple[tuple[int, ...], ...]:
    """Return every legal rooted singleton bridge in one row."""
    increments = mechanical_increments(u, z)
    bridges = []
    for phase in range(1, u):
        if increments[phase - 1] != 1:
            continue
        values = [0] * (u + 1)
        values[phase] = 1
        bridges.append(tuple(values))
    return tuple(bridges)


def interval_bridge(u: int, z: int, rng: random.Random) -> tuple[int, ...]:
    """Return one legal unit-height interval bridge."""
    increments = mechanical_increments(u, z)
    starts = tuple(phase for phase in range(1, u) if increments[phase - 1] == 1)
    start = rng.choice(starts)
    stop = rng.randrange(start + 1, u + 1)
    return tuple(1 if start <= phase < stop else 0 for phase in range(u + 1))


def random_legal_bridge(u: int, z: int, rng: random.Random, kind: str) -> tuple[int, ...]:
    """Generate one exact legal bridge under a morphology-biased policy."""
    increments = mechanical_increments(u, z)
    values = [0]
    for phase in range(u - 1):
        cap = values[-1] + increments[phase]
        if cap == 0:
            next_height = 0
        elif kind == "sparse":
            next_height = cap if rng.random() < 0.14 else 0
        elif kind == "tall":
            next_height = cap if rng.random() < 0.88 else max(0, cap - rng.randrange(0, min(cap, 2) + 1))
        elif kind == "dense":
            next_height = rng.randrange(cap + 1)
        elif kind == "quantized":
            if rng.random() < 0.72:
                next_height = cap
            else:
                permitted = tuple(value for value in (2, 6, 18, 54) if value <= cap)
                next_height = cap - rng.choice(permitted) if permitted else 0
        else:
            raise ValueError(f"unsupported morphology class: {kind}")
        values.append(next_height)
    values.append(0)
    bridge = tuple(values)
    gaps_from_bridge(bridge, z=z)
    return bridge


def score_bridge(
    *,
    ordinal: int,
    target_n: int,
    n: int,
    u: int,
    kind: str,
    sample_index: int,
    bridge: tuple[int, ...],
) -> dict[str, object]:
    """Return exact arithmetic and loss metrics for one legal bridge."""
    z = n - u
    denominator = (1 << n) - 3**u
    gaps = gaps_from_bridge(bridge, z=z)
    boundary = boundary_polynomial(bridge, u=u, z=z)
    content_v3, reduced = remove_global_three_content(boundary.coefficients)
    reduced_nonzero = tuple(value for value in reduced if value)
    primitive = sum(value % 3 != 0 for value in reduced_nonzero)
    product = repayment_product(reduced, u=u, z=z)
    product_content = 0
    for value in product:
        product_content = math.gcd(product_content, abs(value))
    content_gcd = math.gcd(denominator, product_content)
    _, _, gamma = knight_unit(n, u, denominator)
    evaluation = polynomial_evaluation_mod(reduced, gamma, denominator)
    evaluation_gcd = math.gcd(denominator, evaluation)
    deficit = denominator // content_gcd
    denominator_log2 = math.log2(denominator)
    deficit_log2 = math.log2(deficit)

    weights = mechanical_weights(u, z)
    mass = sum(weights)
    rooted_loss = loss_from_bridge(bridge, weights)
    profile = rho_profile_gap(gaps)
    rotation_loss = profile[0] - min(profile)
    total_loss = rooted_loss + rotation_loss
    modulus = 2 * denominator
    required = (mass - denominator) % modulus
    integer_admissible = rooted_loss % modulus == required
    return {
        "ordinal": ordinal,
        "target_n": target_n,
        "n": n,
        "u": u,
        "z": z,
        "D_bits": denominator.bit_length(),
        "denominator_log2": f"{denominator_log2:.17g}",
        "class": kind,
        "sample_index": sample_index,
        "bridge": json.dumps(bridge),
        "rooted_gaps": json.dumps(gaps),
        "K": boundary.plateau_count,
        "M_height": boundary.max_height,
        "boundary_support": sum(value != 0 for value in boundary.coefficients),
        "reduced_support": len(reduced_nonzero),
        "primitive_impulses": primitive,
        "primitive_fraction": f"{primitive}/{len(reduced_nonzero)}",
        "content_v3": content_v3,
        "boundary_evaluation_gcd_D": evaluation_gcd,
        "repayment_content_gcd_D": content_gcd,
        "content_gcd_equivalence_ok": int(evaluation_gcd == content_gcd),
        "admissibility_deficit": deficit,
        "admissibility_deficit_bits": f"{deficit_log2:.17g}",
        "deficit_fraction_log2": f"{deficit_log2 / denominator_log2:.17g}",
        "boundary_congruence_survivor": int(deficit == 1),
        "bridge_integer_admissible": int(integer_admissible),
        "rooted_loss": rooted_loss,
        "rotation_loss": rotation_loss,
        "total_loss": total_loss,
        "mechanical_mass": mass,
        "normalized_total_loss": f"{total_loss / mass:.17g}",
    }


def iter_class_bridges(*, u: int, z: int, kind: str, samples: int, seed: int) -> Iterator[tuple[int, tuple[int, ...]]]:
    """Yield deterministic or seeded bridges for one adversarial class."""
    rng = random.Random(seed)
    if kind == "singleton":
        for index, bridge in enumerate(singleton_bridges(u, z)):
            yield index, bridge
        return
    for index in range(samples):
        bridge = interval_bridge(u, z, rng) if kind == "interval" else random_legal_bridge(u, z, rng, kind)
        if max(bridge):
            yield index, bridge


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    lines = [
        "# Adversarial Admissibility-Deficit Panel",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {metadata['status']}",
        "",
        f"- target rows: `{metadata['targets']}`",
        f"- samples requested per stochastic class and row: `{metadata['samples_per_class']}`",
        f"- unique legal bridges recorded: `{metadata['records']}`",
        f"- boundary-congruence survivors: `{metadata['boundary_survivors']}`",
        f"- integer-admissible bridges: `{metadata['integer_admissible']}`",
        f"- identity failures: `{metadata['identity_failures']}`",
        f"- records: [`{Path(str(metadata['records_path'])).name}`]({Path(str(metadata['records_path'])).name})",
        f"- witnesses: [`{Path(str(metadata['witnesses_path'])).name}`]({Path(str(metadata['witnesses_path'])).name})",
        f"- metadata: [`{Path(str(metadata['metadata_path'])).name}`]({Path(str(metadata['metadata_path'])).name})",
        f"- command: `{metadata['command']}`",
        f"- detached session: `{metadata['session_name']}`",
        f"- status check: `screen -ls | rg {metadata['session_name']}`",
        "",
        "## Best exact deficits by class",
        "",
        "| class | normalized deficit | deficit bits | deficit | row | ordinal | $K$ | $M$ |",
        "|---|---:|---:|---:|---|---:|---:|---:|",
    ]
    best = dict(metadata["best_by_class"])
    for kind in CLASSES:
        item = best.get(kind)
        if item is None:
            lines.append(f"| {kind} | — | — | — | — | — | — | — |")
        else:
            lines.append(
                f"| {kind} | {item['fraction']} | {item['bits']} | {item['deficit']} | "
                f"$({item['n']},{item['u']})$ | {item['ordinal']} | {item['K']} | {item['M']} |"
            )
    lines.extend(
        [
            "",
            "The deficit is the exact integer quotient",
            r"$D/\gcd(D,\operatorname{cont}[QW_2])$.  Values above one are",
            "nonadmissible, not approximately admissible.  Sampling survival",
            "does not establish a theorem outside the declared finite panel.",
            "",
        ]
    )
    return "\n".join(lines)


def run_panel(  # noqa: C901
    *,
    targets: tuple[int, ...],
    samples_per_class: int,
    seed: int,
    output_prefix: Path,
    progress_seconds: float,
    checkpoint_every: int,
    session_name: str,
) -> dict[str, object]:
    """Run the streaming adversarial panel."""
    records_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    witnesses_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (records_path, witnesses_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "targets": list(targets),
        "samples_per_class": samples_per_class,
        "seed": seed,
        "records": 0,
        "boundary_survivors": 0,
        "integer_admissible": 0,
        "identity_failures": 0,
        "best_by_class": {},
        "records_path": str(records_path),
        "witnesses_path": str(witnesses_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "command": " ".join(sys.argv),
        "session_name": session_name,
        "started_unix": started,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    checkpoint()
    ordinal = 0
    last_progress = started
    status = "interrupted / partial"
    try:
        with (
            records_path.open("x", newline="", encoding="utf-8") as records_file,
            witnesses_path.open("x", encoding="utf-8") as witnesses_file,
        ):
            writer = csv.DictWriter(records_file, fieldnames=FIELDS)
            writer.writeheader()
            records_file.flush()
            for target_n in targets:
                n, u = select_near_critical_row(target_n)
                z = n - u
                seen: set[tuple[int, ...]] = set()
                for class_index, kind in enumerate(CLASSES):
                    class_seed = seed + 100_003 * target_n + 997 * class_index
                    for sample_index, bridge in iter_class_bridges(
                        u=u,
                        z=z,
                        kind=kind,
                        samples=samples_per_class,
                        seed=class_seed,
                    ):
                        if bridge in seen:
                            continue
                        seen.add(bridge)
                        ordinal += 1
                        record = score_bridge(
                            ordinal=ordinal,
                            target_n=target_n,
                            n=n,
                            u=u,
                            kind=kind,
                            sample_index=sample_index,
                            bridge=bridge,
                        )
                        writer.writerow(record)
                        records_file.flush()
                        metadata["records"] = ordinal
                        metadata["boundary_survivors"] = int(metadata["boundary_survivors"]) + int(
                            record["boundary_congruence_survivor"]
                        )
                        metadata["integer_admissible"] = int(metadata["integer_admissible"]) + int(
                            record["bridge_integer_admissible"]
                        )
                        failure = not bool(record["content_gcd_equivalence_ok"])
                        metadata["identity_failures"] = int(metadata["identity_failures"]) + int(failure)
                        if failure or record["boundary_congruence_survivor"] or record["bridge_integer_admissible"]:
                            witnesses_file.write(json.dumps(record, sort_keys=True) + "\n")
                            witnesses_file.flush()

                        bits = float(record["admissibility_deficit_bits"])
                        fraction = float(record["deficit_fraction_log2"])
                        best = dict(metadata["best_by_class"])
                        current = best.get(kind)
                        if current is None or fraction < float(current["fraction"]):
                            best[kind] = {
                                "fraction": fraction,
                                "bits": bits,
                                "deficit": str(record["admissibility_deficit"]),
                                "n": n,
                                "u": u,
                                "ordinal": ordinal,
                                "K": record["K"],
                                "M": record["M_height"],
                            }
                            metadata["best_by_class"] = best

                        now = time.time()
                        if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                            checkpoint()
                            print(
                                f"[progress] target={target_n} row=({n},{u}) class={kind} "
                                f"records={ordinal} survivors={metadata['boundary_survivors']} "
                                f"elapsed={now - started:.1f}s",
                                flush=True,
                            )
                            last_progress = now
                checkpoint()
                print(
                    f"[row] target={target_n} row=({n},{u}) unique={len(seen)} "
                    f"records={ordinal} survivors={metadata['boundary_survivors']}",
                    flush=True,
                )
        status = "complete exact sampled computation"
    finally:
        metadata["status"] = status
        metadata["finished_unix"] = time.time()
        checkpoint()
        print(
            f"[summary] status={status} records={metadata['records']} "
            f"survivors={metadata['boundary_survivors']} "
            f"integer={metadata['integer_admissible']} failures={metadata['identity_failures']} "
            f"elapsed={metadata['elapsed_seconds']:.1f}s",
            flush=True,
        )
    return metadata


def parse_targets(text: str) -> tuple[int, ...]:
    """Parse a comma-separated target list."""
    targets = tuple(int(value) for value in text.split(",") if value.strip())
    if not targets or any(value < 3 for value in targets):
        raise ValueError("targets must contain integers at least three")
    return targets


def parse_target_range(text: str) -> tuple[int, ...]:
    """Parse an inclusive ``START:STOP`` target range."""
    parts = text.split(":")
    if len(parts) != 2:
        raise ValueError("target range must have START:STOP form")
    start, stop = (int(value) for value in parts)
    if start < 3 or stop < start:
        raise ValueError("target range must satisfy 3 <= START <= STOP")
    return tuple(range(start, stop + 1))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    target_group = parser.add_mutually_exclusive_group()
    target_group.add_argument("--targets")
    target_group.add_argument("--target-range")
    parser.add_argument("--samples-per-class", type=int, default=500)
    parser.add_argument("--seed", type=int, default=20260719)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="adversarial_admissibility_deficit")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    targets = (
        parse_target_range(args.target_range)
        if args.target_range
        else parse_targets(args.targets or "40,60,80,120,160,220,300")
    )
    run_panel(
        targets=targets,
        samples_per_class=args.samples_per_class,
        seed=args.seed,
        output_prefix=args.output_prefix,
        progress_seconds=args.progress_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
    )


if __name__ == "__main__":
    main()
