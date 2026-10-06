"""Exact cyclic-segment terminal allowances on saved complete necklaces."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal

PREFIX = "TRA-segment-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-segment-01.md"
)


def score(length: int, ones: int) -> Fraction:
    if not 0 <= ones <= length:
        raise ValueError("invalid composition")
    value = Fraction(1, 2**length)
    for j in range(1, ones + 1):
        value *= Fraction(6 * j + 2, 2 * j + 1)
    return value


def envelope(word: str, ranks: dict[tuple[int, int], int]) -> tuple[int, int, int]:
    """Return a maximizing (start, length, weight), first in scan order."""
    if not word or set(word) - {"0", "1"}:
        raise ValueError("nonempty binary word required")
    n = len(word)
    doubled = tuple(map(int, word * 2))
    best, result = -1, (0, 1, 0)
    for start in range(n):
        ones = 0
        for length in range(1, n + 1):
            ones += doubled[start + length - 1]
            rank = ranks[length, ones]
            if rank > best:
                best, result = rank, (start, length, ones)
    return result


def rank_table(n: int) -> dict[tuple[int, int], int]:
    values = {(length, ones): score(length, ones) for length in range(1, n + 1) for ones in range(length + 1)}
    order = {value: i for i, value in enumerate(sorted(set(values.values())))}
    return {key: order[value] for key, value in values.items()}


def direct_max(word: str) -> Fraction:
    n = len(word)
    return max(
        score(length, (word * 2)[start : start + length].count("1")) for start in range(n) for length in range(1, n + 1)
    )


def main() -> int:  # noqa: C901 -- auditable sequential probe phases
    run = Run(PREFIX, 180, 64 * 1024**2)
    out = csv.DictWriter(run.open("words.csv"), "n u profile word start length ones score survivor thresholds".split())
    out.writeheader()
    hist = Counter()
    counts = Counter()
    extrema: dict[str, dict] = {}
    try:
        paths = [
            Path(__file__),
            PREREG,
            Path("tools/run_tra_segment.zsh"),
            Path("tools/probe_tra_cover.py"),
            BASE / "TRA-root-01-necklaces.jsonl",
            BASE / "TRA-couple-01-cases.csv",
            BASE / "TRA-couple-01-children.jsonl",
        ]
        for path in paths:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
            run.tick()
        with paths[-2].open() as handle:
            parents = {int(r["parent"]) for r in csv.DictReader(handle) if int(r["admissible"])}
        survivors: set[int] = set()
        child_count = 0
        with paths[-1].open() as handle:
            for line in handle:
                child = json.loads(line)
                if child["joint_candidates"] and child["parent"] in parents:
                    check_equal(child["proper"], True, "proper surviving child")
                    survivors.update(member[0] for member in child["members"])
                    child_count += 1
                run.tick()
        check_equal(child_count, 40, "admissible surviving children")
        run.emit({"admissible_surviving_children": child_count, "surviving_profiles": len(survivors)})
        tables = {n: rank_table(n) for n in (21, 22)}
        seen: set[tuple[int, str]] = set()
        found_survivors: set[int] = set()
        with paths[-3].open() as handle:
            for line in handle:
                rec = json.loads(line)
                n, u, _ = rec["row"]
                word, profile = rec["word"], rec["profile"]
                check_equal((len(word), word.count("1")), (n, u), "composition")
                check_equal(min(n * word[:t].count("1") - u * t for t in range(n + 1)), 0, "canonical")
                key = (n, word)
                if key in seen:
                    raise ArithmeticError("duplicate word")
                seen.add(key)
                start, length, ones = envelope(word, tables[n])
                value = score(length, ones)
                check_equal((word * 2)[start : start + length].count("1"), ones, "maximizer replay")
                if profile % 997 == 1:
                    check_equal(value, direct_max(word), "independent maximum replay")
                selected = n == 22 and profile in survivors
                if selected:
                    found_survivors.add(profile)
                row = dict(
                    n=n,
                    u=u,
                    profile=profile,
                    word=word,
                    start=start,
                    length=length,
                    ones=ones,
                    score=str(value),
                    survivor=int(selected),
                    thresholds=";".join(str(h) for h in (1, 2, 3, 5, 17) if value > h),
                )
                out.writerow(row)
                groups = [f"row{n}"] + (["survivors22"] if selected else [])
                for group in groups:
                    hist[group, str(value)] += 1
                    for direction in ("min", "max"):
                        label = group + "_" + direction
                        if label not in extrema or (
                            value < Fraction(extrema[label]["score"])
                            if direction == "min"
                            else value > Fraction(extrema[label]["score"])
                        ):
                            extrema[label] = row
                            run.emit({"extreme": label, **row})
                counts[n] += 1
                run.state.update(phase="segments", queries=sum(counts.values()), counts=dict(counts), extrema=extrema)
                if sum(counts.values()) % 128 == 0:
                    run.tick()
        check_equal(dict(counts), {21: 9690, 22: 22610}, "complete row counts")
        check_equal(found_survivors, survivors, "survivor join coverage")
        summary = csv.writer(run.open("histogram.csv"))
        summary.writerow(["group", "score", "necklaces"])
        for (group, value), count in sorted(hist.items(), key=lambda item: (item[0][0], Fraction(item[0][1]))):
            summary.writerow([group, value, count])
        for row in extrema.values():
            check_equal(Fraction(row["score"]), direct_max(row["word"]), "extreme independent replay")
        run.state.update(surviving_profiles=len(survivors), children=child_count)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
