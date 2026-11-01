#!/usr/bin/env python3
"""Fixed, preregistered exact arithmetic for TOPAZ2/04; not a cycle search."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import time

resource.setrlimit(resource.RLIMIT_CPU, (15, 20))
resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
started = time.monotonic()
here = Path(__file__).resolve().parent
input_path = here / "short_carrier_inputs.json"
raw = input_path.read_bytes()
config = json.loads(raw)
assert config["row"] == {"n": 10456, "u": 6597, "z": 3859}
assert config["cutoff"] == 32
assert config["minimum_heights"] == [605, 2111, 68059, 100000, 500000, 930707, 933143, 960407]
assert config["log_series_terms"] == 4
assert config["display_decimal_places"] == 24
n, u, cutoff = 10456, 6597, 32
two_n, three_u = 1 << n, 3 ** u
assert two_n > three_u
long_den = 3 ** 16
long_num = long_den + 2
assert 38 * long_den < 2 * ((1 << 32) - 38)

def signed_hash(value):
    sign = "+" if value > 0 else "-" if value < 0 else "0"
    magnitude = abs(value)
    data = magnitude.to_bytes((magnitude.bit_length() + 7) // 8, "big")
    return {"sign": sign, "bits": magnitude.bit_length(), "sha256_magnitude_big_endian": hashlib.sha256(data).hexdigest()}

def compare_capacity(m, short_count):
    long_count = (n - short_count) // cutoff
    # Compare (1+38/(11m))^s (1+2/3^16)^ell with 2^n/3^u.
    numerator = (11 * m + 38) ** short_count * long_num ** long_count
    denominator = (11 * m) ** short_count * long_den ** long_count
    delta = numerator * three_u - denominator * two_n
    return delta, long_count

results = []
for m in config["minimum_heights"]:
    assert m >= 605
    # Capacity is strictly increasing in s, even at a lost long-fragment slot.
    assert 38 * long_den > 22 * m
    lo, hi = 0, n
    assert compare_capacity(m, lo)[0] <= 0
    assert compare_capacity(m, hi)[0] > 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if compare_capacity(m, mid)[0] <= 0:
            lo = mid
        else:
            hi = mid
    below, ell_below = compare_capacity(m, hi - 1)
    above, ell_above = compare_capacity(m, hi)
    assert below <= 0 < above
    results.append({
        "minimum_height": m,
        "necessary_short_fragments": hi,
        "largest_excluded_short_count": hi - 1,
        "long_slots_at_excluded_count": ell_below,
        "long_slots_at_first_unexcluded_count": ell_above,
        "excluded_comparison": signed_hash(below),
        "first_unexcluded_comparison": signed_hash(above),
        "interpretation": "Necessary bound only; the first unexcluded count is not an attained native cycle or jointly feasible length allocation."
    })

# Rational atanh bounds are used only to display the fixed demand, never to decide a count.
t = Fraction(two_n - three_u, two_n + three_u)
lower = sum((2 * t ** (2 * k + 1) / (2 * k + 1) for k in range(4)), Fraction())
upper = lower + 2 * t ** 9 / (9 * (1 - t * t))
scale = 10 ** 24
floor_scaled = lower.numerator * scale // lower.denominator
ceil_scaled = (upper.numerator * scale + upper.denominator - 1) // upper.denominator
assert Fraction(floor_scaled, scale) < lower < upper < Fraction(ceil_scaled, scale)
output = {
    "status": "PASS",
    "scope": config["purpose"],
    "input_sha256": hashlib.sha256(raw).hexdigest(),
    "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "row": config["row"],
    "cutoff": cutoff,
    "demand_E_strict_interval": {"lower_integer": floor_scaled, "upper_integer": ceil_scaled, "denominator": scale},
    "long_capacity_base": {"numerator": long_num, "denominator": long_den},
    "A_long_base_le_B_long_base": True,
    "results": results,
    "native_transitions_executed": 0,
    "words_enumerated": 0,
    "censoring": "None if PASS is reached; timeout or memory failure is a failed fixed run, not authority to enlarge the domain.",
    "elapsed_seconds": time.monotonic() - started
}
print(json.dumps(output, indent=2, sort_keys=True))
