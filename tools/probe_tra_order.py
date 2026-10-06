"""Whole-carrier incoming order and minimum escape arity, streamed exactly."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_entrance import forward_word
from tools.probe_tra_hidden import pinned_json, trajectory


def incoming_less(left: str, right: str) -> bool:
    if len(left) != len(right) or left.count("1") != right.count("1") or set(left + right) - {"0", "1"}:
        raise ValueError("equal-composition binary words required")
    return left != right and all(
        a <= b
        for a, b in zip(
            (j for j, bit in enumerate(left) if bit == "1"), (j for j, bit in enumerate(right) if bit == "1")
        )
    )


def excursions(left: str, right: str) -> int:
    if len(left) != len(right) or left.count("1") != right.count("1") or set(left + right) - {"0", "1"}:
        raise ValueError("equal-composition binary words required")
    balance, count = 0, 0
    for a, b in zip(left, right):
        following = balance + int(a) - int(b)
        count += balance == 0 and following != 0
        balance = following
    return count


def geometry(words: list[str]) -> tuple[list[list[int]], list[int | None], list[tuple[int, int, int]]]:
    above = [[j for j, other in enumerate(words) if incoming_less(word, other)] for word in words]
    escape = [min((excursions(words[i], words[j]) for j in js), default=None) for i, js in enumerate(above)]
    covers = [
        (i, j, excursions(words[i], words[j]))
        for i, js in enumerate(above)
        for j in js
        if not any(j in above[k] for k in js)
    ]
    return above, escape, covers


def main() -> int:  # noqa: C901
    run = Run("TRA-order-01", 60, 32 * 1024**2)
    pairs = csv.writer(run.open("pairs.csv"))
    pairs.writerow(["n", "carrier", "left", "right", "ordered", "excursions"])
    out = run.open("words.jsonl")
    cases = csv.writer(run.open("cases.csv"))
    cases.writerow(
        [
            "n",
            "carrier",
            "proper",
            "population",
            "words",
            "maximal",
            "ordered_pairs",
            "max_cover_arity",
            "max_escape_arity",
            "branch",
        ]
    )
    try:
        run.tick(True)
        preg = Path(
            "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-order-01.md"
        )
        for path in (Path(__file__), preg, BASE / "TRA-entrance-01-candidates.csv"):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        source = pinned_json(
            run, BASE / "TRA-hidden-01-paths.jsonl", "e7314c57946a674deeb8a36f99e9bf823e28062b2c1aa92f5db35c1c3ffe27eb"
        )
        path = BASE / "TRA-hidden-01-cases.csv"
        check_equal(
            hashlib.sha256(path.read_bytes()).hexdigest(),
            "89832f08356b3aa8077ff87bed40056d32cc44e936119796d97fb6efaaf72a48",
            "case pin",
        )
        with path.open() as handle:
            metadata = {(int(r["n"]), int(r["carrier"])): r for r in csv.DictReader(handle)}
        families = defaultdict(list)
        for rec in source:
            check_equal(trajectory(rec["entrance"], rec["hidden"]), rec["states"], "path replay")
            families[rec["n"], rec["carrier"]].append(rec)
        check_equal((len(families), len(source)), (42, 109), "complete panel")
        counts = Counter()
        for (n, carrier), records in sorted(families.items()):
            meta = metadata[n, carrier]
            words = [r["hidden"] for r in records]
            check_equal(len(set(words)), len(words), "distinct words")
            check_equal(len(words), int(meta["positive"]), "positive population")
            check_equal({r["states"][-1] for r in records}, {int(meta["x"])}, "common terminal")
            above, escape, covers = geometry(words)
            valid = [i for i, r in enumerate(records) if r["first_violation"] is None]
            check_equal(len(valid), int(meta["window"]), "window population")
            for i, rec in enumerate(records):
                check_equal(i in valid, all(v <= int(meta["V"]) for v in rec["states"]), "window replay")
                for j, other in enumerate(records):
                    if i == j:
                        continue
                    ordered = j in above[i]
                    arity = excursions(words[i], words[j])
                    pairs.writerow([n, carrier, i, j, int(ordered), arity])
                    if ordered:
                        check_equal(
                            all(a >= b for a, b in zip(rec["states"], other["states"])),
                            True,
                            "pointwise incoming order",
                        )
                    run.state.update(
                        phase="pairs", n=n, carrier=carrier, left=i, right=j, queries=run.state["queries"] + 1
                    )
                    run.tick()
                if i in valid:
                    check_equal(set(above[i]) <= set(valid), True, "upper-cone invariance")
                out.write(
                    json.dumps(
                        {
                            **rec,
                            "index": i,
                            "above": above[i],
                            "escape_arity": escape[i],
                            "escape_witness": next(
                                (j for j in above[i] if excursions(words[i], words[j]) == escape[i]), None
                            ),
                            "covers": [[j, a] for k, j, a in covers if k == i],
                        }
                    )
                    + "\n"
                )
            for label, indices in (("positive", list(range(len(words)))), ("window", valid)):
                subwords = [words[i] for i in indices]
                subabove, subescape, subcovers = geometry(subwords)
                for k, i in enumerate(indices):
                    if label == "window":
                        check_equal(subescape[k], escape[i], "window escape invariance")
                pair_count = sum(map(len, subabove))
                branch = (
                    "empty"
                    if not indices
                    else "singleton"
                    if len(indices) == 1
                    else "antichain"
                    if not pair_count
                    else "fail"
                    if any(a is not None and a > 2 for a in subescape)
                    else "pass"
                )
                result = [
                    n,
                    carrier,
                    int(meta["proper"]),
                    label,
                    len(indices),
                    sum(not js for js in subabove),
                    pair_count,
                    max((a for _, _, a in subcovers), default=0),
                    max((a for a in subescape if a is not None), default=0),
                    branch,
                ]
                cases.writerow(result)
                counts[f"{n}_{meta['proper']}_{label}_{branch}"] += 1
            run.state.update(counts=dict(counts), cases_done=run.state.get("cases_done", 0) + 1)
            run.tick(True)
        # Replay, rather than enlarge, the single prior-rejected E1 witness.
        with (BASE / "TRA-entrance-01-candidates.csv").open() as handle:
            prior = [
                int(r["entrance"])
                for r in csv.DictReader(handle)
                if r["n"] == "100" and r["x"] == "71" and r["disposition"] == "prior"
            ]
        check_equal(len(prior), 1, "single prior witness")
        status, hidden = forward_word(prior[0], 71, 61, 35)
        check_equal(status, "accepted", "unrestricted realization")
        with (BASE / "TRA-horizon-01-candidates.jsonl").open() as handle:
            rec = next(r for r in map(json.loads, handle) if r["n"] == 100 and r["initial"] == 71)
        word = rec["bits"] + hidden
        first = next(j for j in range(1, 101) if 100 * word[:j].count("1") < 63 * j)
        run.emit(
            {
                "kind": "prior_witness",
                "n": 100,
                "u": 63,
                "x": 71,
                "entrance": prior[0],
                "word": word,
                "first_canonical_failure": first,
                "states": trajectory(prior[0], hidden),
            }
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
