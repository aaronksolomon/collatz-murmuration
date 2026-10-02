#!/usr/bin/env python3
"""HD-1: bounded exact model validation; no cycle search or phase assertion."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import resource
import signal
import sys

Matrix = tuple[tuple[int, ...], ...]
T0: Matrix = ((1, 0, 0), (1, 1, 0), (1, 1, 1))
T1: Matrix = ((1, 1, 0), (1, 1, 1), (1, 1, 1))
ID: Matrix = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
EXPECTED_M1: Matrix = ((1, 1, 0), (2, 2, 1), (3, 3, 2))
EXPECTED_M2: Matrix = ((2, 2, 1), (5, 5, 3), (8, 8, 5))


class Budget:
    def __init__(self) -> None:
        self.candidates = 0
        self.work = 0

    def tick(self, amount: int = 1) -> None:
        self.work += amount
        if self.work > 100_000:
            raise RuntimeError("HD-1 work ceiling exceeded")

    def candidate(self) -> None:
        self.candidates += 1
        if self.candidates > 5_000:
            raise RuntimeError("HD-1 candidate ceiling exceeded")
        self.tick()


def matmul(left: Matrix, right: Matrix, budget: Budget) -> Matrix:
    result = []
    for i in range(3):
        row = []
        for j in range(3):
            value = 0
            for t in range(3):
                budget.tick()
                value += left[i][t] * right[t][j]
            row.append(value)
        result.append(tuple(row))
    return tuple(result)


def save(path: Path, data: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def install_limits() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
    resource.setrlimit(resource.RLIMIT_AS, (128 * 1024**2, 128 * 1024**2))

    def alarm(_signum: int, _frame: object) -> None:
        raise TimeoutError("HD-1 10-second wall ceiling exceeded")

    signal.signal(signal.SIGALRM, alarm)
    signal.alarm(10)


def run(output: Path) -> dict[str, object]:
    budget = Budget()
    u, n = 13, 21
    z = n - u
    determinant = 2**n - 3**u
    assert determinant > 1 and math.gcd(u, z) == 1
    assert 3 * u < 2 * n and 3 * n < 5 * u
    increments = tuple((t + 1) * z // u - t * z // u for t in range(u))
    assert increments[0] == 0
    budget.tick(u)
    m1 = matmul(T0, T1, budget)
    m2 = matmul(m1, T1, budget)
    assert m1 == EXPECTED_M1 and m2 == EXPECTED_M2

    # Check the two-state aggregation on a basis, not on sampled real vectors.
    for matrix, agg in ((m1, ((3, 1), (3, 2))),
                        (m2, ((7, 4), (8, 5)))):
        for j in range(3):
            budget.tick()
            z0, z1 = (1, 0) if j < 2 else (0, 1)
            actual = (matrix[0][j] + matrix[1][j], matrix[2][j])
            expected = (agg[0][0] * z0 + agg[0][1] * z1,
                        agg[1][0] * z0 + agg[1][1] * z1)
            assert actual == expected

    records: list[dict[str, object]] = []
    state: dict[str, object] = {
        "run": "HD-1", "status": "working", "row": {"n": n, "u": u, "z": z, "D": determinant},
        "python": sys.version.split()[0],
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Exact height-two dictionaries with zero endpoints; no integer-cycle claim.",
        "records": records,
    }
    checkpoint = output.with_name(output.stem + ".checkpoint.json")
    try:
        for k in range(1, 9):
            matrix = ID
            for a in increments[:k]:
                matrix = matmul(matrix, T1 if a else T0, budget)
            seen: set[tuple[int, ...]] = set()
            digest = hashlib.sha256()
            example: dict[str, object] | None = None
            legal_count = 0
            for middle in itertools.product(range(3), repeat=k - 1):
                budget.candidate()
                heights = (0, *middle, 0)
                gaps = []
                valid = True
                for i in range(k):
                    budget.tick()
                    gap = increments[i] + heights[i] - heights[i + 1]
                    if gap < 0:
                        valid = False
                        break
                    gaps.append(gap)
                if not valid:
                    continue
                legal_count += 1
                profile = heights + (0,) * (u - k)
                assert len(profile) == u + 1 and profile[0] == profile[-1] == 0
                assert max(profile) <= 2
                for i in range(u):
                    budget.tick()
                    assert profile[i + 1] <= profile[i] + increments[i]
                word = tuple(gaps)
                assert word not in seen, "Fixed-endpoint gap decoder is not injective"
                seen.add(word)
                value = 0
                for i, gap in enumerate(word):
                    budget.tick()
                    value += increments[i] - gap
                    assert value == heights[i + 1]
                assert value == 0
                digest.update(bytes(heights) + b"|" + bytes(word) + b"\n")
                example = {"height_prefix": list(heights), "gap_word": list(word)}
            assert legal_count == matrix[0][0] == len(seen)

            # Whole 01/011 blocks end just before the next mechanical zero.
            complete_length = max(i for i in range(k + 1) if increments[i] == 0)
            singles = doubles = 0
            i = 0
            while i < complete_length:
                budget.tick()
                assert increments[i] == 0
                j = i + 1
                while j < complete_length and increments[j] == 1:
                    budget.tick()
                    j += 1
                ones = j - i - 1
                assert ones in (1, 2)
                singles += ones == 1
                doubles += ones == 2
                i = j
            assert k - complete_length <= 2
            lower_numerator = 3 * 4**singles * 11**doubles
            assert 121 * legal_count >= lower_numerator
            records.append({
                "k": k, "matrix_count": matrix[0][0], "enumerated_count": legal_count,
                "distinct_gap_words": len(seen), "complete_length": complete_length,
                "blocks_01": singles, "blocks_011": doubles,
                "lower_bound_numerator_over_121": lower_numerator,
                "legal_vectors_digest_sha256": digest.hexdigest(), "example": example,
                "cumulative_candidates": budget.candidates, "cumulative_work": budget.work,
            })
            state["terminal_counters"] = {"candidates": budget.candidates, "work": budget.work}
            save(checkpoint, state)
        assert budget.candidates == 3280
        state["status"] = "passed"
        state["terminal_counters"] = {"candidates": budget.candidates, "work": budget.work}
        state["checks"] = [
            "Exact block and aggregate matrices",
            "All fixed-zero-endpoint height words for k=1,...,8",
            "Every accepted word extends to a full canonical legal profile",
            "Fixed-mechanical-word and fixed-initial-height gap injectivity",
            "Uniform componentwise lower bound on every tested prefix",
        ]
        save(output, state)
        return state
    except BaseException as exc:
        state["status"] = "failed_or_interrupted"
        state["error"] = f"{type(exc).__name__}: {exc}"
        state["terminal_counters"] = {"candidates": budget.candidates, "work": budget.work}
        save(checkpoint, state)
        raise
    finally:
        signal.alarm(0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("evidence/hd-1.json"))
    args = parser.parse_args()
    install_limits()
    result = run(args.output)
    print(json.dumps({"status": result["status"], "row": result["row"],
                      "terminal_counters": result["terminal_counters"]}, sort_keys=True))


if __name__ == "__main__":
    main()
