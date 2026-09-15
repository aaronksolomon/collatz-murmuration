"""Stream complete canonical-budget head classes on a bounded rank panel."""

from __future__ import annotations

import csv
import hashlib
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c55_ceil import direct_need, pair
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_head import head_code, positions
from tools.probe_tra_head_full import Head, admitted_head, cost_data, decode_head, head_target
from tools.probe_tra_sync import numerator

PREFIX = "TRA-head-cap-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-head-cap-01.md"
)
RANKS = tuple(range(2, 65)) + tuple(range(72, 129, 8))
SLOPES = (Fraction(65, 41), Fraction(485, 306))
CONNECTOR = "1001101111"


def extend_head(word: str, steps: int) -> str:
    if steps < 0 or not word.endswith(CONNECTOR):
        raise ValueError("fixed connector and nonnegative insertion count required")
    return word[: -len(CONNECTOR)] + "101" * steps + CONNECTOR


def canonical_position_maxima(k: int, x: Fraction, budget: Fraction) -> tuple[int, ...] | None:
    if k < 2 or x <= 1 or budget < 0:
        raise ValueError("rank >= 2, slope > 1 and nonnegative budget required")
    lower = positions("101" * k + "1001100")
    maximum = tuple(min(k + 7 + i, (budget + x * i).__floor__()) for i in range(2 * k + 3))
    return maximum if all(b >= a for a, b in zip(lower, maximum)) else None


def affordable_lifts(k: int, x: Fraction, budget: Fraction) -> range:
    maximum = canonical_position_maxima(k, x, budget)
    if maximum is None:
        return range(0)
    lower = numerator("101" * k + "1001100")
    upper = head_code(maximum)
    modulus = 3 ** (2 * k + 3)
    first = lower + (head_target(k) - lower) % modulus
    return range(first, upper + 1, modulus)


def floor_budget(k: int, x: Fraction, extra: int = 6) -> tuple[int, Fraction]:
    _, old, _ = pair(k, 5)
    floor = int(cost_data(k, 5, x, old[: 3 * k + 10])["floor"])
    return floor, Fraction(3 * k + 12 + floor + extra) - x * (2 * k + 8)


def load_controls() -> dict[int, list[Head]]:
    controls: dict[int, list[Head]] = {}
    with (BASE / "TRA-head-full-01-heads.csv").open() as handle:
        for row in csv.DictReader(handle):
            controls.setdefault(int(row["k"]), []).append(
                Head(row["head"], int(row["gap"]), int(row["precision"]), int(row["arity"]))
            )
    return controls


def scan_case(
    run: Run, k: int, x: Fraction, controls: dict[int, list[Head]], out: csv.DictWriter
) -> tuple[list[tuple[Head, int, bool]], int, int]:
    floor, budget = floor_budget(k, x)
    candidates = affordable_lifts(k, x, budget)
    templates = {extend_head(h.word, k - 9): h for h in controls[9]} if k >= 9 else {}
    accepted: list[tuple[Head, int, bool]] = []
    counts: Counter[str] = Counter()
    run.state.update(
        phase="affordable_heads",
        k=k,
        slope=str(x),
        floor=floor,
        budget=str(budget),
        candidates=len(candidates),
        next_numerator=candidates.start,
        counts={},
        rank_attempts=0,
    )
    run.tick(True)
    for index, value in enumerate(candidates, 1):
        word = decode_head(value, k)
        head = admitted_head(k, value, word) if word is not None else None
        need = direct_need(word, x) if head is not None else None
        kind = (
            "decoder_reject"
            if word is None
            else "order_reject"
            if head is None
            else "budget_reject"
            if need > budget
            else "accepted"
        )
        counts[kind] += 1
        if kind == "accepted":
            cost = cost_data(k, 5, x, head.word)
            excess = int(cost["excess"])
            if excess > 6:
                raise ArithmeticError("accepted head exceeds canonical budget")
            known = head.word in templates
            if known:
                check_equal(
                    (head.gap, head.arity),
                    (templates[head.word].gap, templates[head.word].arity),
                    "rank extension invariants",
                )
            accepted.append((head, excess, known))
            out.writerow(
                {
                    "k": k,
                    "slope": str(x),
                    "numerator": value,
                    "head": head.word,
                    "gap": head.gap,
                    "precision": head.precision,
                    "arity": head.arity,
                    "head_need": str(need),
                    "floor": floor,
                    "excess": excess,
                    "template": known if k >= 9 else "not_applicable",
                }
            )
        elif counts[kind] == 1:
            run.emit({"k": k, "slope": str(x), "kind": kind, "numerator": value, "word": word, "need": str(need)})
        run.state["queries"] += 1
        run.state.update(rank_attempts=index, next_numerator=value + candidates.step)
        if index % 128 == 0:
            run.state["counts"] = dict(counts)
            run.tick()
            if run.state["queries"] > 1_100_000:
                raise TimeoutError("preregistered numerator ceiling")
    if k in controls:
        expected = {h.word for h in controls[k] if direct_need(h.word, x) <= budget}
        check_equal({h.word for h, _, _ in accepted}, expected, "complete full-head control intersection")
    run.state.update(counts=dict(counts), accepted=len(accepted), completed_scan=[k, str(x)])
    run.tick(True)
    return accepted, floor, len(candidates)


def record_cases(
    run: Run,
    k: int,
    x: Fraction,
    accepted: list[tuple[Head, int, bool]],
    floor: int,
    candidates: int,
    out: csv.DictWriter,
) -> None:
    for s in range(5):
        eligible = [entry for entry in accepted if entry[0].precision >= s]
        best = min(eligible, key=lambda entry: (entry[1], entry[0].arity, entry[0].word), default=None)
        row = {
            "k": k,
            "s": s,
            "slope": str(x),
            "floor": floor,
            "candidate_lifts": candidates,
            "accepted": len(eligible),
            "outsiders": sum(not known for _, _, known in eligible) if k >= 9 else "not_applicable",
        }
        row.update({f"within_{j}": sum(excess <= j for _, excess, _ in eligible) for j in (0, 1, 2, 6)})
        if best is None:
            row["status"] = "cost_gt_6_or_empty"
        else:
            head, excess, known = best
            row.update(
                status="exact_minimum",
                minimum_excess=excess,
                best_arity=head.arity,
                best_gap=head.gap,
                best_head=head.word,
                best_template=known if k >= 9 else "not_applicable",
            )
        out.writerow(row)
        run.state["case_rows"] += 1
    run.state["completed_case"] = [k, str(x)]
    run.tick(True)


def main() -> int:
    run = Run(PREFIX, 240, 128 * 1024**2)
    heads = csv.DictWriter(
        run.open("heads.csv"), "k slope numerator head gap precision arity head_need floor excess template".split()
    )
    heads.writeheader()
    fields = (
        "k s slope floor candidate_lifts accepted outsiders within_0 within_1 within_2 within_6 "
        "status minimum_excess best_arity best_gap best_head best_template"
    ).split()
    cases = csv.DictWriter(run.open("cases.csv"), fields)
    cases.writeheader()
    run.state.update(case_rows=0)
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_head_cap.zsh"),
            *(
                Path("tools") / f"probe_tra_{name}.py"
                for name in ("head_full", "c55", "c55_ceil", "dense", "head", "cover", "order", "sync")
            ),
            BASE / "TRA-head-full-01-heads.csv",
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "ranks": RANKS,
                "slopes": list(map(str, SLOPES)),
                "surplus": [0, 4],
                "slack_excess_budget": [0, 1, 2, 6],
                "m": 5,
                "physical_population": "not supplied",
            }
        )
        controls = load_controls()
        check_equal(len(controls[9]), 21, "complete seed count")
        for k in RANKS:
            for x in SLOPES:
                accepted, floor, candidates = scan_case(run, k, x, controls, heads)
                record_cases(run, k, x, accepted, floor, candidates, cases)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
