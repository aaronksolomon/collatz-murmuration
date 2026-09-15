"""Exact canonical ceilings for the four supplied carry-55 tails."""

from __future__ import annotations

import csv
import hashlib
import math
import sys
from fractions import Fraction
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c55 import envelope
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import numerator

PREFIX = "TRA-c55-ceil-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-c55-ceil-01.md"
)
DEFECT = "01110111100111110111011110110011111111110010011110000100101111010011001101010101"
TAILS = {
    5: "1000110101",
    14: "10110110110011110001011",
    15: "101101101101001110101011",
    146: "101" * 47 + "10" + DEFECT,
}
Piece = tuple[Fraction, Fraction, int, int]


def pair(k: int, m: int) -> tuple[str, str, int]:
    if k < 2 or m not in TAILS:
        raise ValueError("rank >= 2 and a declared suffix length required")
    tail = TAILS[m]
    slack = len(tail) + 3 - m
    return "101" * k + "1001100" + "1" * m + "0" * slack, "0" * 6 + "101" * (k - 2) + "1001101111" + tail, slack


def direct_need(word: str, x: Fraction) -> Fraction:
    ones, best = 0, Fraction(0)
    for position, bit in enumerate(word):
        if bit == "1":
            best = max(best, position - x * ones)
            ones += 1
    return best


def threshold(word: str, x: Fraction, base_length: int, slack: int) -> int:
    return max(slack, math.ceil(x * word.count("1") - base_length + direct_need(word, x)))


def value(pieces: list[Piece], x: Fraction) -> Fraction:
    return next(a + b * x for lo, hi, a, b in pieces if lo <= x <= hi)


def threshold_cells(
    lower: list[Piece], upper: list[Piece], weight: int, base: int
) -> list[tuple[str, Fraction, Fraction]]:
    cuts = {Fraction(3, 2), Fraction(2)}
    for lo, hi, a, b in lower + upper:
        cuts.update((lo, hi))
        gradient, intercept = weight + b, a - base
        if gradient <= 0:
            raise ArithmeticError("positive remaining odd count required")
        for integer in range(math.ceil(intercept + gradient * lo), math.floor(intercept + gradient * hi) + 1):
            cuts.add(Fraction(integer - intercept, gradient))
    ordered = sorted(cuts)
    cells = [("point", x, x) for x in ordered]
    cells += [("open", lo, hi) for lo, hi in zip(ordered, ordered[1:])]
    return sorted(cells, key=lambda cell: (cell[1], cell[2]))


def positive_slope(x: Fraction) -> bool:
    return x < 2 and 2**x.numerator > 3**x.denominator


def physical_sample(kind: str, lo: Fraction, hi: Fraction) -> Fraction | None:
    if kind == "point":
        return lo if positive_slope(lo) else None
    if 2**hi.numerator <= 3**hi.denominator or lo >= 2:
        return None
    sample = (lo + hi) / 2
    while not positive_slope(sample):
        lo = sample
        sample = (lo + hi) / 2
    return sample


def verify_envelope(word: str, pieces: list[Piece]) -> None:
    check_equal((pieces[0][0], pieces[-1][1]), (Fraction(3, 2), Fraction(2)), "envelope coverage")
    check_equal(all(a[1] == b[0] for a, b in zip(pieces, pieces[1:])), True, "envelope continuity")
    for lo, hi, a, b in pieces:
        for x in (lo, (lo + hi) / 2, hi):
            check_equal(a + b * x, direct_need(word, x), "independent envelope maximum")


def control(k: int, lower: str, upper: str, left: list[Piece], right: list[Piece]) -> int:
    count = 0
    with (BASE / "TRA-c55-01-ceilings.csv").open() as handle:
        for row in csv.DictReader(handle):
            if int(row["k"]) != k:
                continue
            check_equal((lower, upper), (row["lower_word"], row["upper_word"]), "control words")
            for x in (Fraction(row["slope_lo"]), Fraction(row["slope_hi"])):
                for label, pieces in (("lower", left), ("upper", right)):
                    expected = int(row[f"{label}_intercept"]) + int(row[f"{label}_slope"]) * x
                    check_equal(value(pieces, x), expected, "saved m=5 control")
            count += 1
    return count


def audit_pair(run: Run, k: int, m: int, outputs: dict[str, object]) -> None:
    lower, upper, minimum = pair(k, m)
    weight, base = lower.count("1"), len(lower) - minimum
    check_equal(numerator(TAILS[m]), 7 * 3**m - 2 ** (m - 3), "supplied tail target")
    check_equal(incoming_less(lower, upper), True, "incoming order")
    check_equal(excursions(lower, upper), 1, "one excursion")
    check_equal(numerator(upper) - numerator(lower), 441 * 3**weight, "numerator difference")
    envelopes = []
    for label, word in (("lower", lower), ("upper", upper)):
        run.state.update(phase="envelope", side=label)
        run.tick(True)
        pieces = envelope(word)
        verify_envelope(word, pieces)
        for lo, hi, a, b in pieces:
            outputs["envelopes"].writerow([m, k, label, lo, hi, a, b, a - base, b + weight, a, -b])
        envelopes.append(pieces)
        run.tick(True)
    left, right = envelopes
    checked = control(k, lower, upper, left, right) if m == 5 else 0
    run.state["controls"] += checked
    gap_cells, physical_cells, largest_gap = 0, 0, 0
    for cursor, (kind, lo, hi) in enumerate(threshold_cells(left, right, weight, base)):
        x = (lo + hi) / 2
        thresholds = [max(minimum, math.ceil(x * weight - base + value(pieces, x))) for pieces in envelopes]
        for word, actual in zip((lower, upper), thresholds):
            check_equal(actual, threshold(word, x, base, minimum), "independent slack threshold")
        low, high = thresholds
        if high < low:
            raise ArithmeticError("upper threshold below lower")
        physical = physical_sample(kind, lo, hi)
        gap_cells += high > low
        physical_cells += physical is not None and high > low
        if physical is not None:
            largest_gap = max(largest_gap, high - low)
        outputs["slacks"].writerow([m, k, kind, lo, hi, low, high, high - low, physical is not None, physical or ""])
        run.state.update(phase="slacks", cell=cursor, cells=run.state["cells"] + 1)
        run.tick()
    outputs["pairs"].writerow(
        [m, k, minimum, base, weight, len(left), len(right), gap_cells, physical_cells, largest_gap, lower, upper]
    )
    run.state.update(pairs=run.state["pairs"] + 1, queries=run.state["queries"] + 1)
    run.tick(True)


def main() -> int:
    run = Run(PREFIX, 180, 64 * 1024**2)
    headers = {
        "pairs": (
            "m k min_slack base_length weight lower_pieces upper_pieces "
            "gap_cells positive_D_gap_cells max_extra_slack lower upper"
        ),
        "envelopes": "m k side lo hi intercept slope slack_intercept slack_slope binding_position binding_ordinal",
        "slacks": "m k kind lo hi lower_slack upper_slack extra_slack positive_D_overlap positive_D_sample",
    }
    outputs = {}
    for name, header in headers.items():
        outputs[name] = csv.writer(run.open(name + ".csv"))
        outputs[name].writerow(header.split())
    run.state.update(pairs=0, cells=0, controls=0)
    try:
        for path in [
            Path(__file__),
            PREREG,
            Path("tools/run_tra_c55_ceil.zsh"),
            Path("tools/probe_tra_c55.py"),
            Path("tools/probe_tra_cover.py"),
            Path("tools/probe_tra_order.py"),
            Path("tools/probe_tra_sync.py"),
            BASE / "TRA-c55-01-ceilings.csv",
        ]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit({"m": list(TAILS), "k": [2, 32], "slope": ["3/2", "2"], "slack": "all integers >= tail minimum"})
        run.tick(True)
        for m in TAILS:
            for k in range(2, 33):
                run.state.update(m=m, k=k, phase="pair", cell=None)
                run.tick(True)
                audit_pair(run, k, m, outputs)
        check_equal(run.state["controls"], 95, "complete old control coverage")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
