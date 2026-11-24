"""Fixed, preregistered MICA1/02 mechanism checks; not a trajectory search."""

from __future__ import annotations

import hashlib
import json
import platform
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ALIGNED_WORD = "10111110101101110111101001110110111111001111000101010001001110"


def rational(value: Fraction | int) -> dict[str, str]:
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def decimal(value: Fraction | int) -> Decimal:
    value = Fraction(value)
    return Decimal(value.numerator) / Decimal(value.denominator)


def v2(value: int) -> int:
    assert value > 0
    return (value & -value).bit_length() - 1


def factors(value: int) -> dict[int, int]:
    assert value > 0
    result = {}
    for prime in (2, 3):
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            result[prime] = exponent
    assert value <= 2**32, "Unanticipated factorization residual exceeds preregistered bound"
    prime = 5
    while prime * prime <= value:
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            result[prime] = exponent
        prime += 2
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


def rank(values: list[int]) -> tuple[int, list[int]]:
    vectors = [factors(value) for value in set(values)]
    primes = sorted({prime for vector in vectors for prime in vector})
    matrix = [[Fraction(vector.get(prime, 0)) for prime in primes] for vector in vectors]
    pivot_row = 0
    for column in range(len(primes)):
        pivot = next((i for i in range(pivot_row, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        scale = matrix[pivot_row][column]
        matrix[pivot_row] = [value / scale for value in matrix[pivot_row]]
        for i in range(pivot_row + 1, len(matrix)):
            scale = matrix[i][column]
            if scale:
                matrix[i] = [left - scale * right for left, right in zip(matrix[i], matrix[pivot_row])]
        pivot_row += 1
    return pivot_row, primes


def manifest() -> list[dict]:
    cases = []
    for repetitions in (2, 3, 5):
        for parameter in (1, 2):
            cases.append({
                "id": f"repeat_r{repetitions}_t{parameter}",
                "kind": "repetition", "r": repetitions, "parameter": parameter,
                "x": 2 + parameter * 4**repetitions,
                "n": 2 * repetitions, "expected_word": "01" * repetitions,
            })
    for n, a in ((8, 5), (65, 41), (485, 306)):
        for parameter in (1, 2, 3, 5):
            cases.append({
                "id": f"single_n{n}_a{a}_q{parameter}",
                "kind": "single_run", "a": a, "parameter": parameter,
                "x": 2**(n-a) * (2**a * parameter - 1),
                "n": n, "expected_word": "0" * (n-a) + "1" * a,
            })
    cases.append({"id": "aligned_41_40", "kind": "aligned", "x": 41, "n": 62,
                  "expected_word": ALIGNED_WORD})
    cases.extend([
        {"id": "fixed_point_exception", "kind": "cycle", "x": 2, "n": 4,
         "expected_word": "0101"},
        {"id": "partial_final_odd_run", "kind": "partial", "x": 7, "n": 2,
         "expected_word": "11"},
        {"id": "terminal_even_below_odd_minimum", "kind": "trailing", "x": 5, "n": 4,
         "expected_word": "1000"},
    ])
    assert len(cases) == 22
    assert sum(case["n"] for case in cases) == 2344
    assert max(case["n"] for case in cases) == 485
    return cases


def check(case: dict) -> dict:
    x, n = case["x"], case["n"]
    states = [x]
    bits = []
    numerator, multiplier, denominator = 0, 1, 1
    product = Fraction(1)
    for _ in range(n):
        value = states[-1]
        bit = value % 2
        bits.append(str(bit))
        if bit:
            product *= Fraction(3 * value + 1, 3 * value)
            numerator = 3 * numerator + denominator
            multiplier *= 3
            states.append((3 * value + 1) // 2)
        else:
            states.append(value // 2)
        denominator *= 2
    word = "".join(bits)
    assert word == case["expected_word"], "native word"
    y = states[-1]
    u = word.count("1")
    assert u >= 1
    assert multiplier == 3**u and denominator == 2**n
    assert multiplier * x + numerator == denominator * y, "affine endpoint"
    theta = Fraction(multiplier, denominator)
    correction = Fraction(y, x) / theta
    assert product == correction, "complete correction product"
    odds = [value for value, bit in zip(states[:-1], word) if bit == "1"]
    m = min(odds)
    runs = []
    index = 0
    while index < n:
        if word[index] == "0":
            index += 1
            continue
        start = index
        while index < n and word[index] == "1":
            index += 1
        odd_end = index
        while index < n and word[index] == "0":
            index += 1
        root = states[start]
        full_a = v2(root + 1)
        q = (root + 1) // 2**full_a
        observed_a = odd_end - start
        assert observed_a <= full_a
        assert 2**observed_a <= root + 1
        assert states[odd_end] + 1 == Fraction(3**observed_a * (root + 1), 2**observed_a)
        if odd_end < n:
            assert observed_a == full_a
        runs.append({"start": start, "root": str(root), "a_full": full_a,
                     "a_observed": observed_a, "q": str(q), "following_even": index-odd_end})
    joins = []
    for current, following in zip(runs, runs[1:]):
        a, q = current["a_full"], int(current["q"])
        d = current["following_even"]
        X, Z = 3**a * q, 2**d
        Y = 2**(d + following["a_full"]) * int(following["q"])
        assert current["a_observed"] == a
        assert d == v2(X - 1) and d >= 1
        assert (X - 1) // Z == int(following["root"])
        assert X + Z - Y == 1 and X >= 3 and Z >= 2
        assert all(value != 0 for value in (X, Z, -Y, X+Z, X-Y, Z-Y)), "nondegeneracy"
        p = 2 * X // 3 - 1
        assert p == states[current["start"] + a - 1]
        joins.append({"X": str(X), "Z": str(Z), "Y": str(Y), "reset_source": str(p)})
    distinct = len(set(odds)) == len(odds)
    if distinct:
        assert len({(j["X"], j["Z"], j["Y"]) for j in joins}) == len(joins)
    group_rank, group_primes = rank([2, 3] + [int(run["q"]) for run in runs])
    shifted_rank, shifted_primes = rank([2, 3] + [value + 1 for value in odds])
    assert group_rank == shifted_rank and group_primes == shifted_primes, "shifted group"
    assert any(run["root"] == str(m) for run in runs), "least odd source is a run root"
    c = min(Fraction(1), Fraction(y, x))
    result = {
        "id": case["id"], "kind": case["kind"], "status": "PASS",
        "x": str(x), "y": str(y), "n": n, "u": u, "word": word,
        "states": [str(value) for value in states],
        "numerator": str(numerator), "theta": rational(theta),
        "correction": rational(correction), "odd_minimum": str(m),
        "observed_minimum": str(min(states)),
        "all_states_above_two": min(states) > 2,
        "distinct_odd_sources": distinct,
        "s": len(runs), "runs": runs, "joins": joins,
        "shifted_rank": group_rank, "group_primes": group_primes,
        "relative_endpoint": rational(Fraction(y, x)), "diagnostic_c": rational(c),
    }
    with localcontext() as context:
        context.prec = 100
        ln2 = Decimal(2).ln()
        alpha = Decimal(3).ln() / ln2
        K1 = 2 * alpha / (alpha - 1)
        logheight = (decimal(Fraction(m + 1) / c)).ln() / ln2
        time_bound = K1 * alpha**len(runs) * logheight
        beta = decimal(Fraction(3*m + 1, m)).ln() / ln2
        strengthened = beta * (alpha**len(runs) - 1) / (alpha - 1) * logheight
        assert Decimal(n) <= time_bound + Decimal("1e-75")
        assert Decimal(n) <= strengthened + Decimal("1e-75")
        result["time_bound_diagnostic"] = str(+time_bound)
        result["odd_ledger_bound_diagnostic"] = str(+strengthened)
        if theta < 1:
            D = denominator - multiplier
            xi = Fraction(numerator, D)
            share = xi / x
            gap = abs(1 - share)
            g = 1 - theta
            lower = (1 - g / 4) / theta
            upper = (1 + g / 4) / theta
            assert abs(Fraction(x-y, 1) / g) == abs(x-xi)
            assert correction == 1 + g / theta * share
            assert (gap <= Fraction(1, 4)) == (lower <= correction <= upper)
            dlog = Decimal(n) * ln2 - Decimal(u) * Decimal(3).ln()
            sigma = min(Fraction(1), share)
            minimum_cap = Decimal(u) / (3 * decimal(sigma) * dlog)
            assert Decimal(m) < minimum_cap
            substituted = K1 * alpha**len(runs) * (
                (1 + minimum_cap) / decimal(c)).ln() / ln2
            assert Decimal(n) < substituted
            result.update({
                "D": str(D), "xi": rational(xi), "root_share": rational(share),
                "absolute_gap": rational(abs(x-xi)), "relative_gap": rational(gap),
                "lower_quarter": rational(lower), "upper_quarter": rational(upper),
                "passes_lower_quarter": correction >= lower,
                "passes_upper_quarter": correction <= upper,
                "nonzero_miss": x != y,
                "detuning_log_diagnostic": str(+dlog),
                "minimum_cap_diagnostic": str(+minimum_cap),
                "root_share_bound_diagnostic": str(+substituted),
            })
    if case["kind"] == "repetition":
        r, parameter = case["r"], case["parameter"]
        assert y == 2 + parameter * 3**r
        assert numerator == 2 * (4**r - 3**r)
        assert m == 1 + 2 * parameter * 3**(r-1)
        assert xi == 2 and gap == Fraction(parameter * 4**r, 2 + parameter * 4**r)
        assert gap >= Fraction(2**(2*r-1), 1 + 2**(2*r-1))
        assert result["all_states_above_two"]
        assert result["passes_upper_quarter"] and not result["passes_lower_quarter"]
        for j in range(r + 1):
            assert states[2*j] == 2 + parameter * 3**j * 4**(r-j)
    elif case["kind"] == "single_run":
        a, parameter = case["a"], case["parameter"]
        b = n - a
        assert y == 3**a * parameter - 1 and m == 2**a * parameter - 1
        assert numerator == 2**b * (3**a - 2**a)
        assert states[b] == m and len(runs) == 1 and not joins
        assert group_rank <= 3 and result["all_states_above_two"]
        assert share <= theta / (g * (2**a - 1))
        assert result["passes_upper_quarter"] and not result["passes_lower_quarter"]
        assert distinct and y < x
    elif case["kind"] == "aligned":
        assert y == 40 and u == 39 and m == 23 and states.index(m) == 58
        assert result["all_states_above_two"] and distinct
        assert Fraction(0) < gap <= Fraction(1, 4)
        assert states[48:53] == [866, 433, 650, 325, 488]
        assert word[48:52] == "0101"
        result["local_packet"] = {"times": [48, 52], "word": "0101",
                                  "x": 866, "y": 488, "xi": 2,
                                  "relative_gap": rational(Fraction(432, 433))}
    elif case["kind"] == "cycle":
        assert y == x == 2 and xi == x and gap == 0 and not distinct
        assert correction == 1 / theta
        result["repetition_fixed_point_exception"] = True
    elif case["kind"] == "partial":
        assert runs[-1]["a_observed"] == 2 and runs[-1]["a_full"] == 3
        assert theta > 1
    elif case["kind"] == "trailing":
        assert m == 5 and min(states) == y == 1
        assert runs[-1]["following_even"] == 3
    return result


def main() -> None:
    cases = manifest()
    results = []
    for case in cases:
        try:
            results.append(check(case))
        except Exception as error:
            failure = {"id": case["id"], "status": "FAIL", "error": repr(error)}
            (ROOT / "checks.jsonl").write_text(
                "".join(json.dumps(item, sort_keys=True) + "\n" for item in results + [failure]))
            raise
    output = "".join(json.dumps(item, sort_keys=True) + "\n" for item in results)
    assert len(output.encode()) < 2_000_000
    (ROOT / "checks.jsonl").write_text(output)
    summary = {
        "status": "PASS", "fixture_count": len(results),
        "observed_steps": sum(case["n"] for case in cases),
        "max_observed_steps": max(case["n"] for case in cases),
        "python": sys.version, "platform": platform.platform(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checks_sha256": hashlib.sha256(output.encode()).hexdigest(),
        "exact_arithmetic": "integers and fractions; rank by rational row reduction",
        "diagnostics_only": "100-digit Decimal logarithmic inequalities",
        "scope": "22 preregistered fixtures, no search and no theorem coverage",
        "results": [{key: item[key] for key in (
            "id", "status", "n", "u", "s", "shifted_rank", "distinct_odd_sources")}
            for item in results],
    }
    (ROOT / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
