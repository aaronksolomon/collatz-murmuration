"""Stream the finite all-embedding window audit for the dense lower family."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from bisect import bisect_right
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_dense import dense_pair
from tools.probe_tra_hidden import trajectory
from tools.probe_tra_sync import ceil_div, first_critical, numerator

PREFIX = "TRA-window-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-window-01.md"
)


def actual_path(value: int, length: int) -> tuple[str, list[int]]:
    if value < 1 or length < 0:
        raise ValueError("positive integer and nonnegative length required")
    bits, states = [], [value]
    for _ in range(length):
        bit = value % 2
        bits.append(str(bit))
        value = (3 * value + 1) // 2 if bit else value // 2
        states.append(value)
    return "".join(bits), states


def canonical_failure(word: str) -> int | None:
    n, u, ones = len(word), word.count("1"), 0
    for j, bit in enumerate(word, 1):
        ones += int(bit)
        if n * ones < u * j:
            return j
    return None


def padding_cap(n: int, u: int, rank: int, surplus: int, charge: int) -> tuple[int, list[int]]:
    weight = 2 * rank + 3
    first_weight = u - weight - surplus
    if rank < 1 or surplus not in (0, 1) or first_weight < 1:
        return -1, []
    types = [k for k in (charge - first_weight, charge + 1 - first_weight) if k >= first_weight]
    if not types:
        return -1, []
    cap = n - (3 * rank + 7) - min(types) - surplus
    return cap, types


def terminal_parameters(rank: int, padding: int, upper: int) -> range:
    if rank < 1 or padding < 0 or upper < 1:
        raise ValueError("invalid dense window domain")
    modulus = 1 << (padding + 5)
    first = 35 * pow(3 ** (2 * rank + 3), -1, modulus) % modulus
    last = (upper + 10) // (6 * 9**rank)
    return range(first, last + 1, modulus)


def union_roots(word: str, q: int, charge: int) -> list[int] | None:
    if not 0 < q < len(word):
        raise ValueError("proper component required")
    for offset in range(q):
        rooted = word[offset:] + word[:offset]
        length, _ = first_critical(rooted, charge)
        endpoint = offset + length
        if endpoint == q:
            return list(range(offset + 1))
        if endpoint > q:
            return None
    return None


def replay(n: int, u: int, rank: int, surplus: int, padding: int, j: int, upper: int) -> dict:
    denominator = 2**n - 3**u
    charge = n + u - (denominator.bit_length() - 1)
    hidden = dense_pair(rank)[0] + "0" * padding
    weight, q = hidden.count("1"), n - len(hidden)
    entrance = 2 ** (3 * rank + 2) * j - 7
    terminal, remainder = divmod(3**weight * j - 35, 2 ** (padding + 5))
    check_equal(remainder, 0, "terminal parameter divisibility")
    hidden_states = trajectory(entrance, hidden)
    check_equal(hidden_states[-1], terminal, "dense terminal identity")
    check_equal(hidden_states[3 * rank + 1], 6 * 9**rank * j - 10, "dense peak identity")
    result = {
        "n": n,
        "u": u,
        "rank": rank,
        "surplus": surplus,
        "padding": padding,
        "j": j,
        "V": upper,
        "q": q,
        "U": weight,
        "hidden": hidden,
        "entrance": entrance,
        "terminal": terminal,
        "hidden_states": hidden_states,
    }
    if max(hidden_states) > upper:
        return {**result, "disposition": "hidden_window"}
    component, states = actual_path(terminal, q)
    result.update(component=component, component_states=states, exit=states[-1])
    if max(states) > upper:
        return {**result, "disposition": "component_window"}
    if component.count("1") != u - weight:
        return {**result, "disposition": "component_weight"}
    k0, first_weight = first_critical(component, charge)
    result.update(k0=k0, A=first_weight)
    if u - weight - first_weight != surplus:
        return {**result, "disposition": "critical_type"}
    if (states[-1] - entrance) % (3**surplus):
        return {**result, "disposition": "component_residue"}
    word = component + hidden
    modulus = 3 ** (u - first_weight)
    residue = numerator(word) * pow(denominator, -1, modulus) % modulus
    check_equal(terminal % modulus, residue, "component rational ternary observation")
    check_equal(
        numerator(word) - denominator * terminal,
        2**q * 3**weight * (states[-1] - entrance),
        "full closure defect",
    )
    result.update(
        disposition="component_survivor",
        canonical_failure=canonical_failure(word),
        observed_roots=union_roots(word, q, charge),
        r3=residue,
        closing=states[-1] == entrance,
    )
    return result


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 180, 128 * 1024**2)
    rows = csv.writer(run.open("rows.csv"))
    rows.writerow(["n", "u", "D", "V", "rank", "surplus", "max_padding", "critical_lengths"])
    contexts = csv.writer(run.open("contexts.csv"))
    contexts.writerow(["n", "u", "rank", "surplus", "padding", "q", "j_first", "j_step", "j_count"])
    tests = run.open("tests.jsonl")
    survivors = run.open("survivors.jsonl")
    lengths = csv.writer(run.open("lengths.csv"))
    lengths.writerow(["n", "positive_rows", "coprime_rows", "rank_contexts", "padding_contexts", "terminal_tests"])
    total, dispositions = Counter(), Counter()
    try:
        for path in [
            Path(__file__),
            PREREG,
            *(
                Path(__file__).with_name(name)
                for name in ("probe_tra_cover.py", "probe_tra_dense.py", "probe_tra_hidden.py", "probe_tra_sync.py")
            ),
        ]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        run.emit(
            {
                "n_domain": [5, 4095],
                "rank_domain": [1, 376],
                "surpluses": [0, 1],
                "scope": "all dense-lower padding/critical embeddings; no properness inferred",
            }
        )
        run.tick(True)
        powers3 = [3**u for u in range(4096)]
        peaks = [6 * 9**rank - 10 for rank in range(1, 377)]
        maximum = Counter()
        for n in range(5, 4096):
            counts = Counter()
            power2 = 1 << n
            for u in range(n // 2 + 1, n):
                denominator = power2 - powers3[u]
                if denominator <= 1:
                    break
                counts["positive_rows"] += 1
                if math.gcd(n, u) != 1:
                    continue
                counts["coprime_rows"] += 1
                upper = ((1 << (n - u)) * (powers3[u] - (1 << u))) // denominator
                deficit = n - (denominator.bit_length() - 1)
                charge = u + deficit
                rank_upper = min(376, (u - 3) // 2, (n - 8) // 3, bisect_right(peaks, upper))
                for surplus in (0, 1):
                    rank_lower = max(1, ceil_div(u - 7 - 2 * surplus - deficit, 4))
                    for rank in range(rank_lower, rank_upper + 1):
                        cap, types = padding_cap(n, u, rank, surplus, charge)
                        if cap < 0:
                            continue
                        counts["rank_contexts"] += 1
                        maximum["n"] = max(maximum["n"], n)
                        maximum["rank"] = max(maximum["rank"], rank)
                        rows.writerow([n, u, denominator, upper, rank, surplus, cap, json.dumps(types)])
                        for padding in range(cap + 1):
                            values = terminal_parameters(rank, padding, upper)
                            q = n - (3 * rank + 7 + padding)
                            counts["padding_contexts"] += 1
                            contexts.writerow([n, u, rank, surplus, padding, q, values.start, values.step, len(values)])
                            run.state.update(
                                n=n,
                                u=u,
                                rank=rank,
                                surplus=surplus,
                                padding=padding,
                                next_j=values.start,
                                j_step=values.step,
                                j_stop=values.stop,
                            )
                            run.tick()
                            for j in values:
                                if total["terminal_tests"] + counts["terminal_tests"] >= 100000:
                                    raise TimeoutError("terminal replay cap")
                                result = replay(n, u, rank, surplus, padding, j, upper)
                                tests.write(json.dumps(result, separators=(",", ":")) + "\n")
                                counts["terminal_tests"] += 1
                                dispositions[result["disposition"]] += 1
                                if result["disposition"] == "component_survivor":
                                    survivors.write(json.dumps(result, separators=(",", ":")) + "\n")
                                    if result["canonical_failure"] is None and result["observed_roots"] is not None:
                                        dispositions["qualified_survivor"] += 1
                                    if result["closing"]:
                                        run.tick(True)
                                        raise ArithmeticError("closure match: independent audit required")
                                run.state.update(
                                    next_j=j + values.step, dispositions=dict(dispositions), current_counts=dict(counts)
                                )
                                run.tick()
                run.state.update(
                    phase="row_scan",
                    n=n,
                    u=u,
                    next_u=u + 1,
                    queries=run.state["queries"] + 1,
                    current_counts=dict(counts),
                )
                run.tick()
            lengths.writerow(
                [
                    n,
                    *[
                        counts[k]
                        for k in (
                            "positive_rows",
                            "coprime_rows",
                            "rank_contexts",
                            "padding_contexts",
                            "terminal_tests",
                        )
                    ],
                ]
            )
            total.update(counts)
            run.state.update(
                n=n, next_n=n + 1, totals=dict(total), maximum=dict(maximum), dispositions=dict(dispositions)
            )
            run.tick()
        run.emit(
            {
                "kind": "complete_summary",
                "totals": dict(total),
                "maximum": dict(maximum),
                "dispositions": dict(dispositions),
            }
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
