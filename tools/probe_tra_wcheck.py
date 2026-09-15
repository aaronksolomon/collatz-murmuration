"""Independent finite coverage and terminal-progression certificate replay."""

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

from tools.probe_tra_cover import BASE, Run, check_equal

PREFIX = "TRA-wcheck-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-wcheck-01.md"
)
PINS = {
    "rows.csv": "aa45074ab0267ab5aaffa99fbec05d885908870fa807b81313364e0a9fc8c351",
    "contexts.csv": "b95c9fd0985e8830283316c8f954b4ef6727d2c9210ae5dfbeb4556d13eaa25c",
    "tests.jsonl": "08050330d02b9ebcd6f9a34e4dd62fd4b4d4a321a6dd6f655fdccb6bd4847477",
}


def steps(value: int, length: int) -> tuple[str, list[int]]:
    if value < 1 or length < 0:
        raise ValueError("invalid positive trajectory")
    states, word = [value], ""
    for _ in range(length):
        odd = value & 1
        word += str(odd)
        value = (value * (3 if odd else 1) + odd) // 2
        states.append(value)
    return word, states


def component_status(
    word: str, states: list[int], u: int, weight: int, surplus: int, charge: int, upper: int, entrance: int
) -> str:
    if any(value > upper for value in states):
        return "component_window"
    if sum(map(int, word)) != u - weight:
        return "component_weight"
    ones = 0
    for pos, bit in enumerate(word, 1):
        ones += int(bit)
        if pos + ones >= charge:
            break
    else:
        raise ArithmeticError("missing critical endpoint")
    if u - weight - ones != surplus:
        return "critical_type"
    if (states[-1] - entrance) % (3**surplus):
        return "component_residue"
    return "component_survivor"


def main() -> int:  # noqa: C901
    run = Run(PREFIX, 180, 128 * 1024**2)
    lengths = csv.writer(run.open("lengths.csv"))
    lengths.writerow(["n", "coprime_rows", "rank_contexts"])
    replays = run.open("replays.jsonl")
    try:
        for path in (Path(__file__), PREREG, Path(__file__).with_name("probe_tra_cover.py")):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        source = {}
        for suffix, pin in PINS.items():
            path = BASE / f"TRA-window-01-{suffix}"
            check_equal(hashlib.sha256(path.read_bytes()).hexdigest(), pin, "source hash")
            run.emit({"source": str(path), "sha256": pin})
            with path.open() as handle:
                source[suffix] = (
                    [json.loads(line) for line in handle] if suffix.endswith("jsonl") else list(csv.DictReader(handle))
                )
        expected_rows = {(int(r["n"]), int(r["u"]), int(r["rank"]), int(r["surplus"])): r for r in source["rows.csv"]}
        expected_contexts = {
            (int(r["n"]), int(r["u"]), int(r["rank"]), int(r["surplus"]), int(r["padding"])): r
            for r in source["contexts.csv"]
        }
        expected_tests = {
            (r["n"], r["u"], r["rank"], r["surplus"], r["padding"], r["terminal"]): r for r in source["tests.jsonl"]
        }
        check_equal(len(expected_rows), len(source["rows.csv"]), "unique source rows")
        check_equal(len(expected_tests), len(source["tests.jsonl"]), "unique source terminals")
        found_rows, found_contexts, found_tests = set(), set(), set()
        powers3 = [3**u for u in range(4096)]
        peaks = [6 * 9**k - 10 for k in range(1, 377)]
        total, outcomes = Counter(), Counter()
        run.tick(True)
        for n in range(5, 4096):
            local = Counter()
            for u in range(n // 2 + 1, n):
                denominator = 2**n - powers3[u]
                if denominator <= 1:
                    break
                if math.gcd(n, u) != 1:
                    continue
                local["coprime_rows"] += 1
                upper = (2 ** (n - u) * (powers3[u] - 2**u)) // denominator
                charge = n + u - (denominator.bit_length() - 1)
                peak_rank = bisect_right(peaks, upper)
                for surplus in (0, 1):
                    least_a = max(1, u - 2 * peak_rank - 3 - surplus)
                    greatest_a = min((charge + 1) // 2, u - 5 - surplus)
                    for a in range(least_a, greatest_a + 1):
                        weight = u - a - surplus
                        if weight % 2 != 1:
                            continue
                        rank = (weight - 3) // 2
                        possible_lengths = [d for d in (charge - a, charge + 1 - a) if d >= a]
                        if not possible_lengths:
                            continue
                        cap = n - (3 * rank + 7) - min(possible_lengths) - surplus
                        if cap < 0:
                            continue
                        key = n, u, rank, surplus
                        if key not in expected_rows:
                            run.emit({"unexpected_row": key})
                            raise ArithmeticError("missing row coverage")
                        check_equal(int(expected_rows[key]["max_padding"]), cap, "padding interval coverage")
                        found_rows.add(key)
                        local["rank_contexts"] += 1
                        rho = 189 * 9**rank - 140 * 8**rank
                        for padding in range(cap + 1):
                            context_key = (*key, padding)
                            check_equal(context_key in expected_contexts, True, "padding coverage")
                            found_contexts.add(context_key)
                            length = 3 * rank + 7 + padding
                            hidden = "101" * rank + "1001100" + "0" * padding
                            modulus = powers3[weight]
                            first_x = rho * pow(2**length, -1, modulus) % modulus
                            if first_x == 0:
                                first_x = modulus
                            for terminal in range(first_x, upper + 1, modulus):
                                if total["terminal_checks"] >= 1000000:
                                    raise TimeoutError("terminal verifier cap")
                                entrance, rem = divmod(2**length * terminal - rho, modulus)
                                check_equal(rem, 0, "independent entrance divisibility")
                                actual, path = steps(entrance, length)
                                check_equal((actual, path[-1]), (hidden, terminal), "actual hidden parity replay")
                                total["terminal_checks"] += 1
                                run.state.update(
                                    n=n,
                                    u=u,
                                    rank=rank,
                                    surplus=surplus,
                                    padding=padding,
                                    next_terminal=terminal + modulus,
                                    terminal_step=modulus,
                                    terminal_checks=total["terminal_checks"],
                                )
                                run.tick()
                                if max(path) > upper:
                                    continue
                                test_key = (*context_key, terminal)
                                if test_key not in expected_tests:
                                    run.emit({"unexpected_terminal": test_key, "hidden_states": path})
                                    raise ArithmeticError("missing terminal coverage")
                                saved = expected_tests[test_key]
                                qword, qstates = steps(terminal, n - length)
                                status = component_status(qword, qstates, u, weight, surplus, charge, upper, entrance)
                                check_equal(
                                    (path, qword, qstates, status),
                                    (
                                        saved["hidden_states"],
                                        saved["component"],
                                        saved["component_states"],
                                        saved["disposition"],
                                    ),
                                    "independent component replay",
                                )
                                replays.write(
                                    json.dumps({"key": test_key, "disposition": status}, separators=(",", ":")) + "\n"
                                )
                                found_tests.add(test_key)
                                outcomes[status] += 1
                run.state.update(
                    phase="coverage",
                    n=n,
                    next_u=u + 1,
                    queries=run.state["queries"] + 1,
                    covered_rows=len(found_rows),
                    covered_contexts=len(found_contexts),
                    covered_tests=len(found_tests),
                    outcomes=dict(outcomes),
                )
                run.tick()
            lengths.writerow([n, local["coprime_rows"], local["rank_contexts"]])
            total.update(local)
            run.state.update(next_n=n + 1, totals=dict(total))
            run.tick()
        check_equal(found_rows, set(expected_rows), "exhausted row certificate")
        check_equal(found_contexts, set(expected_contexts), "exhausted padding certificate")
        check_equal(found_tests, set(expected_tests), "exhausted terminal certificate")
        run.emit(
            {
                "kind": "verified",
                "totals": dict(total),
                "rows": len(found_rows),
                "contexts": len(found_contexts),
                "tests": len(found_tests),
                "outcomes": dict(outcomes),
            }
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
