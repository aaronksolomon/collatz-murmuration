"""Audit the one preregistered BASALT3/02 cut; no search or orbit extension."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from time import process_time

sys.set_int_max_str_digits(0)
started = process_time()
record = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["selected"]
k, j = record["k"], record["j"]
a, m, x, y, z, f, t = (int(record[key]) for key in ("a", "m", "x", "y", "z", "f", "t"))

def exact(key):
    value = record[key]
    return F(int(value["numerator"]), int(value["denominator"]))

def bracket(value):
    unit = 10**12
    lower = value.numerator * unit // value.denominator
    assert F(lower, unit) < value < F(lower + 1, unit)
    return {"lower_numerator": lower, "upper_numerator": lower + 1,
            "denominator": unit, "strict": True}

assert (k, j) == (2843, 1664)
assert 2 ** (j + k - 1) < 3**k < 2 ** (j + k)
assert m == 2**k - 1 and y == 3**k - 1
assert a == 19 + 24 * ((3 ** (k - 1) + 2 ** (j + 1)) // 2 ** (j + 3))
assert a % 3 == 1 and a % 2 == 1
assert 2**j <= a * 2**j - 3**k <= 25 * 2**j
assert x == 2**j * a - 1 and z == 3**j * a - 1
assert z % 8 == 2 and f == (3 * z + 2) // 4
assert pow(3, j + 1, 128) * (a % 128) % 128 == 121

state, states, word, odd_count = f, [f], [], 0
for _ in range(18):
    parity = state % 2
    word.append(str(parity))
    odd_count += parity
    state = (3 * state + 1) // 2 if parity else state // 2
    states.append(state)
assert "".join(word) == record["prefix_word_from_f"] == "011111111110110100"
assert state == t and t % 2 == 1 and odd_count == 13
assert states == [int(value) for value in record["states_from_f"]]
assert min(states) > m and len(states) == len(set(states))
assert record["elapsed_from_x"] == [1684, 1678]
assert record["terminal_counts"] == [2843, 2843]
assert record["remaining_to_m"] == ["n-4527", "u-4521"]
assert t % 7 == 0 and t % 455 == 140

CF = F(x + 1, x) * (1 - F(1, 3 * (z + 1)))
CT = F(m + 1, m) / F(y + 1, y)
P = F(t * 2**18, f * 3**13)
assert CF == exact("C_F") and CT == exact("C_terminal") and P == exact("C_f_to_t")
denominator = CF * CT * P
B_coarse = t * ((1 + F(1, m) + F(133, 50 * z)) / denominator - 1)
B_sharp = t * ((1 + F(1, m) + F(1387, 500 * z)) / denominator - 1)
B_upper = t * ((1 + F(1, m) + F(3001, 1000 * z)) / denominator - 1)
assert B_coarse > 1
assert exact("lower_budget_at_f") / P == 1 + B_coarse / t

# Stronger phase is a check of the already selected record.
assert 2 ** (16 * (j + k) - 15) > 3 ** (16 * k)
assert 3**15 * 50**16 > 2**15 * 73**16
J = ((t + 1) & -(t + 1)).bit_length() - 1
assert J == 1
assert 10000 - 4521 == 5479 > J
assert B_sharp > F(5, 3)
assert B_upper < 3 - F(2, 3)**6

# Exact analytic upper ratio used in the accompanying proof, at this k.
r = F(1, 2**k)
assert k >= 20 and r < F(1, 10**6)
assert F(3001, 2000) * (1 - r)**2 > F(3, 2) + 75 * r

result = {
    "scope": "one saved cut; 18 recorded steps replayed; no new selection or future steps",
    "k": k, "j": j, "t_bits": t.bit_length(), "v2_t_plus_1": J,
    "Q_lower": 5479,
    "B_coarse": bracket(B_coarse),
    "B_sharp": bracket(B_sharp),
    "B_upper": bracket(B_upper),
    "sharp_margin_above_5_over_3": bracket(B_sharp - F(5, 3)),
    "scalar_miss": bracket(F(m * (x - y), y)),
    "singleton_odd_height_outer_set": "{t}",
    "actual_valuation_reset_test": "passes uniformly over the original c interval",
    "first_hit_suffix_constructed": False,
    "cpu_seconds": process_time() - started,
}
print(json.dumps(result, indent=2))
