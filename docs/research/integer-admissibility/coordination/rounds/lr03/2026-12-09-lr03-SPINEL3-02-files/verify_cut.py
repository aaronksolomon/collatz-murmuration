"""Check the single frozen BASALT3/02 record and SPINEL3/02 constants."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys
import time

sys.set_int_max_str_digits(0)
EXPECTED_BLOB = "5c5c152b295fc38b56245fd195c642615536302e"


def main():
    started = time.process_time()
    checks = []

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        if time.process_time() - started > 10:
            raise RuntimeError("Preregistered 10-second CPU limit exceeded")
        checks.append(name)

    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 verify_cut.py PATH_TO_FROZEN_CUT_JSON")
    data = Path(sys.argv[1]).read_bytes()
    check("input size within 192 KiB", len(data) <= 192 * 1024)
    blob = hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\0" + data
    ).hexdigest()
    check("exact frozen input Git blob", blob == EXPECTED_BLOB)
    record = json.loads(data)
    s = record["selected"]
    k, j = s["k"], s["j"]
    a, m, x, y, z, f, t = (
        int(s[name]) for name in ("a", "m", "x", "y", "z", "f", "t")
    )
    check("selected fixed k and j", (k, j) == (2843, 1664))
    check("exact ceil logarithm for j", j == (3**k).bit_length() - k)
    check("original parameter identities", (
        m == 2**k - 1 and y == 3**k - 1
        and x == 2**j * a - 1 and z == 3**j * a - 1
        and 4 * f == 3 * z + 2
    ))
    check("original residue classes", a % 2 == 1 and a % 3 == 1
          and (z + 1) % 8 == 3)
    miss_numerator = 2**j * a - 3**k
    check("original miss from 1 through 25",
          2**j <= miss_numerator <= 25 * 2**j)
    check("exact high-phase gate", 2**(8 * (j + k) - 7) >= 3**(8 * k))
    check("four-odd residue gate", pow(3, j + 1, 128) * a % 128 == 121)
    check("initial segment above minimum", x > m and z // 2 > m and f > m)

    word = s["prefix_word_from_f"]
    states = list(map(int, s["states_from_f"]))
    check("fixed saved word and counts",
          word == "011111111110110100" and len(word) == 18
          and word.count("1") == 13
          and s["d_from_f"] == 18 and s["odds_from_f"] == 13)
    check("saved trace shape", len(states) == 19 and states[0] == f
          and states[-1] == t)
    transitions_ok = True
    for i, bit in enumerate(word):
        current = states[i]
        expected = (3 * current + 1) // 2 if current % 2 else current // 2
        transitions_ok &= int(bit) == current % 2 and states[i + 1] == expected
    check("all eighteen saved transitions", transitions_ok)
    check("saved sources distinct and above minimum",
          min(states) > m and len(set(states)) == len(states))
    check("record guards correctly labeled", s["all_observed_states_above_m"]
          and s["source_distinct"] and not s["actual_complete_parent"])
    check("shared physical and odd inventories",
          s["elapsed_from_x"] == [1684, 1678]
          and s["terminal_counts"] == [2843, 2843]
          and s["remaining_to_m"] == ["n-4527", "u-4521"])
    check("recorded ordinary residues",
          s["forward_residues"] == {"7": t % 7, "455": t % 455}
          and (t % 7, t % 455) == (0, 140))

    def saved_fraction(name):
        value = s[name]
        return F(int(value["numerator"]), int(value["denominator"]))

    cf = (1 + F(1, x)) * (1 - F(1, 3 * (z + 1)))
    ct = (1 + F(1, m)) / (1 + F(1, y))
    multiplier = F(2**18, 3**13)
    spent = multiplier * t / f
    lower = (1 + F(1, m) + F(133, 50 * z)) / (cf * ct)
    forecast = spent * (1 + F(1, t))
    check("five saved exact products", all([
        cf == saved_fraction("C_F"),
        ct == saved_fraction("C_terminal"),
        spent == saved_fraction("C_f_to_t"),
        lower == saved_fraction("lower_budget_at_f"),
        forecast == saved_fraction("infinite_forecast_at_f"),
    ]))
    check("previous cut forecast genuinely passes", forecast <= lower)

    odd_count = 0
    even_positions = []
    forecast_constant = F(1)
    for i, bit in enumerate(word):
        if bit == "0":
            even_positions.append(i)
            forecast_constant += F(2**i, 3**odd_count)
        else:
            odd_count += 1
    check("ordered even charges",
          even_positions == [0, 11, 14, 16, 17] and odd_count == 13)
    h18 = f * (spent - 1) + multiplier
    check("exact H18 and M18",
          h18 == forecast_constant == F(3489702, 1594323)
          and multiplier == F(262144, 1594323))
    check("cut residue forces valuation three", t % 16 == 13
          and (3 * t + 1) % 16 == 8)
    forced_states = [t]
    forced_word = ""
    for _ in range(3):
        value = forced_states[-1]
        forced_word += str(value % 2)
        forced_states.append((3 * value + 1) // 2 if value % 2 else value // 2)
    w = forced_states[-1]
    check("exact next three forced transitions", forced_word == "100"
          and w == (3 * t + 1) // 8 and w % 2 == 1)
    check("forced segment remains above minimum", min(forced_states) > m)

    h21 = h18 + 2 * multiplier
    spent21 = F(w * 2**21, f * 3**14)
    check("same cost at advanced cut",
          h21 == F(4013990, 1594323)
          and f * (spent21 - 1) + F(2**21, 3**14) == h21)
    coarse_error = F(120, 2**k) + F(300, 2**(k // 2))
    check("finite cap error strictly below bound",
          coarse_error < F(1, 2**1400) < F(1, 2000))
    check("logarithm enclosure constants", 3**2 > 2**3 and 3**5 < 2**8)
    cap_f_upper = F(5, 2) + F(1, 2000)
    cap_t_upper = 1 + (cap_f_upper - h18) / multiplier
    threshold_margin = h18 + F(19, 10) * multiplier - F(5, 2)
    check("remaining cap below 29 over 10",
          threshold_margin == F(19681, 15943230) > F(1, 2000)
          and cap_t_upper < F(29, 10))
    ratio = F(2, 3)
    check("complete odd-height singleton threshold", ratio**6 < F(1, 10))
    lower_t_q10 = 3 - 4 * ratio**10
    check("forced continuation overspends at ten remaining odds",
          lower_t_q10 > F(29, 10) > cap_t_upper)
    lower_f_q9 = h21 - 4 * multiplier * ratio**9
    q9_margin = lower_f_q9 - F(5, 2)
    check("independent nine-odd rational cross-check",
          q9_margin == F(35690471, 62762119218) > F(1, 2000))
    check("published row rule supplies odd inventory", 10000 - 4521 == 5479
          and 5479 >= 10)

    result = {
        "status": "PASS",
        "input_git_blob": blob,
        "input_sha256": hashlib.sha256(data).hexdigest(),
        "input_bytes": len(data),
        "python": sys.version.split()[0],
        "records_checked": 1,
        "saved_transitions_checked": 18,
        "new_forced_transitions_checked": 3,
        "complete_parent_asserted": False,
        "k": k,
        "j": j,
        "remaining_odd_count_lower_bound": 5479,
        "word_from_f": word,
        "forced_word_from_t": forced_word,
        "t_mod_16": t % 16,
        "H18": str(h18),
        "M18": str(multiplier),
        "H21": str(h21),
        "t_scaled_cap_strict_upper_bound": str(cap_t_upper),
        "t_scaled_cost_lower_bound_at_Q10": str(lower_t_q10),
        "f_scaled_excess_over_5_2_at_Q9": str(q9_margin),
        "checks_passed": len(checks),
        "checks": checks,
        "cpu_seconds": time.process_time() - started,
    }
    output = json.dumps(result, indent=2) + "\n"
    if len(output.encode("utf-8")) > 8 * 1024:
        raise RuntimeError("Preregistered output limit exceeded")
    print(output, end="")


if __name__ == "__main__":
    main()
