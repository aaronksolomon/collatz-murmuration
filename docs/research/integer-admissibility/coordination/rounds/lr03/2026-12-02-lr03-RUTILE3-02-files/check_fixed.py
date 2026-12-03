"""Six preregistered exact fixtures; no search or modified evaluator."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import signal
import time
from fractions import Fraction


OWN = Path(__file__).resolve().parent
REPO = OWN.parents[6]
EVALUATOR = REPO / "docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"
PINS = {
    EVALUATOR: "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae",
    REPO / "collatz/cycles.py": "eee56de0f116a31dab1457b43d40c0d0fde038be6de13ec33212e9674ac7e4dd",
    REPO / "collatz/word_alignment.py": "e8e7e17be9ed6597c16218e1ef2898db6bbb2d9d39ba660dc17e8b1a4b850412",
}


def affine(word: str, odd_multiplier: int = 3) -> tuple[int, int, int]:
    coefficient, rho = 1, 0
    for i, bit in enumerate(word):
        if bit == "1":
            coefficient *= odd_multiplier
            rho = odd_multiplier * rho + (1 << i)
    return coefficient, rho, 1 << len(word)


def valuation(value: int, prime: int) -> int | None:
    value = abs(value)
    if not value:
        return None
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def exact(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def common_cyclic_prefix(word: str, i: int, j: int) -> int | None:
    for length in range(len(word)):
        if word[(i + length) % len(word)] != word[(j + length) % len(word)]:
            return length
    return None  # Equal infinite rotations.


def request(seed: int, offset: int, length: int, odds: int, label: str, reason: str) -> dict:
    return {
        "seed": str(seed), "offset": offset, "length": length,
        "expected_row": [length, odds],
        "provenance": {
            "generator": "RUTILE3/02-preregistered-fixed-analytic-fixture",
            "phase": f"actual seed {seed}, offset {offset}",
            "reason": reason,
            "prior_coverage": "108 is a prior short control; other inputs are declared analytic controls, not population samples",
            "contrast": label,
            "run_preregistration_commit": "061eaacc715a9172b658e39cf25d98b0dc6199ba",
            "scope": "not an asymptotic critical survivor or retained counterfamily",
        },
    }


FIXED = [
    request(108, 0, 8, 5, "retained-108", "Nonzero commutator with no dyadic/ternary load at cut 5"),
    request(9, 0, 10, 6, "parent-9", "Actual two-boundary parent of the separate 14-to-5 middle"),
    request(9, 1, 8, 4, "middle-14", "Cut 3 has a determinant prime absent from the parent's boundary cofactors"),
    request(65, 0, 4, 2, "rank-two", "Repeated context with private-prime valuation minor at 5,7"),
    request(6785, 0, 6, 3, "rank-three", "Repeated context with private-prime valuation minor at 5,7,11"),
    request(2154, 0, 10, 2, "cubic-power", "Native (01000)^2 with repeated rational cuts and distinct actual states"),
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OWN)
    parser.add_argument("--from-saved", action="store_true", help="Consume preserved requests/witnesses without evaluating again")
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    names = ["requests-01.jsonl", "witnesses-01.jsonl", "exact-checks.json"]
    if not args.from_saved and any((out / name).exists() for name in names):
        raise FileExistsError("Use a fresh output directory; preserve existing evidence")
    if args.from_saved and (out / names[2]).exists():
        raise FileExistsError("Preserve existing derived diagnostics")
    signal.alarm(30)
    started = time.monotonic()
    hashes = {}
    for path, expected in PINS.items():
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == expected, (str(path), actual, expected)
        hashes[str(path.relative_to(REPO))] = actual
    spec = importlib.util.spec_from_file_location("frozen_lr02_evaluate", EVALUATOR)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    if args.from_saved:
        requests = [json.loads(line) for line in (out / names[0]).read_text().splitlines()]
        records = [json.loads(line) for line in (out / names[1]).read_text().splitlines()]
        assert requests == FIXED
        assert [record["request"] for record in records] == FIXED
    else:
        with (out / names[0]).open("x") as stream:
            for item in FIXED:
                stream.write(json.dumps(item, sort_keys=True) + "\n")
        records = []
        with (out / names[1]).open("x") as stream:
            for item in FIXED:
                record = module.evaluate_request(item)
                records.append(record)
                stream.write(json.dumps(record, sort_keys=True) + "\n")

    count = 0
    checks = []
    actuals = {}
    for record in records:
        actual = record["observed_or_lifted"] or record["least"]
        label = record["request"]["provenance"]["contrast"]
        actuals[label] = actual
        word = actual["word"]
        states = [int(x) for x in actual["states"]]
        n, u = len(word), word.count("1")
        rho, determinant = int(actual["rho"]), int(actual["determinant"])
        rotated = [affine(word[i:] + word[:i])[1] for i in range(n)]
        values = [rho - value for value in rotated]
        for i in range(1, n):
            left, right = word[:i], word[i:]
            c1, r1, d1 = affine(left)
            c2, r2, d2 = affine(right)
            commutator = (c2 - d2) * r1 - (c1 - d1) * r2
            via_visits = determinant * (states[-1] - states[i]) + c1 * (c2 - d2) * (states[-1] - states[0])
            assert values[i] == commutator == via_visits
            if states[0] % 2 == 0 and states[i] % 2:
                assert values[i] % 2 == 1
                assert Fraction(values[i], 1 << n).denominator == 1 << n
            count += 1
        for i, bit in enumerate(word):
            following = values[(i + 1) % n]
            rhs = rho if bit == "0" else -rho - determinant
            assert 2 * following - (1 if bit == "0" else 3) * values[i] == rhs
            count += 1
        gcd_values = math.gcd(*values)
        assert gcd_values == math.gcd(rho, determinant)
        count += 1
        pair_checks = 0
        for i in range(n):
            for j in range(i + 1, n):
                agreement = common_cyclic_prefix(word, i, j)
                assert valuation(values[i] - values[j], 2) == agreement
                pair_checks += 1
                count += 1
        i, j = 1, n // 2
        prefix, block = word[:i], word[i:j]
        c1, r1, d1 = affine(prefix)
        c2, r2, d2 = affine(block)
        cj, rj, dj = affine(word[:j])
        minor = (d1 - c1) * rj - (dj - cj) * r1
        inner_k = (c2 - d2) * r1 - (c1 - d1) * r2
        assert minor == d1 * inner_k
        assert d2 * values[j] - c2 * values[i] == (d2 - c2) * rho - determinant * r2
        count += 1
        checks.append({
            "label": label, "word": word, "start": actual["start"], "end": actual["end"],
            "n": n, "u": u, "states": actual["states"],
            "least_address": actual["least_positive_address"], "lift": actual["lift"],
            "actual_survives_above_two": actual["survives_above_two"],
            "least_survives_above_two": record["least"]["survives_above_two"],
            "actual_endpoint_inclusively_distinct": len(set(states)) == len(states),
            "odd_source_distinct": actual["odd_source_distinct"],
            "root_share": actual["root_share"],
            "rho": str(rho), "D": str(determinant),
            "rotation_numerators": list(map(str, rotated)), "commutators": list(map(str, values)),
            "common_gcd": str(gcd_values),
            "word_primitive": len(set(rotated)) == n,
            "pair_dyadic_checks": pair_checks,
            "nested_prefix_check": {"i": i, "j": j, "minor": str(minor), "removed_overlap_factor": str(d1)},
        })

    selected = []
    for label, cut, predicted in [("retained-108", 5, 817), ("middle-14", 3, -237), ("cubic-power", 1, 35), ("cubic-power", 6, 35)]:
        rec = actuals[label]
        word, states = rec["word"], [int(s) for s in rec["states"]]
        rho = int(rec["rho"])
        k = rho - affine(word[cut:] + word[:cut])[1]
        assert k == predicted
        z, v, m = states[0], states[cut], states[-1]
        beta = Fraction(rho, 1 << len(word))
        lower, upper = beta * (1 - Fraction(v, m)), beta * (1 - Fraction(v, z))
        assert lower <= Fraction(k, 1 << len(word)) <= upper
        threshold = Fraction(2 * m * z, m + z)
        if v >= threshold:
            assert abs(Fraction(k, 1 << len(word))) <= beta * (Fraction(v, m) - 1)
        count += 1
        prefix_odds = word[:cut].count("1")
        gap_v3 = valuation(m - v, 3)
        if prefix_odds and gap_v3 is not None and gap_v3 < prefix_odds:
            assert valuation(k, 3) == gap_v3
            count += 1
        selected.append({"label": label, "cut": cut, "state": str(v), "K": str(k),
                         "v2_K": valuation(k, 2), "v3_K": valuation(k, 3),
                         "normalized_K": exact(Fraction(k, 1 << len(word))),
                         "height_interval": [exact(lower), exact(upper)]})

    rank_controls = []
    for label, primes in [("rank-two", [5, 7]), ("rank-three", [5, 7, 11])]:
        rec = actuals[label]
        sources = [int(rec["states"][i]) for i in rec["odd_source_positions"]]
        tuples = [(3 * v + 1, -3 * v) for v in sources]
        minor = [[valuation(pair[1], prime) for pair in tuples] for prime in primes]
        assert all(minor[i][j] > 0 if i == j else minor[i][j] == 0 for i in range(len(primes)) for j in range(len(primes)))
        assert all(x + y == 1 for x, y in tuples)
        count += 1
        rank_controls.append({"label": label, "odd_sources": list(map(str, sources)),
                              "tuples": [[str(x), str(y)] for x, y in tuples],
                              "private_primes_second_coordinate": primes,
                              "valuation_minor": minor, "minor_determinant": math.prod(minor[i][i] for i in range(len(primes))),
                              "tuple_rank": len(primes), "rank_upper_bound": len(tuples)})

    assert int(actuals["parent-9"]["start"]) + 1 == 2 * 5
    assert int(actuals["middle-14"]["end"]) + 1 == 2 * 3
    assert 2 * 5 - 3 * 3 == 1
    assert 237 == 3 * 79 and (5 * 3 * 1) % 79 != 0
    count += 1
    power = actuals["cubic-power"]
    assert power["word"] == "01000" * 2
    assert int(power["rho"]) == 70 and int(power["determinant"]) == 1015
    assert math.gcd(70, 1015) == 35 and Fraction(70, 1015) == Fraction(2, 29)
    count += 1

    five_states = [208, 104, 52, 26, 13, 33, 83, 208]
    five_word = "0000111"
    for i, bit in enumerate(five_word):
        value = five_states[i]
        assert value % 2 == int(bit)
        assert (5 * value + 1 if value % 2 else value) // 2 == five_states[i + 1]
    _, five_rho, five_den = affine(five_word, 5)
    five_d = five_den - 5 ** five_word.count("1")
    five_k = five_rho - affine(five_word[5:] + five_word[:5], 5)[1]
    assert five_k == 525 == five_d * (208 - 33)
    count += 1

    assert len(records) == 6 and count <= 300
    result = {
        "schema": "rutile3-02-derived-exact-diagnostics-v1",
        "preregistration_commit": "061eaacc715a9172b658e39cf25d98b0dc6199ba",
        "scope": "Six fixed native controls only; not a search, critical survivor, or retained family",
        "official_records": 6, "cut_pair_and_selected_check_groups": count,
        "consumed_preserved_records_without_reevaluation": args.from_saved,
        "runtime_source_sha256": hashes,
        "check_fixed_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "fixtures": checks, "selected_cuts": selected, "rank_controls": rank_controls,
        "boundary_control": {"parent": "parent-9", "middle": "middle-14", "A": 5, "B": 3, "e": 1,
                             "new_commutator_prime": 79, "critical_dominance_not_claimed": True},
        "separate_5x_plus_1_control": {"map": "even x/2; odd (5x+1)/2", "not_lr02_witness": True,
                                        "word": five_word, "states": list(map(str, five_states)),
                                        "rho": str(five_rho), "D": str(five_d), "cut": 5,
                                        "K": str(five_k), "exact_closure": True},
        "elapsed_seconds": time.monotonic() - started,
    }
    with (out / names[2]).open("x") as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write("\n")
    output_bytes = sum((out / name).stat().st_size for name in names)
    assert output_bytes <= 1_000_000
    signal.alarm(0)
    print(json.dumps({"official_records": 6, "checks": count, "output_bytes": output_bytes,
                      "elapsed_seconds": result["elapsed_seconds"], "selected_cuts": selected,
                      "rank_controls": rank_controls}, sort_keys=True))


if __name__ == "__main__":
    main()
