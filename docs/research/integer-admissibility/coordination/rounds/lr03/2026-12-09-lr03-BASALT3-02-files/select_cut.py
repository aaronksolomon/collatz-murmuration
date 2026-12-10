"""Select one original miss-25 cut under BASALT3/02's published limits."""
import json
import time
import sys

sys.set_int_max_str_digits(0)
from fractions import Fraction as F


def rational(value):
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def main():
    started = time.process_time()
    counts = {"scalar_indices": 0, "high_phase": 0, "residue_pass": 0,
              "native_prefixes": 0, "budget_failures": 0, "survival_failures": 0}
    selected = None
    for k in range(1021, 8192, 2):
        if time.process_time() - started > 19:
            break
        counts["scalar_indices"] += 1
        power = 3**k
        j = power.bit_length() - k
        if 1 << (8 * (j + k) - 7) < power**8:
            continue
        counts["high_phase"] += 1
        modulus = 1 << j
        low = 1 + (power + modulus - 1) // modulus
        residue = 1 if j % 2 else 19
        a = low + (residue - low) % 24
        assert modulus <= a * modulus - power <= 25 * modulus
        if pow(3, j + 1, 128) * a % 128 != 121:
            continue
        counts["residue_pass"] += 1
        m, x, y = (1 << k) - 1, modulus * a - 1, power - 1
        z = 3**j * a - 1
        f = (3 * z + 2) // 4
        state, q = f, 0
        states, bits = [f], []
        for step in range(48):
            if step >= 16 and state % 2:
                break
            bit = state % 2
            bits.append(str(bit))
            q += bit
            state = (3 * state + 1) // 2 if bit else state // 2
            states.append(state)
        counts["native_prefixes"] += 1
        if state % 2 == 0 or min(states) <= m:
            counts["survival_failures"] += 1
            continue
        d = len(bits)
        cf = (1 + F(1, x)) * (1 - F(1, 3 * (z + 1)))
        ct = (1 + F(1, m)) / (1 + F(1, y))
        spent = F(state * (1 << d), f * 3**q)
        lower = (1 + F(1, m) + F(133, 50 * z)) / (cf * ct)
        forecast = spent * (1 + F(1, state))
        if forecast > lower:
            counts["budget_failures"] += 1
            continue
        selected = {
            "k": k, "j": j, "a": str(a), "m": str(m), "x": str(x), "y": str(y),
            "z": str(z), "f": str(f), "t": str(state), "prefix_word_from_f": "".join(bits),
            "states_from_f": list(map(str, states)), "d_from_f": d, "odds_from_f": q,
            "elapsed_from_x": [j + 2 + d, j + 1 + q], "terminal_counts": [k, k],
            "remaining_to_m": [f"n-{k+j+2+d}", f"u-{k+j+1+q}"],
            "C_F": rational(cf), "C_terminal": rational(ct), "C_f_to_t": rational(spent),
            "lower_budget_at_f": rational(lower), "infinite_forecast_at_f": rational(forecast),
            "forward_residues": {str(mod): state % mod for mod in (7,455)},
            "all_observed_states_above_m": True, "source_distinct": len(set(states)) == len(states),
            "actual_complete_parent": False,
        }
        break
    print(json.dumps({"counts": counts, "selected": selected,
                      "cpu_seconds": time.process_time() - started}, indent=2))


if __name__ == "__main__":
    main()
