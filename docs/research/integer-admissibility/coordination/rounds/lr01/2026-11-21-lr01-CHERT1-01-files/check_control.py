"""Exact fixed witness check for CHERT1/01; no search or orbit extension."""

from __future__ import annotations

import json
import math
import platform
from fractions import Fraction
from pathlib import Path


def encoded(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> None:
    out = Path(__file__).with_name("control.json")
    out.write_text(json.dumps({"status": "running", "steps_completed": 0}) + "\n")
    print("Starting one fixed 24-step native control", flush=True)
    d, e, a = 15, 10, 14
    threshold = 2**20
    minimum = 2**d - 1
    entrance = (2**e * minimum - 1) // 3
    word = "1" + "0" * (e - 1) + "1" * a
    states = [entrance]
    for bit in word:
        state = states[-1]
        require(state % 2 == int(bit), "Prescribed word is not native")
        states.append((3 * state + 1) // 2 if state % 2 else state // 2)
    odd_sources = [state for state in states[:-1] if state % 2]
    require(min(states) == minimum, "Wrong physical minimum")
    require(len(set(odd_sources)) == len(odd_sources), "Repeated source")
    require(all(state > 2 for state in states), "Entered trivial basin")
    require(states[-1] == 3**a * 2 ** (d - a) - 1, "Endpoint formula failed")
    ordered = sorted(odd_sources)
    ranks = {state: index for index, state in enumerate(ordered)}
    next_rank = {ranks[left]: ranks[right] for left, right in zip(odd_sources, odd_sources[1:])}
    valuations = {}
    for left, right in zip(odd_sources, odd_sources[1:]):
        quotient = (3 * left + 1) // right
        require(quotient * right == 3 * left + 1, "Inexact odd edge")
        require(quotient & (quotient - 1) == 0, "Odd edge quotient not power of two")
        valuations[ranks[left]] = quotient.bit_length() - 1
    edges = []
    missing = []
    for rank in range(len(ordered) - 1):
        if rank in next_rank and rank + 1 in next_rank and next_rank[rank + 1] == next_rank[rank] + 1 and valuations[rank] == valuations[rank + 1]:
            edges.append([rank, next_rank[rank]])
        else:
            missing.append(rank)
    require(missing == [a - 2, a - 1], "Wrong missing gap edges")
    require(all(ordered[rank] > threshold for rank in missing), "A break is low")
    total = math.prod((Fraction(3 * state + 1, 3 * state) for state in odd_sources), start=Fraction(1))
    selected = [state for state in odd_sources if state < threshold]
    low = math.prod((Fraction(3 * state + 1, 3 * state) for state in selected), start=Fraction(1))
    require(low**100 > total**97, "Low correction share is not above 97 percent")
    n, u = len(word), word.count("1")
    theta = Fraction(3**u, 2**n)
    require(theta < 1, "Wrong determinant sign")
    gap = 1 - theta
    miss = entrance - states[-1]
    alignment = Fraction(abs(miss), entrance) / gap
    root_ratio = theta * (total - 1) / gap
    require(alignment == 1 - root_ratio, "Alignment identity failed")
    require(alignment > Fraction(4999, 5000), "Claimed alignment lower bound failed")
    closed_total = Fraction(2**e, 2**e * minimum - 1) * (minimum + 1 - Fraction(2, 3) ** a)
    require(total == closed_total, "Closed correction formula failed")
    result = {
        "status": "completed", "python": platform.python_version(),
        "parameters": {"d": d, "e": e, "a": a, "H": threshold},
        "row": {"n": n, "u": u}, "entrance": entrance, "endpoint": states[-1],
        "minimum": minimum, "word": word, "states": states,
        "odd_sources": odd_sources, "ordered_sources": ordered,
        "next_rank": next_rank, "valuations_by_rank": valuations,
        "good_gap_edges": edges, "missing_gap_edges": missing,
        "break_left_sources": [ordered[rank] for rank in missing],
        "low_sources": selected, "total_correction_product": encoded(total),
        "low_correction_product": encoded(low), "low_log_share_exceeds": "97/100",
        "theta": encoded(theta), "miss": miss, "alignment": encoded(alignment),
        "root_entrance_ratio": encoded(root_ratio),
        "approximate_log_share": math.log(float(low)) / math.log(float(total)),
        "approximate_alignment": float(alignment),
        "omitted_target_conditions": ["485/306 row", "160 incoming odd sources", "quarter alignment", "native target joining beyond this fixed word"],
        "steps_completed": n,
    }
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "completed", "row": [n, u], "entrance": entrance, "minimum": minimum, "endpoint": states[-1], "breaks": missing, "log_share": result["approximate_log_share"], "alignment": float(alignment)}), flush=True)


if __name__ == "__main__":
    main()
