#!/usr/bin/env python3
"""Calibrate exact RT-C6 motif transport on the upper-convergent row (485,306)."""

from __future__ import annotations

import argparse
import csv
import json
import random
import time
from collections import Counter, defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_low_height_structure import contracted_circuit  # noqa: E402
from tools.probe_cbr_pin_lift import pin_defects, refined_pin_minimum  # noqa: E402
from tools.probe_cbr_r7_low_height import (  # noqa: E402
    capped_legal_bridge,
    score_low_height_bridge,
)
from tools.probe_cbr_span_pin import crt_minimum_amplitude  # noqa: E402
from tools.probe_central_bridge_falsification import boundary_polynomial  # noqa: E402
from tools.probe_rt_pin_descent import _amplitude_caps, crt_descent  # noqa: E402

N = 485
U = 306
Z = N - U
KINDS = ("h2_dense", "h2_sticky", "h2_reset")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def transport_signature(edge: dict[str, object], next_edge: dict[str, object]) -> tuple[object, ...]:
    """Return the row-independent mechanical signature used by RT-C6."""
    return (
        int(edge["m_i"]),
        int(edge["m_next"]),
        int(next_edge["m_next"]),
        int(edge["nu_i"]),
        int(next_edge["nu_i"]),
        int(edge["source_q"]),
        int(next_edge["source_q"]),
        str(edge["source_type"]),
        str(next_edge["source_type"]),
    )


def load_target_signatures(path: Path) -> dict[tuple[object, ...], list[dict[str, object]]]:
    """Load strengthened RT-C1 motifs grouped by transport signature."""
    targets: dict[tuple[object, ...], list[dict[str, object]]] = defaultdict(list)
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["strengthens_first_bound"]:
                targets[transport_signature(record["edge"], record["next_edge"])].append(record)
    if not targets:
        raise ValueError("target motif stream contains no strengthened motifs")
    return dict(targets)


def _pins(edges: list[dict[str, object]]) -> tuple[int, ...]:
    count = len(edges)
    return tuple(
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


def _summary_text(metadata: dict[str, object]) -> str:
    return f"""# RT-C6 Upper-Convergent Motif-Transport Calibration

Date: 2026-07-22  
Status: {metadata["status"]}

- target row: `({N},{U})`
- requested attempts: `{metadata["requested_attempts"]}`
- completed attempts: `{metadata["attempts"]}`
- unique exact-height-two bridges: `{metadata["unique_bridges"]}`
- R5 exclusions: `{metadata["r5_excluded"]}`
- nonpositive repayment responses: `{metadata["nonpositive_response"]}`
- positive-response circuits: `{metadata["positive_circuits"]}`
- mechanically matched bridges: `{metadata["matched_bridges"]}`
- matched embeddings: `{metadata["matched_embeddings"]}`
- exact full-key matches: `{metadata["exact_key_matches"]}`
- radius-two strengthened embeddings: `{metadata["radius_two_strengthened"]}`
- pin-perfect matched bridges: `{metadata["pin_perfect"]}`
- exact construction failures: `{metadata["failures"]}`
- signature counts: `{json.dumps(metadata.get("signature_counts", {}), sort_keys=True)}`
- attempts: [`{Path(str(metadata["attempt_path"])).name}`]({Path(str(metadata["attempt_path"])).name})
- matched bridges: [`{Path(str(metadata["bridge_path"])).name}`]({Path(str(metadata["bridge_path"])).name})
- embedding certificates: [`{Path(str(metadata["embedding_path"])).name}`]({Path(str(metadata["embedding_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

This deterministic calibration samples only primitive exact-height-two legal
bridges on $(485,306)$ and retains a bridge as an RT-C6 realization only when
its exact contracted circuit contains one of the mechanically transported
signatures extracted from the two $(65,41)$ first-lift survivors.  Sampling
absence is not a non-realizability theorem.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    motif_path: Path,
    output_prefix: Path,
    attempts: int,
    seed: int,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Run the targeted RT-C6 calibration."""
    if attempts < 1 or checkpoint_every < 1:
        raise ValueError("attempt and checkpoint counts must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    attempt_path = output_prefix.with_name(output_prefix.name + "_attempts.csv")
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.jsonl")
    embedding_path = output_prefix.with_name(output_prefix.name + "_embeddings.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (attempt_path, bridge_path, embedding_path, failure_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    targets = load_target_signatures(motif_path)
    target_ids = {signature: index for index, signature in enumerate(sorted(targets, key=repr))}
    metadata: dict[str, object] = {
        "status": "running",
        "requested_attempts": attempts,
        "attempts": 0,
        "unique_bridges": 0,
        "height_rejects": 0,
        "duplicates": 0,
        "nonprimitive": 0,
        "r5_excluded": 0,
        "nonpositive_response": 0,
        "positive_circuits": 0,
        "matched_bridges": 0,
        "matched_embeddings": 0,
        "exact_key_matches": 0,
        "radius_two_strengthened": 0,
        "pin_perfect": 0,
        "failures": 0,
        "target_signatures": len(targets),
        "target_motifs": sum(len(records) for records in targets.values()),
        "motif_path": str(motif_path),
        "attempt_path": str(attempt_path),
        "bridge_path": str(bridge_path),
        "embedding_path": str(embedding_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "seed": seed,
        "started_unix": time.time(),
    }
    seen: set[tuple[int, ...]] = set()
    signature_counts: Counter[int] = Counter()

    def checkpoint() -> None:
        metadata["signature_counts"] = {str(key): value for key, value in sorted(signature_counts.items())}
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    fields = ("attempt", "kind", "outcome", "K", "matched_embeddings")
    with (
        attempt_path.open("x", newline="", encoding="utf-8") as attempt_handle,
        bridge_path.open("x", encoding="utf-8") as bridge_handle,
        embedding_path.open("x", encoding="utf-8") as embedding_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        writer = csv.DictWriter(attempt_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        for attempt in range(1, attempts + 1):
            kind = KINDS[(attempt - 1) % len(KINDS)]
            rng = random.Random(seed + 1_000_003 * attempt)
            outcome = "unknown"
            edge_count = ""
            matched_count = 0
            try:
                bridge = capped_legal_bridge(U, Z, height=2, kind=kind, rng=rng)
                metadata["attempts"] = attempt
                if max(bridge) != 2:
                    metadata["height_rejects"] = int(metadata["height_rejects"]) + 1
                    outcome = "height_reject"
                    continue
                if bridge in seen:
                    metadata["duplicates"] = int(metadata["duplicates"]) + 1
                    outcome = "duplicate"
                    continue
                seen.add(bridge)
                metadata["unique_bridges"] = int(metadata["unique_bridges"]) + 1
                score = score_low_height_bridge(
                    ordinal=attempt,
                    attempt=attempt,
                    n=N,
                    u=U,
                    kind=kind,
                    sample_index=attempt,
                    bridge=bridge,
                )
                if score is None:
                    metadata["r5_excluded"] = int(metadata["r5_excluded"]) + 1
                    outcome = "r5_excluded"
                    continue
                if not score["primitive"]:
                    metadata["nonprimitive"] = int(metadata["nonprimitive"]) + 1
                    outcome = "nonprimitive"
                    continue
                if not score["response_positive"]:
                    metadata["nonpositive_response"] = int(metadata["nonpositive_response"]) + 1
                    outcome = "nonpositive_response"
                    continue
                boundary_record = boundary_polynomial(bridge, u=U, z=Z)
                edges, circuit_ok = contracted_circuit(
                    coefficients=boundary_record.coefficients,
                    response_product=tuple(score["_response_product"]),
                    heights=boundary_record.knight_heights,
                    n=N,
                    u=U,
                    z=Z,
                )
                if not circuit_ok:
                    raise ArithmeticError("contracted circuit validation failed")
                metadata["positive_circuits"] = int(metadata["positive_circuits"]) + 1
                edge_count = len(edges)
                matches = [
                    (index, transport_signature(edge, edges[(index + 1) % len(edges)]))
                    for index, edge in enumerate(edges)
                    if transport_signature(edge, edges[(index + 1) % len(edges)]) in targets
                ]
                if not matches:
                    outcome = "no_transport_signature"
                    continue

                pins = _pins(edges)
                a_values = tuple(1 << int(edge["alpha_i"]) for edge in edges)
                b_values = tuple(3 ** int(edge["m_next"]) for edge in edges)
                q_values = tuple(int(edge["source_q"]) for edge in edges)
                defects = pin_defects(a=a_values, b=b_values, q=q_values, pins=pins)
                caps = _amplitude_caps(
                    {"edges": edges, "n": N, "u": U},
                    pins,
                )
                descent = crt_descent(a=a_values, b=b_values, q=q_values, caps=caps)
                metadata["matched_bridges"] = int(metadata["matched_bridges"]) + 1
                metadata["pin_perfect"] = int(metadata["pin_perfect"]) + int(not any(defects))
                matched_count = len(matches)
                metadata["matched_embeddings"] = int(metadata["matched_embeddings"]) + matched_count
                bridge_handle.write(
                    json.dumps(
                        {
                            "attempt": attempt,
                            "kind": kind,
                            "bridge": bridge,
                            "K": len(edges),
                            "edges": edges,
                            "pins": pins,
                            "defects": defects,
                            "caps": caps,
                            "descent": descent,
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                for center, signature in matches:
                    next_index = (center + 1) % len(edges)
                    second_defect = a_values[next_index] * defects[center] + b_values[center] * defects[next_index]
                    full_key = (
                        a_values[center],
                        b_values[center],
                        defects[center],
                        defects[next_index],
                        second_defect,
                        q_values[center],
                        q_values[next_index],
                        int(edges[center]["m_i"]),
                        int(edges[center]["m_next"]),
                        int(edges[next_index]["m_next"]),
                    )
                    target_keys = {tuple(record["canonical_key"]) for record in targets[signature]}
                    exact_key = full_key in target_keys
                    radius_two = refined_pin_minimum(
                        index=center,
                        radius=2,
                        a=a_values,
                        b=b_values,
                        q=q_values,
                    )[0]
                    strengthens = radius_two > pins[center]
                    signature_id = target_ids[signature]
                    signature_counts[signature_id] += 1
                    metadata["exact_key_matches"] = int(metadata["exact_key_matches"]) + int(exact_key)
                    metadata["radius_two_strengthened"] = int(metadata["radius_two_strengthened"]) + int(strengthens)
                    embedding_handle.write(
                        json.dumps(
                            {
                                "attempt": attempt,
                                "center": center,
                                "signature_id": signature_id,
                                "transport_signature": signature,
                                "source_motif_origins": [
                                    [record["ordinal"], record["center"]] for record in targets[signature]
                                ],
                                "full_key": full_key,
                                "exact_source_key_match": exact_key,
                                "pin": pins[center],
                                "radius_two_pin": radius_two,
                                "radius_two_strengthens": strengthens,
                                "edge": edges[center],
                                "next_edge": edges[next_index],
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                outcome = "matched"
            except Exception as error:  # noqa: BLE001 - retain exact failed attempt
                metadata["failures"] = int(metadata["failures"]) + 1
                outcome = "failure"
                failure_handle.write(
                    json.dumps(
                        {"attempt": attempt, "kind": kind, "error": f"{type(error).__name__}: {error}"},
                        separators=(",", ":"),
                    )
                    + "\n"
                )
            finally:
                writer.writerow(
                    {
                        "attempt": attempt,
                        "kind": kind,
                        "outcome": outcome,
                        "K": edge_count,
                        "matched_embeddings": matched_count,
                    }
                )
                if attempt % checkpoint_every == 0:
                    attempt_handle.flush()
                    bridge_handle.flush()
                    embedding_handle.flush()
                    failure_handle.flush()
                    checkpoint()
                    print(
                        f"[progress] attempts={attempt}/{attempts} positive={metadata['positive_circuits']} "
                        f"matched={metadata['matched_bridges']} embeddings={metadata['matched_embeddings']} "
                        f"failures={metadata['failures']}",
                        flush=True,
                    )
    metadata["status"] = "complete exact sampled calibration"
    checkpoint()
    print(
        f"[summary] attempts={metadata['attempts']} positive={metadata['positive_circuits']} "
        f"matched={metadata['matched_bridges']} embeddings={metadata['matched_embeddings']} "
        f"exact_keys={metadata['exact_key_matches']} failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--motif-path", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--attempts", type=int, default=10_000)
    parser.add_argument("--seed", type=int, default=20260722)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_c6_motif_transport.py "
        f"--motif-path {args.motif_path} --output-prefix {args.output_prefix} "
        f"--attempts {args.attempts} --seed {args.seed} --checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        motif_path=args.motif_path,
        output_prefix=args.output_prefix,
        attempts=args.attempts,
        seed=args.seed,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
