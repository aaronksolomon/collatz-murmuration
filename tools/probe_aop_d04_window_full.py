#!/usr/bin/env python3
"""Expand the AOP Direction-04 radius-window gate to its full source domain."""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import asdict
from decimal import Decimal
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_d04_cascade import Reporter, Totals, replace_json, replace_text, run_gate_c  # noqa: E402


def manifest_text(status: str, source: Path, output_dir: Path, totals: Totals, detail: str = "") -> str:
    lines = [
        "# AOP Direction-04 Full Window 01 Operational Manifest",
        "",
        f"Status: {status}",
        "",
        f"- Frozen source: `{source}`",
        "- Exact domain: all `5,802` joint records at `(u,z,X)=(29,17,174)`.",
        "- Relational gate: exact radius two; only survivors or unresolved records advance through radius four.",
        f"- Streaming records: `{output_dir / 'window-band.csv'}`",
        f"- Checkpoint: `{output_dir / 'checkpoint.json'}`",
        f"- Combined stdout/stderr log: `{output_dir / 'window-full.log'}`",
        "- Detached launch: `screen -dmS aop_d04_window_full_01 /bin/zsh "
        "working_data/actual-orbit-packing/d04-window-full-01/run.zsh`",
        "- Status check: `screen -ls | rg aop_d04_window_full_01; tail -n 30 "
        "working_data/actual-orbit-packing/d04-window-full-01/window-full.log`",
        "- Stop/adaptation rules: Direction 04 §13.5 and `preregistration.md`.",
        "- Scope boundary: finite independent-window matching only; no full recurrence or row-uniform inference.",
        f"- Current counters: `{json.dumps(asdict(totals), sort_keys=True)}`",
    ]
    if detail:
        lines.append(f"- Detail: {detail}")
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--max-radius", type=int, default=4)
    parser.add_argument("--scan-cap", type=int, default=2_000_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    return parser.parse_args(argv)


def run(args: argparse.Namespace) -> Totals:
    if not args.source.is_file():
        raise FileNotFoundError(args.source)
    if not 2 <= args.max_radius <= 4 or args.scan_cap <= 0 or args.heartbeat_seconds <= 0:
        raise ValueError("require radius in [2,4] and positive scan/heartbeat limits")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint = args.output_dir / "checkpoint.json"
    manifest = args.output_dir / "probe-summary.md"
    totals = Totals(gate_status={"A": "not_in_extension", "B": "not_in_extension"})
    reporter = Reporter(checkpoint, totals, args.heartbeat_seconds)
    replace_text(manifest, manifest_text("running", args.source, args.output_dir, totals))
    reporter.emit("C-full", {"output_dir": str(args.output_dir)}, force=True)
    try:
        run_gate_c(
            args.source,
            args.output_dir / "window-band.csv",
            totals,
            reporter,
            Decimal("100"),
            args.max_radius,
            args.scan_cap,
        )
        if totals.window_selected_records != totals.window_source_records:
            raise RuntimeError("full-window selection did not retain every source record")
        if totals.window_exclusions == totals.window_source_records:
            totals.gate_status["C"] = "all_joint_records_excluded_by_radius_2"
    except BaseException as error:
        replace_json(
            checkpoint,
            {"status": "failed", "error": repr(error), "totals": asdict(totals), "updated_unix": time.time()},
        )
        replace_text(manifest, manifest_text("failed", args.source, args.output_dir, totals, repr(error)))
        raise
    replace_json(
        checkpoint,
        {"status": "completed", "totals": asdict(totals), "updated_unix": time.time()},
    )
    replace_text(manifest, manifest_text("completed", args.source, args.output_dir, totals))
    print(f"[complete] totals={json.dumps(asdict(totals), sort_keys=True)}", flush=True)
    return totals


def main(argv: list[str] | None = None) -> int:
    run(parse_args(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
