#!/usr/bin/env python3
"""Locate the exact height-two legal-loss wall and audit its first crossing."""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter, defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cylinders import cylinder_pair, word_summary  # noqa: E402
from collatz.resonant_transfer import mechanical_increments, sheet_parameters  # noqa: E402
from tools.probe_constrained_rho_floor_loss import rooted_from_bridge  # noqa: E402
from tools.probe_rt_sheet_crf_normalization import (  # noqa: E402
    legal_reduced_bridges,
    reduced_loss,
    reduced_weights,
)
from tools.probe_rt_short_carry_decoder import decode_short_carry  # noqa: E402


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def closest_positive_row(u0: int) -> tuple[int, int]:
    """Return the least positive-denominator row at fixed ``u0``."""
    if u0 < 1:
        raise ValueError("u0 must be positive")
    n0 = (3**u0).bit_length()
    if math.gcd(n0, u0) != 1:
        raise ValueError("the closest row is not reduced")
    return n0, u0


def exact_height_two_maximum(n0: int, u0: int) -> tuple[int, tuple[int, ...]]:
    """Return four times the exact legal loss maximum and one maximizing bridge."""
    increments = mechanical_increments(sheet_parameters(n0, u0))[:u0]
    weights = reduced_weights(n0, u0)
    states: dict[int, tuple[int, tuple[int, ...]]] = {0: (0, ())}
    multipliers = (0, 2, 3)
    for phase, increment in enumerate(increments):
        next_states: dict[int, tuple[int, tuple[int, ...]]] = {}
        for current_height, (score, path) in states.items():
            for next_height in range(3):
                if next_height > current_height + increment:
                    continue
                candidate = score + multipliers[current_height] * weights[phase]
                incumbent = next_states.get(next_height)
                if incumbent is None or candidate > incumbent[0]:
                    next_states[next_height] = (candidate, (*path, current_height))
        states = next_states
    score, path = states[0]
    return score, (*path, 0)


def _parity_word(bridge: tuple[int, ...], *, n0: int, u0: int) -> tuple[int, ...]:
    gaps = rooted_from_bridge(bridge, n0 - u0)
    return tuple(value for gap in gaps for value in (1, *(0,) * gap))


def _bridge_record(index: int, bridge: tuple[int, ...], *, n0: int, u0: int) -> dict[str, object]:
    loss = reduced_loss(bridge, n0=n0, u0=u0)
    if loss.denominator != 1:
        raise ArithmeticError("first-crossing legal loss is unexpectedly nonintegral")
    cylinders = cylinder_pair(word_summary(_parity_word(bridge, n0=n0, u0=u0)))
    nonzero = tuple(position for position, height in enumerate(bridge) if height)
    return {
        "index": index,
        "bridge": bridge,
        "loss": int(loss),
        "cylinder_R": cylinders.residue,
        "cylinder_H": cylinders.endpoint,
        "cylinder_tau": cylinders.endpoint - cylinders.residue,
        "first_nonzero": nonzero[0] if nonzero else None,
        "last_nonzero": nonzero[-1] if nonzero else None,
        "left_state": bridge[:4],
        "right_state": bridge[-4:],
    }


def short_code_collisions(
    n0: int, u0: int
) -> tuple[tuple[dict[str, object], ...], tuple[dict[str, object], ...], dict[str, int]]:
    """Return the exhaustive legal language and all decoder-reaching short pairs."""
    mathsf_u = 1 << n0
    mathsf_v = 3**u0
    d0 = mathsf_u - mathsf_v
    weights = reduced_weights(n0, u0)
    carry_bound = 3 * sum(weights) // (4 * mathsf_u)
    inverse_u = pow(mathsf_u, -1, d0)
    language = tuple(
        _bridge_record(index, bridge, n0=n0, u0=u0)
        for index, bridge in enumerate(legal_reduced_bridges(n0, u0, height=2))
    )
    buckets: defaultdict[int, list[dict[str, object]]] = defaultdict(list)
    for record in language:
        buckets[inverse_u * int(record["loss"]) % d0].append(record)

    collisions: list[dict[str, object]] = []
    candidate_pairs = 0
    for code, left_records in buckets.items():
        for h in range(1, 2 * carry_bound + 1):
            right_records = buckets.get((code + h) % d0, ())
            for left in left_records:
                for right in right_records:
                    decoded = decode_short_carry(
                        defects=(int(left["loss"]), int(right["loss"])),
                        mathsf_u=mathsf_u,
                        mathsf_v=mathsf_v,
                        carry_bound=carry_bound,
                    )
                    candidate_pairs += 1
                    if not decoded["difference_sum_divisible"] or not decoded["carry_range_ok"]:
                        continue
                    intercepts = tuple(int(value) for value in decoded["intercepts"])
                    collisions.append(
                        {
                            "h": h,
                            "left": left,
                            "right": right,
                            "loss_chord": int(right["loss"]) - int(left["loss"]),
                            "wall": mathsf_u + mathsf_v,
                            "wall_residual": mathsf_u + mathsf_v - abs(int(right["loss"]) - int(left["loss"])),
                            "carries": decoded["carries"],
                            "potential": decoded["potential"],
                            "intercepts": intercepts,
                            "intercept_oscillation": max(intercepts) - min(intercepts),
                            "constant_intercept": decoded["constant_intercept"],
                        }
                    )
    statistics = {
        "legal_bridges": len(language),
        "distinct_losses": len({int(record["loss"]) for record in language}),
        "distinct_codes": len(buckets),
        "max_code_multiplicity": max(map(len, buckets.values())),
        "short_candidate_pairs": candidate_pairs,
        "decoder_reaching_pairs": len(collisions),
        "decoder_acceptances": sum(bool(record["constant_intercept"]) for record in collisions),
        "carry_bound": carry_bound,
    }
    return language, tuple(collisions), statistics


def _summary_text(metadata: dict[str, object]) -> str:
    return rf"""# RT Exact Legal-Loss Wall

Date: 2026-07-22  
Status: {metadata["status"]}

- closest reduced rows scanned: `{metadata["rows_scanned"]}`
- scan domain: `$2\le u_0\le {metadata["max_u"]}$`
- first exact wall crossing: `{metadata["first_crossing"]}`
- first-crossing legal bridges: `{metadata["legal_bridges"]}`
- distinct losses / translated codes: `{metadata["distinct_losses"]}` / `{metadata["distinct_codes"]}`
- decoder-reaching short pairs: `{metadata["decoder_reaching_pairs"]}`
- decoder acceptances: `{metadata["decoder_acceptances"]}`
- wall scan: [`{Path(str(metadata["scan_path"])).name}`]({Path(str(metadata["scan_path"])).name})
- first-crossing language: [`{Path(str(metadata["language_path"])).name}`]({Path(str(metadata["language_path"])).name})
- collision certificates: [`{Path(str(metadata["collision_path"])).name}`]({Path(str(metadata["collision_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For each reduced closest positive row, the scan computes

```math
4\Delta_{{\max}}^{{(2)}}=
\max_{{K_0=K_{{u_0}}=0}}
\sum_{{s=0}}^{{u_0-1}}\omega_s^{{(0)}}
\left(4-\frac{{4}}{{2^{{K_s}}}}\right),
\qquad
K_{{s+1}}\le K_s+\epsilon_s,\quad 0\le K_s\le2.
```

The exact wall is crossed when
$4\Delta_{{\max}}^{{(2)}}\ge4(\mathsf U+\mathsf V)$.
At the first crossing, every legal bridge is enumerated and every pair whose
translated codes differ by `$1\le h\le2C_2$` is checked by the RT-R9 decoder.
Nothing is claimed outside the displayed finite domain and height cap.
"""


def run_probe(  # noqa: C901
    *,
    output_prefix: Path,
    max_u: int,
    checkpoint_every: int,
    session_name: str,
    command: str,
    log_path: Path,
) -> dict[str, object]:
    """Run the exact wall scan and first-crossing collision audit."""
    if max_u < 2 or checkpoint_every < 1:
        raise ValueError("invalid scan bound or checkpoint interval")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    scan_path = output_prefix.with_name(output_prefix.name + "_scan.csv")
    language_path = output_prefix.with_name(output_prefix.name + "_language.csv")
    collision_path = output_prefix.with_name(output_prefix.name + "_collisions.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (scan_path, language_path, collision_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "max_u": max_u,
        "rows_scanned": 0,
        "first_crossing": None,
        "legal_bridges": 0,
        "distinct_losses": 0,
        "distinct_codes": 0,
        "decoder_reaching_pairs": 0,
        "decoder_acceptances": 0,
        "scan_path": str(scan_path),
        "language_path": str(language_path),
        "collision_path": str(collision_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    first_crossing: tuple[int, int] | None = None
    scan_fields = (
        "n0",
        "u0",
        "U",
        "V",
        "D0",
        "max_loss_times_4",
        "wall_times_4",
        "crosses_wall",
        "maximizing_bridge",
    )
    with scan_path.open("x", newline="", encoding="utf-8") as scan_handle:
        writer = csv.DictWriter(scan_handle, fieldnames=scan_fields)
        writer.writeheader()
        checkpoint()
        for u0 in range(2, max_u + 1):
            n0 = (3**u0).bit_length()
            if math.gcd(n0, u0) != 1:
                continue
            maximum4, witness = exact_height_two_maximum(n0, u0)
            mathsf_u = 1 << n0
            mathsf_v = 3**u0
            wall4 = 4 * (mathsf_u + mathsf_v)
            crosses = maximum4 >= wall4
            if crosses and first_crossing is None:
                first_crossing = (n0, u0)
            writer.writerow(
                {
                    "n0": n0,
                    "u0": u0,
                    "U": mathsf_u,
                    "V": mathsf_v,
                    "D0": mathsf_u - mathsf_v,
                    "max_loss_times_4": maximum4,
                    "wall_times_4": wall4,
                    "crosses_wall": int(crosses),
                    "maximizing_bridge": json.dumps(witness, separators=(",", ":")),
                }
            )
            metadata["rows_scanned"] = int(metadata["rows_scanned"]) + 1
            if int(metadata["rows_scanned"]) % checkpoint_every == 0:
                scan_handle.flush()
                checkpoint()
                print(
                    f"[progress] rows={metadata['rows_scanned']} row=({n0},{u0}) crosses={int(crosses)}",
                    flush=True,
                )
    if first_crossing is None:
        raise RuntimeError("no exact wall crossing found in the declared domain")
    metadata["first_crossing"] = list(first_crossing)
    checkpoint()
    language, collisions, statistics = short_code_collisions(*first_crossing)
    metadata.update(statistics)
    language_fields = (
        "index",
        "bridge",
        "loss",
        "translated_code",
        "cylinder_R",
        "cylinder_H",
        "cylinder_tau",
        "first_nonzero",
        "last_nonzero",
        "left_state",
        "right_state",
    )
    n0, u0 = first_crossing
    mathsf_u = 1 << n0
    d0 = mathsf_u - 3**u0
    inverse_u = pow(mathsf_u, -1, d0)
    with language_path.open("x", newline="", encoding="utf-8") as language_handle:
        writer = csv.DictWriter(language_handle, fieldnames=language_fields)
        writer.writeheader()
        for record in language:
            writer.writerow(
                {
                    **record,
                    "bridge": json.dumps(record["bridge"], separators=(",", ":")),
                    "translated_code": inverse_u * int(record["loss"]) % d0,
                    "left_state": json.dumps(record["left_state"], separators=(",", ":")),
                    "right_state": json.dumps(record["right_state"], separators=(",", ":")),
                }
            )
    with collision_path.open("x", encoding="utf-8") as collision_handle:
        for record in collisions:
            collision_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
            collision_handle.flush()
    oscillations = Counter(int(record["intercept_oscillation"]) for record in collisions)
    chords = Counter(int(record["loss_chord"]) for record in collisions)
    metadata["intercept_oscillations"] = dict(oscillations)
    metadata["loss_chords"] = dict(chords)
    metadata["status"] = "complete exact legal-loss wall audit"
    checkpoint()
    print(
        f"[summary] first_crossing={first_crossing} legal={len(language)} "
        f"short_pairs={len(collisions)} accepted={metadata['decoder_acceptances']}",
        flush=True,
    )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-u", type=int, default=306)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--command", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    arguments = parser.parse_args()
    run_probe(
        output_prefix=arguments.output_prefix,
        max_u=arguments.max_u,
        checkpoint_every=arguments.checkpoint_every,
        session_name=arguments.session_name,
        command=arguments.command,
        log_path=arguments.log_path,
    )


if __name__ == "__main__":
    main()
