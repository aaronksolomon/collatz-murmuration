#!/usr/bin/env python3
"""Test exact minimum-centered CRT windows on same-bridge CTF arc words."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_ctf_full_arc_graph import FullArc, full_arcs  # noqa: E402

FIVE_ARC_TYPES = frozenset(
    {
        (8, 9, 1),
        (32, 27, 7),
        (8, 9, 5),
        (16, 9, 5),
        (32, 27, 23),
    }
)


@dataclass(frozen=True)
class ComposedArc:
    """One exact composition of consecutive CTF arcs."""

    dyadic: int
    ternary: int
    source: int

    @property
    def determinant(self) -> int:
        """Return the dyadic-minus-ternary determinant."""
        return self.dyadic - self.ternary


@dataclass(frozen=True)
class WindowTest:
    """One proper equal-radius CTF-R3a CRT-window test."""

    radius: int
    backward_determinant: int
    forward_determinant: int
    lower: int | None
    upper: int | None
    residue: int | None
    modulus: int | None
    first_candidate: int | None
    survivor: bool | None
    disposition: str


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


def compose_arcs(arcs: Sequence[FullArc]) -> ComposedArc:
    """Compose ordered equations ``A_i x_{i+1}-B_i x_i=q_i``."""
    if not arcs:
        raise ValueError("at least one arc is required")
    dyadic = 1
    ternary = 1
    source = 0
    for arc in arcs:
        source = arc.ternary * source + dyadic * arc.source
        dyadic *= arc.dyadic
        ternary *= arc.ternary
    return ComposedArc(dyadic, ternary, source)


def _cyclic_slice(values: Sequence[FullArc], start: int, length: int) -> tuple[FullArc, ...]:
    return tuple(values[(start + offset) % len(values)] for offset in range(length))


def _ceil_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def _crt_coprime(first_residue: int, first_modulus: int, second_residue: int, second_modulus: int) -> tuple[int, int]:
    """Combine two congruences with coprime positive moduli."""
    if min(first_modulus, second_modulus) < 1:
        raise ValueError("CRT moduli must be positive")
    modulus = first_modulus * second_modulus
    residue = first_residue + first_modulus * (
        (second_residue - first_residue) * pow(first_modulus, -1, second_modulus) % second_modulus
    )
    return residue % modulus, modulus


def evaluate_window(arcs: Sequence[FullArc], *, root: int, radius: int) -> WindowTest:
    """Return the exact CTF-R3a equal-radius window disposition."""
    rank = len(arcs)
    if rank < 3 or not 1 <= radius <= (rank - 1) // 2:
        raise ValueError("radius must define a nonempty proper two-sided window")
    if not 0 <= root < rank:
        raise ValueError("root index is outside the circuit")

    backward = compose_arcs(_cyclic_slice(arcs, root - radius, radius))
    forward = compose_arcs(_cyclic_slice(arcs, root, radius))
    if backward.determinant <= 0:
        return WindowTest(
            radius,
            backward.determinant,
            forward.determinant,
            None,
            None,
            None,
            None,
            None,
            False,
            "backward_not_supercritical",
        )

    lower = _ceil_div(backward.source, backward.determinant)
    if forward.determinant <= 0:
        return WindowTest(
            radius,
            backward.determinant,
            forward.determinant,
            lower,
            None,
            None,
            None,
            None,
            None,
            "no_proper_forward_upper_bound",
        )

    upper = forward.source // forward.determinant
    backward_residue = pow(backward.dyadic, -1, backward.ternary) * backward.source % backward.ternary
    forward_residue = -pow(forward.ternary, -1, forward.dyadic) * forward.source % forward.dyadic
    residue, modulus = _crt_coprime(
        backward_residue,
        backward.ternary,
        forward_residue,
        forward.dyadic,
    )
    first_candidate = residue or modulus
    if first_candidate < lower:
        first_candidate += _ceil_div(lower - first_candidate, modulus) * modulus
    survivor = first_candidate <= upper and first_candidate % 2 == 1
    return WindowTest(
        radius,
        backward.determinant,
        forward.determinant,
        lower,
        upper,
        residue,
        modulus,
        first_candidate,
        survivor,
        "survivor" if survivor else "empty_crt_interval",
    )


def closest_row_grammar(*, n: int, u: int) -> bool:
    """Return whether the cyclic mechanical word meets the CTF-R2a grammar."""
    if u < 67:
        return False
    word = mechanical_increments(u, n - u)
    doubled = word + word[:2]
    return all(tuple(doubled[index : index + 2]) != (0, 0) for index in range(u)) and all(
        tuple(doubled[index : index + 3]) != (1, 1, 1) for index in range(u)
    )


def _summary(metadata: dict[str, object]) -> str:
    return rf"""# CTF Same-Bridge CRT-Window Probe

Date: 2026-07-28
Status: {metadata["status"]}

- input records: `{metadata["input_path"]}`
- input SHA-256: `{metadata["input_sha256"]}`
- input bridges scanned: `{metadata["bridges_scanned"]}`
- bridges with at least three full arcs: `{metadata["rank_at_least_three"]}`
- closest-row grammar bridges: `{metadata["closest_grammar_bridges"]}`
- bridges entirely in the CTF-R2a five-arc alphabet: `{metadata["five_arc_bridges"]}`
- root candidates tested: `{metadata["roots_tested"]}`
- roots eliminated by a proper same-bridge window: `{metadata["roots_eliminated"]}`
- roots with at least one CRT-surviving proper window: `{metadata["roots_with_any_crt_survivor"]}`
- roots surviving every tested proper window: `{metadata["roots_surviving_all_proper_windows"]}`
- roots with no proper forward-supercritical window: `{metadata["terminal_crossing_roots"]}`
- window records: [`{Path(str(metadata["window_path"])).name}`]({Path(str(metadata["window_path"])).name})
- bridge records: [`{Path(str(metadata["bridge_path"])).name}`]({Path(str(metadata["bridge_path"])).name})
- capped witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For each input bridge, this probe preserves the actual cyclic order of its
CTF-R3 full arcs.  At a proposed minimum and proper equal radius \(r\), it
tests the exact CTF-R3a predicate

```math
\mathcal S_r(n,u,L,i_\star)\ne\varnothing,
```

where \(\mathcal S_r\) is the odd CRT class intersected with the backward
extremal lower bound and, when available, the forward-supercritical upper
bound.  This is a necessary-window test, not a sufficient circuit test.

The same-bridge claim is exact for every input record.  The conditional
closest-row and five-arc scopes apply only to records carrying both displayed
flags.  No full obstruction-zero or positive dense repayment is assumed.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    max_records: int,
    max_witnesses: int,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact same-bridge CTF-R3a window census."""
    if checkpoint_every < 1 or progress_seconds <= 0 or max_records < 0 or max_witnesses < 0:
        raise ValueError("invalid checkpoint, progress, record, or witness limit")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    window_path = output_prefix.with_name(output_prefix.name + "_windows.csv")
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (window_path, bridge_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "max_records": max_records,
        "bridges_scanned": 0,
        "rank_at_least_three": 0,
        "closest_grammar_bridges": 0,
        "five_arc_bridges": 0,
        "roots_tested": 0,
        "roots_eliminated": 0,
        "roots_with_any_crt_survivor": 0,
        "roots_surviving_all_proper_windows": 0,
        "terminal_crossing_roots": 0,
        "windows_tested": 0,
        "witnesses_written": 0,
        "max_witnesses": max_witnesses,
        "window_path": str(window_path),
        "bridge_path": str(bridge_path),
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

    window_fields = (
        "ordinal",
        "n",
        "u",
        "height",
        "rank",
        "root",
        *tuple(asdict(WindowTest(1, 1, 1, 1, 1, 1, 1, 1, True, "x"))),
    )
    bridge_fields = (
        "ordinal",
        "n",
        "u",
        "height",
        "rank",
        "closest_row_grammar",
        "five_arc_language",
        "roots",
        "eliminated_roots",
        "roots_with_any_crt_survivor",
        "roots_surviving_all_proper_windows",
        "terminal_crossing_roots",
    )
    last_progress = started
    checkpoint()
    with (
        _open_csv(input_path) as input_handle,
        window_path.open("x", newline="", encoding="utf-8") as window_handle,
        bridge_path.open("x", newline="", encoding="utf-8") as bridge_handle,
        witness_path.open("x", encoding="utf-8") as witness_handle,
    ):
        reader = csv.DictReader(input_handle)
        required = {"n", "u", "bridge"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("input does not contain the CTF bridge fields")
        window_writer = csv.DictWriter(window_handle, fieldnames=window_fields)
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=bridge_fields)
        window_writer.writeheader()
        bridge_writer.writeheader()
        window_handle.flush()
        bridge_handle.flush()

        for ordinal, row in enumerate(reader, start=1):
            if max_records and ordinal > max_records:
                break
            n, u = int(row["n"]), int(row["u"])
            bridge = tuple(int(value) for value in json.loads(row["bridge"]))
            arcs = full_arcs(bridge, n=n, u=u)
            rank = len(arcs)
            metadata["bridges_scanned"] = ordinal
            closest = closest_row_grammar(n=n, u=u)
            five_arc = bool(arcs) and all((arc.dyadic, arc.ternary, arc.source) in FIVE_ARC_TYPES for arc in arcs)
            metadata["closest_grammar_bridges"] = int(metadata["closest_grammar_bridges"]) + int(closest)
            metadata["five_arc_bridges"] = int(metadata["five_arc_bridges"]) + int(five_arc)
            eliminated_roots = 0
            roots_with_any_survivor = 0
            roots_surviving_all = 0
            terminal_roots = 0
            if rank >= 3:
                metadata["rank_at_least_three"] = int(metadata["rank_at_least_three"]) + 1
                for root in range(rank):
                    metadata["roots_tested"] = int(metadata["roots_tested"]) + 1
                    root_eliminated = False
                    root_had_survivor = False
                    root_had_forward_bound = False
                    tests: list[WindowTest] = []
                    for radius in range(1, (rank - 1) // 2 + 1):
                        result = evaluate_window(arcs, root=root, radius=radius)
                        tests.append(result)
                        root_had_forward_bound |= result.upper is not None
                        root_had_survivor |= result.survivor is True
                        metadata["windows_tested"] = int(metadata["windows_tested"]) + 1
                        window_writer.writerow(
                            {
                                "ordinal": ordinal,
                                "n": n,
                                "u": u,
                                "height": max(bridge),
                                "rank": rank,
                                "root": root,
                                **asdict(result),
                            }
                        )
                        if result.survivor is False:
                            root_eliminated = True
                            break
                    eliminated_roots += int(root_eliminated)
                    roots_with_any_survivor += int(root_had_survivor)
                    roots_surviving_all += int(not root_eliminated and root_had_forward_bound)
                    is_terminal = not root_eliminated and not root_had_forward_bound
                    terminal_roots += int(is_terminal)
                    if not root_eliminated and int(metadata["witnesses_written"]) < max_witnesses:
                        witness_handle.write(
                            json.dumps(
                                {
                                    "ordinal": ordinal,
                                    "n": n,
                                    "u": u,
                                    "bridge": bridge,
                                    "arcs": [asdict(arc) for arc in arcs],
                                    "root": root,
                                    "closest_row_grammar": closest,
                                    "five_arc_language": five_arc,
                                    "terminal_crossing": is_terminal,
                                    "windows": [asdict(item) for item in tests],
                                },
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                        witness_handle.flush()
                        metadata["witnesses_written"] = int(metadata["witnesses_written"]) + 1
            metadata["roots_eliminated"] = int(metadata["roots_eliminated"]) + eliminated_roots
            metadata["roots_with_any_crt_survivor"] = (
                int(metadata["roots_with_any_crt_survivor"]) + roots_with_any_survivor
            )
            metadata["roots_surviving_all_proper_windows"] = (
                int(metadata["roots_surviving_all_proper_windows"]) + roots_surviving_all
            )
            metadata["terminal_crossing_roots"] = int(metadata["terminal_crossing_roots"]) + terminal_roots
            bridge_writer.writerow(
                {
                    "ordinal": ordinal,
                    "n": n,
                    "u": u,
                    "height": max(bridge),
                    "rank": rank,
                    "closest_row_grammar": int(closest),
                    "five_arc_language": int(five_arc),
                    "roots": rank,
                    "eliminated_roots": eliminated_roots,
                    "roots_with_any_crt_survivor": roots_with_any_survivor,
                    "roots_surviving_all_proper_windows": roots_surviving_all,
                    "terminal_crossing_roots": terminal_roots,
                }
            )
            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                window_handle.flush()
                bridge_handle.flush()
                checkpoint()
                print(
                    f"[crt] records={ordinal} rank3={metadata['rank_at_least_three']} "
                    f"roots={metadata['roots_tested']} eliminated={metadata['roots_eliminated']} "
                    f"terminal={metadata['terminal_crossing_roots']} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] records={metadata['bridges_scanned']} roots={metadata['roots_tested']} "
        f"eliminated={metadata['roots_eliminated']} terminal={metadata['terminal_crossing_roots']} "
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
    parser.add_argument("--max-witnesses", type=int, default=100)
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
        max_witnesses=args.max_witnesses,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
