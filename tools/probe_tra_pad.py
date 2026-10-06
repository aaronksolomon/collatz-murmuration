"""Stream complete arithmetic fibers of the canonically embedded padded pair.

The sieve has no canonical-prior or state-window filter. Only the designated
endpoints carry the imported physical canonical embedding theorem.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_dense import Lift, decode_lift, dense_pair, lift_candidates, order_interval
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import ceil_div, numerator

PREFIX = "TRA-pad-01"
RANKS = (3, 4, 5, 6)
SURPLUS = 1
PREREG = (
    Path(__file__).resolve().parents[1]
    / "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-pad-01.md"
)


def padded_pair(rank: int) -> tuple[str, str]:
    """The S39 endpoint family; this domain starts at rank three."""
    if rank < 3:
        raise ValueError("canonical padding family requires rank at least three")
    lower, upper = dense_pair(rank)
    padding = "0" * (2 * rank - 4)
    return lower + padding, upper + padding


@dataclass(frozen=True, slots=True)
class Escape:
    upward: bool
    arity: int | None
    in_interval: bool


def classify_lift(decoded: Lift, lower: str, upper: str) -> Escape:
    """Order is tested only after the complete arithmetic-fiber predicate."""
    if not decoded.retained:
        return Escape(False, None, False)
    return Escape(
        incoming_less(lower, decoded.word),
        excursions(lower, decoded.word),
        order_interval(decoded.word, lower, upper),
    )


def escape_branch(upward_count: int, minimum: int | None) -> str:
    if upward_count < 1 or minimum is None or minimum < 1:
        raise ArithmeticError("known upper endpoint missing from the complete cone")
    if minimum <= 2:
        return "escape_le2"
    return "unique_endpoint" if upward_count == 1 else "blocked_le2"


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 120, 128 * 1024**2)
    lift_fields = [
        "r",
        "padding",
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
    lifts_out = csv.writer(run.open("lifts.csv"))
    lifts_out.writerow(lift_fields)
    fiber_out = run.open("fiber.jsonl")
    cases_out = csv.writer(run.open("cases.csv"))
    case_fields = [
        "r",
        "padding",
        "surplus",
        "N",
        "U",
        "sigma",
        "modulus",
        "candidates",
        "candidate_budget",
        "fiber",
        "upward",
        "outside_interval_upward",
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
            *(
                Path(__file__).with_name(name)
                for name in (
                    "probe_tra_dense.py",
                    "probe_tra_coarse.py",
                    "probe_tra_cover.py",
                    "probe_tra_order.py",
                    "probe_tra_sync.py",
                )
            ),
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "scope": "complete padded arithmetic fibers before canonical priors; no surviving-state claim",
                "ranks": list(RANKS),
                "surplus": SURPLUS,
                "seed": None,
                "candidate_budget": sum(ceil_div(2 ** (3 * rank), 3) for rank in RANKS),
                "enumeration": "all bounded numerator lifts; exact dyadic, weight and numerator replay",
                "early_stop_on_escape": False,
            }
        )
        run.tick(True)
        total = Counter()
        for rank in RANKS:
            lower, upper = padded_pair(rank)
            padding, length, weight = 2 * rank - 4, 5 * rank + 3, 2 * rank + 3
            lower_rho, upper_rho = numerator(lower), numerator(upper)
            check_equal(
                (len(lower), len(upper), lower.count("1"), upper.count("1")),
                (length, length, weight, weight),
                "padded endpoint composition",
            )
            check_equal(lower_rho, 189 * 9**rank - 140 * 8**rank, "unchanged lower numerator")
            check_equal(upper_rho, 270 * 9**rank - 140 * 8**rank, "unchanged upper numerator")
            modulus = 3 ** (weight + SURPLUS)
            check_equal(upper_rho - lower_rho, modulus, "endpoint numerator difference")
            check_equal(incoming_less(lower, upper), True, "ordered padded endpoints")
            check_equal(excursions(lower, upper), rank + 2, "unchanged endpoint cover arity")
            residue = lower_rho % modulus
            lifts = lift_candidates(length, weight, SURPLUS, residue)
            budget = ceil_div(2 ** (3 * rank), 3)
            if len(lifts) > budget:
                raise ArithmeticError("proved padded numerator-lift budget exceeded")
            context = {
                "r": rank,
                "padding": padding,
                "surplus": SURPLUS,
                "N": length,
                "U": weight,
                "sigma": residue,
                "modulus": modulus,
            }
            run.emit(
                {
                    "kind": "case_start",
                    **context,
                    "lower_word": lower,
                    "upper_word": upper,
                    "first_lift": lifts.start,
                    "stop_lift": lifts.stop,
                    "lift_step": lifts.step,
                    "candidates": len(lifts),
                    "candidate_budget": budget,
                }
            )
            counts, arities = Counter(), Counter()
            interval_words: list[str] = []
            upward_words: list[str] = []
            endpoint_seen: set[str] = set()
            minimum: int | None = None
            witness: str | None = None
            for cursor, value in enumerate(lifts, 1):
                decoded = decode_lift(value, length, weight)
                order = classify_lift(decoded, lower, upper)
                if decoded.retained:
                    counts["fiber"] += 1
                    check_equal(decoded.numerator % modulus, residue, "retained ternary residue")
                    if decoded.word in (lower, upper):
                        endpoint_seen.add(decoded.word)
                    if order.in_interval:
                        interval_words.append(decoded.word)
                    if order.upward:
                        upward_words.append(decoded.word)
                        counts["outside_interval_upward"] += not order.in_interval
                        arities[order.arity] += 1
                        if minimum is None or (order.arity, decoded.word) < (minimum, witness):
                            minimum, witness = order.arity, decoded.word
                            run.emit(
                                {
                                    "kind": "minimum_escape",
                                    **context,
                                    "arity": minimum,
                                    "witness": witness,
                                    "lift": value,
                                    "in_interval": order.in_interval,
                                }
                            )
                    fiber_out.write(
                        json.dumps(
                            {
                                **context,
                                **asdict(decoded),
                                "upward": order.upward,
                                "excursions": order.arity,
                                "in_interval": order.in_interval,
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                counts["candidates"] += 1
                counts["weight_reject"] += decoded.weight != weight
                counts["integer_lift_reject"] += decoded.weight == weight and decoded.numerator != value
                lift_row = {
                    **context,
                    "lift": value,
                    "dyadic_residue": decoded.dyadic_residue,
                    "word": decoded.word,
                    "weight": decoded.weight,
                    "word_numerator": decoded.numerator,
                    "retained": int(decoded.retained),
                    "upward": int(order.upward),
                    "excursions": order.arity,
                    "in_interval": int(order.in_interval),
                }
                lifts_out.writerow([lift_row[name] for name in lift_fields])
                run.state.update(
                    phase="numerator_lifts",
                    **context,
                    lift_cursor=cursor,
                    last_lift=value,
                    next_lift=value + modulus,
                    current_counts=dict(counts),
                    current_upward=len(upward_words),
                    minimum_arity=minimum,
                    minimum_witness=witness,
                    minimum_status="upper_bound_until_case_complete",
                    queries=run.state["queries"] + 1,
                )
                run.tick()
            check_equal(counts["candidates"], len(lifts), "complete padded lift interval")
            check_equal(endpoint_seen, {lower, upper}, "both padded endpoints realized")
            check_equal(set(interval_words), {lower, upper}, "complete thin interval endpoints")
            check_equal(len(interval_words), 2, "no duplicate interval word")
            branch = escape_branch(len(upward_words), minimum)
            result = {
                **context,
                "candidates": len(lifts),
                "candidate_budget": budget,
                "fiber": counts["fiber"],
                "upward": len(upward_words),
                "outside_interval_upward": counts["outside_interval_upward"],
                "interval": len(interval_words),
                "cover_arity": rank + 2,
                "min_arity": minimum,
                "witness": witness,
                "baseline_maximal": 0,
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
                    "outside_interval_upward": counts["outside_interval_upward"],
                    branch: 1,
                }
            )
            run.state.update(phase="case_complete", totals=dict(total), minimum_status="exact")
            run.tick(True)
        check_equal(total["cases"], len(RANKS), "complete padded rank panel")
        run.emit(
            {
                "kind": "complete_summary",
                **dict(total),
                "scope": "padded arithmetic fibers only; no canonical-prior or state-window filtering",
            }
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
