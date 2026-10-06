"""Exact negative-prefix, deletion and shrinking-slope head audits."""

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

from tools.probe_tra_c55_ceil import direct_need
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_head import positions
from tools.probe_tra_head_cap import affordable_lifts, floor_budget, load_controls
from tools.probe_tra_head_full import decode_head, head_target, ternary_precision
from tools.probe_tra_sync import numerator

PREFIX = "TRA-negative-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-negative-01.md"
)
RANKS = tuple(range(2, 33)) + (40, 48, 64, 96, 102, 128, 192, 256, 384, 512)
BUDGETS = (6, 8, 10)
CYCLE = {-5, -7, -10}


def step(value: int) -> int:
    return (3 * value + 1) // 2 if value % 2 else value // 2


def terminal_catalogue() -> dict[int, str]:
    result = {}
    for code in range(256):
        word = f"{code:08b}"
        chosen = positions(word)
        if len(chosen) < 2 or chosen[-2] < 1 or chosen[-1] < 2:
            continue
        magnitude, remainder = divmod(1795 + numerator(word), 3 ** len(chosen))
        if remainder == 0:
            if magnitude in result:
                raise ArithmeticError("nonunique terminal magnitude")
            result[magnitude] = word
    return result


def slope(k: int) -> Fraction:
    if k < 2:
        raise ValueError("rank at least two required")
    weight = 2 * k + 3
    denominator = 1 << (weight - 1).bit_length()
    return Fraction((3**denominator).bit_length(), denominator)


def magnitude_range(k: int, x: Fraction, budget: int) -> range:
    lifts = affordable_lifts(k, x, Fraction(budget))
    first = 7 + (lifts.start - head_target(k)) // 3 ** (2 * k + 3)
    return range(first, first + len(lifts))


def candidate(
    k: int, magnitude: int, x: Fraction, budget: int, catalogue: dict[int, str], lower: tuple[int, ...]
) -> tuple[str | None, str]:
    """Prune only necessary full-head position constraints; test the exact endpoint."""
    value, ones = -magnitude, 0
    bits = []
    for offset in range(3 * k + 2):
        if offset * x.denominator - x.numerator * ones > budget * x.denominator:
            return None, "prefix_budget"
        bit = value % 2
        if bit:
            if ones >= 2 * k + 1 or offset < lower[ones]:
                return None, "prefix_order_weight"
            ones += 1
        bits.append(str(bit))
        value = step(value)
    terminal = catalogue.get(-value)
    if terminal is None:
        return None, "terminal_miss"
    word = "".join(bits) + terminal
    if word.count("1") != 2 * k + 3:
        return None, "terminal_weight"
    if any(p < a for p, a in zip(positions(word), lower)):
        return None, "terminal_order"
    if direct_need(word, x) > budget:
        return None, "terminal_budget"
    return word, "accepted"


def audit_head(
    k: int,
    word: str,
    x: Fraction,
    budget: Fraction,
    previous_x: Fraction,
    previous_budget: Fraction,
    catalogue: dict[int, str],
) -> dict:
    rho = numerator(word)
    gap, remainder = divmod(rho - head_target(k), 3 ** (2 * k + 3))
    check_equal((len(word), word.count("1"), remainder), (3 * k + 10, 2 * k + 3, 0), "head composition")
    check_equal(decode_head(rho, k), word, "independent numerator decoders")
    lower = positions("101" * k + "1001100")
    check_equal(all(p >= a for p, a in zip(positions(word), lower)), True, "incoming head")
    value = -(gap + 7)
    states = [value]
    match = 3 * k + 2
    for bit in word[:match]:
        check_equal(int(bit), value % 2, "negative prefix parity")
        value = step(value)
        states.append(value)
    check_equal(catalogue[-value], word[match:], "terminal catalogue")
    check_equal(int(word[match]) != value % 2, True, "first mismatch")
    capture = next((i for i, state in enumerate(states) if state in CYCLE), None)
    check_equal(capture is not None, word[match:] == "01101111", "capture equivalence")
    loops = [i for i in range(match - 2) if states[i] in CYCLE and states[i] == states[i + 3]]
    deletions = {word[:i] + word[i + 3 :] for i in loops}
    if len(deletions) > 1:
        raise ArithmeticError("cycle-loop deletions gave different words")
    row = {
        "k": k,
        "slope": str(x),
        "budget": str(budget),
        "head": word,
        "gap": gap,
        "precision": ternary_precision(gap),
        "magnitude": gap + 7,
        "terminal": word[match:],
        "terminal_magnitude": -value,
        "need": str(direct_need(word, x)),
        "capture_time": capture if capture is not None else "",
        "loop_count": len(loops),
        "previous_slope": str(previous_x),
        "previous_budget": str(previous_budget),
        "deletion": "base_rank" if k == 2 else "avoids" if capture is None else "no_full_loop",
        "previous_head": "",
        "order_facet": "",
        "frozen_margin": "",
        "panel_margin": "",
        "frozen_valid": False,
        "panel_valid": False,
    }
    if deletions and k > 2:
        previous = next(iter(deletions))
        check_equal(numerator(previous) - head_target(k - 1), gap * 3 ** (2 * k + 1), "deletion gap")
        previous_lower = positions("101" * (k - 1) + "1001100")
        facet = next((i for i, (p, a) in enumerate(zip(positions(previous), previous_lower)) if p < a), None)
        frozen_margin = budget - direct_need(previous, x)
        panel_margin = previous_budget - direct_need(previous, previous_x)
        row.update(
            previous_head=previous,
            order_facet=facet if facet is not None else "",
            frozen_margin=str(frozen_margin),
            panel_margin=str(panel_margin),
            frozen_valid=facet is None and frozen_margin >= 0,
            panel_valid=facet is None and panel_margin >= 0,
            deletion="order_failure" if facet is not None else "panel_budget_failure" if panel_margin < 0 else "valid",
        )
    return row


def terminal_audit(run: Run, catalogue: dict[int, str]) -> None:
    out = csv.DictWriter(
        run.open("terminals.csv"), "magnitude terminal transient period cycle_ones states bits".split()
    )
    out.writeheader()
    for magnitude, terminal in sorted(catalogue.items()):
        seen, states, bits = {}, [], []
        value = -magnitude
        while value not in seen and len(states) < 4096:
            seen[value] = len(states)
            states.append(value)
            bits.append(str(value % 2))
            value = step(value)
        if value not in seen:
            raise TimeoutError("terminal orbit cap")
        start = seen[value]
        out.writerow(
            dict(
                magnitude=magnitude,
                terminal=terminal,
                transient=start,
                period=len(states) - start,
                cycle_ones=sum(map(int, bits[start:])),
                states=json.dumps(states),
                bits="".join(bits),
            )
        )
        run.state.update(phase="terminals", terminal=magnitude)
        run.tick(True)


FIELDS = (
    "source k slope budget head gap precision magnitude terminal terminal_magnitude need capture_time "
    "loop_count previous_slope previous_budget deletion previous_head order_facet frozen_margin panel_margin "
    "frozen_valid panel_valid"
).split()


def saved_audit(run: Run, catalogue: dict[int, str], out: csv.DictWriter) -> None:
    for name in ("full", "cap"):
        path = BASE / f"TRA-head-{name}-01-heads.csv"
        with path.open() as handle:
            for item in csv.DictReader(handle):
                k, word = int(item["k"]), item["head"]
                x = Fraction(item.get("slope", "65/41"))
                budget = floor_budget(k, x)[1] if name == "cap" else direct_need(word, x)
                previous_budget = floor_budget(k - 1, x)[1] if name == "cap" and k > 2 else budget
                row = audit_head(k, word, x, budget, x, previous_budget, catalogue)
                out.writerow(dict(source=f"saved_{name}", **row))
                run.state.update(phase="saved", source=name, k=k, saved=run.state.get("saved", 0) + 1)
                run.tick()
    run.tick(True)


def record_cases(cases: csv.DictWriter, k: int, x: Fraction, found: list[dict], candidates: int) -> None:
    for budget in BUDGETS:
        for surplus in range(5):
            eligible = [r for r in found if r["budget"] == str(budget) and r["precision"] >= surplus]
            kinds = Counter(r["deletion"] for r in eligible)
            capture = [int(r["capture_time"]) for r in eligible if r["capture_time"] != ""]
            cases.writerow(
                dict(
                    k=k,
                    slope=str(x),
                    budget=budget,
                    surplus=surplus,
                    candidates=candidates,
                    heads=len(eligible),
                    avoiding=sum(r["capture_time"] == "" for r in eligible),
                    captured=len(capture),
                    no_loop=kinds["no_full_loop"],
                    order_failure=kinds["order_failure"],
                    budget_failure=kinds["panel_budget_failure"],
                    valid=kinds["valid"],
                    frozen_valid=sum(r["frozen_valid"] for r in eligible),
                    max_capture=max(capture, default=""),
                )
            )


def audit_budgets(
    run: Run, k: int, word: str, x: Fraction, previous_x: Fraction, catalogue: dict[int, str], heads: csv.DictWriter
) -> list[dict]:
    rows = []
    for budget in BUDGETS:
        if direct_need(word, x) <= budget:
            row = audit_head(k, word, x, Fraction(budget), previous_x, Fraction(budget), catalogue)
            rows.append(row)
            heads.writerow(dict(source="shrinking", **row))
            if row["deletion"] not in ("valid", "base_rank"):
                run.emit(dict(kind="deletion_witness", **row))
    return rows


def scan(run: Run, catalogue: dict[int, str], heads: csv.DictWriter) -> None:
    controls = load_controls()
    cases = csv.DictWriter(
        run.open("cases.csv"),
        (
            "k slope budget surplus candidates heads avoiding captured no_loop order_failure "
            "budget_failure valid frozen_valid max_capture"
        ).split(),
    )
    cases.writeheader()
    for k in RANKS:
        x = slope(k)
        previous_x = slope(k - 1) if k > 2 else x
        domain = magnitude_range(k, x, max(BUDGETS))
        lower = positions("101" * k + "1001100")
        found, counts = [], Counter()
        run.state.update(
            phase="shrinking",
            k=k,
            slope=str(x),
            magnitude_start=domain.start,
            magnitude_stop=domain.stop,
            next_magnitude=domain.start,
            counts={},
        )
        run.tick(True)
        for magnitude in domain:
            word, kind = candidate(k, magnitude, x, max(BUDGETS), catalogue, lower)
            counts[kind] += 1
            if word is None and counts[kind] == 1:
                run.emit(dict(kind=kind, k=k, magnitude=magnitude, slope=str(x), budget=max(BUDGETS)))
            if word is not None:
                check_equal(numerator(word), magnitude * 3 ** (2 * k + 3) - 7180 * 8**k, "normal-form numerator")
                found.extend(audit_budgets(run, k, word, x, previous_x, catalogue, heads))
            run.state["queries"] += 1
            run.state.update(next_magnitude=magnitude + 1, counts=dict(counts))
            if run.state["queries"] % 128 == 0:
                run.tick()
            if run.state["queries"] > 4_000_000:
                raise TimeoutError("magnitude candidate cap")
        if k in controls:
            expected = {h.word for h in controls[k] if direct_need(h.word, x) <= max(BUDGETS)}
            check_equal({r["head"] for r in found}, expected, "complete small-rank inventory")
        record_cases(cases, k, x, found, len(domain))
        run.state.update(completed_rank=k, rank_heads=counts["accepted"], counts=dict(counts))
        run.tick(True)


def main() -> int:
    run = Run(PREFIX, 360, 128 * 1024**2)
    out = csv.DictWriter(run.open("heads.csv"), FIELDS)
    out.writeheader()
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_negative.zsh"),
            BASE / "TRA-head-full-01-heads.csv",
            BASE / "TRA-head-cap-01-heads.csv",
            *(
                Path("tools") / f"probe_tra_{name}.py"
                for name in ("head", "head_full", "head_cap", "cover", "sync", "c55_ceil", "c55", "dense", "order")
            ),
        ):
            run.emit(dict(source=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        run.emit(
            dict(
                ranks=RANKS,
                budgets=BUDGETS,
                surplus=[0, 4],
                slope="ceil(q log2(3))/q; q=next_power_two(2k+3)",
                physical_population=None,
            )
        )
        catalogue = terminal_catalogue()
        check_equal(len(catalogue), 17, "terminal count")
        terminal_audit(run, catalogue)
        saved_audit(run, catalogue, out)
        scan(run, catalogue, out)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
