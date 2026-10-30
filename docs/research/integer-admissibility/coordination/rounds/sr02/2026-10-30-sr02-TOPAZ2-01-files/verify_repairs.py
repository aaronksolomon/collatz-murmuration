"""Fixed, preregistered TOPAZ2 repair arithmetic. Standard library only."""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
A_COUNT = 1369
B_COUNT = 2490
START = time.monotonic()
EVENT = HERE / "repair-events.jsonl"


def event(kind: str, payload: Any) -> None:
    record = {"event": kind, "payload": payload}
    with EVENT.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, sort_keys=True) + "\n")
        stream.flush()
    print(json.dumps(record, sort_keys=True), flush=True)
    if time.monotonic() - START > 30:
        raise TimeoutError("Preregistered 30-second ceiling reached")


def affine(word: str) -> tuple[int, int]:
    odd = 0
    numerator = 0
    for j, bit in enumerate(word):
        if bit == "1":
            numerator = 3 * numerator + (1 << j)
            odd += 1
    return odd, numerator


def first_thresholds() -> list[dict[str, Any]]:
    answer = []
    for cap in (960407, 68052):
        heads = [
            r for r in range(A_COUNT + 1)
            if 16**A_COUNT <= 11 * 27**r * (cap + r) + 19 * 16**r
        ]
        tails = [
            s for s in range(B_COUNT + 1)
            if 4**s * cap >= 3**B_COUNT + 2 * 3**s - 2**s
        ]
        r, s = min(heads), min(tails)
        item = {
            "cap": cap, "first_possible_r": r, "first_possible_s": s,
            "head_possible_is_final_interval": heads == list(range(r, A_COUNT + 1)),
            "tail_possible_is_final_interval": tails == list(range(s, B_COUNT + 1)),
            "head_predecessor_fails": (
                16**A_COUNT > 11 * 27**(r-1) * (cap+r-1) + 19 * 16**(r-1)
            ),
            "tail_predecessor_fails": (
                4**(s-1) * cap < 3**B_COUNT + 2 * 3**(s-1) - 2**(s-1)
            ),
            "total_editable_window_bits_lower_bound": 4*r + 2*s,
        }
        if not all(item[k] for k in (
            "head_possible_is_final_interval", "tail_possible_is_final_interval",
            "head_predecessor_fails", "tail_predecessor_fails",
        )):
            raise ArithmeticError("Endpoint threshold consistency failed")
        answer.append(item)
        event("extent_threshold", item)
    return answer


def a_capacity(k: int, cap: int) -> int:
    # 16^(k+a) <= 27^k*(11M+38)-19*16^k.
    rhs = 27**k * (11*cap+38) - 19 * 16**k
    if rhs <= 0:
        raise ArithmeticError("Nonpositive forward envelope")
    a = (rhs.bit_length()-1)//4-k
    if not (16**(k+a) <= rhs < 16**(k+a+1)):
        raise ArithmeticError("Forward logarithm bracket failed")
    return a


def b_capacity(k: int, cap: int) -> int:
    rhs = 4**k * (cap-1)
    power = 3**k
    b = 0
    while power*3 <= rhs:
        power *= 3
        b += 1
    if not (power <= rhs < power*3):
        raise ArithmeticError("Backward logarithm bracket failed")
    return b


def greedy_schedule(total: int, cap: int, forward: bool) -> dict[str, Any]:
    capacity = a_capacity if forward else b_capacity
    schedule = []
    k = 0
    repairs = 0
    while True:
        run = capacity(k, cap)
        schedule.append({
            "processed_blocks": k,
            "maximum_unchanged_next_run": run,
            "end_reach": k+run,
            "repairs_used": repairs,
        })
        if k+run >= total:
            return {
                "cap": cap,
                "direction": "forward-A" if forward else "backward-B",
                "total_blocks": total,
                "minimum_modified_blocks_in_envelope": repairs,
                "schedule": schedule,
            }
        k += run+1
        repairs += 1
        if repairs > 100 or run < 0:
            raise ArithmeticError("Envelope continuation escaped preregistered bounds")


def grammar_check() -> dict[str, Any]:
    cap, low = 4092, 605
    depths = []
    first_empty = None
    csv_path = HERE / "head-cylinders.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=(
            "blocks", "choices", "word", "residue", "modulus", "root"
        ))
        writer.writeheader()
        stream.flush()
        for k in range(1, 11):
            modulus = 16**k
            roots = []
            admitted_words = 0
            for choices in itertools.product((0, 1), repeat=k):
                word = "".join("1101" if bit else "1110" for bit in choices)
                odd, numerator = affine(word)
                residue = (-pow(3**odd, -1, modulus)*numerator) % modulus
                begin = residue + max(0, (low-residue+modulus-1)//modulus)*modulus
                word_admitted = False
                for root in range(begin, cap+1, modulus):
                    if root % 4 != 3 or root % 3 == 0:
                        continue
                    actual = root
                    for bit in word:
                        if actual % 2 != int(bit):
                            raise ArithmeticError("Inverse cylinder failed native replay")
                        actual = (3*actual+1)//2 if actual % 2 else actual//2
                    word_admitted = True
                    roots.append(root)
                    writer.writerow({
                        "blocks": k, "choices": "".join(map(str, choices)),
                        "word": word, "residue": residue,
                        "modulus": modulus, "root": root,
                    })
                admitted_words += word_admitted
            stream.flush()
            if len(set(roots)) != len(roots):
                raise ArithmeticError("Cylinder overlap")
            item = {
                "blocks": k, "words_checked": 2**k,
                "admitted_words": admitted_words,
                "admitted_roots": len(roots),
                "roots": sorted(roots) if k >= 3 else None,
            }
            if not roots and first_empty is None:
                first_empty = k
            depths.append(item)
            event("head_grammar_depth", item)
    return {
        "lower_root": low, "upper_root": cap, "alphabet": ["1110", "1101"],
        "max_blocks": 10, "first_empty_depth": first_empty, "depths": depths,
        "csv_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
    }


def main() -> None:
    if EVENT.exists():
        raise FileExistsError("Do not overwrite previous run evidence")
    event("start", {"source": "TOPAZ2/01", "operation": "fixed repair study"})
    extents = first_thresholds()
    schedules = []
    for cap in (960407, 68052, 4092):
        for forward, total in ((True, A_COUNT), (False, B_COUNT)):
            result = greedy_schedule(total, cap, forward)
            schedules.append(result)
            event("distributed_cost", {
                k: v for k, v in result.items() if k != "schedule"
            })
    grammar = grammar_check()
    receipt = {
        "status": "complete", "endpoint_extents": extents,
        "distributed_schedules": schedules, "head_grammar": grammar,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (HERE / "repair-receipt.json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True)+"\n", encoding="utf-8"
    )
    event("complete", {
        "elapsed_seconds": round(time.monotonic()-START, 4),
        "receipt_sha256": hashlib.sha256(
            (HERE / "repair-receipt.json").read_bytes()
        ).hexdigest(),
    })


if __name__ == "__main__":
    main()

