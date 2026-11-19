"""Fixed checks for ONYX4 Entry 4; no search and no producer imports."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


def replay(x: int, n: int) -> tuple[list[int], list[int]]:
    states, odds = [x], [0]
    for _ in range(n):
        value = states[-1]
        odd = value % 2
        states.append((value * (1 + 2 * odd) + odd) // 2)
        odds.append(odds[-1] + odd)
    return states, odds


def check_target(x: int, label: str) -> dict:
    n, u, p, q = 485, 306, 84, 53
    states, counts = replay(x, n)
    y = states[-1]
    errors = [abs(v - x) for v in states[1:]]
    determinants = [q * j - p * counts[j] for j in range(n + 1)]
    below = [j for j in range(1, n) if states[j] < y]
    classification = all(
        (states[j] > x if determinants[j] <= 0 else states[j] < y)
        for j in range(1, n)
    )
    first_below = next(j for j in range(1, n + 1) if states[j] < x)
    first_coefficient_hit = next(j for j in range(1, n + 1) if 2**j > 3**counts[j])
    first_positive_determinant = next(j for j in range(1, n + 1) if determinants[j] > 0)
    c_gap = all(
        2**p * states[j] > 3**q * x
        for j in range(1, n) if determinants[j] <= 0
    )
    checks = {
        "full_signature": counts[-1] == u,
        "survival": min(states) > 2,
        "descending": y < x,
        "strict_quality": (x-y)**10 < x**9,
        "endpoint_gap_classification": classification,
        "expanding_state_gap": c_gap,
        "unique_window_minimum": all(err > errors[-1] for err in errors[:-1]),
        "first_descent_equals_coefficient_hit": first_below == first_coefficient_hit == first_positive_determinant,
    }
    if not all(checks.values()):
        raise ValueError(f"Target mechanism check failed for {label}: {checks}")
    return {
        "label": label, "start": str(x), "end": str(y), "error": str(x-y),
        "checks": checks, "first_descent": first_below,
        "proper_states_below_endpoint": below,
        "closest_in_window": n, "odd_sources": counts[-1],
        "word_sha256": hashlib.sha256("".join(str(v % 2) for v in states[:-1]).encode()).hexdigest(),
    }


def main() -> None:
    row_margin = 2**401 * 3**53 + 3**306 - 2**486
    arithmetic = {
        "lower_neighbor": 2**84 < 3**53,
        "upper_row": 3**306 < 2**485,
        "determinant_one": 53*485-84*306 == 1,
        "q_le_u": 53 <= 306,
        "strict_coefficient_gap": row_margin > 0,
    }
    own = check_target(23*2**94-1, "ONYX4")
    peer = check_target(417*2**63-1, "AGATE4 W1")
    if peer["end"] != "3842216467152293957969" or peer["first_descent"] != 485:
        raise ValueError("Peer claim mismatch")
    own_states, _ = replay(23*2**94-1, 485)
    m = min(v for v in own_states[:-1] if v % 2)
    extra = {
        "m_gt_2p96": m > 2**96,
        "D_gt_2p475": 2**485-3**306 > 2**475,
        "3m_minus_u_gt_2p97": 3*m-306 > 2**97,
    }
    control75, odd75 = replay(75, 5)
    control13, odd13 = replay(13, 4)
    controls = {
        "gap_guard_is_needed": {
            "states": control75, "odd_sources": odd75[-1],
            "unit_determinant": 2*5-3*3,
            "error_at3": abs(control75[3]-75), "error_at5": abs(control75[5]-75),
            "earlier_is_closer": abs(control75[3]-75) < abs(control75[5]-75),
            "gap_condition_fails": (3**2-2**3)*2**5 < (2**5-3**3)*2**3,
        },
        "unit_determinant_is_needed": {
            "states": control13, "odd_sources": odd13[-1],
            "determinant": 1*4-1*2,
            "intermediate_state_between_endpoints": control13[-1] < control13[2] < 13,
        },
    }
    passed = (
        all(arithmetic.values()) and all(extra.values())
        and controls["gap_guard_is_needed"]["earlier_is_closer"]
        and controls["gap_guard_is_needed"]["gap_condition_fails"]
        and controls["unit_determinant_is_needed"]["intermediate_state_between_endpoints"]
        and odd75[-1] == 3 and odd13[-1] == 2
    )
    receipt = {
        "status": "PASS" if passed else "FAIL",
        "scope": "Fixed integer arithmetic and four supplied paths; no search; general proof separate",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "row_checks": arithmetic, "row_gap_integer_margin": str(row_margin),
        "correction_bound_checks": extra, "targets": [own, peer], "controls": controls,
    }
    out = Path(__file__).with_name("mechanism-verification.json")
    out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2), flush=True)
    if not passed:
        raise ValueError("Mechanism checks failed")


if __name__ == "__main__":
    main()

