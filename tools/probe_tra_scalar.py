"""Full-row arithmetic baselines on an existing proper first-query partition."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_coarse import critical_candidate, g1_index
from tools.probe_tra_couple import FRONTIER, FRONTIER_HASH, step
from tools.probe_tra_cover import BASE, Run, check_equal

PREFIX = "TRA-scalar-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-scalar-01.md"
)


def full_trace(x: int, n: int, u: int, upper: int, ternary: int) -> dict:
    if x < 1 or not 0 <= u <= n or upper < 1 or ternary < 0:
        raise ValueError("invalid finite row test")
    states, bits = [x], []
    for _ in range(n):
        bits.append(str(states[-1] % 2))
        states.append(step(states[-1]))
    word = "".join(bits)
    return dict(
        x=x,
        word=word,
        weight=word.count("1"),
        states=states,
        maximum=max(states),
        weight_pass=word.count("1") == u,
        window_pass=max(states) <= upper,
        residue_pass=(states[-1] - x) % 3**ternary == 0,
        closes=states[-1] == x,
    )


def main() -> int:
    run = Run(PREFIX, 60, 16 * 1024**2)
    out = csv.DictWriter(
        run.open("answers.csv"),
        (
            "key words proper g1 weight window residue closing "
            "g1_candidates weight_candidates window_candidates residue_candidates"
        ).split(),
    )
    out.writeheader()
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_scalar.zsh"),
            FRONTIER,
            BASE / "TRA-bits-01-cases.csv",
            Path("tools/probe_tra_coarse.py"),
        ):
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if path == FRONTIER:
                check_equal(digest, FRONTIER_HASH, "frontier hash")
            run.emit(dict(source=str(path), sha256=digest))
            run.tick()
        traces = {}
        traceout = run.open("candidates.jsonl")
        for x in range(1, 313):
            traces[x] = full_trace(x, 22, 13, 312, 4)
            traceout.write(json.dumps(traces[x]) + "\n")
        index = g1_index([critical_candidate(x, 22, 13, 312) for x in range(1, 313)], 13, 1, 4)
        counts, populations = Counter(), Counter()
        with FRONTIER.open() as handle:
            for scanned, row in enumerate(csv.DictReader(handle), 1):
                if tuple(int(row[k]) for k in ("n", "u", "b", "c")) != (22, 13, 1, 4):
                    continue
                key = tuple(int(row[k]) for k in ("k", "A", "r2", "r3"))
                candidates = list(index.get(key, ()))
                check_equal(int(row["proper"]), 1, "all-proper partition")
                check_equal(int(row["g1_retained"]), len(candidates), "G1 baseline")
                weight = [x for x in candidates if traces[x]["weight_pass"]]
                window = [x for x in weight if traces[x]["window_pass"]]
                residue = [x for x in window if traces[x]["residue_pass"]]
                closing = [x for x in residue if traces[x]["closes"]]
                out.writerow(
                    dict(
                        key=json.dumps(key),
                        words=row["words"],
                        proper=1,
                        g1=len(candidates),
                        weight=len(weight),
                        window=len(window),
                        residue=len(residue),
                        closing=len(closing),
                        g1_candidates=json.dumps(candidates),
                        weight_candidates=json.dumps(weight),
                        window_candidates=json.dumps(window),
                        residue_candidates=json.dumps(residue),
                    )
                )
                counts["answers"] += 1
                populations["words"] += int(row["words"])
                for name, values in (
                    ("g1", candidates),
                    ("weight", weight),
                    ("window", window),
                    ("residue", residue),
                    ("closing", closing),
                ):
                    counts[name] += bool(values)
                    populations[name] += int(row["words"]) * bool(values)
                run.state.update(
                    phase="scalar",
                    queries=counts["answers"],
                    source_cursor=scanned,
                    counts=dict(counts),
                    populations=dict(populations),
                )
                if counts["answers"] % 64 == 0:
                    run.tick()
        check_equal((counts["answers"], counts["g1"], populations["words"]), (604, 70, 497420), "complete partition")
        run.emit(dict(control_all_integers_weight_pass=sum(t["weight_pass"] for t in traces.values())))
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
