#!/usr/bin/env python3
"""Exhaust exchange-success density on the hardest adversarial RLL pairs."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rll_ordinal_adversarial import rotate_word  # noqa: E402, I001
from tools.probe_rll_ordinal_large_n import (  # noqa: E402, I001
    LargeWord,
    audit_large_word,
    ordinal_exchange_passes,
)


CSV_FIELDS = (
    "event",
    "elapsed_seconds",
    "u",
    "z",
    "n",
    "shift_offset",
    "exchanges_checked",
    "eligible_exchanges",
    "successes",
    "x_improvements",
    "y_improvements",
    "both_equal",
    "success_density",
    "x",
    "y",
    "note",
)


@dataclass(frozen=True)
class HardPair:
    u: int
    z: int
    x: LargeWord
    y: LargeWord


@dataclass(frozen=True)
class DensityResult:
    u: int
    z: int
    shift_offset: int
    eligible: int
    successes: int
    x_improvements: int
    y_improvements: int
    both_equal: int
    elapsed_seconds: float

    @property
    def density(self) -> float:
        return self.successes / self.eligible


class StreamWriter:
    def __init__(self, path: Path, *, started: float) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.started = started
        self.handle = path.open("w", newline="")
        self.writer = csv.DictWriter(self.handle, fieldnames=CSV_FIELDS)
        self.writer.writeheader()
        self.handle.flush()

    def emit(self, **values: object) -> None:
        row = {field: "" for field in CSV_FIELDS}
        row.update(
            event=values.pop("event", "checkpoint"),
            elapsed_seconds=f"{time.monotonic() - self.started:.6f}",
        )
        row.update(values)
        self.writer.writerow(row)
        self.handle.flush()

    def close(self) -> None:
        self.handle.flush()
        self.handle.close()


def load_hardest_pairs(path: Path) -> list[HardPair]:
    hardest_rows: dict[tuple[int, int], dict[str, str]] = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["event"] != "hard_case":
                continue
            key = (int(row["u"]), int(row["z"]))
            previous = hardest_rows.get(key)
            if previous is None or int(row["exchanges_checked"]) > int(previous["exchanges_checked"]):
                hardest_rows[key] = row
    pairs: list[HardPair] = []
    for (u, z), row in sorted(hardest_rows.items()):
        x = audit_large_word(tuple(json.loads(row["x"])), "adversarial_hardest")
        y = audit_large_word(tuple(json.loads(row["y"])), "adversarial_hardest")
        if x is None or y is None:
            raise RuntimeError(f"hard pair ({u},{z}) lost primitive-mixed status")
        pairs.append(HardPair(u, z, x, y))
    return pairs


def audit_density(
    pair: HardPair,
    *,
    shift_offset: int,
    heartbeat_seconds: float,
    writer: StreamWriter,
) -> DensityResult:
    started = time.monotonic()
    y = rotate_word(pair.y, shift_offset)
    moves = [(i, j) for i in range(pair.u) if pair.x.g[i] > y.g[i] for j in range(pair.u) if pair.x.g[j] < y.g[j]]
    successes = x_improvements = y_improvements = both_equal = 0
    last_heartbeat = started
    for checked, (i, j) in enumerate(moves, start=1):
        passes, witness = ordinal_exchange_passes(pair.x, y, i, j)
        successes += passes
        x_improvements += witness.delta_x > 0
        y_improvements += witness.delta_y > 0
        both_equal += witness.delta_x == 0 and witness.delta_y == 0
        now = time.monotonic()
        if checked % 500 == 0 or now - last_heartbeat >= heartbeat_seconds:
            print(
                f"DENSITY row=({pair.u},{pair.z}) shift={shift_offset} "
                f"checked={checked}/{len(moves)} successes={successes}",
                flush=True,
            )
            writer.emit(
                event="density_checkpoint",
                u=pair.u,
                z=pair.z,
                n=pair.u + pair.z,
                shift_offset=shift_offset,
                exchanges_checked=checked,
                eligible_exchanges=len(moves),
                successes=successes,
                x_improvements=x_improvements,
                y_improvements=y_improvements,
                both_equal=both_equal,
                x=json.dumps(pair.x.g),
                y=json.dumps(y.g),
            )
            last_heartbeat = now
    return DensityResult(
        u=pair.u,
        z=pair.z,
        shift_offset=shift_offset,
        eligible=len(moves),
        successes=successes,
        x_improvements=x_improvements,
        y_improvements=y_improvements,
        both_equal=both_equal,
        elapsed_seconds=time.monotonic() - started,
    )


def write_markdown(
    results: list[DensityResult],
    path: Path,
    *,
    status: str,
    input_csv: Path,
    output_csv: Path,
    log_path: Path,
    session_name: str,
    command: str,
    elapsed_seconds: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Hard-Pair Weak-Ordinal Success Density",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {status}",
        "",
        "## Metadata",
        "",
        f"- Input: [`{input_csv.name}`](./{input_csv.name})",
        f"- Session: `{session_name}`",
        f"- Command: `{command}`",
        f"- CSV: [`{output_csv.name}`](./{output_csv.name})",
        f"- Log: [`{log_path.name}`](./{log_path.name})",
        f"- Elapsed seconds: `{elapsed_seconds:.6f}`",
        "",
        "Each row takes the pair that required the most randomized exchange "
        "attempts in the adversarial panel and exhausts every eligible exchange.",
        "",
        "## Results",
        "",
        "| $(u,z)$ | $n$ | shift | eligible | successes | density | improve $x$ | improve $y$ | both equal | seconds |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for result in results:
        lines.append(
            f"| $({result.u},{result.z})$ | {result.u + result.z} | "
            f"{result.shift_offset} | {result.eligible} | {result.successes} | "
            f"{result.density:.8f} | {result.x_improvements} | "
            f"{result.y_improvements} | {result.both_equal} | "
            f"{result.elapsed_seconds:.3f} |"
        )
    lines.extend(["", "## Interpretation", ""])
    if results and all(result.successes > 0 for result in results):
        minimum = min(results, key=lambda result: result.density)
        lines.append(
            "Every hardest pair has at least one successful exchange.  The "
            f"smallest measured density is `{minimum.density:.8f}` in row "
            f"$({minimum.u},{minimum.z})$."
        )
    if any(result.successes == 0 for result in results):
        lines.append("At least one exact weak ordinal failure was found.")
    path.write_text("\n".join(lines) + "\n")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-csv",
        type=Path,
        default=Path("working_data/local_ladder/rll_ordinal_adversarial_20260714.csv"),
    )
    parser.add_argument("--shift-radius", type=int, default=0)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_ordinal_hard_density_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_ordinal_hard_density_{today}.md"),
    )
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path, default=Path(""))
    parser.add_argument("--command", default="")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    started = time.monotonic()
    command = args.command or " ".join(sys.argv)
    writer = StreamWriter(args.output_csv, started=started)
    writer.emit(event="metadata", note=command)
    results: list[DensityResult] = []
    status = "running"
    try:
        for pair in load_hardest_pairs(args.input_csv):
            for shift in range(-args.shift_radius, args.shift_radius + 1):
                print(f"ROW start u={pair.u} z={pair.z} shift={shift}", flush=True)
                result = audit_density(
                    pair,
                    shift_offset=shift,
                    heartbeat_seconds=args.heartbeat_seconds,
                    writer=writer,
                )
                results.append(result)
                writer.emit(
                    event="density_summary",
                    u=result.u,
                    z=result.z,
                    n=result.u + result.z,
                    shift_offset=result.shift_offset,
                    exchanges_checked=result.eligible,
                    eligible_exchanges=result.eligible,
                    successes=result.successes,
                    x_improvements=result.x_improvements,
                    y_improvements=result.y_improvements,
                    both_equal=result.both_equal,
                    success_density=f"{result.density:.12f}",
                )
                write_markdown(
                    results,
                    args.output_md,
                    status="partial; run in progress",
                    input_csv=args.input_csv,
                    output_csv=args.output_csv,
                    log_path=args.log_path,
                    session_name=args.session_name,
                    command=command,
                    elapsed_seconds=time.monotonic() - started,
                )
        status = "complete"
    except KeyboardInterrupt:
        status = "interrupted; durable CSV contains partial checkpoints"
        writer.emit(event="interrupted", note=status)
        raise
    finally:
        write_markdown(
            results,
            args.output_md,
            status=status,
            input_csv=args.input_csv,
            output_csv=args.output_csv,
            log_path=args.log_path,
            session_name=args.session_name,
            command=command,
            elapsed_seconds=time.monotonic() - started,
        )
        writer.emit(event="final", note=status)
        writer.close()
    print(f"DONE cases={len(results)} elapsed={time.monotonic() - started:.3f}", flush=True)


if __name__ == "__main__":
    main()
