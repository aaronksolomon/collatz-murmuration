"""Independent progression and canonical-boundary controls."""

from fractions import Fraction

from tools.probe_tra_c55_ceil import pair, threshold
from tools.probe_tra_c55_phys import physical_disposition, progression_data, selected_slacks, slack_threshold
from tools.probe_tra_odd_feas import replay
from tools.probe_tra_window import canonical_failure


def test_progressions_against_direct_integer_inventory():
    for k, m, ell in ((1, 2, 1), (1, 3, 2), (2, 2, 3), (2, 5, 8)):
        upper = 100000
        first, step, last, count = progression_data(k, m, ell, upper)
        expected = []
        for b in range(1, (upper + 1) // 3 ** (m + 1) + 1):
            j, rem = divmod(2 ** (m + 5) * b + 1, 3 ** (2 * k + 2))
            if rem == 0 and (3 ** (m + 1) * b - 1) % 2**ell == 0 and 6 * 9**k * j - 10 <= upper:
                expected.append(b)
        assert [first + i * step for i in range(count)] == expected
        assert count == max(0, (last - first) // step + 1)


def test_known_history_and_canonical_sign():
    n, u = 37, 23
    upper = (2 ** (n - u) * (3**u - 2**u)) // (2**n - 3**u)
    rec = replay(n, u, 1, 6, 1, 0, 7, upper)
    assert rec["disposition"] == "critical_type"
    assert rec["critical"] == [17, 9]
    assert canonical_failure("10") is None
    assert canonical_failure("01") == 1


def test_phase_one_threshold_and_panel_boundaries():
    for m in (5, 14, 15, 146):
        low, high, minimum = pair(2, m)
        for word in (low, high):
            assert slack_threshold(word, 8, 5, len(low) - minimum, minimum) == threshold(
                word, Fraction(8, 5), len(low) - minimum, minimum
            )
        panel, left, right = selected_slacks(8, 5, 2, m)
        assert panel == sorted({minimum, left, right - 1, right, right + 1})
    panel, left, right = selected_slacks(8, 5, 2, 197)
    assert right is None
    assert set((1, 5, 12, 80, 96, 128, left, left + 1, left + 7)) == set(panel)


def test_bypass_replay_on_synthetic_component_gate():
    # Only exercise the downstream replay; this synthetic override is not
    # evidence of an actual first-critical component survivor.
    upper = 10**30
    first, _, _, count = progression_data(2, 5, 8, upper)
    assert count > 0
    rec = replay(40, 24, 2, 5, 8, 0, first, upper)
    rec["disposition"] = "component_survivor"
    assert physical_disposition(rec) in {"baseline_canonical", "bypass_canonical", "bypass_admitted"}
    assert rec["bypass_states"][0] == rec["hidden_states"][0] - 441
    assert rec["bypass_states"][-1] == rec["hidden_states"][-1]
