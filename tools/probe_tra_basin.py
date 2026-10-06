"""Audit saved budget advantages against uniform power-of-two capture."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_coarse import pin_source
from tools.probe_tra_couple import step
from tools.probe_tra_cover import BASE, Run, check_equal

PREFIX = "TRA-basin-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-basin-01.md"
)
PINS = {
    "answers.csv": "bb06f2d2ef780029673ce4e9ed913e666d794a19f1d3dafca7e2a0c1ad2cf440",
    "candidates.jsonl": "ad50ec27a89a78d2df3db470780114ca8e4083c530b2063d25cde9df62e11ed8",
    "horizons.csv": "6bba8a43453a3c0d69e55e62a5131df09c2cae7ce29122d9f8781130db0f5799",
    "events.jsonl": "bf7f400b1541fc6c3036ce998bbe45e9b97577b359f3d4ec7a6b9e3d6d82cc90",
    "checkpoint.json": "3214bf13cd5baf854626f5fcc5b7069d0e12eda5380827e469ed1ccb76489808",
}


def power_of_two(value: int) -> bool:
    return value > 0 and value & (value - 1) == 0


def capture_depth(values: list[int], powers: bool = True) -> int:
    """One past the saved horizon denotes no observed capture."""
    for t, value in enumerate(values):
        if power_of_two(value) if powers else value in (1, 2):
            return t
    return len(values)


def retained_advantage(horizons: list[tuple[int, int | None]], start: int, old: int, new: int) -> int | None:
    if not start <= new <= old or [h for h, _ in horizons] != list(range(start, old)):
        raise ValueError("incomplete saved policy domain or invalid deadline")
    return next((h for h, depth in horizons if h < new and depth is not None), None)


def main() -> int:  # noqa: C901 -- complete replay before reporting strengthened comparisons
    run = Run(PREFIX, 60, 16 * 1024**2)
    candidates = csv.DictWriter(
        run.open("candidates.csv"), "answer x old_depth cycle_entry power_entry captured_power new_depth".split()
    )
    candidates.writeheader()
    out = csv.DictWriter(
        run.open("answers.csv"),
        (
            "answer key words pins k old_deadline cycle_deadline power_deadline "
            "old_first_win cycle_first_win power_first_win disposition"
        ).split(),
    )
    out.writeheader()
    try:
        for path in (Path(__file__), PREREG, Path("tools/run_tra_basin.zsh")):
            run.emit(dict(source=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        for suffix, digest in PINS.items():
            pin_source(run, BASE / f"TRA-budget-01-{suffix}", digest)
        checkpoint = json.loads((BASE / "TRA-budget-01-checkpoint.json").read_text())
        check_equal(checkpoint["status"], "complete", "budget source completion")
        check_equal(
            checkpoint["counts"],
            dict(
                answers=604,
                words=497420,
                initial_survivors=10,
                selected_words=71940,
                pins=72,
                strict_advantage=7,
                no_advantage=3,
            ),
            "budget source counts",
        )
        traces = {}
        with (BASE / "TRA-budget-01-candidates.jsonl").open() as handle:
            for line in handle:
                rec = json.loads(line)
                x, rows = rec["x"], rec["depths"]
                value, ones, bits = x, 0, ""
                check_equal(len(rows), 23, "full saved trace")
                for t, row in enumerate(rows):
                    check_equal(
                        (row["t"], row["value"], row["ones"], row["bits"]),
                        (t, value, ones, bits),
                        "saved positive trajectory",
                    )
                    if t < 22:
                        bit = value % 2
                        bits += str(bit)
                        ones += bit
                        value = step(value)
                old = next(row["t"] for row in rows if row["failures"])
                values = [row["value"] for row in rows]
                cycle, power = capture_depth(values, False), capture_depth(values)
                result = dict(
                    answer=rec["answer"],
                    x=x,
                    old_depth=old,
                    cycle_entry=cycle,
                    power_entry=power,
                    captured_power=values[power] if power < len(values) else None,
                    new_depth=min(old, power),
                )
                key = rec["answer"], x
                if key in traces:
                    raise ArithmeticError("duplicate candidate occurrence")
                traces[key] = result
                candidates.writerow(result)
                run.state.update(phase="candidate_replay", queries=len(traces))
                run.tick()
        horizons: dict[int, list[tuple[int, int | None]]] = {}
        with (BASE / "TRA-budget-01-horizons.csv").open() as handle:
            for row in csv.DictReader(handle):
                horizons.setdefault(int(row["answer"]), []).append(
                    (int(row["horizon"]), int(row["depth"]) if row["depth"] else None)
                )
        completed = {}
        with (BASE / "TRA-budget-01-events.jsonl").open() as handle:
            for cursor, line in enumerate(handle, 1):
                event = json.loads(line)
                if event.get("kind") == "answer_complete":
                    completed[event["answer"]] = event
                if cursor % 100 == 0:
                    run.state.update(phase="event_replay", source_cursor=cursor)
                    run.tick()
        counts = Counter()
        with (BASE / "TRA-budget-01-answers.csv").open() as handle:
            for row in csv.DictReader(handle):
                answer, k, old = int(row["answer"]), int(row["k"]), int(row["scalar_depth"])
                pins = json.loads(row["pins"])
                cases = [traces[answer, x] for x in pins]
                check_equal(
                    {str(c["x"]): c["old_depth"] for c in cases},
                    json.loads(row["raw_scalar_depths"]),
                    "original scalar deaths",
                )
                cycle = max(k, max(min(c["old_depth"], c["cycle_entry"]) for c in cases))
                power = max(k, max(c["new_depth"] for c in cases))
                observed = horizons.get(answer, [])
                first = retained_advantage(observed, k, old, old)
                cycle_win = retained_advantage(observed, k, old, cycle)
                power_win = retained_advantage(observed, k, old, power)
                if old > k:
                    check_equal(len(pins), 1, "singleton active game")
                    check_equal(first, completed[answer]["first_winning_horizon"], "complete game replay")
                counts["answers"] += 1
                counts["pins"] += len(pins)
                counts["old_advantage"] += first is not None
                counts["cycle_advantage"] += cycle_win is not None
                counts["power_advantage"] += power_win is not None
                counts["old_alive_at_k"] += old > k
                counts["cycle_alive_at_k"] += cycle > k
                counts["power_alive_at_k"] += power > k
                out.writerow(
                    dict(
                        answer=answer,
                        key=row["key"],
                        words=row["words"],
                        pins=row["pins"],
                        k=k,
                        old_deadline=old,
                        cycle_deadline=cycle,
                        power_deadline=power,
                        old_first_win=first,
                        cycle_first_win=cycle_win,
                        power_first_win=power_win,
                        disposition="advantage_remains" if power_win is not None else "no_advantage",
                    )
                )
                run.state.update(phase="deadline_comparison", counts=dict(counts))
                run.tick()
        check_equal(
            (counts["answers"], counts["pins"], counts["old_alive_at_k"], counts["old_advantage"]),
            (70, 72, 10, 7),
            "complete comparison",
        )
        run.state["disposition"] = "all_absorbed" if not counts["power_advantage"] else "retained_advantage"
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
