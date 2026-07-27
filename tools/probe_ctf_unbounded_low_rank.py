#!/usr/bin/env python3
"""Search a finite full-arc catalog for state-unbounded rank-one and rank-two circuits."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, order=True)
class ArcGroup:
    """Arc multiplier pair and its determined temporal/physical lengths."""

    dyadic: int
    ternary: int
    temporal_length: int
    physical_length: int


def rank_one_state(*, dyadic: int, ternary: int, source: int) -> int | None:
    """Return the positive integral fixed state of one arc, if it exists."""
    determinant = dyadic - ternary
    if determinant <= 0:
        return None
    state, remainder = divmod(source, determinant)
    return state if remainder == 0 and state > 0 else None


def rank_two_states(
    *,
    first: ArcGroup,
    first_source: int,
    second: ArcGroup,
    second_source: int,
) -> tuple[int, int] | None:
    """Return the positive integral states of an ordered two-arc circuit."""
    determinant = first.dyadic * second.dyadic - first.ternary * second.ternary
    if determinant <= 0:
        return None
    numerator = second.ternary * first_source + first.dyadic * second_source
    first_state, remainder = divmod(numerator, determinant)
    if remainder:
        return None
    second_numerator = first.ternary * first_state + first_source
    second_state, remainder = divmod(second_numerator, first.dyadic)
    if remainder or first_state <= 0 or second_state <= 0:
        return None
    return first_state, second_state


def matching_rank_two_sources(
    *,
    first: ArcGroup,
    first_sources: tuple[int, ...],
    second: ArcGroup,
    second_sources: tuple[int, ...],
    witness_limit: int,
) -> tuple[int, tuple[tuple[int, int, int, int], ...]]:
    """Count ordered source pairs closing at rank two and retain bounded witnesses."""
    determinant = first.dyadic * second.dyadic - first.ternary * second.ternary
    if determinant <= 0:
        return 0, ()
    inverse = pow(first.ternary, -1, determinant)
    second_by_residue: dict[int, list[int]] = defaultdict(list)
    for source in second_sources:
        second_by_residue[source % determinant].append(source)
    matches = 0
    witnesses: list[tuple[int, int, int, int]] = []
    for first_source in first_sources:
        target = (-second.dyadic * first_source * inverse) % determinant
        candidates = second_by_residue.get(target, ())
        matches += len(candidates)
        if len(witnesses) >= witness_limit:
            continue
        for second_source in candidates:
            states = rank_two_states(
                first=first,
                first_source=first_source,
                second=second,
                second_source=second_source,
            )
            if states is None:
                raise ArithmeticError("rank-two congruence produced a nonintegral circuit")
            witnesses.append((first_source, second_source, *states))
            if len(witnesses) >= witness_limit:
                break
    return matches, tuple(witnesses)


def _open_catalog(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", newline="", encoding="utf-8")
    return path.open("r", newline="", encoding="utf-8")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _group_payload(group: ArcGroup) -> dict[str, int]:
    return {
        "dyadic": group.dyadic,
        "ternary": group.ternary,
        "temporal_length": group.temporal_length,
        "physical_length": group.physical_length,
    }


def _summary(metadata: dict[str, object]) -> str:
    return f"""# CTF State-Unbounded Low-Rank Full-Arc Circuits

Date: 2026-07-27
Status: {metadata["status"]}

- input catalog: `{metadata["catalog_path"]}`
- catalog SHA-256: `{metadata["catalog_sha256"]}`
- distinct arc types: `{metadata["catalog_arc_types"]}`
- multiplier groups: `{metadata["multiplier_groups"]}`
- rank-one circuits: `{metadata["rank_one_circuits"]}`
- ordered rank-two group pairs tested: `{metadata["rank_two_group_pairs_tested"]}`
- positive-determinant rank-two group pairs: `{metadata["rank_two_positive_determinant_pairs"]}`
- ordered rank-two circuits: `{metadata["rank_two_circuits"]}`
- written witnesses exceeding prior state bound: `{metadata["written_witnesses_above_prior_bound"]}`
- prior comparison bound: `{metadata["prior_state_bound"]}`
- group-pair records: [`{Path(str(metadata["pair_path"])).name}`]({Path(str(metadata["pair_path"])).name})
- bounded witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For an ordered pair

```math
A_1x_2-B_1x_1=Q_1,
\\qquad
A_2x_1-B_2x_2=Q_2,
```

the probe tests the exact state-free closure condition

```math
A_1A_2-B_1B_2>0,
\\qquad
A_1A_2-B_1B_2
\\mid
A_2Q_1+B_1Q_2.
```

Every match is reconstructed with exact integer arithmetic and checked
phasewise for positive integral states. The search is exhaustive for ranks one
and two over the displayed finite arc catalog, with no bound on state size.
It freely mixes catalogued arcs across rows and bridges. It does not test arc
types absent from the input catalog or circuits of rank three and above.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    catalog_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    max_witnesses: int,
    prior_state_bound: int,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the compact state-unbounded low-rank circuit census."""
    if checkpoint_every < 1 or progress_seconds <= 0 or max_witnesses < 0:
        raise ValueError("checkpoint, progress, and witness limits are invalid")
    if prior_state_bound < 1:
        raise ValueError("prior state bound must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    pair_path = output_prefix.with_name(output_prefix.name + "_group_pairs.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_cycles.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (pair_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "catalog_path": str(catalog_path),
        "catalog_sha256": _sha256(catalog_path),
        "catalog_arc_types": 0,
        "multiplier_groups": 0,
        "rank_one_circuits": 0,
        "rank_two_group_pairs_tested": 0,
        "rank_two_positive_determinant_pairs": 0,
        "rank_two_circuits": 0,
        "written_witnesses_above_prior_bound": 0,
        "witnesses_written": 0,
        "max_witnesses": max_witnesses,
        "prior_state_bound": prior_state_bound,
        "pair_path": str(pair_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")

    groups_mutable: dict[ArcGroup, set[int]] = defaultdict(set)
    checkpoint()
    last_progress = started
    with _open_catalog(catalog_path) as catalog_handle:
        reader = csv.DictReader(catalog_handle)
        expected = {"dyadic", "ternary", "source", "temporal_length", "physical_length"}
        if set(reader.fieldnames or ()) != expected:
            raise ValueError("catalog columns do not match the CTF full-arc schema")
        for row_index, row in enumerate(reader, start=1):
            group = ArcGroup(
                int(row["dyadic"]),
                int(row["ternary"]),
                int(row["temporal_length"]),
                int(row["physical_length"]),
            )
            source = int(row["source"])
            if min(group.dyadic, group.ternary, source) <= 0:
                raise ValueError("catalog contains a nonpositive arc parameter")
            groups_mutable[group].add(source)
            metadata["catalog_arc_types"] = row_index
            now = time.time()
            catalog_checkpoint_every = max(10_000, 1_000 * checkpoint_every)
            if row_index % catalog_checkpoint_every == 0 or now - last_progress >= progress_seconds:
                metadata["multiplier_groups"] = len(groups_mutable)
                checkpoint()
                print(
                    f"[catalog] arcs={row_index} groups={len(groups_mutable)} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    groups = {group: tuple(sorted(sources)) for group, sources in groups_mutable.items()}
    ordered_groups = tuple(sorted(groups))
    metadata["multiplier_groups"] = len(groups)
    checkpoint()

    pair_fields = (
        "first_dyadic",
        "first_ternary",
        "first_temporal_length",
        "first_physical_length",
        "first_sources",
        "second_dyadic",
        "second_ternary",
        "second_temporal_length",
        "second_physical_length",
        "second_sources",
        "determinant",
        "positive_determinant",
        "rank_two_circuits",
    )
    with (
        pair_path.open("x", newline="", encoding="utf-8") as pair_handle,
        witness_path.open("x", encoding="utf-8") as witness_handle,
    ):
        pair_writer = csv.DictWriter(pair_handle, fieldnames=pair_fields)
        pair_writer.writeheader()
        pair_handle.flush()

        for group in ordered_groups:
            for source in groups[group]:
                state = rank_one_state(
                    dyadic=group.dyadic,
                    ternary=group.ternary,
                    source=source,
                )
                if state is None:
                    continue
                metadata["rank_one_circuits"] = int(metadata["rank_one_circuits"]) + 1
                if int(metadata["witnesses_written"]) < max_witnesses:
                    if state > prior_state_bound:
                        metadata["written_witnesses_above_prior_bound"] = (
                            int(metadata["written_witnesses_above_prior_bound"]) + 1
                        )
                    witness_handle.write(
                        json.dumps(
                            {
                                "rank": 1,
                                "arc": {**_group_payload(group), "source": source},
                                "states": [state],
                            },
                            sort_keys=True,
                        )
                        + "\n"
                    )
                    witness_handle.flush()
                    metadata["witnesses_written"] = int(metadata["witnesses_written"]) + 1

        total_pairs = len(ordered_groups) ** 2
        for first in ordered_groups:
            for second in ordered_groups:
                determinant = first.dyadic * second.dyadic - first.ternary * second.ternary
                remaining_witnesses = max(0, max_witnesses - int(metadata["witnesses_written"]))
                matches, witnesses = matching_rank_two_sources(
                    first=first,
                    first_sources=groups[first],
                    second=second,
                    second_sources=groups[second],
                    witness_limit=remaining_witnesses,
                )
                metadata["rank_two_group_pairs_tested"] = int(metadata["rank_two_group_pairs_tested"]) + 1
                metadata["rank_two_positive_determinant_pairs"] = int(
                    metadata["rank_two_positive_determinant_pairs"]
                ) + int(determinant > 0)
                metadata["rank_two_circuits"] = int(metadata["rank_two_circuits"]) + matches
                for first_source, second_source, first_state, second_state in witnesses:
                    if max(first_state, second_state) > prior_state_bound:
                        metadata["written_witnesses_above_prior_bound"] = (
                            int(metadata["written_witnesses_above_prior_bound"]) + 1
                        )
                    witness_handle.write(
                        json.dumps(
                            {
                                "rank": 2,
                                "first_arc": {**_group_payload(first), "source": first_source},
                                "second_arc": {**_group_payload(second), "source": second_source},
                                "states": [first_state, second_state],
                            },
                            sort_keys=True,
                        )
                        + "\n"
                    )
                    witness_handle.flush()
                    metadata["witnesses_written"] = int(metadata["witnesses_written"]) + 1
                pair_writer.writerow(
                    {
                        "first_dyadic": first.dyadic,
                        "first_ternary": first.ternary,
                        "first_temporal_length": first.temporal_length,
                        "first_physical_length": first.physical_length,
                        "first_sources": len(groups[first]),
                        "second_dyadic": second.dyadic,
                        "second_ternary": second.ternary,
                        "second_temporal_length": second.temporal_length,
                        "second_physical_length": second.physical_length,
                        "second_sources": len(groups[second]),
                        "determinant": determinant,
                        "positive_determinant": int(determinant > 0),
                        "rank_two_circuits": matches,
                    }
                )
                tested = int(metadata["rank_two_group_pairs_tested"])
                now = time.time()
                if tested % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    pair_handle.flush()
                    checkpoint()
                    print(
                        f"[rank-two] pairs={tested}/{total_pairs} circuits="
                        f"{metadata['rank_two_circuits']} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now

    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] arcs={metadata['catalog_arc_types']} groups={len(groups)} "
        f"rank1={metadata['rank_one_circuits']} rank2={metadata['rank_two_circuits']} "
        f"elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--max-witnesses", type=int, default=100)
    parser.add_argument("--prior-state-bound", type=int, default=2_000_000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        catalog_path=args.catalog,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        max_witnesses=args.max_witnesses,
        prior_state_bound=args.prior_state_bound,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
