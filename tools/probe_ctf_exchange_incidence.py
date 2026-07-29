#!/usr/bin/env python3
"""Audit lower-height incidence inside exact CTF obstruction classes."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402


def _open_csv(path: Path):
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


def cyclic_support_span(support: Sequence[int], *, period: int) -> int:
    """Return the shortest cyclic phase interval containing ``support``."""
    points = tuple(sorted(set(support)))
    if period < 1 or any(point < 0 or point >= period for point in points):
        raise ValueError("support lies outside the cyclic period")
    if not points:
        return 0
    empty_gaps = tuple((points[(index + 1) % len(points)] - point - 1) % period for index, point in enumerate(points))
    return period - max(empty_gaps)


def exchange_response(
    *,
    increments: Sequence[int],
    source_difference: Sequence[int],
    weights: Sequence[int],
    denominator: int,
) -> tuple[int, ...]:
    """Return the integral response to one same-class source difference."""
    if (
        not increments
        or len(increments) != len(source_difference)
        or len(source_difference) != len(weights)
        or denominator <= 0
    ):
        raise ValueError("exchange data have incompatible dimensions")
    character = sum(value * weight for value, weight in zip(source_difference, weights, strict=True))
    initial, remainder = divmod(character, denominator)
    if remainder:
        raise ValueError("source difference is not in the integral bridge image")
    response = [initial]
    for phase in range(len(increments) - 1):
        numerator = 3 * response[-1] + source_difference[phase]
        next_value, remainder = divmod(numerator, 1 << (increments[phase] + 1))
        if remainder:
            raise ArithmeticError("same-class response lost integrality")
        response.append(next_value)
    final_numerator = 3 * response[-1] + source_difference[-1]
    final_value, remainder = divmod(final_numerator, 1 << (increments[-1] + 1))
    if remainder or final_value != initial:
        raise ArithmeticError("same-class response failed cyclic closure")
    return tuple(response)


def _initialize_database(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE classes (
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            residue TEXT NOT NULL,
            count INTEGER NOT NULL,
            min_height INTEGER NOT NULL,
            max_height INTEGER NOT NULL,
            min_bridge TEXT NOT NULL,
            min_proper_height INTEGER,
            min_proper_bridge TEXT,
            PRIMARY KEY (n, u, residue)
        )
        """
    )


def _upsert_class(
    connection: sqlite3.Connection,
    *,
    n: int,
    u: int,
    residue: int,
    height: int,
    bridge_text: str,
    has_proper_zero: bool,
) -> None:
    proper_height = height if has_proper_zero else None
    proper_bridge = bridge_text if has_proper_zero else None
    connection.execute(
        """
        INSERT INTO classes (
            n, u, residue, count, min_height, max_height, min_bridge,
            min_proper_height, min_proper_bridge
        )
        VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?)
        ON CONFLICT (n, u, residue) DO UPDATE SET
            count = classes.count + 1,
            min_bridge = CASE
                WHEN excluded.min_height < classes.min_height
                  OR (
                    excluded.min_height = classes.min_height
                    AND excluded.min_bridge < classes.min_bridge
                  )
                THEN excluded.min_bridge
                ELSE classes.min_bridge
            END,
            min_height = MIN(classes.min_height, excluded.min_height),
            max_height = MAX(classes.max_height, excluded.max_height),
            min_proper_bridge = CASE
                WHEN excluded.min_proper_height IS NULL
                THEN classes.min_proper_bridge
                WHEN classes.min_proper_height IS NULL
                  OR excluded.min_proper_height < classes.min_proper_height
                  OR (
                    excluded.min_proper_height = classes.min_proper_height
                    AND excluded.min_proper_bridge < classes.min_proper_bridge
                  )
                THEN excluded.min_proper_bridge
                ELSE classes.min_proper_bridge
            END,
            min_proper_height = CASE
                WHEN excluded.min_proper_height IS NULL
                THEN classes.min_proper_height
                WHEN classes.min_proper_height IS NULL
                THEN excluded.min_proper_height
                ELSE MIN(classes.min_proper_height, excluded.min_proper_height)
            END
        """,
        (
            n,
            u,
            str(residue),
            height,
            height,
            bridge_text,
            proper_height,
            proper_bridge,
        ),
    )


def _class_totals(connection: sqlite3.Connection) -> dict[str, int]:
    row = connection.execute(
        """
        SELECT
            COUNT(*),
            COALESCE(SUM(count = 1), 0),
            COALESCE(SUM(count > 1), 0),
            COALESCE(SUM(max_height > min_height), 0)
        FROM classes
        """
    ).fetchone()
    if row is None:
        return {
            "obstruction_classes": 0,
            "singleton_classes": 0,
            "multi_vertex_classes": 0,
            "mixed_height_classes": 0,
        }
    return {
        "obstruction_classes": int(row[0]),
        "singleton_classes": int(row[1]),
        "multi_vertex_classes": int(row[2]),
        "mixed_height_classes": int(row[3]),
    }


def _summary(metadata: dict[str, object]) -> str:
    header = f"""# CTF Obstruction-Class Exchange Incidence

Date: 2026-07-28
Status: {metadata["status"]}

- input records: `{metadata["input_path"]}`
- input SHA-256: `{metadata["input_sha256"]}`
- pass: `{metadata["pass"]}`
- vertices indexed: `{metadata["vertices_indexed"]}`
- vertices audited: `{metadata["vertices_audited"]}`
- obstruction classes: `{metadata["obstruction_classes"]}`
- singleton classes: `{metadata["singleton_classes"]}`
- multi-vertex classes: `{metadata["multi_vertex_classes"]}`
- mixed-height classes: `{metadata["mixed_height_classes"]}`
- class-zero vertices: `{metadata["zero_class_vertices"]}`
- vertices with a lower positive-height target: `{metadata["lower_target_vertices"]}`
- vertices with a height-drop-one target: `{metadata["drop_one_vertices"]}`
- lower targets having a proper cap zero: `{metadata["lower_proper_zero_vertices"]}`
- vertices sharing the omitted height-zero control class: `{metadata["zero_control_vertices"]}`
- exchange-integrality failures: `{metadata["exchange_integrality_failures"]}`
- maximum source support: `{metadata["maximum_support"]}`
- maximum cyclic support span: `{metadata["maximum_support_span"]}`
- class database: [`{Path(str(metadata["database_path"])).name}`]({Path(str(metadata["database_path"])).name})
- lower-target records: [`{Path(str(metadata["vertex_path"])).name}`]({Path(str(metadata["vertex_path"])).name})
- row-height statistics: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`
"""
    definitions = r"""
Vertices are the positive-height legal canonical profiles in the input.
The exact directed incidence predicate is

```math
L\longrightarrow\widetilde L
\iff
\begin{cases}
\operatorname{Char}_a(v(\widetilde L))
\equiv\operatorname{Char}_a(v(L))\pmod D,\\
H(\widetilde L)<H(L).
\end{cases}
```

Class equality is equivalent to

```math
(\mathsf A_a^{\mathrm{br}})^{-1}
\bigl(v(\widetilde L)-v(L)\bigr)\in\mathbb Z^u.
```

The probe records one deterministic target: the lexicographically least
profile at minimum positive height in the class.  It does not enumerate the
complete bipartite edge set.  Support and cyclic-span statistics therefore
describe that canonical witness rather than a support-minimizing exchange.

The height-zero bridge is absent from the source CSV.  Its obstruction class
is tested separately as a control and never counted as a positive-height
descent.  Because the input contains every retained positive height through
its declared bound, lower-positive-target absence is exhaustive only inside
that finite row/height language.

The class-zero track is the theorem track: a lower target there would be a
genuine positive integral successor.  Nonzero-class incidence describes only
the surrounding legal representative geometry and is not itself a descent
theorem.
"""
    return header + definitions


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    max_records: int,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Build and audit the finite obstruction-class incidence table."""
    if checkpoint_every < 1 or progress_seconds <= 0 or max_records < 0:
        raise ValueError("invalid checkpoint, progress, or record limit")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_classes.sqlite")
    vertex_path = output_prefix.with_name(output_prefix.name + "_vertices.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (database_path, vertex_path, row_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "pass": "class index",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "max_records": max_records,
        "vertices_indexed": 0,
        "vertices_audited": 0,
        "obstruction_classes": 0,
        "singleton_classes": 0,
        "multi_vertex_classes": 0,
        "mixed_height_classes": 0,
        "zero_class_vertices": 0,
        "lower_target_vertices": 0,
        "drop_one_vertices": 0,
        "lower_proper_zero_vertices": 0,
        "zero_control_vertices": 0,
        "exchange_integrality_failures": 0,
        "maximum_support": 0,
        "maximum_support_span": 0,
        "support_histogram": {},
        "span_histogram": {},
        "database_path": str(database_path),
        "vertex_path": str(vertex_path),
        "row_path": str(row_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }
    row_stats: dict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)
    support_histogram: Counter[int] = Counter()
    span_histogram: Counter[int] = Counter()

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        metadata["support_histogram"] = {str(size): count for size, count in sorted(support_histogram.items())}
        metadata["span_histogram"] = {str(span): count for span, count in sorted(span_histogram.items())}
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")
        with row_path.open("w", newline="", encoding="utf-8") as handle:
            fields = (
                "n",
                "u",
                "height",
                "vertices",
                "zero_class",
                "lower_target",
                "drop_one",
                "lower_proper_zero",
                "zero_control",
            )
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for (n, u, height), counts in sorted(row_stats.items()):
                writer.writerow({"n": n, "u": u, "height": height, **counts})

    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA journal_mode=WAL")
    connection.execute("PRAGMA synchronous=NORMAL")
    _initialize_database(connection)
    checkpoint()
    last_progress = started
    with _open_csv(input_path) as input_handle:
        reader = csv.DictReader(input_handle)
        required = {
            "n",
            "u",
            "height",
            "bridge",
            "cap_residues",
            "proper_zero_depths",
        }
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("input does not contain the CTF cap fields")
        for ordinal, row in enumerate(reader, start=1):
            if max_records and ordinal > max_records:
                break
            residues = tuple(int(value) for value in json.loads(row["cap_residues"]))
            _upsert_class(
                connection,
                n=int(row["n"]),
                u=int(row["u"]),
                residue=residues[-1],
                height=int(row["height"]),
                bridge_text=row["bridge"],
                has_proper_zero=bool(json.loads(row["proper_zero_depths"])),
            )
            metadata["vertices_indexed"] = ordinal
            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                connection.commit()
                metadata.update(_class_totals(connection))
                checkpoint()
                print(
                    f"[exchange-index] records={ordinal} "
                    f"classes={metadata['obstruction_classes']} "
                    f"elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now
    connection.commit()
    metadata.update(_class_totals(connection))
    metadata["pass"] = "vertex incidence"
    checkpoint()
    print(
        f"[exchange-index-complete] records={metadata['vertices_indexed']} "
        f"classes={metadata['obstruction_classes']} elapsed={time.time() - started:.1f}s",
        flush=True,
    )

    fields = (
        "ordinal",
        "n",
        "u",
        "residue",
        "height",
        "target_height",
        "height_drop",
        "bridge",
        "target_bridge",
        "target_has_proper_zero",
        "support_size",
        "support_span",
        "response_positive",
        "response_negative",
        "response_zero",
        "response_l1",
        "response_linf",
    )
    row_cache: dict[tuple[int, int], tuple[tuple[int, ...], tuple[int, ...], int, int]] = {}
    last_progress = time.time()
    with (
        _open_csv(input_path) as input_handle,
        vertex_path.open("x", newline="", encoding="utf-8") as vertex_handle,
    ):
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(vertex_handle, fieldnames=fields)
        writer.writeheader()
        vertex_handle.flush()
        for ordinal, row in enumerate(reader, start=1):
            if max_records and ordinal > max_records:
                break
            n, u, height = int(row["n"]), int(row["u"]), int(row["height"])
            bridge = tuple(int(value) for value in json.loads(row["bridge"]))
            residues = tuple(int(value) for value in json.loads(row["cap_residues"]))
            residue = residues[-1]
            class_row = connection.execute(
                """
                SELECT count, min_height, min_bridge, min_proper_height,
                       min_proper_bridge
                FROM classes
                WHERE n = ? AND u = ? AND residue = ?
                """,
                (n, u, str(residue)),
            ).fetchone()
            if class_row is None:
                raise ArithmeticError("indexed obstruction class disappeared")
            _, min_height, min_bridge_text, min_proper_height, _ = class_row
            stats = row_stats[(n, u, height)]
            stats["vertices"] += 1
            stats["zero_class"] += int(residue == 0)
            metadata["zero_class_vertices"] = int(metadata["zero_class_vertices"]) + int(residue == 0)

            cache_key = (n, u)
            if cache_key not in row_cache:
                increments = mechanical_increments(u, n - u)
                weights = mechanical_weights(u, n - u)
                denominator = (1 << n) - 3**u
                zero_residue = sum(weights) % denominator
                row_cache[cache_key] = (increments, weights, denominator, zero_residue)
            increments, weights, denominator, zero_residue = row_cache[cache_key]
            zero_control = residue == zero_residue
            stats["zero_control"] += int(zero_control)
            metadata["zero_control_vertices"] = int(metadata["zero_control_vertices"]) + int(zero_control)

            lower_target = int(min_height) < height
            stats["lower_target"] += int(lower_target)
            metadata["lower_target_vertices"] = int(metadata["lower_target_vertices"]) + int(lower_target)
            if lower_target:
                target_bridge = tuple(int(value) for value in json.loads(str(min_bridge_text)))
                target_height = int(min_height)
                drop = height - target_height
                drop_one = drop == 1
                target_has_proper_zero = min_proper_height is not None and int(min_proper_height) == target_height
                stats["drop_one"] += int(drop_one)
                stats["lower_proper_zero"] += int(target_has_proper_zero)
                metadata["drop_one_vertices"] = int(metadata["drop_one_vertices"]) + int(drop_one)
                metadata["lower_proper_zero_vertices"] = int(metadata["lower_proper_zero_vertices"]) + int(
                    target_has_proper_zero
                )
                source = tuple(1 << (height - level) for level in bridge[:-1])
                target_source = tuple(1 << (target_height - level) for level in target_bridge[:-1])
                difference = tuple(target - current for target, current in zip(target_source, source, strict=True))
                support = tuple(phase for phase, value in enumerate(difference) if value != 0)
                support_size = len(support)
                support_span = cyclic_support_span(support, period=u)
                support_histogram[support_size] += 1
                span_histogram[support_span] += 1
                metadata["maximum_support"] = max(int(metadata["maximum_support"]), support_size)
                metadata["maximum_support_span"] = max(int(metadata["maximum_support_span"]), support_span)
                try:
                    response = exchange_response(
                        increments=increments,
                        source_difference=difference,
                        weights=weights,
                        denominator=denominator,
                    )
                except (ArithmeticError, ValueError):
                    metadata["exchange_integrality_failures"] = int(metadata["exchange_integrality_failures"]) + 1
                    raise
                writer.writerow(
                    {
                        "ordinal": ordinal,
                        "n": n,
                        "u": u,
                        "residue": residue,
                        "height": height,
                        "target_height": target_height,
                        "height_drop": drop,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "target_bridge": json.dumps(target_bridge, separators=(",", ":")),
                        "target_has_proper_zero": int(target_has_proper_zero),
                        "support_size": support_size,
                        "support_span": support_span,
                        "response_positive": sum(value > 0 for value in response),
                        "response_negative": sum(value < 0 for value in response),
                        "response_zero": sum(value == 0 for value in response),
                        "response_l1": sum(abs(value) for value in response),
                        "response_linf": max(abs(value) for value in response),
                    }
                )
            metadata["vertices_audited"] = ordinal
            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                vertex_handle.flush()
                checkpoint()
                print(
                    f"[exchange-audit] records={ordinal} "
                    f"lower={metadata['lower_target_vertices']} "
                    f"zero_class={metadata['zero_class_vertices']} "
                    f"elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    connection.close()
    metadata["status"] = "complete"
    metadata["pass"] = "complete"
    checkpoint()
    print(
        f"[complete] records={metadata['vertices_audited']} "
        f"classes={metadata['obstruction_classes']} "
        f"lower={metadata['lower_target_vertices']} "
        f"integrality_failures={metadata['exchange_integrality_failures']} "
        f"elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--max-records", type=int, default=0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        max_records=args.max_records,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
