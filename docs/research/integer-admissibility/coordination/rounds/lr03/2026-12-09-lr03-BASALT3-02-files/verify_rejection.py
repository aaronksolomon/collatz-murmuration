"""Verify SPINEL3's same-cut exclusion using BASALT3's exact upper cap."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from time import process_time

sys.set_int_max_str_digits(0)
started = process_time()
rec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["selected"]
k, j = rec["k"], rec["j"]
m, z, t = (int(rec[key]) for key in ("m", "z", "t"))

def exact(key):
    value = rec[key]
    return F(int(value["numerator"]), int(value["denominator"]))

def pair(value):
    return {"numerator": value.numerator, "denominator": value.denominator}

def bracket(value):
    unit = 10**12
    lo = value.numerator * unit // value.denominator
    assert F(lo, unit) < value < F(lo + 1, unit)
    return {"lower_numerator": lo, "upper_numerator": lo + 1,
            "denominator": unit, "strict": True}

assert (k, j) == (2843, 1664)
assert t % 16 == 13
v2 = ((3 * t + 1) & -(3 * t + 1)).bit_length() - 1
assert v2 == 3
w = (3 * t + 1) // 8
assert w % 2 == 1 and w > m
spent = exact("C_F") * exact("C_terminal") * exact("C_f_to_t")
B_upper = t * ((1 + F(1, m) + F(3001, 1000 * z)) / spent - 1)

# Q=10 is a sufficient boundary; the lower bound increases with Q.
Q0 = 10
r = F(2, 3)
lower = 3 - 4 * r**Q0
prefix_and_future = (1 + F(1, 3 * t)) * (1 + (1 - r**(Q0 - 1)) / w)
assert t * (prefix_and_future - 1) == lower
assert 5479 >= Q0
assert B_upper < F(2897053689003, 10**12) < F(29, 10) < lower

# Mandatory positive control retains its actual one-halving gap and final divisions.
control_s, control_w, control_Q = 881, 661, 2
assert 3 * control_s + 1 == 4 * control_w
control_product = (1 + F(1, 3 * control_s)) * (
    1 + (1 - r**(control_Q - 1)) / control_w
)
assert control_product == F(7936, 7929)
control_cost = control_s * (control_product - 1)
assert control_cost == F(7, 9)
assert control_cost == 1 + r - 2 * r**control_Q

result = {
    "scope": "same k2843 record; exact residue and universal suffix-cost inequality",
    "t_mod_16": t % 16,
    "v2_3t_plus_1": v2,
    "forced_physical_prefix": "100",
    "forced_prefix_counts": [3, 1],
    "Q_threshold": Q0,
    "row_Q_lower": 5479,
    "lower_cost_at_Q_threshold": pair(lower),
    "uniform_upper_cost_bracket": bracket(B_upper),
    "strict_gap_at_Q_threshold": bracket(lower - B_upper),
    "positive_control_actual_product": pair(control_product),
    "positive_control_cost": pair(control_cost),
    "complete_affordable_odd_start_set": "empty, using the published singleton bound",
    "cpu_seconds": process_time() - started,
}
print(json.dumps(result, indent=2))
