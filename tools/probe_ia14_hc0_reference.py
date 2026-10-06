#!/usr/bin/env python3
"""Stream the exact IA-14 HC-0 legal-continuation reference audit."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import shlex
import signal
import sys
import time
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ut_charged_bridge import (
    legal_bridges,
    rooted_numerator,
    translation_numerator,
    word_from_bridge,
)

SCHEMA_VERSION = "ia14-hc0-reference-v1"
DEFAULT_ROWS = "5:3,7:4,8:5,9:5,11:6,12:7,13:7,13:8,15:8,16:9,17:9,17:10,18:11,19:10,19:11,20:11"
WORD_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge",
    "word_key",
    "word",
    "rho",
    "rho_mod_D",
    "height",
    "support",
)
INCIDENCE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "profile_index",
    "cut",
    "prefix_weight",
    "prefix_key",
    "suffix_key",
    "anchor_mod_D",
    "suffix_term_mod_D",
    "response_mod_D",
)
CUT_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "cut",
    "prefix_states",
    "suffix_states",
    "incidences",
    "empty_prefix_rows",
    "empty_suffix_columns",
    "incidence_digest",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "expected_profiles",
    "profiles",
    "unique_words",
    "incidences",
    "rho_checks",
    "affine_checks",
    "cut_count",
    "status",
)


@dataclass(frozen=True)
class RowSpec:
    n: int
    u: int
    z: int
    denominator: int
    expected_profiles: int


@dataclass(frozen=True)
class OutputPaths:
    words: Path
    incidences: Path
    cuts: Path
    rows: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.words, self.incidences, self.cuts, self.rows, self.failures, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    pass


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        words=prefix.with_name(prefix.name + "-words.csv"),
        incidences=prefix.with_name(prefix.name + "-incidences.csv"),
        cuts=prefix.with_name(prefix.name + "-cuts.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def parse_rows(value: str) -> tuple[RowSpec, ...]:
    rows: list[RowSpec] = []
    seen: set[tuple[int, int]] = set()
    for item in value.split(","):
        try:
            n_text, u_text = item.split(":")
            n, u = int(n_text), int(u_text)
        except ValueError as error:
            raise ValueError("rows must use comma-separated n:u pairs") from error
        if (n, u) in seen:
            raise ValueError("row list contains a duplicate")
        seen.add((n, u))
        z = n - u
        if not 0 < z < u or math.gcd(u, z) != 1:
            raise ValueError("rows require coprime 0 < z < u")
        denominator = (1 << n) - 3**u
        if denominator <= 1:
            raise ValueError("rows require D > 1")
        population, remainder = divmod(math.comb(n, u), n)
        if remainder:
            raise ArithmeticError("legal population formula is not integral")
        rows.append(RowSpec(n, u, z, denominator, population))
    if not rows:
        raise ValueError("at least one row is required")
    return tuple(rows)


def word_key(word: Sequence[int]) -> int:
    key = 0
    for bit in word:
        if bit not in (0, 1):
            raise ValueError("word bits must be zero or one")
        key = (key << 1) | bit
    return key


def rho_by_definition(word: Sequence[int]) -> int:
    suffix_ones = sum(word)
    value = 0
    for index, bit in enumerate(word):
        if bit:
            suffix_ones -= 1
            value += (1 << index) * 3**suffix_ones
    return value


def prefix_suffix_rows(word: tuple[int, ...], *, u: int, denominator: int) -> Iterator[dict[str, int]]:
    direct = rho_by_definition(word)
    for cut in range(1, len(word)):
        prefix, suffix = word[:cut], word[cut:]
        prefix_weight = sum(prefix)
        prefix_rho = rho_by_definition(prefix)
        suffix_rho = rho_by_definition(suffix)
        affine = 3 ** (u - prefix_weight) * prefix_rho + (1 << cut) * suffix_rho
        if affine != direct:
            raise ArithmeticError("affine concatenation identity failed")
        anchor = 3 ** (u - prefix_weight) * prefix_rho % denominator
        suffix_term = (1 << cut) * suffix_rho % denominator
        yield {
            "cut": cut,
            "prefix_weight": prefix_weight,
            "prefix_key": word_key(prefix),
            "suffix_key": word_key(suffix),
            "anchor_mod_D": anchor,
            "suffix_term_mod_D": suffix_term,
            "response_mod_D": (anchor + suffix_term) % denominator,
        }


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    handle.flush()


def _atomic_json(path: Path, record: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14 HC-0 Reference Audit — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: {SCHEMA_VERSION}
- session: {session_name}
- command: {command}
- status check: screen -ls | rg {session_name}
- log: {log_path}
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted legal words: {state["profiles"]}
- streamed incidences: {state["incidences"]}
- exact rho checks: {state["rho_checks"]}
- exact affine checks: {state["affine_checks"]}
- current row: {state["current_row"]}
- current profile: {state["current_profile"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}

Artifacts: {paths.words}, {paths.incidences}, {paths.cuts}, {paths.rows},
{paths.failures}, {paths.events}, {paths.checkpoint}.

The words and sparse incidences reconstruct every finite matrix M_j(P,V);
missing prefix--suffix pairs are its exact zero entries. This is an HC-0
operational manifest only, with no claim beyond the displayed domain.
"""


def _persist(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    session_name: str,
    command: str,
    log_path: Path,
) -> None:
    state["updated_unix"] = time.time()
    _atomic_json(paths.checkpoint, state)
    paths.summary.write_text(_summary_text(state, rows, paths, session_name, command, log_path))


def run_probe(  # noqa: C901
    *,
    rows: Sequence[RowSpec],
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint and time controls must be positive")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows_total": len(rows),
        "rows_completed": 0,
        "profiles": 0,
        "incidences": 0,
        "rho_checks": 0,
        "affine_checks": 0,
        "current_row": None,
        "current_profile": 0,
        "stopped_by": None,
        "failure": None,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    start = time.monotonic()
    last_heartbeat = start
    handles = [path.open("x", newline="") for path in paths.streams()]
    words_handle, incidences_handle, cuts_handle, rows_handle, failures_handle, events_handle = handles
    word_writer = csv.DictWriter(words_handle, fieldnames=WORD_FIELDS)
    incidence_writer = csv.DictWriter(incidences_handle, fieldnames=INCIDENCE_FIELDS)
    cut_writer = csv.DictWriter(cuts_handle, fieldnames=CUT_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (word_writer, incidence_writer, cut_writer, row_writer):
        writer.writeheader()
    for handle in handles:
        handle.flush()

    def persist() -> None:
        for handle in handles:
            handle.flush()
        _persist(state, rows, paths, session_name, command, log_path)

    def stop_if_requested() -> None:
        if deferred.signal_name:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.monotonic() - start >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

    try:
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "rows": [asdict(row) for row in rows],
                "session": session_name,
                "command": command,
            },
        )
        persist()
        for row_index, spec in enumerate(rows, start=1):
            state["current_row"] = asdict(spec)
            state["current_profile"] = 0
            unique_words: set[int] = set()
            supports = [defaultdict(set) for _ in range(spec.n)]
            reverse = [defaultdict(set) for _ in range(spec.n)]
            digests = [hashlib.sha256() for _ in range(spec.n)]
            row_profiles = row_incidences = row_rho_checks = row_affine_checks = 0
            _write_jsonl(
                events_handle,
                {"schema_version": SCHEMA_VERSION, "event": "row_start", "row_index": row_index, **asdict(spec)},
            )
            for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
                stop_if_requested()
                word = word_from_bridge(bridge, u=spec.u, z=spec.z)
                direct_rho = rho_by_definition(word)
                recurrence_rho = translation_numerator(word)
                bridge_rho = rooted_numerator(bridge, u=spec.u, z=spec.z)
                if direct_rho != recurrence_rho or direct_rho != bridge_rho:
                    _write_jsonl(
                        failures_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "kind": "rho_mismatch",
                            "row_index": row_index,
                            "profile_index": profile_index,
                            "bridge": bridge,
                            "word": word,
                            "definition_rho": direct_rho,
                            "recurrence_rho": recurrence_rho,
                            "bridge_rho": bridge_rho,
                        },
                    )
                    raise ArithmeticError("translation numerator audit failed")
                key = word_key(word)
                if key in unique_words:
                    _write_jsonl(
                        failures_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "kind": "duplicate_word",
                            "row_index": row_index,
                            "profile_index": profile_index,
                            "bridge": bridge,
                            "word": word,
                            "word_key": key,
                        },
                    )
                    raise ArithmeticError("legal bridge map produced a duplicate word")
                unique_words.add(key)
                word_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "profile_index": profile_index,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "word_key": key,
                        "word": "".join(map(str, word)),
                        "rho": direct_rho,
                        "rho_mod_D": direct_rho % spec.denominator,
                        "height": max(bridge),
                        "support": sum(height > 0 for height in bridge[:-1]),
                    }
                )
                row_profiles += 1
                row_rho_checks += 1
                for incidence in prefix_suffix_rows(word, u=spec.u, denominator=spec.denominator):
                    cut = incidence["cut"]
                    prefix = (incidence["prefix_weight"], incidence["prefix_key"])
                    suffix = (spec.u - incidence["prefix_weight"], incidence["suffix_key"])
                    supports[cut][prefix].add(suffix)
                    reverse[cut][suffix].add(prefix)
                    digests[cut].update(f"{prefix[0]}:{prefix[1]}:{suffix[0]}:{suffix[1]}\n".encode())
                    incidence_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "z": spec.z,
                            "profile_index": profile_index,
                            **incidence,
                        }
                    )
                    row_incidences += 1
                    row_affine_checks += 1
                state["profiles"] = int(state["profiles"]) + 1
                state["incidences"] = int(state["incidences"]) + spec.n - 1
                state["rho_checks"] = int(state["rho_checks"]) + 1
                state["affine_checks"] = int(state["affine_checks"]) + spec.n - 1
                state["current_profile"] = profile_index
                now = time.monotonic()
                if profile_index % checkpoint_every == 0 or now - last_heartbeat >= heartbeat_seconds:
                    persist()
                    print(
                        f"[heartbeat] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                        f"profile={profile_index}/{spec.expected_profiles} "
                        f"incidences={state['incidences']} elapsed={now - start:.1f}s",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now

            if row_profiles != spec.expected_profiles or len(unique_words) != spec.expected_profiles:
                _write_jsonl(
                    failures_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "kind": "population_mismatch",
                        "row_index": row_index,
                        "expected": spec.expected_profiles,
                        "profiles": row_profiles,
                        "unique_words": len(unique_words),
                    },
                )
                raise ArithmeticError("legal population audit failed")
            for cut in range(1, spec.n):
                edges = sum(map(len, supports[cut].values()))
                reverse_edges = sum(map(len, reverse[cut].values()))
                empty_rows = sum(not values for values in supports[cut].values())
                empty_columns = sum(not values for values in reverse[cut].values())
                if edges != row_profiles or reverse_edges != row_profiles or empty_rows or empty_columns:
                    raise ArithmeticError("sparse incidence projection audit failed")
                cut_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "cut": cut,
                        "prefix_states": len(supports[cut]),
                        "suffix_states": len(reverse[cut]),
                        "incidences": edges,
                        "empty_prefix_rows": empty_rows,
                        "empty_suffix_columns": empty_columns,
                        "incidence_digest": digests[cut].hexdigest(),
                    }
                )
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "expected_profiles": spec.expected_profiles,
                    "profiles": row_profiles,
                    "unique_words": len(unique_words),
                    "incidences": row_incidences,
                    "rho_checks": row_rho_checks,
                    "affine_checks": row_affine_checks,
                    "cut_count": spec.n - 1,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "profiles": row_profiles,
                    "incidences": row_incidences,
                    **asdict(spec),
                },
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} "
                f"u={spec.u} profiles={row_profiles} incidences={row_incidences}",
                file=out,
                flush=True,
            )

        state["status"] = "complete"
        state["current_row"] = None
        state["current_profile"] = 0
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "rows_completed": state["rows_completed"],
                "profiles": state["profiles"],
                "incidences": state["incidences"],
            },
        )
        persist()
        print(
            f"[complete] rows={state['rows_completed']} profiles={state['profiles']} "
            f"incidences={state['incidences']} elapsed={time.monotonic() - start:.1f}s",
            file=out,
            flush=True,
        )
        return state
    except ProbeStopped:
        state["status"] = "partial"
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "stopped",
                "stopped_by": state["stopped_by"],
                "profiles": state["profiles"],
                "incidences": state["incidences"],
            },
        )
        persist()
        print(f"[stopped] by={state['stopped_by']}", file=out, flush=True)
        return state
    except Exception as error:
        state["status"] = "failed"
        state["failure"] = f"{type(error).__name__}: {error}"
        _write_jsonl(
            events_handle,
            {"schema_version": SCHEMA_VERSION, "event": "failed", "failure": state["failure"]},
        )
        persist()
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
        for handle in handles:
            handle.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--wall-seconds", type=float, default=1200.0)
    parser.add_argument("--session-name", default="ia14_hc0_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    state = run_probe(
        rows=parse_rows(args.rows),
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command or shlex.join(sys.argv),
    )
    return 0 if state["status"] in {"complete", "partial"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
