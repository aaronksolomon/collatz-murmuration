#!/usr/bin/env python3
"""Stratify the frozen same-bridge CRT frontier by exact CTF parameters."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ParameterKey:
    """One exact height/top-rank/coarea-slack stratum."""

    height: int
    top_rank: int
    coarea_slack: int


@dataclass
class StratumCount:
    """Exact bridge and root counts in one parameter stratum."""

    bridges: int = 0
    roots: int = 0
    eliminated_roots: int = 0
    backward_failure_roots: int = 0
    empty_crt_interval_roots: int = 0
    terminal_roots: int = 0
    proper_window_survivor_roots: int = 0


@dataclass(frozen=True)
class RootOutcome:
    """Disposition reconstructed from one root's ordered window rows."""

    ordinal: int
    n: int
    u: int
    height: int
    top_rank: int
    root: int
    last_radius: int
    elimination_disposition: str | None
    had_forward_bound: bool
    had_survivor: bool

    @property
    def coarea_slack(self) -> int:
        return self.n - self.u + 1 - self.height - self.top_rank

    @property
    def terminal(self) -> bool:
        return not self.eliminated and not self.had_forward_bound

    @property
    def eliminated(self) -> bool:
        return self.elimination_disposition is not None

    @property
    def backward_failure(self) -> bool:
        return self.elimination_disposition == "backward_not_supercritical"

    @property
    def empty_crt_interval(self) -> bool:
        return self.elimination_disposition == "empty_crt_interval"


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


def _open_csv(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", newline="", encoding="utf-8")
    return path.open("r", newline="", encoding="utf-8")


def _required_int(row: dict[str, str], field: str) -> int:
    value = row.get(field)
    if value is None or value == "":
        raise ValueError(f"missing integer field {field!r}")
    return int(value)


def parameter_key(row: dict[str, str]) -> ParameterKey:
    """Return the exact CTF parameter key from one bridge aggregate row."""
    n = _required_int(row, "n")
    u = _required_int(row, "u")
    height = _required_int(row, "height")
    top_rank = _required_int(row, "rank")
    return ParameterKey(height, top_rank, n - u + 1 - height - top_rank)


def aggregate_bridge_rows(rows: Iterable[dict[str, str]]) -> tuple[dict[ParameterKey, StratumCount], Counter[str]]:
    """Aggregate tested rank-at-least-three summaries and verify their partition."""
    strata: dict[ParameterKey, StratumCount] = {}
    totals: Counter[str] = Counter()
    for row in rows:
        key = parameter_key(row)
        if key.top_rank < 3:
            totals["untested_low_rank_bridges"] += 1
            continue
        roots = _required_int(row, "roots")
        eliminated = _required_int(row, "eliminated_roots")
        terminal = _required_int(row, "terminal_crossing_roots")
        survivors = _required_int(row, "roots_surviving_all_proper_windows")
        if roots and roots != eliminated + terminal + survivors:
            raise ValueError(
                f"root partition failed at ordinal {row.get('ordinal')}: {roots}!={eliminated}+{terminal}+{survivors}"
            )
        count = strata.setdefault(key, StratumCount())
        count.bridges += 1
        count.roots += roots
        count.eliminated_roots += eliminated
        count.terminal_roots += terminal
        count.proper_window_survivor_roots += survivors
        totals["bridges"] += 1
        totals["roots"] += roots
        totals["eliminated_roots"] += eliminated
        totals["terminal_roots"] += terminal
        totals["proper_window_survivor_roots"] += survivors
    return strata, totals


def _root_outcome(rows: list[dict[str, str]]) -> RootOutcome:
    first = rows[0]
    dispositions = {row["disposition"] for row in rows}
    elimination_dispositions = dispositions & {"empty_crt_interval", "backward_not_supercritical"}
    if len(elimination_dispositions) > 1:
        raise ValueError(f"root has incompatible elimination dispositions: {sorted(elimination_dispositions)}")
    elimination_disposition = next(iter(elimination_dispositions), None)
    had_forward = any(row.get("upper", "") != "" for row in rows)
    had_survivor = any(row.get("survivor", "").lower() == "true" for row in rows)
    return RootOutcome(
        ordinal=_required_int(first, "ordinal"),
        n=_required_int(first, "n"),
        u=_required_int(first, "u"),
        height=_required_int(first, "height"),
        top_rank=_required_int(first, "rank"),
        root=_required_int(first, "root"),
        last_radius=max(_required_int(row, "radius") for row in rows),
        elimination_disposition=elimination_disposition,
        had_forward_bound=had_forward,
        had_survivor=had_survivor,
    )


def iter_root_outcomes(rows: Iterable[dict[str, str]]) -> Iterator[RootOutcome]:
    """Group consecutive window rows into exact root outcomes."""
    group: list[dict[str, str]] = []
    key: tuple[str, str] | None = None
    for row in rows:
        row_key = (row["ordinal"], row["root"])
        if key is not None and row_key != key:
            yield _root_outcome(group)
            group = []
        group.append(row)
        key = row_key
    if group:
        yield _root_outcome(group)


def _summary(metadata: dict[str, object]) -> str:
    return f"""# CTF Complementary-Window Frontier Diagnostic

Date: 2026-07-30
Status: {metadata["status"]}

## Structural question

On the frozen complete same-bridge CRT rank-at-least-three panel, is the
proper-window wall caused by growing exclusion radius, or by the absence of a
proper forward-supercritical window? Does terminal crossing disappear at low
height, few top components, or minimum coarea slack?

## Exact domain and method

- bridge aggregates: `{metadata["bridge_path"]}`
- bridge SHA-256: `{metadata["bridge_sha256"]}`
- window records: `{metadata["window_path"]}`
- window SHA-256: `{metadata["window_sha256"]}`
- source profiles: `{metadata["profile_path"]}`
- source-profile SHA-256: `{metadata["profile_sha256"]}`
- session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`
- log: `{metadata["log_path"]}`
- strata: [`{Path(str(metadata["strata_path"])).name}`]({Path(str(metadata["strata_path"])).name})
- radius counts: [`{Path(str(metadata["radius_path"])).name}`]({Path(str(metadata["radius_path"])).name})
- witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})

The original CRT probe defines proper equal-radius windows only at top rank
at least three; lower-rank bridge rows are outside this derived domain. All
counts use exact integer parsing of the frozen outputs. Coarea slack is

```math
\\operatorname{{slack}}_{{\\mathrm{{co}}}}
=
n-u+1-H-m_{{\\mathrm{{top}}}}.
```

## Current findings

- roots represented by bridge aggregates: `{metadata["bridge_roots"]}`
- roots represented by window groups: `{metadata["window_roots"]}`
- roots failing backward supercriticality at the proposed minimum:
  `{metadata["backward_failure_roots"]}`
- roots reaching a two-sided proper window with empty CRT interval:
  `{metadata["empty_crt_interval_roots"]}`
- combined necessary-window exclusions: `{metadata["eliminated_roots"]}`
- terminal-crossing roots: `{metadata["terminal_roots"]}`
- roots surviving an available proper window: `{metadata["proper_window_survivor_roots"]}`
- maximum first excluding radius: `{metadata["max_excluding_radius"]}`
- minimum terminal-crossing slack: `{metadata["min_terminal_slack"]}`
- terminal-crossing height range: `{metadata["terminal_height_min"]}` to `{metadata["terminal_height_max"]}`

The result is a derived exact classification of the stated finite panel. It
does not assume full obstruction zero or positive integral repayment, and it
makes no claim about another row or a row-uniform witness theorem.
"""


def _profile_records(profile_path: Path, ordinals: set[int]) -> dict[int, dict[str, object]]:
    records: dict[int, dict[str, object]] = {}
    if not ordinals:
        return records
    with _open_csv(profile_path) as handle:
        for index, row in enumerate(csv.DictReader(handle), start=1):
            ordinal = int(row.get("ordinal") or index)
            if ordinal in ordinals:
                records[ordinal] = {
                    "ordinal": ordinal,
                    "n": int(row["n"]),
                    "u": int(row["u"]),
                    "height": int(row["height"]),
                    "bridge": json.loads(row["bridge"]),
                    "cap_primitive": int(row.get("cap_primitive", "0")),
                    "full_zero": int(row.get("full_zero", "0")),
                }
                if len(records) == len(ordinals):
                    break
    return records


def run_analysis(  # noqa: C901, PLR0915
    *,
    bridge_path: Path,
    window_path: Path,
    profile_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact derived frontier analysis."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint interval and progress interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    strata_path = output_prefix.with_name(output_prefix.name + "_strata.csv")
    radius_path = output_prefix.with_name(output_prefix.name + "_radii.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (strata_path, radius_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "bridge_path": str(bridge_path),
        "bridge_sha256": _sha256(bridge_path),
        "window_path": str(window_path),
        "window_sha256": _sha256(window_path),
        "profile_path": str(profile_path),
        "profile_sha256": _sha256(profile_path),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "strata_path": str(strata_path),
        "radius_path": str(radius_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "bridge_roots": 0,
        "window_roots": 0,
        "eliminated_roots": 0,
        "backward_failure_roots": 0,
        "empty_crt_interval_roots": 0,
        "terminal_roots": 0,
        "proper_window_survivor_roots": 0,
        "max_excluding_radius": 0,
        "min_terminal_slack": None,
        "terminal_height_min": None,
        "terminal_height_max": None,
        "started_unix": started,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")

    checkpoint()
    with bridge_path.open(newline="", encoding="utf-8") as handle:
        strata, bridge_totals = aggregate_bridge_rows(csv.DictReader(handle))
    metadata["bridge_roots"] = bridge_totals["roots"]
    metadata["eliminated_roots"] = bridge_totals["eliminated_roots"]
    metadata["terminal_roots"] = bridge_totals["terminal_roots"]
    metadata["proper_window_survivor_roots"] = bridge_totals["proper_window_survivor_roots"]
    checkpoint()

    backward_failure_radii: Counter[int] = Counter()
    empty_crt_interval_radii: Counter[int] = Counter()
    terminal_radii: Counter[int] = Counter()
    outcome_totals: Counter[str] = Counter()
    terminal_examples: list[RootOutcome] = []
    radius_three_examples: list[RootOutcome] = []
    last_progress = time.time()
    with window_path.open(newline="", encoding="utf-8") as handle:
        for outcome in iter_root_outcomes(csv.DictReader(handle)):
            outcome_totals["roots"] += 1
            key = ParameterKey(outcome.height, outcome.top_rank, outcome.coarea_slack)
            if key not in strata:
                raise ValueError(f"window outcome has no bridge stratum: {key}")
            if outcome.eliminated:
                outcome_totals["eliminated_roots"] += 1
                if outcome.backward_failure:
                    outcome_totals["backward_failure_roots"] += 1
                    backward_failure_radii[outcome.last_radius] += 1
                    strata[key].backward_failure_roots += 1
                elif outcome.empty_crt_interval:
                    outcome_totals["empty_crt_interval_roots"] += 1
                    empty_crt_interval_radii[outcome.last_radius] += 1
                    strata[key].empty_crt_interval_roots += 1
                else:  # pragma: no cover - protected by RootOutcome.eliminated
                    raise ValueError("unknown elimination disposition")
                if outcome.last_radius == 3 and len(radius_three_examples) < 3:
                    radius_three_examples.append(outcome)
            elif outcome.terminal:
                outcome_totals["terminal_roots"] += 1
                terminal_radii[outcome.last_radius] += 1
                terminal_examples.append(outcome)
            else:
                outcome_totals["proper_window_survivor_roots"] += 1
            count = outcome_totals["roots"]
            now = time.time()
            if count % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                metadata["window_roots"] = count
                checkpoint()
                print(
                    f"[frontier] roots={count} excluded={outcome_totals['eliminated_roots']} "
                    f"terminal={outcome_totals['terminal_roots']} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    metadata["window_roots"] = outcome_totals["roots"]
    for field in ("eliminated_roots", "terminal_roots", "proper_window_survivor_roots"):
        if outcome_totals[field] != bridge_totals[field]:
            raise ValueError(f"bridge/window mismatch for {field}: {bridge_totals[field]} != {outcome_totals[field]}")
    if (
        outcome_totals["backward_failure_roots"] + outcome_totals["empty_crt_interval_roots"]
        != outcome_totals["eliminated_roots"]
    ):
        raise ValueError("exact elimination categories do not partition eliminated roots")
    for key, count in strata.items():
        if count.backward_failure_roots + count.empty_crt_interval_roots != count.eliminated_roots:
            raise ValueError(f"stratum elimination categories do not partition {key}")

    terminal_examples.sort(key=lambda item: (item.coarea_slack, item.height, item.top_rank, item.ordinal, item.root))
    selected = terminal_examples[:3] + radius_three_examples
    profiles = _profile_records(profile_path, {item.ordinal for item in selected})
    metadata["backward_failure_roots"] = outcome_totals["backward_failure_roots"]
    metadata["empty_crt_interval_roots"] = outcome_totals["empty_crt_interval_roots"]
    metadata["max_excluding_radius"] = max(
        (*backward_failure_radii, *empty_crt_interval_radii),
        default=0,
    )
    metadata["min_terminal_slack"] = min((item.coarea_slack for item in terminal_examples), default=None)
    metadata["terminal_height_min"] = min((item.height for item in terminal_examples), default=None)
    metadata["terminal_height_max"] = max((item.height for item in terminal_examples), default=None)

    with strata_path.open("x", newline="", encoding="utf-8") as handle:
        fields = (
            "height",
            "top_rank",
            "coarea_slack",
            "bridges",
            "roots",
            "eliminated_roots",
            "backward_failure_roots",
            "empty_crt_interval_roots",
            "terminal_roots",
            "proper_window_survivor_roots",
        )
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for key in sorted(strata, key=lambda item: (item.coarea_slack, item.height, item.top_rank)):
            count = strata[key]
            writer.writerow(
                {
                    "height": key.height,
                    "top_rank": key.top_rank,
                    "coarea_slack": key.coarea_slack,
                    **count.__dict__,
                }
            )
        handle.flush()

    with radius_path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("disposition", "radius", "roots"))
        writer.writeheader()
        for disposition, counter in (
            ("backward_not_supercritical", backward_failure_radii),
            ("empty_crt_interval", empty_crt_interval_radii),
            ("terminal_crossing", terminal_radii),
        ):
            for radius, roots in sorted(counter.items()):
                writer.writerow({"disposition": disposition, "radius": radius, "roots": roots})
        handle.flush()

    with witness_path.open("x", encoding="utf-8") as handle:
        for outcome in selected:
            payload = {
                **outcome.__dict__,
                "coarea_slack": outcome.coarea_slack,
                "terminal": outcome.terminal,
                "profile": profiles.get(outcome.ordinal),
            }
            handle.write(json.dumps(payload, separators=(",", ":")) + "\n")
            handle.flush()

    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] roots={metadata['window_roots']} excluded={metadata['eliminated_roots']} "
        f"terminal={metadata['terminal_roots']} max_radius={metadata['max_excluding_radius']} "
        f"elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bridge-path", type=Path, required=True)
    parser.add_argument("--window-path", type=Path, required=True)
    parser.add_argument("--profile-path", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=100_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_analysis(
        bridge_path=args.bridge_path,
        window_path=args.window_path,
        profile_path=args.profile_path,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
