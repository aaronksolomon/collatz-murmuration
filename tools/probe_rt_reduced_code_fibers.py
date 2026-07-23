#!/usr/bin/env python3
"""Exhaust reduced-code fibers and bounded carry cycles on one legal language."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterator

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cylinders import cylinder_pair, word_summary  # noqa: E402
from collatz.resonant_transfer import mechanical_increments, sheet_parameters  # noqa: E402
from tools.probe_constrained_rho_floor_loss import rooted_from_bridge  # noqa: E402
from tools.probe_rt_sheet_crf_normalization import reduced_weights  # noqa: E402
from tools.probe_rt_short_carry_decoder import decode_short_carry  # noqa: E402


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def legal_bridges(n0: int, u0: int, *, height: int = 2) -> Iterator[tuple[int, ...]]:
    """Yield every legal endpoint-zero bridge without scanning illegal words."""
    if height < 0:
        raise ValueError("height must be nonnegative")
    increments = mechanical_increments(sheet_parameters(n0, u0))[:u0]
    path = [0]

    def visit(phase: int) -> Iterator[tuple[int, ...]]:
        if phase == u0:
            if path[-1] == 0:
                yield tuple(path)
            return
        current = path[-1]
        for next_height in range(height + 1):
            if next_height <= current + increments[phase]:
                path.append(next_height)
                yield from visit(phase + 1)
                path.pop()

    yield from visit(0)


def bridge_loss(bridge: tuple[int, ...], *, weights: tuple[int, ...]) -> int:
    """Return the exact integral height-two loss."""
    if len(bridge) != len(weights) + 1 or max(bridge) > 2:
        raise ValueError("bridge does not match the height-two weight system")
    numerator4 = sum((0, 2, 3)[bridge[index]] * weight for index, weight in enumerate(weights))
    loss, remainder = divmod(numerator4, 4)
    if remainder:
        raise ArithmeticError("legal reduced loss is unexpectedly nonintegral")
    return loss


def _parity_word(bridge: tuple[int, ...], *, n0: int, u0: int) -> tuple[int, ...]:
    gaps = rooted_from_bridge(bridge, n0 - u0)
    return tuple(value for gap in gaps for value in (1, *(0,) * gap))


def cylinder_record(bridge: tuple[int, ...], *, n0: int, u0: int) -> dict[str, int]:
    """Return the exact cylinder decoration used by RT-R9.16."""
    pair = cylinder_pair(word_summary(_parity_word(bridge, n0=n0, u0=u0)))
    return {"R": pair.residue, "H": pair.endpoint, "tau": pair.endpoint - pair.residue}


def find_heterogeneous_cycles(  # noqa: C901
    *,
    defects: tuple[int, ...],
    mathsf_u: int,
    mathsf_v: int,
    carry_bound: int,
    max_length: int,
) -> tuple[dict[str, object], ...]:
    """Return every primitive heterogeneous closure through ``max_length``."""
    if max_length < 2:
        raise ValueError("cycle length bound must be at least two")
    d0 = mathsf_u - mathsf_v
    inverse_u = pow(mathsf_u, -1, d0)
    defect_set = set(defects)
    found: dict[tuple[tuple[int, int], ...], dict[str, object]] = {}

    def canonical(sequence: tuple[int, ...], carries: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
        paired = tuple(zip(sequence, carries, strict=True))
        return min(paired[index:] + paired[:index] for index in range(len(paired)))

    for first_defect in defects:
        first_code = inverse_u * first_defect % d0
        for first_carry in range(-carry_bound, carry_bound + 1):
            base_code = (first_code - first_carry) % d0
            intercept = first_defect - mathsf_u * first_carry

            def visit(
                potential: int,
                sequence: tuple[int, ...],
                carries: tuple[int, ...],
            ) -> None:
                depth = len(sequence)
                if depth >= 2 and potential == 0:
                    if len(set(sequence)) > 1:
                        key = canonical(sequence, carries)
                        found.setdefault(
                            key,
                            {
                                "base_code": base_code,
                                "intercept": intercept,
                                "defects": sequence,
                                "carries": carries,
                            },
                        )
                    return
                if depth >= max_length:
                    return
                for carry in range(-carry_bound, carry_bound + 1):
                    target = intercept + d0 * potential + mathsf_u * carry
                    if target in defect_set:
                        visit(
                            potential + carry,
                            (*sequence, target),
                            (*carries, carry),
                        )

            visit(first_carry, (first_defect,), (first_carry,))
    return tuple(found.values())


def _summary_text(metadata: dict[str, object]) -> str:
    return rf"""# RT Reduced-Code Fibers And Bounded Carry Cycles

Date: 2026-07-22  
Status: {metadata["status"]}

- reduced row: `({metadata["n0"]},{metadata["u0"]})`
- height cap: `{metadata["height"]}`
- legal bridges: `{metadata["legal_bridges"]}`
- distinct losses: `{metadata["distinct_losses"]}`
- distinct translated codes: `{metadata["distinct_codes"]}`
- non-singleton code fibers: `{metadata["non_singleton_fibers"]}`
- maximum fiber size: `{metadata["maximum_fiber_size"]}`
- decoder-reaching unordered short pairs: `{metadata["decoder_reaching_pairs"]}`
- decoder acceptances: `{metadata["decoder_acceptances"]}`
- heterogeneous primitive cycles through length `{metadata["max_cycle_length"]}`:
  `{metadata["heterogeneous_cycles"]}`
- language: [`{Path(str(metadata["language_path"])).name}`]({Path(str(metadata["language_path"])).name})
- fibers: [`{Path(str(metadata["fiber_path"])).name}`]({Path(str(metadata["fiber_path"])).name})
- short pairs: [`{Path(str(metadata["pair_path"])).name}`]({Path(str(metadata["pair_path"])).name})
- cycles: [`{Path(str(metadata["cycle_path"])).name}`]({Path(str(metadata["cycle_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

The language is exhaustive under

```math
K_0=K_{{u_0}}=0,\qquad
0\le K_s\le2,\qquad
K_{{s+1}}\le K_s+\epsilon_s.
```

For every translated-code fiber and every unordered code pair with centered
distance at most $2C_2^{{\mathrm{{sh}}}}$, the pass retains exact loss,
cylinder, carry, potential, and intercept data.  The bounded cycle search uses

```math
\delta_j=q+D_0r_j+\mathsf Uc_j,\qquad
r_{{j+1}}=r_j+c_j,
```

and exhausts primitive returns to $r=0$ through the displayed length.  Nothing
is claimed at greater height, on another row, or beyond that cycle length.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    n0: int,
    u0: int,
    output_prefix: Path,
    max_cycle_length: int,
    checkpoint_every: int,
    session_name: str,
    command: str,
    log_path: Path,
) -> dict[str, object]:
    """Run the exhaustive reduced-code fiber and bounded-cycle audit."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    language_path = output_prefix.with_name(output_prefix.name + "_language.csv")
    fiber_path = output_prefix.with_name(output_prefix.name + "_fibers.jsonl")
    pair_path = output_prefix.with_name(output_prefix.name + "_short_pairs.jsonl")
    cycle_path = output_prefix.with_name(output_prefix.name + "_cycles.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (language_path, fiber_path, pair_path, cycle_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    mathsf_u = 1 << n0
    mathsf_v = 3**u0
    d0 = mathsf_u - mathsf_v
    weights = reduced_weights(n0, u0)
    carry_bound = 3 * sum(weights) // (4 * mathsf_u)
    inverse_u = pow(mathsf_u, -1, d0)
    metadata: dict[str, object] = {
        "status": "running",
        "n0": n0,
        "u0": u0,
        "height": 2,
        "carry_bound": carry_bound,
        "no_wrap": 4 * carry_bound < d0,
        "max_cycle_length": max_cycle_length,
        "legal_bridges": 0,
        "distinct_losses": 0,
        "distinct_codes": 0,
        "non_singleton_fibers": 0,
        "maximum_fiber_size": 0,
        "decoder_reaching_pairs": 0,
        "decoder_acceptances": 0,
        "heterogeneous_cycles": 0,
        "language_path": str(language_path),
        "fiber_path": str(fiber_path),
        "pair_path": str(pair_path),
        "cycle_path": str(cycle_path),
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

    rows: list[dict[str, object]] = []
    buckets: defaultdict[int, list[dict[str, object]]] = defaultdict(list)
    fields = ("index", "bridge", "loss", "translated_code")
    with language_path.open("x", newline="", encoding="utf-8") as language_handle:
        writer = csv.DictWriter(language_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        for index, bridge in enumerate(legal_bridges(n0, u0)):
            loss = bridge_loss(bridge, weights=weights)
            code = inverse_u * loss % d0
            record: dict[str, object] = {
                "index": index,
                "bridge": bridge,
                "loss": loss,
                "translated_code": code,
            }
            rows.append(record)
            buckets[code].append(record)
            writer.writerow({**record, "bridge": json.dumps(bridge, separators=(",", ":"))})
            metadata["legal_bridges"] = index + 1
            if (index + 1) % checkpoint_every == 0:
                language_handle.flush()
                checkpoint()
                print(f"[language] bridges={index + 1} codes={len(buckets)}", flush=True)

    metadata["distinct_losses"] = len({int(record["loss"]) for record in rows})
    metadata["distinct_codes"] = len(buckets)
    metadata["non_singleton_fibers"] = sum(len(records) > 1 for records in buckets.values())
    metadata["maximum_fiber_size"] = max(map(len, buckets.values()))
    checkpoint()

    cylinder_cache: dict[int, dict[str, int]] = {}

    def decorated(record: dict[str, object]) -> dict[str, object]:
        index = int(record["index"])
        if index not in cylinder_cache:
            cylinder_cache[index] = cylinder_record(tuple(int(value) for value in record["bridge"]), n0=n0, u0=u0)
        return {**record, "cylinder": cylinder_cache[index]}

    fiber_quotients: Counter[int] = Counter()
    with fiber_path.open("x", encoding="utf-8") as fiber_handle:
        for code, records in buckets.items():
            if len(records) < 2:
                continue
            decorated_records = [decorated(record) for record in records]
            for left, right in itertools.combinations(decorated_records, 2):
                quotient, remainder = divmod(int(right["loss"]) - int(left["loss"]), d0)
                if remainder:
                    raise ArithmeticError("same-code loss difference is not divisible by D0")
                fiber_quotients[quotient] += 1
            fiber_handle.write(
                json.dumps(
                    {"translated_code": code, "records": decorated_records},
                    separators=(",", ":"),
                )
                + "\n"
            )
            fiber_handle.flush()
    metadata["fiber_loss_quotients"] = dict(fiber_quotients)
    checkpoint()

    pair_stage_counts: Counter[str] = Counter()
    pair_chords: Counter[tuple[int, int]] = Counter()
    pair_oscillations: Counter[int] = Counter()
    with pair_path.open("x", encoding="utf-8") as pair_handle:
        for code, left_records in buckets.items():
            pair_sources: list[tuple[int, dict[str, object], dict[str, object]]] = []
            pair_sources.extend((0, left, right) for left, right in itertools.combinations(left_records, 2))
            for h in range(1, 2 * carry_bound + 1):
                pair_sources.extend(
                    (h, left, right) for left in left_records for right in buckets.get((code + h) % d0, ())
                )
            for h, left, right in pair_sources:
                decoded = decode_short_carry(
                    defects=(int(left["loss"]), int(right["loss"])),
                    mathsf_u=mathsf_u,
                    mathsf_v=mathsf_v,
                    carry_bound=carry_bound,
                )
                if not decoded["difference_sum_divisible"]:
                    pair_stage_counts["difference_sum"] += 1
                    continue
                if not decoded["carry_range_ok"]:
                    pair_stage_counts["carry_range"] += 1
                    continue
                pair_stage_counts["accepted" if decoded["constant_intercept"] else "intercept_variation"] += 1
                metadata["decoder_reaching_pairs"] = int(metadata["decoder_reaching_pairs"]) + 1
                metadata["decoder_acceptances"] = int(metadata["decoder_acceptances"]) + int(
                    bool(decoded["constant_intercept"])
                )
                intercepts = tuple(int(value) for value in decoded["intercepts"])
                chord = int(right["loss"]) - int(left["loss"])
                oscillation = max(intercepts) - min(intercepts)
                pair_chords[(h, chord)] += 1
                pair_oscillations[oscillation] += 1
                pair_handle.write(
                    json.dumps(
                        {
                            "h": h,
                            "left": decorated(left),
                            "right": decorated(right),
                            "loss_chord": chord,
                            "carries": decoded["carries"],
                            "potential": decoded["potential"],
                            "intercepts": intercepts,
                            "intercept_oscillation": oscillation,
                            "constant_intercept": decoded["constant_intercept"],
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                pair_handle.flush()
    metadata["pair_stage_counts"] = dict(pair_stage_counts)
    metadata["pair_chords"] = {f"{h}:{chord}": count for (h, chord), count in pair_chords.items()}
    metadata["pair_oscillations"] = dict(pair_oscillations)
    checkpoint()

    cycles = find_heterogeneous_cycles(
        defects=tuple(int(record["loss"]) for record in rows),
        mathsf_u=mathsf_u,
        mathsf_v=mathsf_v,
        carry_bound=carry_bound,
        max_length=max_cycle_length,
    )
    with cycle_path.open("x", encoding="utf-8") as cycle_handle:
        for cycle in cycles:
            cycle_handle.write(json.dumps(cycle, separators=(",", ":")) + "\n")
            cycle_handle.flush()
    metadata["heterogeneous_cycles"] = len(cycles)
    metadata["cycle_length_counts"] = dict(Counter(len(cycle["defects"]) for cycle in cycles))
    metadata["status"] = "complete exact reduced-code fiber and bounded-cycle audit"
    checkpoint()
    print(
        f"[summary] legal={len(rows)} fibers={metadata['non_singleton_fibers']} "
        f"short_pairs={metadata['decoder_reaching_pairs']} cycles={len(cycles)}",
        flush=True,
    )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n0", type=int, required=True)
    parser.add_argument("--u0", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-cycle-length", type=int, default=13)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--command", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    arguments = parser.parse_args()
    run_probe(
        n0=arguments.n0,
        u0=arguments.u0,
        output_prefix=arguments.output_prefix,
        max_cycle_length=arguments.max_cycle_length,
        checkpoint_every=arguments.checkpoint_every,
        session_name=arguments.session_name,
        command=arguments.command,
        log_path=arguments.log_path,
    )


if __name__ == "__main__":
    main()
