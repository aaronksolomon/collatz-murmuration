"""Exact, preregistered partial-connector tests for BASALT3/01 section 8."""
import json
from fractions import Fraction as F


def shortcut(value):
    return (3 * value + 1) // 2 if value % 2 else value // 2


def odd_part(value):
    return value // (value & -value)


def check(k, j, a, power):
    m = (1 << k) - 1
    x = (1 << j) * a - 1
    y = power - 1
    z = 3**j * a - 1
    f = (3 * z + 2) // 4
    forward = (1 + F(1, x)) * (1 - F(1, 3 * (z + 1)))
    terminal = (1 + F(1, m)) / (1 + F(1, y))
    inverse_upper = 1 / (1 - F(5, 96 * (z + 1)))
    lower = (1 + F(1, m) + F(133, 50 * z)) / (forward * terminal * inverse_upper)
    upper = (1 + F(1, m) + F(3001, 1000 * z)) / (forward * terminal)
    future_eight = 1 - F(2, 3)**8
    first_odd = odd_part(f)
    assert first_odd == f // 2 and first_odd % 16 == 15
    state, spent, odds = f, F(1), 0
    result = {
        "k": k,
        "j": j,
        "a_mod_128": a % 128,
        "initial_odd_run": ((first_odd + 1) & -(first_odd + 1)).bit_length() - 1,
        "initial_infinite_all_odd_forecast_fits_lower": 1 + F(1, first_odd) <= lower,
    }
    for elapsed in range(97):
        forecast = spent * (1 + future_eight / odd_part(state))
        if forecast > upper:
            # The reported integer certifies a rational lower bound on excess.
            scaled = (forecast - upper) * z * 10**6
            result.update(deciding_cut=elapsed, odds_elapsed=odds,
                          scaled_excess_floor=scaled.numerator // scaled.denominator)
            break
        if elapsed == 96:
            result.update(deciding_cut=None, odds_elapsed=odds)
            break
        if state % 2:
            spent *= 1 + F(1, 3 * state)
            odds += 1
        state = shortcut(state)
    return result


def main():
    selected = []
    tested = high_phase = 0
    for k in range(31, 4096, 2):
        tested += 1
        power = 3**k
        j = power.bit_length() - k
        if 1 << (8 * (j + k) - 7) < power**8:
            continue
        high_phase += 1
        modulus = 1 << j
        lower_integer = 1 + (power + modulus - 1) // modulus
        residue = 1 if j % 2 else 19
        a = lower_integer + (residue - lower_integer) % 24
        assert modulus <= a * modulus - power <= 25 * modulus
        if pow(3, j + 1, 128) * a % 128 != 121:
            continue
        selected.append(check(k, j, a, power))
        if len(selected) == 3:
            break
    print(json.dumps({"scalar_indices_tested": tested, "high_phase_indices": high_phase,
                      "records": selected}, indent=2))


if __name__ == "__main__":
    main()
