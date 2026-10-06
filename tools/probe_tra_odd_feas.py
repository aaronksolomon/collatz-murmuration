"""Bounded, streaming exact feasibility pilot for dense odd-suffix histories."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_hidden import trajectory
from tools.probe_tra_sync import first_critical
from tools.probe_tra_window import actual_path, canonical_failure

PREFIX = "TRA-odd-feas-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-odd-feas-01.md"
)


def parameters(rank: int, odd: int, slack: int, upper: int) -> range:
    """All b giving integral terminals and both exact hidden peaks <= upper."""
    if rank < 1 or odd < 2 or slack < 1 or upper < 1:
        raise ValueError("invalid parameter domain")
    ternary, dyadic = 3 ** (2 * rank + 2), 1 << slack
    first3 = -pow(1 << (odd + 5), -1, ternary) % ternary
    first2 = pow(3 ** (odd + 1), -1, dyadic)
    first = first3 + ternary * ((first2 - first3) * pow(ternary, -1, dyadic) % dyadic)
    step = ternary * dyadic
    first = first or step
    max_j = (upper + 10) // (6 * 9**rank)
    last = min((upper + 1) // 3 ** (odd + 1), (ternary * max_j - 1) // (1 << (odd + 5)))
    return range(first, max(first, last + 1), step)


def replay(n: int, u: int, rank: int, odd: int, slack: int, surplus: int, b: int, upper: int) -> dict:
    hidden = "101" * rank + "1001100" + "1" * odd + "0" * slack
    j, rem = divmod((1 << (odd + 5)) * b + 1, 3 ** (2 * rank + 2))
    check_equal(rem, 0, "core parameter")
    terminal, rem = divmod(3 ** (odd + 1) * b - 1, 1 << slack)
    check_equal(rem, 0, "terminal parameter")
    entrance = (1 << (3 * rank + 2)) * j - 7
    states = trajectory(entrance, hidden)
    check_equal(states[-1], terminal, "terminal replay")
    check_equal(max(states), max(6 * 9**rank * j - 10, 3 ** (odd + 1) * b - 1), "two peaks")
    if min(states) < 1 or max(states) > upper:
        raise ArithmeticError("hidden-window parameter mismatch")
    q = n - len(hidden)
    word, component = actual_path(terminal, q)
    target_weight = u - hidden.count("1")
    required_a = target_weight - surplus
    charge = n + u - ((2**n - 3**u).bit_length() - 1)
    # The complete row word makes a critical prefix available even if Q is too short.
    length, weight = first_critical(word + hidden, charge) if n + (word + hidden).count("1") >= charge else (n + 1, -1)
    disposition = (
        "weight"
        if word.count("1") != target_weight
        else "critical_type"
        if length > q or weight != required_a
        else "component_window"
        if max(component) > upper
        else "surplus"
        if (component[-1] - entrance) % 3**surplus
        else "component_survivor"
    )
    return dict(
        n=n,
        u=u,
        k=rank,
        m=odd,
        ell=slack,
        surplus=surplus,
        b=b,
        j=j,
        V=upper,
        hidden=hidden,
        hidden_states=states,
        Q=word,
        component_states=component,
        critical=[length, weight],
        required_A=required_a,
        disposition=disposition,
        canonical_failure=canonical_failure(word + hidden),
        closing=component[-1] == entrance,
    )


def main() -> int:  # noqa: C901 -- bounded nested domain, one streaming owner
    run = Run(PREFIX, seconds=45, data_cap=128 * 1024**2)
    rows = csv.writer(run.open("rows.csv"))
    rows.writerow(["n", "coprime_rows", "typed_contexts", "nonempty_progressions", "histories"])
    contexts = csv.writer(run.open("contexts.csv"))
    contexts.writerow(["n", "u", "k", "m", "ell", "surplus", "first_b", "step", "count"])
    tests = run.open("tests.jsonl")
    totals, failures = Counter(), Counter()
    try:
        for path in [
            Path(__file__),
            PREREG,
            *[
                Path("tools") / name
                for name in ("probe_tra_cover.py", "probe_tra_hidden.py", "probe_tra_sync.py", "probe_tra_window.py")
            ],
        ]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "global_sufficient_n_exclusive": 262144,
                "pilot_n_max": 512,
                "scope": "all typed odd-suffix histories at slacks 1..5, surplus 0,1; bounded pilot",
            }
        )
        powers = [3**i for i in range(1025)]
        for n in range(5, 513):
            counts = Counter()
            for u in range(n // 2 + 1, n):
                denominator = (1 << n) - powers[u]
                if denominator <= 1:
                    break
                if math.gcd(n, u) != 1:
                    continue
                counts["coprime_rows"] += 1
                upper = ((1 << (n - u)) * (powers[u] - (1 << u))) // denominator
                charge = n + u - (denominator.bit_length() - 1)
                for rank in range(1, (n - 10) // 3 + 1):
                    if 6 * 9**rank - 10 > upper:
                        break
                    for odd in range(2, n - 3 * rank - 7):
                        if powers[odd + 1] - 1 > upper:
                            break
                        weight = 2 * rank + odd + 3
                        for surplus in (0, 1):
                            a = u - weight - surplus
                            if a < 1:
                                continue
                            lengths = [v for v in (charge - a, charge + 1 - a) if v >= a]
                            if not lengths:
                                continue
                            for slack in range(1, 6):
                                q = n - (3 * rank + 7 + odd + slack)
                                if q < min(lengths) + surplus:
                                    continue
                                counts["typed_contexts"] += 1
                                values = parameters(rank, odd, slack, upper)
                                run.state.update(
                                    n=n,
                                    u=u,
                                    k=rank,
                                    m=odd,
                                    ell=slack,
                                    surplus=surplus,
                                    next_b=values.start,
                                    b_step=values.step,
                                    b_stop=values.stop,
                                    totals=dict(totals),
                                    current_counts=dict(counts),
                                    failures=dict(failures),
                                )
                                run.tick()
                                if values:
                                    counts["nonempty_progressions"] += 1
                                    contexts.writerow(
                                        [n, u, rank, odd, slack, surplus, values.start, values.step, len(values)]
                                    )
                                for b in values:
                                    if totals["histories"] + counts["histories"] >= 10000:
                                        raise TimeoutError("10000 replay ceiling")
                                    rec = replay(n, u, rank, odd, slack, surplus, b, upper)
                                    tests.write(json.dumps(rec) + "\n")
                                    counts["histories"] += 1
                                    failures[rec["disposition"]] += 1
                                    run.state.update(
                                        next_b=b + values.step, current_counts=dict(counts), failures=dict(failures)
                                    )
                                    run.tick()
                                    if rec["closing"]:
                                        raise ArithmeticError("closure match requires independent audit")
                    run.tick()
                run.state.update(n=n, u=u, next_u=u + 1, queries=run.state["queries"] + 1)
                run.tick()
            rows.writerow(
                [n, *[counts[key] for key in ("coprime_rows", "typed_contexts", "nonempty_progressions", "histories")]]
            )
            totals.update(counts)
            run.state.update(completed_n=n, next_n=n + 1, totals=dict(totals), failures=dict(failures))
            run.tick()
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
