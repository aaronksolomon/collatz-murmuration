"""Stream complete unpadded arithmetic fibers of the dense cover family."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from functools import cache
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_coarse import decoded_prefix
from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import ceil_div, numerator

PREFIX = "TRA-dense-01"
PREREG = (
    Path(__file__).resolve().parents[1]
    / "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-dense-01.md"
)


def numerator_bounds(length: int, weight: int) -> tuple[int, int]:
    if length < 0 or not 0 <= weight <= length:
        raise ValueError("invalid fixed-composition domain")
    lower = 3**weight - 2**weight
    return lower, (2 ** (length - weight)) * lower


def lift_candidates(length: int, weight: int, surplus: int, residue: int) -> range:
    """All numerator lifts in the universal interval of one ternary fiber."""
    lower, upper = numerator_bounds(length, weight)
    if surplus < 0:
        raise ValueError("negative surplus")
    modulus = 3 ** (weight + surplus)
    first = lower + (residue - lower) % modulus
    return range(first, upper + 1, modulus)


@cache
def dyadic_multiplier(length: int, weight: int) -> int:
    return -pow(3**weight, -1, 2**length) % (2**length)


@dataclass(frozen=True, slots=True)
class Lift:
    value: int
    dyadic_residue: int
    word: str
    weight: int
    numerator: int
    retained: bool


def decode_lift(value: int, length: int, weight: int) -> Lift:
    """Decode the formal dyadic residue; exact numerator equality is essential."""
    if value < 0 or length < 0 or not 0 <= weight <= length:
        raise ValueError("invalid numerator decoder domain")
    residue = dyadic_multiplier(length, weight) * value % (2**length)
    word = decoded_prefix(residue, length)
    actual_weight, rho = word.count("1"), numerator(word)
    return Lift(value, residue, word, actual_weight, rho, actual_weight == weight and rho == value)


def dense_pair(rank: int) -> tuple[str, str]:
    if rank < 0:
        raise ValueError("negative dense-family rank")
    return "101" * rank + "1001100", "011" * rank + "0100101"


def order_interval(word: str, lower: str, upper: str) -> bool:
    return (word == lower or incoming_less(lower, word)) and (word == upper or incoming_less(word, upper))


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 120, 128 * 1024**2)
    lifts_out = csv.writer(run.open("lifts.csv"))
    lifts_out.writerow(
        [
            "r",
            "surplus",
            "N",
            "U",
            "sigma",
            "modulus",
            "lift",
            "dyadic_residue",
            "word",
            "weight",
            "word_numerator",
            "retained",
            "upward",
            "excursions",
            "in_interval",
        ]
    )
    fiber_out = run.open("fiber.jsonl")
    cases_out = csv.writer(run.open("cases.csv"))
    case_fields = [
        "r",
        "surplus",
        "N",
        "U",
        "sigma",
        "modulus",
        "candidates",
        "candidate_budget",
        "fiber",
        "upward",
        "interval",
        "cover_arity",
        "min_arity",
        "witness",
        "baseline_maximal",
        "branch",
    ]
    cases_out.writerow(case_fields)
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path(__file__).with_name("probe_tra_coarse.py"),
            Path(__file__).with_name("probe_tra_cover.py"),
            Path(__file__).with_name("probe_tra_order.py"),
            Path(__file__).with_name("probe_tra_sync.py"),
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "scope": "complete unpadded arithmetic fibers; no integer-terminal, canonical or window claim",
                "ranks": [0, 12],
                "surpluses": [0, 1],
                "enumeration": "bounded exact numerator lifts, dyadic decoding, weight and integer numerator replay",
                "early_stop_on_escape_failure": False,
            }
        )
        run.tick(True)
        total = Counter()
        for rank in range(13):
            lower_word, upper_word = dense_pair(rank)
            length, weight = 3 * rank + 7, 2 * rank + 3
            lower_rho, upper_rho = numerator(lower_word), numerator(upper_word)
            check_equal(
                (len(lower_word), len(upper_word), lower_word.count("1"), upper_word.count("1")),
                (length, length, weight, weight),
                "dense endpoint composition",
            )
            check_equal(lower_rho, 189 * 9**rank - 140 * 8**rank, "lower numerator formula")
            check_equal(upper_rho, 270 * 9**rank - 140 * 8**rank, "upper numerator formula")
            check_equal(upper_rho - lower_rho, 3 ** (weight + 1), "endpoint numerator difference")
            check_equal(incoming_less(lower_word, upper_word), True, "ordered dense endpoints")
            check_equal(excursions(lower_word, upper_word), rank + 2, "dense cover excursion count")
            for surplus in (0, 1):
                modulus = 3 ** (weight + surplus)
                residue = lower_rho % modulus
                check_equal(upper_rho % modulus, residue, "endpoint common fiber")
                lifts = lift_candidates(length, weight, surplus, residue)
                budget = ceil_div(2 ** (rank + 4), 3**surplus)
                if len(lifts) > budget:
                    raise ArithmeticError("proved numerator-lift budget exceeded")
                run.emit(
                    {
                        "kind": "case_start",
                        "r": rank,
                        "surplus": surplus,
                        "N": length,
                        "U": weight,
                        "sigma": residue,
                        "modulus": modulus,
                        "first_lift": lifts.start,
                        "stop_lift": lifts.stop,
                        "lift_step": lifts.step,
                        "candidates": len(lifts),
                        "candidate_budget": budget,
                        "lower_word": lower_word,
                        "upper_word": upper_word,
                    }
                )
                counts = Counter()
                arities = Counter()
                interval_words, upward_words = [], []
                endpoint_seen = set()
                minimum, witness = None, None
                for cursor, value in enumerate(lifts, 1):
                    decoded = decode_lift(value, length, weight)
                    upward, arity, in_interval = False, None, False
                    if decoded.retained:
                        counts["fiber"] += 1
                        check_equal(decoded.numerator % modulus, residue, "retained ternary residue")
                        upward = incoming_less(lower_word, decoded.word)
                        arity = excursions(lower_word, decoded.word)
                        in_interval = order_interval(decoded.word, lower_word, upper_word)
                        if decoded.word in (lower_word, upper_word):
                            endpoint_seen.add(decoded.word)
                        if in_interval:
                            interval_words.append(decoded.word)
                        if upward:
                            upward_words.append(decoded.word)
                            arities[arity] += 1
                            if minimum is None or (arity, decoded.word) < (minimum, witness):
                                minimum, witness = arity, decoded.word
                                run.emit(
                                    {
                                        "kind": "minimum_escape",
                                        "r": rank,
                                        "surplus": surplus,
                                        "arity": minimum,
                                        "witness": witness,
                                        "lift": value,
                                    }
                                )
                        fiber_out.write(
                            json.dumps(
                                {
                                    "r": rank,
                                    "surplus": surplus,
                                    "N": length,
                                    "U": weight,
                                    "sigma": residue,
                                    "modulus": modulus,
                                    **asdict(decoded),
                                    "upward": upward,
                                    "excursions": arity,
                                    "in_interval": in_interval,
                                },
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                    counts["candidates"] += 1
                    counts["weight_reject"] += decoded.weight != weight
                    counts["integer_lift_reject"] += decoded.weight == weight and decoded.numerator != value
                    lifts_out.writerow(
                        [
                            rank,
                            surplus,
                            length,
                            weight,
                            residue,
                            modulus,
                            value,
                            decoded.dyadic_residue,
                            decoded.word,
                            decoded.weight,
                            decoded.numerator,
                            int(decoded.retained),
                            int(upward),
                            arity if arity is not None else "",
                            int(in_interval),
                        ]
                    )
                    run.state.update(
                        phase="numerator_lifts",
                        r=rank,
                        surplus=surplus,
                        lift_cursor=cursor,
                        last_lift=value,
                        next_lift=value + modulus,
                        current_counts=dict(counts),
                        current_upward=len(upward_words),
                        minimum_arity=minimum,
                        minimum_witness=witness,
                        queries=run.state["queries"] + 1,
                    )
                    run.tick()
                check_equal(counts["candidates"], len(lifts), "complete numerator-lift interval")
                check_equal(endpoint_seen, {lower_word, upper_word}, "both endpoints realized")
                check_equal(set(interval_words), {lower_word, upper_word}, "complete thin interval endpoints")
                check_equal(len(interval_words), 2, "no duplicate interval word")
                baseline_maximal = not upward_words
                branch = "maximal" if baseline_maximal else "escape_le2" if minimum <= 2 else "blocked_le2"
                result = {
                    "r": rank,
                    "surplus": surplus,
                    "N": length,
                    "U": weight,
                    "sigma": residue,
                    "modulus": modulus,
                    "candidates": len(lifts),
                    "candidate_budget": budget,
                    "fiber": counts["fiber"],
                    "upward": len(upward_words),
                    "interval": len(interval_words),
                    "cover_arity": rank + 2,
                    "min_arity": minimum,
                    "witness": witness,
                    "baseline_maximal": int(baseline_maximal),
                    "branch": branch,
                }
                cases_out.writerow([result[name] for name in case_fields])
                run.emit(
                    {
                        "kind": "case_complete",
                        **result,
                        "arity_histogram": dict(arities),
                        "upper_cone": upward_words,
                        "rejections": dict(counts),
                    }
                )
                total.update(
                    {
                        "cases": 1,
                        "candidates": len(lifts),
                        "fiber": counts["fiber"],
                        "upward": len(upward_words),
                        branch: 1,
                    }
                )
                run.state.update(phase="case_complete", totals=dict(total))
                run.tick(True)
        check_equal(total["cases"], 26, "complete rank/surplus panel")
        run.emit(
            {
                "kind": "complete_summary",
                **dict(total),
                "scope": "unpad arithmetic fibers only; complete upper cones of the designated lower endpoints",
            }
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
