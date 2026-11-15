"""Verify and summarize saved word-alignment data; never starts a search."""

from __future__ import annotations

import argparse
import json
import statistics
from collections import Counter, defaultdict
from fractions import Fraction
from math import log2
from pathlib import Path

from collatz.word_alignment import placement, replay


def prefix_check(word: str) -> tuple[int, int]:
    residue, modulus, coefficient, endpoint = 0, 1, 1, 0
    for ch in word:
        bit = int(ch)
        if endpoint % 2 != bit:
            residue += modulus
            endpoint += coefficient
        endpoint = (3 * endpoint + 1) // 2 if bit else endpoint // 2
        coefficient *= 3 if bit else 1
        modulus *= 2
    return residue, endpoint


def load(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]


def score(row: dict) -> Fraction:
    x, y = int(row["start"], 16), int(row["end"], 16)
    return Fraction(abs(y - x), x)


def main() -> None:  # noqa: C901 — saved-data verification and fixed summary tables
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--packet", type=Path)
    args = parser.parse_args()
    rows = load(args.run / "attempts.jsonl")
    by_id = {r["id"]: r for r in rows}
    seeds = {r["family"]: r for r in rows if r["phase"] == "seed"}
    winners = {r["family"]: by_id[r["id"]] for r in json.loads((args.run / "incumbents.json").read_text())}
    operators = defaultdict(list)
    for row in rows:
        if "improved" in row:
            operators[row["operator"]].append(row)
    summary = dict(
        evaluations=len(rows),
        unique_words=len({r["sha256"] for r in rows}),
        phases=dict(Counter(r["phase"] for r in rows)),
        hard_successes=sum(r["precision_gate"] for r in rows),
        bonus_underflows=sum(r["bonus_underflow"] for r in rows),
        best_id=min(rows, key=score)["id"],
        nonzero_lifts=sum(r["lift"] != 0 for r in rows),
        operators={
            op: dict(
                distinct_edits=len(group),
                improved=sum(r["improved"] for r in group),
                median_delta_start=statistics.median(r["delta_start_bits"] for r in group),
                median_delta_root=statistics.median(r["delta_root_bits"] for r in group),
                median_delta_gap=statistics.median(r["delta_gap_bits"] for r in group),
            )
            for op, group in operators.items()
        },
        lineages=[
            dict(
                family=family,
                initial_id=seeds[family]["id"],
                final_id=row["id"],
                initial_gap=seeds[family]["root_gap_bits"],
                final_gap=row["root_gap_bits"],
                gap_gain=seeds[family]["root_gap_bits"] - row["root_gap_bits"],
                start_bits=row["start_bits"],
                root_bits=row["root_bits"],
                q_end=row["q_end"],
            )
            for family, row in winners.items()
        ],
    )
    # Fixed selected-data audit: all seeds and final incumbents, best observed,
    # largest root increase, and the best random comparator. No new words.
    paired = [r for r in rows if "improved" in r]
    root_edit = max(paired, key=lambda r: r["delta_root_bits"])
    genuine = [r for r in paired if r["improved"] and r["word"] not in by_id[r["parent"]]["word"] * 2]
    ordering_edit = min(genuine, key=lambda r: r["delta_gap_bits"])
    damage = max(
        (
            r
            for r in paired
            if r["phase"] == "paired" and r["family"] == "previous-forced-rise" and r["operator"] == "adjacent"
        ),
        key=lambda r: r["delta_gap_bits"],
    )
    winner_noncontrol = min((r for r in rows if r["family"] != "previous-forced-rise"), key=score)
    selected = set(r["id"] for r in seeds.values()) | set(r["id"] for r in winners.values())
    selected |= {
        ordering_edit["id"],
        ordering_edit["parent"],
        damage["id"],
        damage["parent"],
        summary["best_id"],
        root_edit["id"],
        root_edit["parent"],
        winner_noncontrol["id"],
    }
    verified = []
    for identity in sorted(selected):
        row = by_id[identity]
        p = placement(row["word"])
        r, _ = prefix_check(row["word"])
        if r != p.residue or p.start != int(row["start"], 16) or p.numerator != int(row["numerator"], 16):
            raise ArithmeticError("Independent prefix-lift verification failed.")
        values, diagnostics = replay(p)
        rational = p.numerator
        rational_bits = [log2(rational) - log2(p.determinant)]
        for ch in p.word:
            rational, remainder = divmod(3 * rational + p.determinant if ch == "1" else rational, 2)
            if remainder:
                raise ArithmeticError("Rational cyclic numerator failed.")
            rational_bits.append(log2(rational) - log2(p.determinant))
        if rational != p.numerator:
            raise ArithmeticError("Rational root did not close.")
        verified.append(dict(**row, **diagnostics, native_bits=[log2(v) for v in values], rational_bits=rational_bits))
    summary["verified_witnesses"] = len(verified)
    summary["all_selected_low_gate_fail"] = all(not r["low_gate"] for r in verified)
    summary["max_root_edit_id"] = root_edit["id"]
    summary["local_damage_id"] = damage["id"]
    summary["ordering_edit_id"] = ordering_edit["id"]
    summary["nonrotation_improvements"] = len(genuine)
    summary["start_cap_passes"] = sum(int(r["start"], 16) < 2**3880 for r in rows)
    summary["best_noncontrol_id"] = winner_noncontrol["id"]
    summary["first_bit_checks"] = len(paired)
    (args.run / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (args.run / "verified.json").write_text(json.dumps(verified) + "\n")
    if args.packet:
        pairs = {}
        by_verified = {r["id"]: r for r in verified}
        for name, key in (
            ("root-gain", "max_root_edit_id"),
            ("local-damage", "local_damage_id"),
            ("ordering-gain", "ordering_edit_id"),
        ):
            child = by_verified[summary[key]]
            pairs[name] = [child["parent"], child["id"]]
        ids = {i for pair in pairs.values() for i in pair} | {summary["best_id"], summary["best_noncontrol_id"]}
        packet_rows = [
            {k: v for k, v in by_verified[i].items() if k not in ("native_bits", "rational_bits")} for i in sorted(ids)
        ]
        args.packet.parent.mkdir(parents=True, exist_ok=True)
        args.packet.write_text(
            json.dumps(
                dict(
                    description="Selected replay-verified empirical controls; no hard-gated near-return. "
                    "Exact integers hexadecimal; complete samples local-only.",
                    seed=2026111503,
                    row=[10456, 6597],
                    pairs=pairs,
                    witnesses=packet_rows,
                ),
                indent=2,
            )
            + "\n"
        )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
