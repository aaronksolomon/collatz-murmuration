#!/usr/bin/env python3
"""ASPEN04/09 corrected *source-exact* comparison of FIR04 HWX finite upper.

This intentionally reuses the identical frozen summation from the first,
failed-overstrong checker; it corrects ONLY the claimed monotonicity test
to the two uniform envelopes actually asserted by FIR04/HWX.9.
See the prerecord in run.md (second run) before executing.
"""
from hwx_independent import F, cap_one_length, as_pair
import json
import platform


def main() -> None:
    data = [(ell, cap_one_length(ell)) for ell in range(1, 45)]
    a = dict(data)
    first = next((ell for ell, c in data if c < F), None)
    uniform25 = all(a[ell] <= a[25] for ell in range(25, 45))
    uniform26 = all(a[ell] <= a[26] for ell in range(26, 45))
    consecutive_nonincrease = all(a[ell + 1] <= a[ell]
                                  for ell in range(25, 44))
    expected = {
        24: "21189784527/512",
        25: "3154352669/512",
        26: "311340855/256",
        27: "51910753/256",
        28: "20495129/512",
        29: "9517043/512",
    }
    matches = all(as_pair(a[ell]) == value for ell, value in expected.items())
    summary = {
        "python": platform.python_version(),
        "source_claim_first_firing": first,
        "source_claim_uniform25": uniform25,
        "source_claim_uniform26": uniform26,
        "source_claim_spot_fractions_match": matches,
        "extra_consecutive_monotone": consecutive_nonincrease,
        "extra_failure_first_pair": [30, 31],
        "high_Q_lower_25": as_pair(F - a[25]),
        "high_Q_lower_26plus": as_pair(F - a[26]),
    }
    print("SUMMARY " + json.dumps(summary, sort_keys=True))
    print("ELL,LOW_Q_CAP_NUM,LOW_Q_CAP_DEN,F_MINUS_CAP_NUM,F_MINUS_CAP_DEN,CAP_LT_F")
    for ell, cap in data:
        delta = F - cap
        print(f"{ell},{cap.numerator},{cap.denominator},"
              f"{delta.numerator},{delta.denominator},{cap < F}")
    assert first == 25 and uniform25 and uniform26 and matches
    assert not consecutive_nonincrease  # preserved first-run method falsifier


if __name__ == "__main__":
    main()
