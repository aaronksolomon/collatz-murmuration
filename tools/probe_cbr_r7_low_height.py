#!/usr/bin/env python3
"""Sample exact CBR-R5-surviving height-one/two bridges for CBR-R7."""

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

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import (  # noqa: E402
    gaps_from_bridge,
    mechanical_increments,
    select_near_critical_row,
)
from tools.probe_cbr_r5_residual import (  # noqa: E402
    score_r5_record,
)
from tools.probe_central_bridge_falsification import (  # noqa: E402
    boundary_polynomial,
    polynomial_evaluation_mod,
    repayment_product,
)
from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    is_primitive,
    loss_from_bridge,
    mechanical_weights,
)
from tools.probe_singleton_knight_census import knight_unit  # noqa: E402

CLASS_HEIGHTS = {
    "h1_sparse": 1,
    "h1_dense": 1,
    "h1_sticky": 1,
    "h2_dense": 2,
    "h2_sticky": 2,
    "h2_reset": 2,
}

FIELDS = (
    "ordinal",
    "attempt",
    "n",
    "u",
    "z",
    "class",
    "sample_index",
    "bridge",
    "rooted_gaps",
    "primitive",
    "K",
    "M_height",
    "boundary_l1",
    "source_gap_lengths",
    "max_source_gap",
    "r5_profile_lhs",
    "r5_profile_rhs",
    "r5_profile_log2_ratio",
    "response_positive",
    "response_sign_changes",
    "response_negative_coefficients",
    "response_zero_coefficients",
    "response_minimum",
    "response_maximum",
    "scaled_U0",
    "scaled_U_last",
    "scaled_U_min_increment",
    "scaled_U_upper_slack",
    "octave_ordered",
    "positivity_octave_equivalence_ok",
    "boundary_evaluation_gcd_D",
    "repayment_content_gcd_D",
    "content_gcd_equivalence_ok",
    "admissibility_deficit",
    "admissibility_deficit_bits",
    "deficit_fraction_log2",
    "boundary_congruence_survivor",
    "bridge_integer_admissible",
)


def capped_legal_bridge(  # noqa: C901
    u: int, z: int, *, height: int, kind: str, rng: random.Random
) -> tuple[int, ...]:
    """Generate a legal bridge whose values are capped at one or two."""
    if height not in (1, 2) or CLASS_HEIGHTS.get(kind) != height:
        raise ValueError("generator class and requested height disagree")
    increments = mechanical_increments(u, z)
    values = [0]
    for phase in range(u - 1):
        current = values[-1]
        cap = min(height, current + increments[phase])
        if cap == 0:
            next_height = 0
        elif kind == "h1_sparse":
            next_height = int(rng.random() < 0.18)
        elif kind == "h1_dense":
            next_height = int(rng.random() < 0.68)
        elif kind == "h1_sticky":
            threshold = 0.93 if current else 0.52
            next_height = int(rng.random() < threshold)
        elif kind == "h2_dense":
            next_height = rng.randrange(cap + 1)
        elif kind == "h2_sticky":
            if current == 2 and cap == 2:
                next_height = 2 if rng.random() < 0.92 else rng.randrange(2)
            elif rng.random() < 0.72:
                next_height = cap
            else:
                next_height = rng.randrange(cap + 1)
        elif kind == "h2_reset":
            draw = rng.random()
            if cap == 2:
                next_height = 2 if draw < 0.58 else (1 if draw < 0.70 else 0)
            else:
                next_height = int(draw < 0.48)
        else:
            raise ValueError(f"unsupported low-height class: {kind}")
        values.append(next_height)
    values.append(0)
    bridge = tuple(values)
    gaps_from_bridge(bridge, z=z)
    return bridge


def inverse_boundary(coefficients: tuple[int, ...]) -> tuple[int, ...]:
    """Apply the CBR-R2 cumulative inverse to an ordinary coefficient vector."""
    u = len(coefficients)
    if u == 0:
        raise ValueError("boundary vector must be nonempty")
    values = [sum(coefficients)]
    for r in range(1, u):
        values.append(values[-1] + coefficients[u - r])
    return tuple(values)


def cyclic_sign_changes(values: tuple[int, ...]) -> int:
    """Count cyclic sign changes, treating zero as its own obstruction."""
    if not values:
        raise ValueError("sign sequence must be nonempty")
    signs = tuple(1 if value > 0 else -1 if value < 0 else 0 for value in values)
    return sum(signs[index] != signs[(index + 1) % len(signs)] for index in range(len(signs)))


def score_low_height_bridge(  # noqa: C901
    *,
    ordinal: int,
    attempt: int,
    n: int,
    u: int,
    kind: str,
    sample_index: int,
    bridge: tuple[int, ...],
) -> dict[str, object] | None:
    """Score one bridge, returning only records not excluded by CBR-R5."""
    z = n - u
    gaps = gaps_from_bridge(bridge, z=z)
    boundary = boundary_polynomial(bridge, u=u, z=z)
    r5 = score_r5_record(
        {
            "ordinal": str(ordinal),
            "n": str(n),
            "u": str(u),
            "z": str(z),
            "class": kind,
            "K": str(boundary.plateau_count),
            "M_height": str(boundary.max_height),
            "bridge": json.dumps(bridge),
        }
    )
    if r5["r5_profile_excluded"]:
        return None

    denominator = (1 << n) - 3**u
    product = repayment_product(boundary.coefficients, u=u, z=z)
    response_positive = all(value > 0 for value in product)
    knight_response = tuple(product[(t * z) % u] for t in range(u))
    scaled_u = inverse_boundary(product)
    increments = tuple(scaled_u[index] - scaled_u[index - 1] for index in range(1, u))
    octave_ordered = (
        all(scaled_u[index] < scaled_u[index + 1] for index in range(u - 1)) and scaled_u[-1] < 2 * scaled_u[0]
    )
    equivalence_ok = response_positive == octave_ordered

    product_content = 0
    for value in product:
        product_content = math.gcd(product_content, abs(value))
    content_gcd = math.gcd(denominator, product_content)
    _, _, gamma = knight_unit(n, u, denominator)
    evaluation = polynomial_evaluation_mod(boundary.coefficients, gamma, denominator)
    evaluation_gcd = math.gcd(denominator, evaluation)
    deficit = denominator // content_gcd
    denominator_log2 = math.log2(denominator)
    deficit_log2 = math.log2(deficit)

    weights = mechanical_weights(u, z)
    rooted_loss = loss_from_bridge(bridge, weights)
    modulus = 2 * denominator
    required = (sum(weights) - denominator) % modulus
    integer_admissible = rooted_loss % modulus == required
    return {
        "ordinal": ordinal,
        "attempt": attempt,
        "n": n,
        "u": u,
        "z": z,
        "class": kind,
        "sample_index": sample_index,
        "bridge": json.dumps(bridge),
        "rooted_gaps": json.dumps(gaps),
        "primitive": int(is_primitive(gaps)),
        "K": boundary.plateau_count,
        "M_height": boundary.max_height,
        "boundary_l1": r5["boundary_l1"],
        "source_gap_lengths": r5["source_gap_lengths"],
        "max_source_gap": r5["max_source_gap"],
        "r5_profile_lhs": r5["r5_profile_lhs"],
        "r5_profile_rhs": r5["r5_profile_rhs"],
        "r5_profile_log2_ratio": r5["r5_profile_log2_ratio"],
        "response_positive": int(response_positive),
        "response_sign_changes": cyclic_sign_changes(knight_response),
        "response_negative_coefficients": sum(value < 0 for value in product),
        "response_zero_coefficients": sum(value == 0 for value in product),
        "response_minimum": min(product),
        "response_maximum": max(product),
        "scaled_U0": scaled_u[0],
        "scaled_U_last": scaled_u[-1],
        "scaled_U_min_increment": min(increments) if increments else 0,
        "scaled_U_upper_slack": 2 * scaled_u[0] - scaled_u[-1],
        "octave_ordered": int(octave_ordered),
        "positivity_octave_equivalence_ok": int(equivalence_ok),
        "boundary_evaluation_gcd_D": evaluation_gcd,
        "repayment_content_gcd_D": content_gcd,
        "content_gcd_equivalence_ok": int(evaluation_gcd == content_gcd),
        "admissibility_deficit": deficit,
        "admissibility_deficit_bits": f"{deficit_log2:.17g}",
        "deficit_fraction_log2": f"{deficit_log2 / denominator_log2:.17g}",
        "boundary_congruence_survivor": int(deficit == 1),
        "bridge_integer_admissible": int(integer_admissible),
        "_response_product": product,
        "_scaled_U": scaled_u,
    }


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    by_class = dict(metadata["by_class"])
    records_name = Path(str(metadata["records_path"])).name
    details_name = Path(str(metadata["details_path"])).name
    witnesses_name = Path(str(metadata["witnesses_path"])).name
    metadata_name = Path(str(metadata["metadata_path"])).name
    lines = [
        "# CBR-R7 Targeted Low-Height Panel",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {metadata['status']}",
        "",
        f"- target range: `{metadata['target_range']}`",
        f"- target rows: `{len(metadata['target_rows'])}`",
        f"- samples requested per class and row: `{metadata['samples_per_class']}`",
        f"- attempts: `{metadata['attempts']}`",
        f"- unique exact-height bridges: `{metadata['unique_bridges']}`",
        f"- CBR-R5 exclusions: `{metadata['r5_excluded']}`",
        f"- CBR-R5 not-excluded records: `{metadata['records']}`",
        f"- CBR-R7 mixed/nonpositive-response exclusions: `{metadata['r7_sign_excluded']}`",
        f"- positive/octave-ordered responses: `{metadata['response_positive']}`",
        f"- nontrivial divisor gcds: `{metadata['nontrivial_gcd']}`",
        f"- boundary-congruence hits: `{metadata['boundary_survivors']}`",
        f"- full bridge hits: `{metadata['integer_admissible']}`",
        f"- identity/equivalence failures: `{metadata['failures']}`",
        f"- records: [`{records_name}`]({records_name})",
        f"- exact response details: [`{details_name}`]({details_name})",
        f"- witnesses: [`{witnesses_name}`]({witnesses_name})",
        f"- metadata: [`{metadata_name}`]({metadata_name})",
        f"- command: `{metadata['command']}`",
        f"- detached session: `{metadata['session_name']}`",
        f"- status check: `screen -ls | rg {metadata['session_name']}`",
    ]
    if metadata.get("selection_manifest"):
        manifest_name = Path(str(metadata["selection_manifest"])).name
        lines.append(f"- row-selection manifest: [`{manifest_name}`]({manifest_name})")
    lines.extend(
        [
            "",
            "## Counts By Generator",
            "",
            "| class | attempts | unique exact height | R5 excluded | retained | positive response | nontrivial gcd |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for kind in CLASS_HEIGHTS:
        values = by_class.get(kind, {})
        lines.append(
            f"| {kind} | {values.get('attempts', 0)} | {values.get('unique', 0)} | "
            f"{values.get('r5_excluded', 0)} | {values.get('records', 0)} | "
            f"{values.get('response_positive', 0)} | {values.get('nontrivial_gcd', 0)} |"
        )
    lines.extend(
        [
            "",
            "Every retained record is primitive and has exact height one or",
            "two.  A nonpositive response is incompatible with least-period",
            "admissibility by CBR-R7.  Positive response and octave ordering",
            "are necessary conditions only; neither implies admissibility.",
            "The panel is a deterministic seeded sample, not an enumeration.",
            "",
        ]
    )
    return "\n".join(lines)


def run_panel(  # noqa: C901
    *,
    min_n: int,
    max_n: int,
    samples_per_class: int,
    seed: int,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    targets: tuple[int, ...] | None = None,
    extra_metadata: dict[str, object] | None = None,
) -> dict[str, object]:
    """Run the streaming targeted CBR-R7 panel."""
    records_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    details_path = output_prefix.with_name(output_prefix.name + "_details.jsonl")
    witnesses_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (records_path, details_path, witnesses_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    if min_n < 3 or max_n < min_n:
        raise ValueError("target range must satisfy 3 <= min_n <= max_n")
    target_rows = targets or tuple(range(min_n, max_n + 1))
    if not target_rows or any(n < min_n or n > max_n for n in target_rows):
        raise ValueError("explicit targets must lie inside the declared range")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "target_range": [min_n, max_n],
        "target_rows": list(target_rows),
        "samples_per_class": samples_per_class,
        "seed": seed,
        "attempts": 0,
        "unique_bridges": 0,
        "height_rejects": 0,
        "duplicates": 0,
        "r5_excluded": 0,
        "records": 0,
        "r7_sign_excluded": 0,
        "response_positive": 0,
        "nontrivial_gcd": 0,
        "boundary_survivors": 0,
        "integer_admissible": 0,
        "failures": 0,
        "by_class": {},
        "best_positive_deficit": None,
        "records_path": str(records_path),
        "details_path": str(details_path),
        "witnesses_path": str(witnesses_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "command": " ".join(sys.argv),
        "session_name": session_name,
        "started_unix": started,
    }
    if extra_metadata:
        metadata.update(extra_metadata)

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    checkpoint()
    last_progress = started
    status = "interrupted / partial"
    accepted_ordinal = 0
    try:
        with (
            records_path.open("x", newline="", encoding="utf-8") as records_file,
            details_path.open("x", encoding="utf-8") as details_file,
            witnesses_path.open("x", encoding="utf-8") as witnesses_file,
        ):
            writer = csv.DictWriter(records_file, fieldnames=FIELDS)
            writer.writeheader()
            records_file.flush()
            for n in target_rows:
                _, u = select_near_critical_row(n)
                z = n - u
                seen: set[tuple[int, ...]] = set()
                for class_index, (kind, target_height) in enumerate(CLASS_HEIGHTS.items()):
                    rng = random.Random(seed + 100_003 * n + 997 * class_index)
                    for sample_index in range(samples_per_class):
                        metadata["attempts"] = int(metadata["attempts"]) + 1
                        attempt = int(metadata["attempts"])
                        by_class = {key: dict(value) for key, value in dict(metadata["by_class"]).items()}
                        class_counts = by_class.setdefault(kind, {})
                        class_counts["attempts"] = int(class_counts.get("attempts", 0)) + 1
                        metadata["by_class"] = by_class
                        bridge = capped_legal_bridge(u, z, height=target_height, kind=kind, rng=rng)
                        if max(bridge) != target_height:
                            metadata["height_rejects"] = int(metadata["height_rejects"]) + 1
                            continue
                        if bridge in seen:
                            metadata["duplicates"] = int(metadata["duplicates"]) + 1
                            continue
                        seen.add(bridge)
                        metadata["unique_bridges"] = int(metadata["unique_bridges"]) + 1
                        class_counts["unique"] = int(class_counts.get("unique", 0)) + 1
                        candidate_ordinal = accepted_ordinal + 1
                        record = score_low_height_bridge(
                            ordinal=candidate_ordinal,
                            attempt=attempt,
                            n=n,
                            u=u,
                            kind=kind,
                            sample_index=sample_index,
                            bridge=bridge,
                        )
                        if record is None:
                            metadata["r5_excluded"] = int(metadata["r5_excluded"]) + 1
                            class_counts["r5_excluded"] = int(class_counts.get("r5_excluded", 0)) + 1
                            continue
                        accepted_ordinal += 1
                        record["ordinal"] = accepted_ordinal
                        metadata["records"] = accepted_ordinal
                        class_counts["records"] = int(class_counts.get("records", 0)) + 1

                        response_product = record.pop("_response_product")
                        scaled_u = record.pop("_scaled_U")
                        writer.writerow(record)
                        records_file.flush()
                        details_file.write(
                            json.dumps(
                                {
                                    "ordinal": accepted_ordinal,
                                    "response_product": response_product,
                                    "scaled_U": scaled_u,
                                },
                                sort_keys=True,
                            )
                            + "\n"
                        )
                        details_file.flush()

                        positive = bool(record["response_positive"])
                        metadata["response_positive"] = int(metadata["response_positive"]) + int(positive)
                        metadata["r7_sign_excluded"] = int(metadata["r7_sign_excluded"]) + int(not positive)
                        class_counts["response_positive"] = int(class_counts.get("response_positive", 0)) + int(
                            positive
                        )
                        nontrivial_gcd = int(record["repayment_content_gcd_D"]) > 1
                        metadata["nontrivial_gcd"] = int(metadata["nontrivial_gcd"]) + int(nontrivial_gcd)
                        class_counts["nontrivial_gcd"] = int(class_counts.get("nontrivial_gcd", 0)) + int(
                            nontrivial_gcd
                        )
                        metadata["boundary_survivors"] = int(metadata["boundary_survivors"]) + int(
                            record["boundary_congruence_survivor"]
                        )
                        metadata["integer_admissible"] = int(metadata["integer_admissible"]) + int(
                            record["bridge_integer_admissible"]
                        )
                        failure = not bool(record["positivity_octave_equivalence_ok"]) or not bool(
                            record["content_gcd_equivalence_ok"]
                        )
                        metadata["failures"] = int(metadata["failures"]) + int(failure)
                        if failure or record["boundary_congruence_survivor"] or record["bridge_integer_admissible"]:
                            witnesses_file.write(json.dumps(record, sort_keys=True) + "\n")
                            witnesses_file.flush()

                        if positive:
                            fraction = float(record["deficit_fraction_log2"])
                            current = metadata["best_positive_deficit"]
                            if current is None or fraction < float(current["fraction"]):
                                metadata["best_positive_deficit"] = {
                                    "fraction": fraction,
                                    "deficit": str(record["admissibility_deficit"]),
                                    "n": n,
                                    "u": u,
                                    "class": kind,
                                    "K": record["K"],
                                    "M": record["M_height"],
                                    "ordinal": accepted_ordinal,
                                }

                        now = time.time()
                        if attempt % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                            checkpoint()
                            print(
                                f"[progress] n={n} attempts={attempt} unique={metadata['unique_bridges']} "
                                f"r5_excluded={metadata['r5_excluded']} records={accepted_ordinal} "
                                f"positive={metadata['response_positive']} elapsed={now - started:.1f}s",
                                flush=True,
                            )
                            last_progress = now
                checkpoint()
                print(
                    f"[row] n={n} u={u} unique={len(seen)} records={accepted_ordinal} "
                    f"positive={metadata['response_positive']}",
                    flush=True,
                )
        status = "complete exact sampled computation"
    finally:
        metadata["status"] = status
        metadata["finished_unix"] = time.time()
        checkpoint()
        print(
            f"[summary] status={status} attempts={metadata['attempts']} "
            f"records={metadata['records']} positive={metadata['response_positive']} "
            f"hits={metadata['boundary_survivors']} failures={metadata['failures']} "
            f"elapsed={metadata['elapsed_seconds']:.1f}s",
            flush=True,
        )
    return metadata


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=40)
    parser.add_argument("--max-n", type=int, default=300)
    parser.add_argument("--samples-per-class", type=int, default=100)
    parser.add_argument("--seed", type=int, default=20260719)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=500)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="cbr_r7_low_height")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    run_panel(
        min_n=args.min_n,
        max_n=args.max_n,
        samples_per_class=args.samples_per_class,
        seed=args.seed,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
    )


if __name__ == "__main__":
    main()
