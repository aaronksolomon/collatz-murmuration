"""Bounded exact carry-55 tail and canonical ceiling audit."""

from __future__ import annotations

import csv
import hashlib
import sys
from fractions import Fraction
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_dense import decode_lift
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import numerator

PREFIX = "TRA-c55-01"


def strip_decode(value: int, weight: int) -> tuple[str | None, str]:
    """Independent forced-bit recursion, terminating at the last one."""
    if value < 0 or weight < 0:
        raise ValueError("nonnegative target and weight required")
    bits = []
    while value and weight:
        bit = value % 2
        bits.append(str(bit))
        if bit:
            value -= 3 ** (weight - 1)
            weight -= 1
        if value < 0:
            return None, f"negative residual at position {len(bits) - 1}: {value}"
        value //= 2
    if value or weight:
        return None, f"terminal residual={value}, remaining_weight={weight}"
    return "".join(bits), "exact"


def minimal_tail(value: int, weight: int) -> tuple[str | None, str, str]:
    length = max(weight, value.bit_length())
    lift = decode_lift(value, length, weight)
    word = lift.word.rstrip("0") if lift.retained else None
    independent, reason = strip_decode(value, weight)
    check_equal(word, independent, "independent target decoder")
    return word, lift.word, reason


def lines(word: str) -> list[tuple[int, int]]:
    return [(0, 0)] + [(p, -i) for i, p in enumerate(j for j, b in enumerate(word) if b == "1")]


def envelope(word: str) -> list[tuple[Fraction, Fraction, int, int]]:
    """Intersect each affine candidate's exact dominance inequalities."""
    candidates = sorted(set(lines(word)))
    result = []
    for intercept, slope in candidates:
        lo, hi = Fraction(3, 2), Fraction(2)
        valid = True
        for other, other_slope in candidates:
            difference = slope - other_slope
            if difference > 0:
                lo = max(lo, Fraction(other - intercept, difference))
            elif difference < 0:
                hi = min(hi, Fraction(other - intercept, difference))
            elif intercept < other:
                valid = False
        if valid and lo < hi:
            result.append((lo, hi, intercept, slope))
    return sorted(result)


def explicit_pair(rank: int) -> tuple[str, str]:
    if rank < 2:
        raise ValueError("rank at least two required")
    return (
        "101" * rank + "1001100" + "1" * 5 + "0" * 8,
        "0" * 6 + "101" * (rank - 2) + "1001101111" + "1000110101",
    )


def main() -> int:
    run = Run(PREFIX, 45, 128 * 1024**2)
    tails = csv.writer(run.open("tails.csv"))
    tails.writerow(
        [
            "m",
            "target",
            "bit_length",
            "exists",
            "tail",
            "length",
            "min_slack",
            "candidate",
            "reason",
            "shadow",
            "even_count",
            "defect_target",
            "defect_word",
            "defect_candidate",
        ]
    )
    ceilings = csv.writer(run.open("ceilings.csv"))
    ceilings.writerow(
        [
            "k",
            "lower_word",
            "upper_word",
            "slope_lo",
            "slope_hi",
            "lower_intercept",
            "lower_slope",
            "upper_intercept",
            "upper_slope",
            "extra_intercept",
            "extra_slope",
            "length",
            "weight",
        ]
    )
    run.emit(
        {
            "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "m_domain": [4, 128],
            "k_domain": [2, 32],
        }
    )
    run.state.update(tails=0, tail_exists=0, ceiling_pairs=0, intervals=0)
    try:
        run.tick(True)
        for m in range(4, 129):
            target = 7 * 3**m - 2 ** (m - 3)
            word, candidate, reason = minimal_tail(target, m)
            shadow, prefix, even = -56, "", 0
            for _ in range(m):
                bit = shadow % 2
                prefix += str(bit)
                even += 1 - bit
                shadow = (3 * shadow + 1) // 2 if bit else shadow // 2
            defect = 3**even * (-shadow) - 1
            tail, defect_candidate, _ = minimal_tail(defect, even)
            check_equal(word is not None, tail is not None, "defect existence")
            if word is not None and tail is not None:
                isolated = (prefix + tail).rstrip("0")
                check_equal(isolated[:3], "000", "room")
                check_equal(isolated[3:], word, "defect word transfer")
            tails.writerow(
                [
                    m,
                    target,
                    target.bit_length(),
                    word is not None,
                    word,
                    len(word) if word else "",
                    len(word) + 3 - m if word else "",
                    candidate,
                    reason,
                    shadow,
                    even,
                    defect,
                    tail,
                    defect_candidate,
                ]
            )
            run.state.update(
                phase="tails",
                m=m,
                tails=run.state["tails"] + 1,
                tail_exists=run.state["tail_exists"] + (word is not None),
                queries=run.state["queries"] + 1,
            )
            run.tick(True)
        for rank in range(2, 33):
            lower, upper = explicit_pair(rank)
            check_equal(incoming_less(lower, upper), True, "incoming order")
            check_equal(excursions(lower, upper), 1, "one excursion")
            check_equal(numerator(upper) - numerator(lower), 441 * 3 ** lower.count("1"), "exact difference")
            for lo, hi, a, b in envelope(lower):
                for ulo, uhi, c, d in envelope(upper):
                    left, right = max(lo, ulo), min(hi, uhi)
                    if left >= right:
                        continue
                    for slope in (left, (left + right) / 2, right):
                        check_equal(a + b * slope, max(v + s * slope for v, s in lines(lower)), "lower envelope")
                        check_equal(c + d * slope, max(v + s * slope for v, s in lines(upper)), "upper envelope")
                    ceilings.writerow(
                        [rank, lower, upper, left, right, a, b, c, d, c - a, d - b, len(lower), lower.count("1")]
                    )
                    run.state["intervals"] += 1
            run.state.update(
                phase="ceilings", k=rank, ceiling_pairs=run.state["ceiling_pairs"] + 1, queries=run.state["queries"] + 1
            )
            run.tick(True)
    except Exception as error:
        return run.finish(error)
    return run.finish()


if __name__ == "__main__":
    raise SystemExit(main())
