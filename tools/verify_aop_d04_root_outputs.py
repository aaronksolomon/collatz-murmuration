#!/usr/bin/env python3
"""Replay and verify the AOP D04 root-window output series."""

from __future__ import annotations

import csv
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_d04_root_window import (  # noqa: E402
    WindowState,
    certified_full_return_upper,
    combined_root_class,
    extend_state,
    first_candidate_at_least,
    initial_state,
    is_proper_first_return_prefix,
)
from tools.verify_aop_dir04 import optimizer_window_cylinder  # noqa: E402

LOWER = 2**71
RUNS = (
    ("d04-root-window-01", 114_208_327_604, 72_057_431_991, 34, 42_311, 155_193),
    ("d04-root-window-02", 217_976_794_617, 137_528_045_312, 36, 141_679, 437_634),
    ("d04-root-window-03", 1_411_629_234_715, 890_638_885_193, 38, 231_098, 826_136),
    ("d04-root-window-04", 2_605_281_674_813, 1_643_749_725_074, 38, 319_989, 1_060_613),
    ("d04-root-window-05", 3_798_934_114_911, 2_396_860_564_955, 38, 417_987, 1_261_113),
    ("d04-root-window-06", 4_992_586_555_009, 3_149_971_404_836, 38, 471_372, 1_471_698),
)


@dataclass(frozen=True)
class VerifiedRun:
    name: str
    n: int
    u: int
    certified_upper: int
    exclusion_radius: int
    maximum_frontier: int
    states_examined: int


def state_candidate(state: WindowState) -> int:
    residue, modulus = combined_root_class(state)
    return first_candidate_at_least(residue, modulus, LOWER)


def verify_state(state: WindowState, upper: int) -> None:
    word = tuple(1 if letter == "A" else 2 for letter in state.word)
    assert combined_root_class(state) == optimizer_window_cylinder(1, word)
    assert state_candidate(state) <= upper
    assert is_proper_first_return_prefix(state)


def verify_run(root: Path, specification: tuple[str, int, int, int, int, int]) -> VerifiedRun:
    name, n, u, expected_radius, expected_peak, expected_examined = specification
    path = root / name / "radius.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == expected_radius
    upper = certified_full_return_upper(n, u)
    frontier = [initial_state()]
    peak = 0
    examined = 0
    for radius, row in enumerate(rows, start=1):
        assert (int(row["n"]), int(row["u"]), int(row["radius"])) == (n, u, radius)
        source_count = len(frontier)
        if radius > 1:
            next_frontier = []
            for state in frontier:
                examined += 1
                for letter in ("A", "B"):
                    extension = extend_state(state, letter)
                    if not is_proper_first_return_prefix(extension):
                        continue
                    if state_candidate(extension) <= upper:
                        next_frontier.append(extension)
            frontier = next_frontier
        assert int(row["source_states"]) == source_count
        assert int(row["survivor_states"]) == len(frontier)
        if frontier:
            assert row["status"] == "survives"
            sampled = frontier[: min(len(frontier), 10_000)]
            assert int(row["minimum_candidate"]) == min(state_candidate(state) for state in sampled)
            assert any(state.word == row["sample_word"] for state in frontier)
            sample = next(state for state in frontier if state.word == row["sample_word"])
            verify_state(sample, upper)
            for state in frontier[:: max(1, len(frontier) // 97)]:
                verify_state(state, upper)
        else:
            assert row["status"] == "excluded"
            assert radius == expected_radius
        peak = max(peak, len(frontier))
        print(
            f"[verify] run={name} radius={radius} survivors={len(frontier)}",
            flush=True,
        )
    assert not frontier
    assert peak == expected_peak
    assert examined == expected_examined
    return VerifiedRun(name, n, u, upper, expected_radius, peak, examined)


def main() -> int:
    root = Path("working_data/actual-orbit-packing")
    output = root / "d04-root-verify-01" / "verification.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    verified = [verify_run(root, specification) for specification in RUNS]
    payload = {
        "status": "verified",
        "runs": [asdict(run) for run in verified],
        "total_states_examined": sum(run.states_examined for run in verified),
    }
    temporary = output.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(output)
    print(f"[complete] {json.dumps(payload, sort_keys=True)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
