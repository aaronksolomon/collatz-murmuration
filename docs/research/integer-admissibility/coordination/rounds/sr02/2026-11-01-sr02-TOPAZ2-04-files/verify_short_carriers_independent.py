#!/usr/bin/env python3
"""Independent rational-log verification of the fixed TOPAZ2/04 predicate.

The author inspected the primary code before writing this separate method.
This program never reads primary output and uses a direct count scan with
outward-rounded atanh intervals, rather than exponentiating the capacity.
No trajectory or parity-word enumeration is performed.
"""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import time

resource.setrlimit(resource.RLIMIT_CPU, (15, 20))
resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
start = time.monotonic()
here = Path(__file__).resolve().parent
input_bytes = (here / "short_carrier_inputs.json").read_bytes()
config = json.loads(input_bytes)
n, u, cutoff = 10456, 6597, 32
fixed_heights = [605, 2111, 68059, 100000, 500000, 930707, 933143, 960407]
assert config["row"] == {"n": n, "u": u, "z": 3859}
assert config["cutoff"] == cutoff
assert config["minimum_heights"] == fixed_heights
assert config["log_series_terms"] == 4
assert config["display_decimal_places"] == 24

# Fixed in this independent implementation: never increased after ambiguity.
precision_bits = 128
series_terms = 8
binary_scale = 1 << precision_bits

def log_ratio_interval(p, q):
    """Strict enclosing bounds on log(p/q), using p>q>0."""
    assert p > q > 0
    numerator, denominator = p - q, p + q
    scaled_floor = numerator * binary_scale // denominator
    # The chosen upper endpoint is strictly above the exact atanh argument.
    lo_t = Fraction(scaled_floor, binary_scale)
    hi_t = Fraction(scaled_floor + 1, binary_scale)
    assert 0 < lo_t < hi_t < 1
    exact_t = Fraction(numerator, denominator)
    assert lo_t <= exact_t < hi_t
    lower = Fraction(0)
    upper_partial = Fraction(0)
    for k in range(series_terms):
        degree = 2 * k + 1
        lower += 2 * lo_t ** degree / degree
        upper_partial += 2 * hi_t ** degree / degree
    degree = 2 * series_terms + 1
    upper = upper_partial + 2 * hi_t ** degree / (degree * (1 - hi_t * hi_t))
    # Positivity makes the finite lower sum strictly smaller than the log;
    # the geometric tail overestimate makes the upper bound strict.
    assert 0 < lower < upper
    return lower, upper

def interval_record(interval):
    lo, hi = interval
    return {
        "lower_numerator": str(lo.numerator),
        "lower_denominator": str(lo.denominator),
        "upper_numerator": str(hi.numerator),
        "upper_denominator": str(hi.denominator),
        "bounds_are_strict": True,
    }

demand = log_ratio_interval(2 ** n, 3 ** u)
long_den = 3 ** 16
long_interval = log_ratio_interval(long_den + 2, long_den)
assert 38 * long_den < 2 * (2 ** 32 - 38)
rows = []
for m in fixed_heights:
    short_interval = log_ratio_interval(11 * m + 38, 11 * m)
    # This is sufficient even when one long slot is lost as s increases.
    assert short_interval[0] > long_interval[1]
    transcript = []
    first = None
    below_record = None
    for s in range(n + 1):
        ell = (n - s) // cutoff
        cap_lower = s * short_interval[0] + ell * long_interval[0]
        cap_upper = s * short_interval[1] + ell * long_interval[1]
        if cap_upper <= demand[0]:
            transcript.append(f"{s}:excluded\n")
            below_record = {
                "short_count": s,
                "long_slots": ell,
                "positive_separation": interval_record(
                    (demand[0] - cap_upper, demand[1] - cap_lower)
                ),
            }
        elif cap_lower > demand[1]:
            transcript.append(f"{s}:unexcluded\n")
            first = s
            above_record = {
                "short_count": s,
                "long_slots": ell,
                "positive_separation": interval_record(
                    (cap_lower - demand[1], cap_upper - demand[0])
                ),
            }
            break
        else:
            raise ArithmeticError(
                f"Fixed 128-bit/eight-term intervals do not decide m={m}, s={s}; "
                "no automatic precision increase or domain extension."
            )
    assert first is not None and first > 0
    assert below_record["short_count"] == first - 1
    rows.append({
        "minimum_height": m,
        "necessary_short_fragments": first,
        "largest_excluded_short_count": first - 1,
        "long_slots_at_excluded_count": below_record["long_slots"],
        "long_slots_at_first_unexcluded_count": above_record["long_slots"],
        "direct_scan_counts_checked": first + 1,
        "direct_scan_transcript_sha256": hashlib.sha256(
            "".join(transcript).encode("ascii")
        ).hexdigest(),
        "last_excluded_certificate": below_record,
        "first_unexcluded_certificate": above_record,
        "short_capacity_strict_log_interval": interval_record(short_interval),
    })

decimal_scale = 10 ** config["display_decimal_places"]
floor_scaled = demand[0].numerator * decimal_scale // demand[0].denominator
ceil_scaled = -((-demand[1].numerator * decimal_scale) // demand[1].denominator)
assert Fraction(floor_scaled, decimal_scale) < demand[0]
assert demand[1] < Fraction(ceil_scaled, decimal_scale)

result = {
    "status": "PASS",
    "scope": "Same fixed row, cutoff, eight heights and scalar predicate as preregistration; independently implemented rational-log direct scan.",
    "independence": "Primary implementation was inspected; no primary output is read. Different exact method and direct count scan.",
    "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
    "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "row": config["row"],
    "cutoff": cutoff,
    "fixed_precision_bits": precision_bits,
    "fixed_atanh_terms": series_terms,
    "demand_E_strict_interval": {
        "lower_integer": floor_scaled,
        "upper_integer": ceil_scaled,
        "denominator": decimal_scale,
    },
    "exact_demand_log_bounds": interval_record(demand),
    "exact_long_capacity_log_bounds": interval_record(long_interval),
    "results": rows,
    "native_transitions_executed": 0,
    "words_enumerated": 0,
    "censoring": "None on PASS; ambiguity, timeout or resource failure ends the fixed run.",
    "elapsed_seconds": time.monotonic() - start,
}
print(json.dumps(result, indent=2, sort_keys=True))

