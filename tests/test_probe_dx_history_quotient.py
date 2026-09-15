import csv
import time
from collections import Counter

from tools.probe_dx_history_quotient import QuotientOutput, lift, run_quotient
from tools.probe_dx_prefix_cover import legal_prefix


def actual(root, depth):
    state, weight = root, 0
    for _ in range(depth):
        bit = state & 1
        weight += bit
        state = (3 * state + 1) // 2 if bit else state // 2
    return weight, state


def test_quotient_states_and_collisions_against_all_low_roots(tmp_path):
    n, u, horizon = 100, 63, 12
    output = QuotientOutput(tmp_path, {"test": True})
    try:
        run_quotient(n, u, horizon, output, deadline=time.monotonic() + 30)
    finally:
        output.close("test_complete")
    with (tmp_path / "states.csv").open() as handle:
        rows = [row for row in csv.DictReader(handle) if row["kind"] == "layer" and int(row["depth"]) == horizon]
    expected = Counter()
    for root in range(1 << horizon):
        state, weight, valid = root, 0, True
        for b in range(1, horizon + 1):
            bit = state & 1
            weight += bit
            state = (3 * state + 1) // 2 if bit else state // 2
            valid &= legal_prefix(n, u, b, weight)
        if valid:
            expected[weight, state] += 1
    assert {(int(row["q"]), int(row["endpoint"])): int(row["count"]) for row in rows} == expected
    for row in rows:
        if row["root1"]:
            for quotient in (0, 1, 7):
                x = int(row["root0"]) + (quotient << horizon)
                y = int(row["root1"]) + (quotient << horizon)
                assert actual(x, horizon) == actual(y, horizon)


def test_lift_keeps_endpoint_range():
    for q in range(5):
        for endpoint in range(3**q):
            for bit in (0, 1):
                (new_q, value), _ = lift((q, endpoint), bit)
                assert 0 <= value < 3**new_q


def test_nonvacuous_shared_endpoint_transfer():
    # These unrestricted prefixes collide; the canonical small panel need not.
    assert actual(4, 3) == actual(5, 3) == (1, 2)
    for quotient in (0, 1, 7):
        for future in (0, 1, 5):
            assert actual(4 + 8 * quotient, 3 + future) == actual(5 + 8 * quotient, 3 + future)


def test_cap_has_no_exact_final_claim(tmp_path):
    output = QuotientOutput(tmp_path, {"test": True})
    try:
        result = run_quotient(100, 63, 12, output, max_states=2, deadline=time.monotonic() + 30)
    finally:
        output.close("test_complete")
    assert result["status"] == "state_cap"
    assert result["processed_parents"] < result["total_parents"]
