"""Stream complete bounded head fibers and exact canonical demand minima."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c55_ceil import direct_need, pair
from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import numerator

PREFIX = "TRA-head-01"
PREREG = Path("docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-head-01.md")
SLOPES = tuple(map(Fraction, ("8/5", "13/8", "5/3", "7/4", "19/10")))


def positions(word: str) -> tuple[int, ...]:
    if set(word) - {"0", "1"}:
        raise ValueError("binary word required")
    return tuple(i for i, bit in enumerate(word) if bit == "1")


def head_code(head: tuple[int, ...]) -> int:
    if any(p < 0 for p in head) or any(a >= b for a, b in zip(head, head[1:])):
        raise ValueError("strictly ordered nonnegative positions required")
    value = 0
    for p in head:
        value = 3 * value + (1 << p)
    return value


def head_domain(lower: tuple[int, ...], stop: int) -> Iterator[tuple[int, tuple[int, ...]]]:
    """Yield legal tuples with cursors in the unfiltered lexicographic domain."""
    head_code(lower)
    if not lower or stop <= lower[-1]:
        raise ValueError("nonempty head and strictly later fixed position required")
    for cursor, head in enumerate(combinations(range(stop), len(lower)), 1):
        if all(a <= p for a, p in zip(lower, head)):
            yield cursor, head


def replace_head(word: str, head: tuple[int, ...]) -> str:
    old = positions(word)
    head_code(head)
    if not head or len(head) >= len(old) or head[-1] >= old[len(head)]:
        raise ValueError("replacement must precede the fixed next one")
    chosen = set(head + old[len(head) :])
    return "".join("1" if i in chosen else "0" for i in range(len(word)))


def target(old_head: tuple[int, ...], surplus: int) -> int:
    if surplus < 0:
        raise ValueError("nonnegative surplus required")
    r = len(old_head)
    return (head_code(old_head) - 441 * 3**r) % (3 ** (r + surplus))


def demand_numerator(head: tuple[int, ...], x: Fraction, offset: int = 0) -> int:
    return max((0, *(p * x.denominator - x.numerator * (offset + i) for i, p in enumerate(head))))


def controls() -> None:
    expected = (
        {(0, 2), (0, 8), (1, 6), (2, 8), (3, 6), (4, 8), (5, 6), (6, 8)},
        {(0, 8), (1, 6), (6, 8)},
        {(6, 8)},
    )
    for s, wanted in enumerate(expected):
        found = {p for _, p in head_domain((0, 2), 9) if p[0] <= 6 and head_code(p) % 3 ** (s + 2) == target((6, 8), s)}
        check_equal(found, wanted, "S69a rectangle")
    lower, old, _ = pair(8, 5)
    for head, gap, arity in (((0, 2), 392, 1), ((1, 6), 399, 2), ((6, 8), 441, 1)):
        changed = replace_head(old, head)
        check_equal(numerator(changed) - numerator(lower), gap * 3**24, "S68 exact gap")
        check_equal(excursions(lower, changed), arity, "S68 arity")
    check_equal(head_code((6, 8)) % 3**5 == target((6, 8), 3), False, "surplus-three old head failure")
    for x in SLOPES:
        check_equal(2**x.numerator > 3**x.denominator and x < 2, True, "positive-D slope")


def record_minima(
    run: Run,
    r: int,
    valid: list[int],
    head: tuple[int, ...],
    best: dict[tuple[int, Fraction], tuple[int, tuple[int, ...]]],
) -> None:
    for s in valid:
        for x in SLOPES:
            need = demand_numerator(head, x)
            candidate = (need, head)
            if (s, x) not in best or candidate < best[s, x]:
                best[s, x] = candidate
                run.emit(
                    {
                        "r": r,
                        "s": s,
                        "x": str(x),
                        "best_head_need": str(Fraction(need, x.denominator)),
                        "positions": head,
                    }
                )


def audit_head(run: Run, r: int, outputs: dict[str, object]) -> None:
    lower, old, minimum = pair(8, 5)
    a, b = positions(lower), positions(old)
    moduli = [3 ** (r + s) for s in range(4)]
    targets = [target(b[:r], s) for s in range(4)]
    images = [set() for _ in moduli]
    hits = [0] * 4
    best: dict[tuple[int, Fraction], tuple[int, tuple[int, ...]]] = {}
    fixed = {x: demand_numerator(b[r:], x, r) for x in SLOPES}
    legal = 0
    stop = b[r]
    run.state.update(r=r, cursor=0, legal=0, image_counts=[0] * 4, hits=[0] * 4, best={})
    run.tick(True)
    for cursor, head in head_domain(a[:r], stop):
        legal += 1
        value = head_code(head)
        residues = [value % modulus for modulus in moduli]
        for image, residue in zip(images, residues):
            image.add(residue)
        outputs["domain"].writerow([r, cursor, json.dumps(head), value])
        if residues[0] == targets[0]:
            word = replace_head(old, head)
            gap, remainder = divmod(value - head_code(b[:r]) + 441 * 3**r, 3**r)
            check_equal(remainder, 0, "normalized gap integral")
            check_equal(numerator(word) - numerator(lower), gap * 3**24, "independent full numerator")
            check_equal(incoming_less(lower, word) and gap > 0, True, "whole-word strict order")
            valid = [s for s in range(4) if residues[s] == targets[s]]
            arity = excursions(lower, word)
            outputs["hits"].writerow([r, cursor, json.dumps(head), gap, arity, json.dumps(valid), word])
            for s in valid:
                hits[s] += 1
            record_minima(run, r, valid, head, best)
        if legal % 512 == 0:
            run.state.update(
                cursor=cursor,
                legal=legal,
                queries=run.state["total_legal"] + legal,
                image_counts=[len(v) for v in images],
                hits=hits.copy(),
                best={f"{s}:{x}": [v, p] for (s, x), (v, p) in best.items()},
            )
            run.tick()
    for s in range(4):
        for x in SLOPES:
            selected = best.get((s, x))
            shared = Fraction(fixed[x], x.denominator)
            base_need, old_need = direct_need(lower, x), direct_need(old, x)
            base_slack = max(minimum, math.ceil(24 * x - 36 + base_need))
            old_slack = max(minimum, math.ceil(24 * x - 36 + old_need))
            row = [
                r,
                s,
                str(x),
                stop,
                math.comb(stop, r),
                legal,
                moduli[s],
                targets[s],
                len(images[s]),
                hits[s],
                str(shared),
                str(base_need),
                base_slack,
                old_slack,
            ]
            if selected is None:
                row += ["", "", "", "", "", "", "", "missing"]
            else:
                head_need, head = selected
                word = replace_head(old, head)
                head_need = Fraction(head_need, x.denominator)
                whole_need = max(head_need, shared)
                check_equal(whole_need, direct_need(word, x), "independent full envelope")
                slack = max(minimum, math.ceil(24 * x - 36 + whole_need))
                binding = "fixed" if shared > head_need else "head" if head_need > shared else "tie"
                row += [
                    str(head_need),
                    str(whole_need),
                    slack,
                    slack - base_slack,
                    json.dumps(head),
                    word,
                    binding,
                    "hit",
                ]
            outputs["cases"].writerow(row)
    run.state.update(
        completed_r=r,
        cursor=math.comb(stop, r),
        legal=legal,
        total_legal=run.state["total_legal"] + legal,
        image_counts=[len(v) for v in images],
        hits=hits.copy(),
        cases=run.state["cases"] + 20,
    )
    run.state["queries"] = run.state["total_legal"]
    run.tick(True)


def main() -> int:
    run = Run(PREFIX, 180, 256 * 1024**2)
    headers = {
        "domain": "r cursor positions head_code",
        "hits": "r cursor positions gap arity surpluses word",
        "cases": (
            "r s slope fixed_next combinations legal modulus target image_size hits "
            "fixed_need base_need base_slack old_slack head_need full_need slack extra_slack "
            "positions word binding status"
        ),
    }
    outputs = {}
    for name, header in headers.items():
        outputs[name] = csv.writer(run.open(name + ".csv"))
        outputs[name].writerow(header.split())
    run.state.update(total_legal=0, cases=0)
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_head.zsh"),
            Path("tools/probe_tra_c55_ceil.py"),
            Path("tools/probe_tra_cover.py"),
            Path("tools/probe_tra_order.py"),
            Path("tools/probe_tra_sync.py"),
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "k": 8,
                "m": 5,
                "r": [2, 10],
                "s": [0, 3],
                "slopes": list(map(str, SLOPES)),
                "physical_population": "not supplied",
            }
        )
        controls()
        run.emit({"controls": "passed", "m197": "excluded analytically by S59; not probed"})
        run.tick(True)
        for r in range(2, 11):
            audit_head(run, r, outputs)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
