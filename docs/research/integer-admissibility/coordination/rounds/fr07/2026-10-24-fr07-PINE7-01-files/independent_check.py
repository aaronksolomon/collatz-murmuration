#!/usr/bin/env python3
"""Independent exact reproduction of the preregistered PINE7 adjacent-run bound.

No imports of producer code.  The initial run writes all 480 independently
computed rows before optionally reading producer evidence in a later run.
Usage: python -u independent_check.py [--compare]
"""

import argparse
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import sys
import time


BASE = Path(__file__).resolve().parent
PAIR_TYPES = {"AA": (53, 84, 53, 48),
              "AB": (53, 84, 41, 220),
              "BA": (41, 65, 53, 220)}


def ceiling(numerator, denominator):
    assert numerator >= 0 and denominator > 0
    return -(-numerator // denominator)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rational(value):
    value = Fraction(value)
    return {"numerator": value.numerator, "denominator": value.denominator}


def convergents(numerator, denominator):
    """Compute all exact rational CF convergents using Euclidean remainders."""
    n, d = numerator, denominator
    p_prev2, p_prev1 = 0, 1
    q_prev2, q_prev1 = 1, 0
    answer = []
    while d:
        quotient, remainder = divmod(n, d)
        p = quotient * p_prev1 + p_prev2
        q = quotient * q_prev1 + q_prev2
        assert q >= 1 and gcd(p, q) == 1
        answer.append((p, q, abs(numerator * q - denominator * p)))
        p_prev2, p_prev1 = p_prev1, p
        q_prev2, q_prev1 = q_prev1, q
        n, d = d, remainder
    assert answer[-1][0] * denominator == numerator * answer[-1][1]
    return answer


def block_catalog(step, modulus, width):
    """For repeated q choose the smallest B; tie-break by D then p."""
    by_q = {}
    all_cf = convergents(step, modulus)
    for p, q, discrepancy in all_cf:
        bound = min(q, ceiling(q * width + (q - 1) * discrepancy, modulus))
        record = {"p": p, "q": q, "D": discrepancy, "B": bound}
        candidate_key = (bound, discrepancy, p)
        if q not in by_q or candidate_key < (
                by_q[q]["B"], by_q[q]["D"], by_q[q]["p"]):
            by_q[q] = record
    assert by_q[1]["B"] == 1
    assert max(by_q) == modulus
    return [by_q[q] for q in sorted(by_q, reverse=True)], all_cf


def greedy_bound(length, catalog):
    remainder = length
    total = 0
    blocks = []
    for rec in catalog:
        multiplicity, remainder = divmod(remainder, rec["q"])
        if multiplicity:
            blocks.append(dict(rec, multiplicity=multiplicity))
            total += multiplicity * rec["B"]
    assert remainder == 0
    assert sum(b["multiplicity"] * b["q"] for b in blocks) == length
    return total, blocks


def v2(positive):
    assert positive > 0
    return (positive & -positive).bit_length() - 1


def reproduce():
    rows = []
    gate_checks = 0
    parameter_checks = 0
    for ell in range(6, 22):
        for pair, (R, E, R_next, strip_denominator) in PAIR_TYPES.items():
            r = R - ell
            r_next = R_next - ell
            k = E - r
            step = 3 ** R
            modulus = 2 ** (k + r_next)
            width = 2 ** (k - 1)
            offset = (step - 1) // 2
            expected_modulus_exp = {"AA": 84, "AB": 72, "BA": 77}[pair]
            expected_width_exp = ell + (23 if pair == "BA" else 30)
            assert modulus == 2 ** expected_modulus_exp
            assert width == 2 ** expected_width_exp
            assert r >= 1 and r_next >= 1 and 0 < width < modulus
            parameter_checks += 1
            catalog, cf = block_catalog(step, modulus, width)
            for t in range(256):
                residue = (step * t + offset) % modulus
                gate = modulus // 2 - width <= residue < modulus // 2
                y_plus_one = 2 * ceiling(step * (2 * t + 1), 2 ** k)
                valuation = v2(y_plus_one) == r_next + 1
                assert gate == valuation, (ell, pair, t, residue, y_plus_one)
                gate_checks += 1
            for h in range(10):
                root_scaled = 2 ** (75 + h)
                spacing_scaled = strip_denominator * 2 ** (r + 2)
                length = ceiling(root_scaled, spacing_scaled)
                simple_exp = h + ell + (32 if pair == "BA" else 20)
                assert length == ceiling(2 ** simple_exp, strip_denominator)
                assert (length - 1) * spacing_scaled < root_scaled <= length * spacing_scaled
                bound, decomposition = greedy_bound(length, catalog)
                rows.append({"ell": ell, "h": h, "pair": pair,
                             "R": R, "E": E, "r": r, "r_next": r_next,
                             "k": k, "a": step, "m": modulus, "L": width,
                             "b": offset, "strip_denominator": strip_denominator,
                             "K": length, "upper": bound,
                             "blocks": decomposition,
                             "cf_count": len(cf),
                             "distinct_denominator_count": len(catalog)})
    rows.sort(key=lambda r: (r["ell"], r["h"], r["pair"]))
    assert len(rows) == 480
    return rows, {"parameter_cases": parameter_checks,
                  "exact_gate_valuation_cases": gate_checks}


def toy_check():
    """Exhaustively check the registered toy maxima, without floor-sum code."""
    maxima_checked = 0
    individual_block_checks = 0
    denominator_one_duplicates = 0
    for modulus in (4, 8, 16, 32, 64):
        for step in range(1, modulus, 2):
            for width in range(1, min(8, modulus - 1) + 1):
                catalog, cf = block_catalog(step, modulus, width)
                denominator_one_duplicates += sum(q == 1 for _, q, _ in cf) - 1
                hits = [int((step * t) % modulus < width) for t in range(2 * modulus)]
                prefix = [0]
                for hit in hits:
                    prefix.append(prefix[-1] + hit)
                maxima = [max(prefix[start + length] - prefix[start]
                              for start in range(modulus))
                          for length in range(min(64, modulus) + 1)]
                for rec in catalog:
                    assert maxima[rec["q"]] <= rec["B"], (
                        modulus, step, width, rec, maxima[rec["q"]])
                    individual_block_checks += 1
                for length, exact_maximum in enumerate(maxima):
                    upper, _ = greedy_bound(length, catalog)
                    assert exact_maximum <= upper, (
                        modulus, step, width, length, exact_maximum, upper)
                    maxima_checked += 1
    return {"toy_greedy_maxima": maxima_checked,
            "toy_block_bounds": individual_block_checks,
            "toy_duplicate_denominator_one_cases": denominator_one_duplicates}


def summarize(rows):
    height_rows = []
    length_rows = []
    for ell in range(6, 22):
        for h in range(10):
            selected = [r for r in rows if r["ell"] == ell and r["h"] == h]
            assert len(selected) == 3
            C = sum(r["upper"] for r in selected)
            height_rows.append({"ell": ell, "h": h, "C": C,
                                "normalized": rational(Fraction(C, 2 ** h))})
        group = [r for r in height_rows if r["ell"] == ell]
        maximum = max(Fraction(r["C"], 2 ** r["h"]) for r in group)
        worst_h = [r["h"] for r in group if Fraction(r["C"], 2 ** r["h"]) == maximum]
        margin = Fraction(15319) - maximum
        direct_exit = margin / (1 + Fraction(3 ** 53, 2 ** 84))
        ratio_exit = margin * Fraction(25, 51)
        length_rows.append({"ell": ell, "max_normalized": rational(maximum),
                            "maximizing_h": worst_h, "positive_margin": margin > 0,
                            "margin": rational(margin),
                            "direct_exit_lower": rational(direct_exit),
                            "ratio_exit_lower": rational(ratio_exit)})
    return {"heights": height_rows, "lengths": length_rows}


def flush_result(result):
    path = BASE / "independent-check.json"
    with path.open("w", encoding="utf-8") as handle:
        json.dump(result, handle, separators=(",", ":"), sort_keys=True)
        handle.write("\n")
        handle.flush()
    print("SAVED", path.name, "sha256", sha256(path), flush=True)


def compare_producer(independent):
    """Compare producer primary CF fields only after independent rows exist."""
    producer_rows_path = BASE / "adjacent-runs.jsonl"
    producer_summary_path = BASE / "adjacent-summary.json"
    producer_rows = [json.loads(line) for line in producer_rows_path.read_text().splitlines()
                     if line.strip()]
    producer_summary = json.loads(producer_summary_path.read_text())
    key = lambda row: (row["ell"], row["h"], row["pair"])
    producer_by_key = {key(row): row for row in producer_rows}
    independent_by_key = {key(row): row for row in independent["rows"]}
    assert len(producer_rows) == len(producer_by_key) == 480
    assert producer_by_key.keys() == independent_by_key.keys()
    for address, row in independent_by_key.items():
        expected = {name: row[name] for name in
                    ("ell", "h", "pair", "R", "E", "r", "k", "a", "m", "L")}
        expected.update({"next_R": row["r_next"] + row["ell"],
                         "next_r": row["r_next"],
                         "strip_den": row["strip_denominator"],
                         "interval_length": row["K"], "greedy_upper": row["upper"],
                         "decomposition_q_multiple_bound":
                         [[b["q"], b["multiplicity"], b["B"]] for b in row["blocks"]]})
        for name, value in expected.items():
            assert producer_by_key[address][name] == value, (address, name)

    def from_record(record):
        value = Fraction(record["numerator"], record["denominator"])
        if "exact" in record:
            assert record["exact"] == str(value)
        return value

    producer_heights = {(r["ell"], r["h"]): r for r in producer_summary["heights"]}
    assert len(producer_heights) == len(producer_summary["heights"]) == 160
    for row in independent["summary"]["heights"]:
        other = producer_heights[(row["ell"], row["h"])]
        assert other["C_greedy"] == row["C"]
        assert from_record(other["normalized_greedy"]) == from_record(row["normalized"])
    producer_lengths = {r["ell"]: r for r in producer_summary["lengths"]}
    assert len(producer_lengths) == len(producer_summary["lengths"]) == 16
    for row in independent["summary"]["lengths"]:
        other = producer_lengths[row["ell"]]
        for source, target in (("K_greedy", "max_normalized"), ("margin", "margin"),
                               ("exit_weight_strict_lower", "direct_exit_lower")):
            assert from_record(other[source]) == from_record(row[target])
        assert other["worst_h"] == row["maximizing_h"][0]
        assert other["positive"] == row["positive_margin"]
    assert from_record(producer_summary["alpha_A"]) == Fraction(3 ** 53, 2 ** 84)
    assert producer_summary["domain"] == {"ell": [6, 21], "h": [0, 9],
                                          "pairs": ["AA", "AB", "BA"]}
    assert producer_summary["row_count"] == 480
    assert producer_summary["status"] == "complete"
    assert producer_summary["all_lengths_positive"] is True
    assert producer_summary["rows_sha256"] == sha256(producer_rows_path)
    assert producer_summary["producer_sha256"] == sha256(BASE / "adjacent_runs.py")
    return {"producer_rows_sha256": sha256(producer_rows_path),
            "producer_summary_sha256": sha256(producer_summary_path),
            "producer_code_sha256": sha256(BASE / "adjacent_runs.py"),
            "matched_pair_rows": 480, "matched_height_rows": 160,
            "matched_length_rows": 16, "matched_decompositions": 480,
            "status": "EXACT_MATCH",
            "scope": "All main CF parameters, bounds, decompositions, rational maxima, margins and exit lower bounds",
            "not_independently_reproduced": ["global_length", "global_count",
                                              "minimum_valid_upper", "C_min", "K_min"]}


def finalize_comparison(result):
    started = time.perf_counter()
    result["producer_comparison"] = compare_producer(result)
    result["status"] = "ACCEPT_MAIN_CF_CERTIFICATE"
    result["review"] = {
        "verdict": "ACCEPT",
        "scope": "P7.13-P7.15 main uniform arithmetic upper on registered ell6..21, h0..9, AA/AB/BA",
        "mathematical_checks": [
            "With r=R-ell and k=E-r, modulus exponents are 84,72,77 and width exponents ell+30,ell+30,ell+23.",
            "For source spacing d=2^(r+2) and strict strip width<W, n candidates imply (n-1)d<W, hence n<=ceil(W/d); no additional point is needed.",
            "The half-open target arc enlarged in one direction by (q-1)|a/m-p/q| remains half-open. A coprime p/q grid contributes at most ceil((qL+(q-1)|aq-mp|)/m), capped by q.",
            "For q=1 the displacement term vanishes and B=ceil(L/m)=1, so repeated denominator-one convergents have identical B. Choosing either tie is valid.",
            "Partitioning into the recorded nonnegative block multiplicities gives exactly K indices and the sum of the uniform block bounds.",
            "Every maximum and positivity comparison uses exact integers or Fraction; floats appear only in runtime metadata."
        ],
        "semantic_limit": "Arithmetic gate hits are candidate supersets. This certificate proves an upper and, conditional on the reviewed same-group transfer, forces exiting-source weight; it does not establish attained sources, image-stock bounds or selected-length exclusion.",
        "worst_normalized_upper": {"ell": 21, "h": 0, "value": 12650,
                                   "margin": 2669},
        "comparison_seconds": time.perf_counter() - started,
    }
    result["inputs"]["final_checker_sha256"] = sha256(__file__)
    flush_result(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    if args.compare:
        existing_path = BASE / "independent-check.json"
        result = json.loads(existing_path.read_text())
        if "precomparison_report_sha256" not in result["inputs"]:
            result["inputs"]["precomparison_report_sha256"] = sha256(existing_path)
        finalize_comparison(result)
        print(json.dumps(result["producer_comparison"], sort_keys=True), flush=True)
        return
    started = time.perf_counter()
    rows, controls = reproduce()
    controls.update(toy_check())
    result = {"status": "INDEPENDENT_BOUNDS_COMPUTED",
              "scope": {"ell": [6, 21], "h": [0, 9], "pairs": list(PAIR_TYPES),
                        "interpretation": "uniform arithmetic upper, not attained sources"},
              "runtime": {"python": sys.version, "platform": platform.platform(),
                          "seconds": time.perf_counter() - started},
              "inputs": {"work_sha256": sha256(BASE.parent / "2026-10-24-fr07-PINE7-01-work.md"),
                         "registration_sha256": sha256(BASE / "run.md"),
                         "checker_sha256": sha256(__file__)},
              "controls": controls, "rows": rows, "summary": summarize(rows),
              "producer_comparison": "not_read"}
    flush_result(result)
    for row in result["summary"]["lengths"]:
        print(json.dumps(row, sort_keys=True), flush=True)
    assert time.perf_counter() - started < 60


if __name__ == "__main__":
    main()
