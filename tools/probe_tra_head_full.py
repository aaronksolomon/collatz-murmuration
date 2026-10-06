"""Complete carry-55 head lifts and exact tail-normalized canonical costs."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Protocol

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c55 import strip_decode
from tools.probe_tra_c55_ceil import TAILS, direct_need, pair
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_dense import decode_lift, numerator_bounds
from tools.probe_tra_head import positions
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import numerator

PREFIX = "TRA-head-full-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-head-full-01.md"
)
SLOPES = tuple(map(Fraction, ("65/41", "485/306", "8/5", "13/8", "5/3", "7/4", "19/10")))


class RowWriter(Protocol):
    def writerow(self, row: list[object]) -> object: ...


@dataclass(frozen=True)
class Head:
    word: str
    gap: int
    precision: int
    arity: int


def head_target(k: int) -> int:
    if k < 2:
        raise ValueError("rank at least two required")
    return 189 * 9**k - 7180 * 8**k


def head_lifts(k: int, surplus: int = 0) -> range:
    target = head_target(k)
    if surplus < 0:
        raise ValueError("nonnegative surplus required")
    lower = numerator("101" * k + "1001100")
    upper = numerator_bounds(3 * k + 10, 2 * k + 3)[1]
    modulus = 3 ** (2 * k + 3 + surplus)
    first = lower + (target - lower) % modulus
    return range(first, upper + 1, modulus)


def decode_head(value: int, k: int) -> str | None:
    length, weight = 3 * k + 10, 2 * k + 3
    minimal, _ = strip_decode(value, weight)
    word = minimal.ljust(length, "0") if minimal is not None and len(minimal) <= length else None
    independent = decode_lift(value, length, weight)
    check_equal(word, independent.word if independent.retained else None, "independent head decoders")
    return word


def ternary_precision(value: int) -> int:
    if value < 1:
        raise ValueError("positive gap required")
    depth = 0
    while value % 3 == 0:
        value //= 3
        depth += 1
    return depth


def admitted_head(k: int, value: int, word: str) -> Head | None:
    lower, _, _ = pair(k, 5)
    count = 2 * k + 3
    if any(p < a for p, a in zip(positions(word), positions(lower)[:count])):
        return None
    gap, remainder = divmod(value - head_target(k), 3**count)
    check_equal(remainder, 0, "integral head gap")
    full = word + TAILS[5]
    check_equal(incoming_less(lower, full), True, "full-word incoming order")
    check_equal(numerator(full) - numerator(lower), gap * 3 ** (count + 5), "tail-independent gap")
    return Head(word, gap, ternary_precision(gap), excursions(lower, full))


def enumerate_heads(run: Run, k: int, out: RowWriter) -> list[Head]:
    candidates = head_lifts(k)
    if len(candidates) > 2 ** (k + 7):
        raise ArithmeticError("proved head candidate bound exceeded")
    counts: Counter[str] = Counter()
    heads = []
    run.state.update(phase="heads", k=k, next_numerator=candidates.start, candidates=len(candidates), counts={})
    run.tick(True)
    for index, value in enumerate(candidates, 1):
        word = decode_head(value, k)
        head = admitted_head(k, value, word) if word is not None else None
        kind = "decoder_reject" if word is None else "order_reject" if head is None else "accepted"
        counts[kind] += 1
        if head is not None:
            heads.append(head)
            out.writerow([k, value, head.gap, head.precision, head.arity, head.word, json.dumps(positions(head.word))])
        elif counts[kind] == 1:
            run.emit({"k": k, "kind": kind, "numerator": value, "word": word})
        run.state.update(next_numerator=value + candidates.step, rank_attempts=index)
        run.state["queries"] += 1
        if index % 128 == 0:
            run.state["counts"] = dict(counts)
            run.tick()
            if run.state["queries"] > 1_100_000:
                raise TimeoutError("preregistered numerator ceiling")
    run.state.update(counts=dict(counts), rank_attempts=len(candidates), head_count=len(heads))
    run.tick(True)
    return heads


def replay_controls(k: int, heads: list[Head]) -> None:
    lower, old, _ = pair(k, 5)
    expected = {old[: 3 * k + 10]: 441}
    if k >= 3:
        suffix = "101" * (k - 3) + "1001101111"
        expected.update({"101000000" + suffix: 392, "010000100" + suffix: 399})
    if k >= 4:
        expected["000101001100" + "101" * (k - 4) + "1001101111"] = 369
    actual = {head.word: head.gap for head in heads}
    check_equal({word: actual.get(word) for word in expected}, expected, "uniform supplied heads")
    if k != 8:
        return
    old_positions = positions(old)[: 2 * k + 3]
    with (BASE / "TRA-head-01-cases.csv").open() as handle:
        controls = {(int(row["r"]), int(row["s"])): int(row["hits"]) for row in csv.DictReader(handle)}
    for (r, s), count in controls.items():
        restricted = [h for h in heads if h.precision >= s and positions(h.word)[r:] == old_positions[r:]]
        check_equal(len(restricted), count, "old restricted-domain count")
    check_equal(lower.count("1"), 24, "control composition")


def cost_data(k: int, m: int, x: Fraction, head: str) -> dict[str, object]:
    lower, _, minimum = pair(k, m)
    n0, u0 = 3 * k + 7, 2 * k + 3
    tail = TAILS[m]
    head_need, tail_need = direct_need(head, x), direct_need(tail, x)
    tail_slack = math.ceil((x - 1) * m + 3 + tail_need)
    head_slack = math.ceil(x * (u0 + m) - n0 - m + head_need)
    base_slack = max(minimum, math.ceil(x * (u0 + m) - n0 - m + direct_need(lower, x)))
    best_slack, floor = max(tail_slack, head_slack), max(tail_slack, base_slack)
    full = head + tail
    direct = max(minimum, math.ceil(x * (u0 + m) - n0 - m + direct_need(full, x)))
    check_equal(best_slack, direct, "direct full-word threshold")
    check_equal(tail_slack >= minimum + 1 and best_slack >= floor, True, "known cost floors")
    for slack in (best_slack - 1, best_slack):
        word = full + "0" * (slack - minimum)
        height = x.denominator * len(word) - x.numerator * word.count("1")
        least = height
        for bit in word:
            height += x.numerator * int(bit) - x.denominator
            least = min(least, height)
        check_equal(least >= 0, slack == best_slack, "independent canonical prefix walk")
    return {
        "head_need": str(head_need),
        "tail_need": str(tail_need),
        "min_padding": minimum,
        "base_slack": base_slack,
        "tail_slack": tail_slack,
        "head_slack": head_slack,
        "floor": floor,
        "best_slack": best_slack,
        "baseline_gap": best_slack - base_slack,
        "excess": best_slack - floor,
        "binding": "head" if head_slack > tail_slack else "tail" if tail_slack > head_slack else "tie",
    }


def audit_costs(run: Run, k: int, heads: list[Head], out: csv.DictWriter) -> None:
    run.state.update(phase="costs", k=k)
    for surplus in range(7):
        eligible = [h for h in heads if h.precision >= surplus]
        for x in SLOPES:
            best = min(eligible, key=lambda h: (direct_need(h.word, x), h.word), default=None)
            for m in TAILS:
                row = {"k": k, "s": surplus, "m": m, "slope": str(x), "heads": len(eligible)}
                if best is None:
                    row["status"] = "empty_head_class"
                else:
                    row.update(
                        cost_data(k, m, x, best.word),
                        status="complete",
                        head=best.word,
                        gap=best.gap,
                        precision=best.precision,
                    )
                out.writerow(row)
                run.state.update(s=surplus, m=m, slope=str(x), cost_rows=run.state["cost_rows"] + 1)
                run.tick()
    run.state["completed_cost_rank"] = k
    run.tick(True)


def main() -> int:
    run = Run(PREFIX, 240, 128 * 1024**2)
    heads_out = csv.writer(run.open("heads.csv"))
    heads_out.writerow("k numerator gap precision arity head positions".split())
    classes = csv.writer(run.open("classes.csv"))
    classes.writerow("k s candidate_lifts accepted max_precision min_gap max_gap min_arity max_arity".split())
    fields = (
        "k s m slope heads status head gap precision head_need tail_need min_padding "
        "base_slack tail_slack head_slack floor best_slack baseline_gap excess binding"
    ).split()
    costs = csv.DictWriter(run.open("costs.csv"), fields)
    costs.writeheader()
    run.state.update(cost_rows=0, completed_head_rank=None, completed_cost_rank=None, total_heads=0)
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_head_full.zsh"),
            *(
                Path("tools") / f"probe_tra_{name}.py"
                for name in ("c55", "c55_ceil", "cover", "dense", "head", "order", "sync")
            ),
            BASE / "TRA-head-01-cases.csv",
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "ranks": [2, 12],
                "surplus": [0, 6],
                "tails": list(TAILS),
                "slopes": list(map(str, SLOPES)),
                "physical_population": "not supplied",
            }
        )
        for x in SLOPES:
            check_equal(2**x.numerator > 3**x.denominator and x < 2, True, "positive-D slope")
        for k in range(2, 13):
            heads = enumerate_heads(run, k, heads_out)
            replay_controls(k, heads)
            for s in range(7):
                eligible = [h for h in heads if h.precision >= s]
                classes.writerow(
                    [
                        k,
                        s,
                        len(head_lifts(k, s)),
                        len(eligible),
                        max((h.precision for h in eligible), default=""),
                        min((h.gap for h in eligible), default=""),
                        max((h.gap for h in eligible), default=""),
                        min((h.arity for h in eligible), default=""),
                        max((h.arity for h in eligible), default=""),
                    ]
                )
            run.state.update(completed_head_rank=k, total_heads=run.state["total_heads"] + len(heads))
            run.tick(True)
            audit_costs(run, k, heads, costs)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
