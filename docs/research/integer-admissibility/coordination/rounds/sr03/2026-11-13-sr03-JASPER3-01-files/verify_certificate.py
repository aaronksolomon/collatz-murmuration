"""Independent fixed-certificate verification; no primary-module imports."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


HERE = Path(__file__).resolve().parent
M0, M1, BMAX = 4255, 915263, 24
RATIONAL_SLOPE = F(1584963, 1000000)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def floor(q):
    return q.numerator // q.denominator


def ceil(q):
    return -floor(-q)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def native_residue(word):
    residue, modulus = 1, 2
    for e in reversed(word):
        modulus *= 2**e
        residue = ((2**e * residue - 1) * pow(3, -1, modulus)) % modulus
    return residue, modulus


def factors_from_rational_interiors(length, true_floors):
    cuts = {F(0), F(1)}
    for j in range(1, length + 1):
        value = -j * RATIONAL_SLOPE
        cuts.add(value - floor(value))
    cuts = sorted(cuts)
    require(len(cuts) == length + 2, "Rational slope has short degeneracy")
    words = set()
    for left, right in zip(cuts, cuts[1:]):
        beta = (left + right) / 2
        cumulative = [floor(j * RATIONAL_SLOPE + beta) for j in range(length + 1)]
        word = tuple(cumulative[j + 1] - cumulative[j] for j in range(length))
        # Inclusion in the irrational language is checked independently for every subword.
        for i in range(length):
            for j in range(i + 1, length + 1):
                count = cumulative[j] - cumulative[i]
                require(count in (true_floors[j - i], true_floors[j - i] + 1),
                        "Rational word does not satisfy true-slope discrepancy")
        words.add(word)
    require(len(words) == length + 1, "Mechanical factor cardinality failed")
    return words


def affine_path(word):
    states = [(F(1), F(0))]
    for e in word:
        a, c = states[-1]
        states.append((3 * a / 2**e, (3 * c + 1) / 2**e))
    return states


def eliminate_band(states):
    # Fourier--Motzkin elimination of the one auxiliary band parameter m.
    lower_m = [(F(0), F(M0))] + [(a / 2, (c + 1) / 2) for a, c in states]
    upper_m = [(F(0), F(M1))] + states
    lower_x = [F(1)]
    upper_x = []
    impossible = False
    for la, lc in lower_m:
        for ua, uc in upper_m:
            a, c = la - ua, uc - lc
            if a > 0:
                upper_x.append(c / a)
            elif a < 0:
                lower_x.append(c / a)
            elif c < 0:
                impossible = True
    require(bool(upper_x), "No finite upper bound")
    return max(lower_x), min(upper_x), impossible


def check_witness(saved, expected_entrance, word):
    require(saved["entrance"] == expected_entrance, "Incorrect witness entrance")
    states = [expected_entrance]
    for e in word:
        numerator = 3 * states[-1] + 1
        require(numerator % 2**e == 0, "Nonintegral witness transition")
        nxt = numerator // 2**e
        require(nxt > 0 and nxt % 2 == 1, "Nonodd witness endpoint")
        states.append(nxt)
    require(saved["states"] == states, "Stored state vector mismatch")
    lo = max(M0, (max(states) + 1) // 2)
    hi = min(M1, min(states))
    require(lo <= hi, "No common integer band")
    require(saved["band_interval"] == [lo, hi], "Stored band interval mismatch")
    require(all(lo <= x < 2 * lo for x in states), "States not in common band")
    require(saved["distinct"] == (len(set(states)) == len(states)), "Distinctness mismatch")


def main():
    receipt_path = HERE / "independent_review.json"
    log_path = HERE / "independent_review.log"
    require(not receipt_path.exists() and not log_path.exists(), "Preserve existing review evidence")
    with log_path.open("x") as log:
        def report(record):
            text = json.dumps(record, sort_keys=True)
            print(text, flush=True)
            log.write(text + "\n")
            log.flush()

        source_paths = [HERE / name for name in
                        ("band_catalogue.py", "run.md", "catalogue.jsonl", "summary.json", "run.log")]
        require(all(path.exists() for path in source_paths), "Missing source artifact")
        catalogue = [json.loads(line) for line in (HERE / "catalogue.jsonl").read_text().splitlines()]
        summary = json.loads((HERE / "summary.json").read_text())
        require(len(catalogue) == 324 and summary["completed_words"] == 324, "Wrong case count")
        require((summary["m0"], summary["m1"], summary["b_max"]) == (M0, M1, BMAX),
                "Domain mismatch")
        require(summary["status"] == "complete", "Primary run is incomplete")
        floors = {0: 0}
        for k in range(1, BMAX + 1):
            # A repeated power comparison establishes the true floor, independent of bit_length.
            power = 3**k
            n = 0
            while 2 ** (n + 1) < power:
                n += 1
            require(2**n < power < 2 ** (n + 1), "Log floor not certified")
            floors[k] = n
            require(floor(k * RATIONAL_SLOPE) == n and (k * RATIONAL_SLOPE).denominator != 1,
                    "Rational comparison slope left the finite floor cell")
            margin = 2 ** (n + 1) * M0**k - (3 * M0 + 1)**k
            require(margin >= 0, "Physical-band guard fails")
            require(summary["guards"][k - 1] == {"k": k, "ceiling": n + 1, "margin": margin},
                    "Guard receipt mismatch")
        report({"status": "guard_and_rational_comparison_pass", "count": BMAX})
        checked = 0
        aggregates = []
        for length in range(1, BMAX + 1):
            rows = [row for row in catalogue if row["b"] == length]
            expected_words = factors_from_rational_interiors(length, floors)
            require(len(rows) == length + 1, "Wrong per-length row count")
            require({tuple(row["word"]) for row in rows} == expected_words,
                    "Missing or extraneous critical mechanical word")
            for row in rows:
                word = tuple(row["word"])
                residue, modulus = native_residue(word)
                require((row["residue"], row["modulus"]) == (residue, modulus),
                        "Backward residue disagrees")
                require(row["sum_e"] == sum(word), "Wrong valuation sum")
                states = affine_path(word)
                rho = states[-1][1] * 2 ** sum(word)
                require(rho.denominator == 1 and row["rho"] == rho.numerator,
                        "Wrong affine numerator")
                low, high, impossible = eliminate_band(states)
                require(F(*row["lower"]) == low and F(*row["upper"]) == high,
                        "Eliminated interval differs")
                require(bool(row["constant_contradiction"]) == impossible,
                        "Constant contradiction differs")
                require(row["integer_interval"] == [ceil(low), floor(high)],
                        "Incorrect integer interval")
                tlo = ceil((low - residue) / modulus)
                thi = floor((high - residue) / modulus)
                count = 0 if impossible else max(0, thi - tlo + 1)
                first = residue + tlo * modulus
                require(row["first_progression_at_lower"] == first, "First progression mismatch")
                q = next(q for q in range(3) if (residue + q * modulus) % 3 == 0)
                excluded = 0 if count == 0 else (thi - q) // 3 - (tlo - 1 - q) // 3
                units = count - excluded
                require((row["native_count"], row["native_three_unit_count"]) == (count, units),
                        "Progression count mismatch")
                if count:
                    check_witness(row["first_witness"], first, word)
                    check_witness(row["last_witness"], residue + thi * modulus, word)
                    if units:
                        first_unit = first if first % 3 else first + modulus
                        check_witness(row["first_three_unit_witness"], first_unit, word)
                        require(first_unit % 3 != 0, "Three-unit witness divisible by three")
                checked += 1
            aggregate = {
                "b": length,
                "word_count": len(rows),
                "surviving_words": sum(row["native_count"] > 0 for row in rows),
                "native_entrances": sum(row["native_count"] for row in rows),
                "three_unit_entrances": sum(row["native_three_unit_count"] for row in rows),
            }
            require(summary["by_length"][length - 1] == aggregate, "Aggregate mismatch")
            aggregates.append(aggregate)
            report(aggregate)
        empty = next((r["b"] for r in aggregates if r["native_entrances"] == 0), None)
        empty_units = next((r["b"] for r in aggregates if r["three_unit_entrances"] == 0), None)
        require(summary["first_empty_length"] == empty and
                summary["first_empty_three_unit_length"] == empty_units, "Empty-length mismatch")
        control = [F(7, 2), F(23, 8), F(77, 32), F(263, 128)]
        require(all(F(2) <= x < F(4) for x in control), "Adverse real band check failed")
        require(all(4 * y == 3 * x + 1 for x, y in zip(control, control[1:])),
                "Adverse real recurrence failed")
        require(native_residue((2, 2, 2)) == (1, 128), "Adverse native residue failed")
        require(summary["control_states"] == [[q.numerator, q.denominator] for q in control],
                "Control output mismatch")
        receipt = {
            "status": "PASS",
            "reviewer": "/root/certificate_review (independent helper to JASPER3)",
            "domain": {"minimum_band": M0, "maximum_band": M1, "lengths": [1, BMAX]},
            "checked_words": checked,
            "first_empty_length": empty,
            "first_empty_three_unit_length": empty_units,
            "b13_witnesses": [row["first_witness"] for row in catalogue
                              if row["b"] == 13 and row["native_count"]],
            "b13_three_unit_witnesses": [row["first_three_unit_witness"] for row in catalogue
                                         if row["b"] == 13 and row["native_three_unit_count"]],
            "source_sha256": {path.name: sha(path) for path in source_paths},
            "checker_sha256": sha(Path(__file__)),
            "method": "Rational-intercept interiors plus true irrational discrepancy inclusion; backward modular peeling; Fourier-Motzkin band elimination; index progression counts; direct state replay.",
            "limits": "Only the registered saved domain; no start census, parameter expansion, cycle completion, external theorem audit, or Lean check.",
        }
        receipt_path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
        report({"status": "PASS", "checked_words": checked, "first_empty_length": empty})


if __name__ == "__main__":
    main()
