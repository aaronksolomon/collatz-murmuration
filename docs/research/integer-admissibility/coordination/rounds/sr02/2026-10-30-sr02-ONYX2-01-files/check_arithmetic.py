"""Fixed ONYX2/01 arithmetic and supplied-witness checks; no trajectory census."""
from __future__ import annotations

import json
import platform
import time
from pathlib import Path

OUT = Path(__file__).with_name("receipt.jsonl")
START = time.monotonic()
LIMIT_SECONDS = 30.0


def emit(handle, kind: str, **data: object) -> None:
    if time.monotonic() - START > LIMIT_SECONDS:
        raise TimeoutError("Predeclared 30-second ceiling reached")
    row = {"kind": kind, **data}
    line = json.dumps(row, sort_keys=True)
    handle.write(line + "\n")
    handle.flush()
    print(line, flush=True)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def native_check(root: int, precision: int, horizon: int, expected: str) -> dict:
    require(root > 0 and root % 4 == 3 and root % 3 != 0, "Bad native root")
    value = root
    odds = 0
    word = ""
    for k in range(1, horizon + 1):
        bit = value % 2
        odds += bit
        if k <= precision:
            word += str(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
        require(3 ** odds > 2 ** k, f"First contraction at {root=}, {k=}")
    require(word == expected, f"Wrong supplied head at {root=}")
    return {"root": root, "precision": precision, "horizon": horizon,
            "head": word, "odds_at_horizon": odds, "endpoint": value}


def main() -> None:
    with OUT.open("x", encoding="utf-8") as handle:
        emit(handle, "start", python=platform.python_version(),
             scope="SR02 ONYX2/01 fixed arithmetic and isolated supplied witnesses")
        count = 0
        contracting = []
        for k in range(1, 65):
            for a in range(k + 1):
                count += 1
                if 2 ** k > 3 ** a:
                    det = 665 * k - 1054 * a
                    require(det >= 24, f"Short barrier failed at {(k, a, det)}")
                    contracting.append((det, k, a))
        minimum = min(x[0] for x in contracting)
        emit(handle, "short_barrier", count_pairs=count,
             minimum=minimum, minimizers=[x for x in contracting if x[0] == minimum],
             lower_bracket=3 ** 12 > 2 ** 19, upper_bracket=3 ** 29 < 2 ** 46)
        require(40703 ** 665 > 2 * 40655 ** 665, "Ratio root guard failed")
        emit(handle, "ratio_guard", numerator=40703, denominator=40655,
             power=665, strictly_above=2)
        guards = []
        for b in range(6):
            passed = 2 ** (b + 2) * 67583 ** 665 < 68052 ** 665
            require(passed == (b <= 4), f"Unexpected guard result at {b=}")
            guards.append({"b": b, "passed": passed})
        emit(handle, "top_guards", source_max=67583, interval_top=68052,
             tested=guards)
        rows = []
        checked = 0
        powers = [1]
        for a in range(6597):
            powers.append(powers[-1] * 3)
        for v in range(5):
            pairs = []
            for a in range(6598):
                checked += 1
                numerator = 1054 * a - v
                if numerator % 665:
                    continue
                j = numerator // 665
                if 0 < j < 10456:
                    require(j == powers[a].bit_length() - 1,
                            f"Deadline mismatch at {(v, j, a)}")
                    pairs.append({"j": j, "a": a})
            require(len(pairs) == (9 if v == 0 else 10), "Wrong level count")
            rows.append({"v": v, "pairs": pairs})
        require(sum(len(row["pairs"]) for row in rows) == 49, "Wrong union size")
        emit(handle, "named_slots", checked=checked, total=49, levels=rows)
        steps = 0
        controls = 0
        for r in (3, 6, 12, 24, 48, 96):
            h_gap = (3 ** (2 * r // 3)).bit_length() - 1
            x = 3 * 2 ** r - 5
            y = x + 4
            pair = [
                native_check(x, r, h_gap, ("110" * ((r + 2) // 3))[:r]),
                native_check(y, r, h_gap, "1" * r),
            ]
            h_cluster = (3 ** r).bit_length() - 1
            cluster = [
                native_check(3 * (r + j) * 2 ** r - 1, r, h_cluster, "1" * r)
                for j in range(3)
            ]
            steps += 2 * h_gap + 3 * h_cluster
            controls += 5
            emit(handle, "supplied_controls", precision=r, gap_pair=pair,
                 three_anchor_cluster=cluster)
        require(steps < 5000, "Source-step ceiling exceeded")
        emit(handle, "complete", count_pairs=count, level_candidates=checked,
             supplied_roots=controls, source_steps=steps,
             elapsed_seconds=time.monotonic() - START)


if __name__ == "__main__":
    main()

