"""One fixed exact-rational certificate for M10.5's numerical root premise.

For a > 1, S_a < log((a+1)/(a-1)) < S_a + R_a, where S_a is
the first N terms of the positive atanh series and R_a its geometric
tail upper. This computes two fixed sums, not a root/word/phase search.
"""

from fractions import Fraction
import json
import sys


N = 96
U = 137528045312
N_EXP = 217976794617
X0 = 2**74 + 3


def log_bounds(a):
    partial = 2 * sum(
        (Fraction(1, (2*k + 1) * a**(2*k + 1)) for k in range(N)),
        Fraction(0),
    )
    tail = Fraction(2*a*a, (2*N + 1) * (a*a - 1) * a**(2*N + 1))
    return partial, partial + tail


ln2_lo, ln2_hi = log_bounds(3)
ln3_lo, ln3_hi = log_bounds(2)
tau_lo = N_EXP * ln2_lo - U * ln3_hi
tau_hi = N_EXP * ln2_hi - U * ln3_lo
dyadic_lower = (tau_lo * 2**60).__floor__()
dyadic_upper = (tau_hi * 2**60).__ceil__()

checks = {
    "positive_interval": 0 < tau_lo < tau_hi,
    "log_lambda_lower_above_2^-44": tau_lo > Fraction(1, 2**44),
    "specified_root_is_odd_and_in_envelope": X0 % 2 == 1 and 2**71 + 3 <= X0 < 2**75,
    "specified_root_log_lower_above_2^30": X0 * tau_lo > 2**30,
    "dyadic_lower_certificate": Fraction(dyadic_lower, 2**60) < tau_lo,
    "dyadic_upper_certificate": tau_hi < Fraction(dyadic_upper, 2**60),
    "reported_dyadic_lower_suffices": dyadic_lower > 2**16,
}
result = {
    "status": "PASS" if all(checks.values()) else "FAIL",
    "domain": {"terms_per_log": N, "logs": [2, 3], "u": U, "n": N_EXP, "root": X0},
    "exact_rational_log_lambda_bounds": {"lower": str(tau_lo), "upper": str(tau_hi)},
    "strict_dyadic_log_lambda_bounds": {
        "lower_numerator": dyadic_lower,
        "upper_numerator": dyadic_upper,
        "common_denominator": 2**60,
    },
    "checks": checks,
    "scope": "For positive tau=log(Lambda), delta=exp(tau)-1>tau. This certifies only the displayed numerical root premise; no finer head license, source code, ARR, genealogy or cycle is tested.",
}
print(json.dumps(result, indent=2))
sys.exit(0 if all(checks.values()) else 1)
