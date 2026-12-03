"""Independent bounded audit: six saved-request replays and 23 selected checks.

No candidate generation, checker import, diagnostic full rerun, or publication.
Run once with python3 -B; the receipt is exclusive-created.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
from pathlib import Path
import signal
import sys
import time
from fractions import Fraction


OWN = Path(__file__).resolve().parent
REPO = OWN.parents[6]
EVALUATOR = REPO / "docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"
FROZEN = {
    EVALUATOR: "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae",
    REPO / "collatz/cycles.py": "eee56de0f116a31dab1457b43d40c0d0fde038be6de13ec33212e9674ac7e4dd",
    REPO / "collatz/word_alignment.py": "e8e7e17be9ed6597c16218e1ef2898db6bbb2d9d39ba660dc17e8b1a4b850412",
}
INPUTS = {
    "check_fixed.py": "da1288388c6db13746fe5d0dcc505f72339558bf4defa003ab07fff125d963cf",
    "requests-01.jsonl": "a6bbcb162a913da32b2b614f154495eeb21e07df550e5873ab2290fc1421d053",
    "witnesses-01.jsonl": "f786bacaab3224ee400b85287b8e0463b5e16fb71a1cc762f476deaeeaae0363",
    "exact-checks.json": "e26564fe6a0d54068d7bb8fef9df82df9add5c50a9aeaa524e9e74fbd5eb8889",
    "failed-run-receipt.json": "49c0ddc3b7b15c0630369ca8eec11542e753e84d60306fddd35e9e7affbf5695",
}
EXPECTED = [
    ("retained-108", "108", 0, 8, [8, 5]),
    ("parent-9", "9", 0, 10, [10, 6]),
    ("middle-14", "9", 1, 8, [8, 4]),
    ("rank-two", "65", 0, 4, [4, 2]),
    ("rank-three", "6785", 0, 6, [6, 3]),
    ("cubic-power", "2154", 0, 10, [10, 2]),
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def affine(word: str, multiplier: int = 3) -> tuple[int, int, int]:
    """Closed ordered-numerator formula, independent of check_fixed.affine."""
    positions = [i for i, bit in enumerate(word) if bit == "1"]
    count = len(positions)
    rho = sum((1 << p) * multiplier ** (count - 1 - j)
              for j, p in enumerate(positions))
    return multiplier ** count, rho, 1 << len(word)


def valuation(value: int, prime: int) -> int | None:
    value = abs(value)
    if value == 0:
        return None  # Infinity: not a finite valuation of zero.
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def cyclic_agreement(word: str, i: int, j: int) -> int | None:
    a, b = word[i:] + word[:i], word[j:] + word[:j]
    if a == b:
        return None  # Identical periodic continuations.
    return next(k for k, (x, y) in enumerate(zip(a, b)) if x != y)


def fraction(obj: dict) -> Fraction:
    return Fraction(int(obj["numerator"]), int(obj["denominator"]))


def fail_timeout(_signum: int, _frame: object) -> None:
    raise TimeoutError("Independent audit exceeded its 30-second hard bound")


def main() -> None:
    target = OWN / "independent-replay-receipt.json"
    if target.exists():
        raise FileExistsError("Preserve the existing independent receipt")
    started = time.monotonic()
    receipt = {
        "schema": "rutile3-02-independent-saved-evidence-audit-v1",
        "reviewer": "evidence_and_delta_audit",
        "authorization": "Exactly six preregistered independent replays; selected saved-fixture evidence audit",
        "preregistration_commit": "061eaacc715a9172b658e39cf25d98b0dc6199ba",
        "status": "incomplete", "evaluator_calls": 0,
        "candidate_searches": 0, "new_fixture_inputs": 0,
        "full_diagnostic_reruns": 0, "selected_check_groups": 0,
        "records": [], "selected_checks": [], "failures": [],
        "independent_script_sha256": digest(Path(__file__)),
        "python": sys.version,
        "run_document_sha256_at_audit": digest(OWN / "run.md"),
    }
    signal.signal(signal.SIGALRM, fail_timeout)
    signal.alarm(30)
    try:
        receipt["frozen_source_sha256"] = {}
        for path, expected in FROZEN.items():
            got = digest(path)
            assert got == expected, (str(path), got, expected)
            receipt["frozen_source_sha256"][str(path.relative_to(REPO))] = got
        receipt["input_sha256"] = {}
        for name, expected in INPUTS.items():
            got = digest(OWN / name)
            assert got == expected, (name, got, expected)
            receipt["input_sha256"][name] = got
        requests = [json.loads(s) for s in (OWN / "requests-01.jsonl").read_text().splitlines() if s.strip()]
        saved = [json.loads(s) for s in (OWN / "witnesses-01.jsonl").read_text().splitlines() if s.strip()]
        diagnostics = json.loads((OWN / "exact-checks.json").read_text())
        failure = json.loads((OWN / "failed-run-receipt.json").read_text())
        assert len(requests) == len(saved) == len(EXPECTED) == 6
        observed_inputs = [(r["provenance"]["contrast"], r["seed"], r["offset"], r["length"], r["expected_row"]) for r in requests]
        assert observed_inputs == EXPECTED
        assert diagnostics["official_records"] == 6
        assert diagnostics["check_fixed_sha256"] == INPUTS["check_fixed.py"]
        assert diagnostics["consumed_preserved_records_without_reevaluation"] is True
        spec = importlib.util.spec_from_file_location("rutile3_02_independent_frozen_evaluator", EVALUATOR)
        assert spec is not None and spec.loader is not None
        evaluator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(evaluator)
        actuals = {}
        for index, (request, source) in enumerate(zip(requests, saved), 1):
            assert request == source["request"]
            assert receipt["evaluator_calls"] < 6
            receipt["evaluator_calls"] += 1
            fresh = evaluator.evaluate_request(request)
            equal = canonical(fresh) == canonical(source)
            label = request["provenance"]["contrast"]
            obj = fresh["observed_or_lifted"] or fresh["least"]
            states = list(map(int, obj["states"]))
            actuals[label] = obj
            row = {
                "index": index, "label": label, "request_equal": fresh["request"] == request,
                "all_structured_fields_equal": equal,
                "fresh_record_canonical_sha256": hashlib.sha256(canonical(fresh).encode()).hexdigest(),
                "actual_start": obj["start"], "actual_end": obj["end"], "row": [obj["n"], obj["u"]],
                "least_address": obj["least_positive_address"], "actual_lift": obj["lift"],
                "actual_survives_above_two": obj["survives_above_two"],
                "least_survives_above_two": fresh["least"]["survives_above_two"],
                "actual_endpoint_inclusively_distinct": len(set(states)) == len(states),
                "odd_source_distinct": obj["odd_source_distinct"], "root_share": obj["root_share"],
            }
            receipt["records"].append(row)
            assert equal, (label, "saved evaluator record mismatch")
            assert fresh["schema"] == "lr02-v1" and fresh["evaluator_sha256"] == FROZEN[EVALUATOR]
        assert receipt["evaluator_calls"] == 6

        fixtures = {f["label"]: f for f in diagnostics["fixtures"]}
        assert set(fixtures) == set(actuals)
        for label, obj in actuals.items():
            f = fixtures[label]
            for key in ["word", "start", "end", "n", "u", "states", "lift", "rho", "root_share"]:
                assert f[key] == obj[key], (label, key)
            assert f["D"] == obj["determinant"]
            assert f["least_address"] == obj["least_positive_address"]
            assert f["actual_survives_above_two"] == obj["survives_above_two"]
            assert f["actual_endpoint_inclusively_distinct"] == (len(set(obj["states"])) == len(obj["states"]))

        def checked(kind: str, **fields: object) -> None:
            receipt["selected_check_groups"] += 1
            assert receipt["selected_check_groups"] <= 23
            receipt["selected_checks"].append({"kind": kind, **fields})

        for item in diagnostics["selected_cuts"]:
            obj = actuals[item["label"]]
            word, cut = obj["word"], item["cut"]
            c1, r1, d1 = affine(word[:cut])
            c2, r2, d2 = affine(word[cut:])
            _, rho, den = affine(word)
            det = den - c1 * c2
            k = (c2 - d2) * r1 - (c1 - d1) * r2
            states = list(map(int, obj["states"]))
            z, v, m = states[0], states[cut], states[-1]
            assert k == int(item["K"]) == rho - affine(word[cut:] + word[:cut])[1]
            assert k == det * (m - v) + c1 * (c2 - d2) * (m - z)
            norm = Fraction(k, den)
            assert norm == fraction(item["normalized_K"])
            assert norm.denominator == den
            assert valuation(k, 2) == item["v2_K"] and valuation(k, 3) == item["v3_K"]
            beta = Fraction(rho, den)
            lo, hi = beta * (1 - Fraction(v, m)), beta * (1 - Fraction(v, z))
            assert [lo, hi] == [fraction(s) for s in item["height_interval"]]
            assert lo <= norm <= hi
            checked("selected_commutator", label=item["label"], cut=cut, K=str(k), denominator=den)

        for label, obj in actuals.items():
            word = obj["word"]
            _, rho, den = affine(word)
            rotations = [affine(word[j:] + word[:j])[1] for j in range(len(word))]
            differences = [rho - r for r in rotations]
            assert list(map(str, rotations)) == fixtures[label]["rotation_numerators"]
            assert list(map(str, differences)) == fixtures[label]["commutators"]
            value = math.gcd(*differences)
            assert value == math.gcd(rho, den - 3 ** word.count("1")) == int(fixtures[label]["common_gcd"])
            checked("full_cut_gcd", label=label, gcd=str(value))

        prefix_pairs = [("retained-108", 0, 1), ("retained-108", 1, 4),
                        ("middle-14", 1, 3), ("rank-two", 0, 2), ("cubic-power", 1, 6)]
        for label, i, j in prefix_pairs:
            word = actuals[label]["word"]
            difference = affine(word[i:] + word[:i])[1] - affine(word[j:] + word[:j])[1]
            agree = cyclic_agreement(word, i, j)
            assert valuation(difference, 2) == agree
            checked("selected_cyclic_prefix", label=label, cuts=[i, j], valuation=agree,
                    infinite_when_null=True)

        for label in ["retained-108", "middle-14", "cubic-power"]:
            word = actuals[label]["word"]
            item = fixtures[label]["nested_prefix_check"]
            i, j = item["i"], item["j"]
            c1, r1, d1 = affine(word[:i])
            cb, rb, db = affine(word[i:j])
            cj, rj, dj = affine(word[:j])
            minor = (d1 - c1) * rj - (dj - cj) * r1
            inner = (cb - db) * r1 - (c1 - d1) * rb
            assert minor == d1 * inner == int(item["minor"])
            assert d1 == int(item["removed_overlap_factor"])
            checked("selected_nested_prefix", label=label, minor=str(minor), overlap_factor=str(d1))

        for item in diagnostics["rank_controls"]:
            obj = actuals[item["label"]]
            sources = [int(obj["states"][i]) for i in obj["odd_source_positions"]]
            tuples = [(3 * v + 1, -3 * v) for v in sources]
            primes = item["private_primes_second_coordinate"]
            minor = [[valuation(y, p) for _, y in tuples] for p in primes]
            assert minor == item["valuation_minor"]
            assert [[str(x), str(y)] for x, y in tuples] == item["tuples"]
            assert all(x + y == 1 for x, y in tuples)
            assert all(minor[i][j] > 0 if i == j else minor[i][j] == 0
                       for i in range(len(primes)) for j in range(len(primes)))
            determinant = math.prod(minor[i][i] for i in range(len(primes)))
            assert determinant == item["minor_determinant"]
            assert len(tuples) == item["tuple_rank"] == item["rank_upper_bound"]
            checked("tuple_rank_minor", label=item["label"], matrix=minor, determinant=determinant,
                    exact_tuple_rank=len(tuples), identity_matrix_required=False)

        parent, middle = actuals["parent-9"], actuals["middle-14"]
        assert parent["states"][1:10] == middle["states"]
        assert int(parent["start"]) + 1 == 2 * 5 and int(middle["end"]) + 1 == 2 * 3
        assert 2 * 5 - 3 * 3 == 1 and 237 == 3 * 79 and (5 * 3) % 79 != 0
        checked("boundary_support_control", A=5, B=3, e=1, private_commutator_prime=79,
                critical_dominance_not_claimed=True)

        power = actuals["cubic-power"]
        assert power["word"] == "01000" * 2
        assert (32 * 32 * 19 - 2 * 32 - 6) % 9 == 0
        assert (32 * 19 - 2) // 3 == 202 and (32 * 202 - 2) // 3 == 2154
        assert (int(power["rho"]), int(power["determinant"])) == (70, 1015)
        assert Fraction(70, 1015) == Fraction(2, 29)
        assert power["states"][1] == "1077" and power["states"][6] == "101"
        assert affine(power["word"][1:] + power["word"][:1])[1] == 35
        assert affine(power["word"][6:] + power["word"][:6])[1] == 35
        checked("proper_power_control", actual_odd_sources=[1077, 101], repeated_rational_odd_cut="1/29",
                observed_lift=2, least_address=106)

        five = diagnostics["separate_5x_plus_1_control"]
        word, cut = five["word"], five["cut"]
        coeff, rho, den = affine(word, 5)
        k = rho - affine(word[cut:] + word[:cut], 5)[1]
        assert (rho, den - coeff, k) == (624, 3, 525)
        assert k == 3 * (208 - 33) and five["not_lr02_witness"] is True
        checked("separate_map_affine_identity_only", map="5x+1", K=525, D=3,
                excluded_from_all_six_evaluator_calls=True, extra_dynamic_replay=False)

        assert receipt["selected_check_groups"] == 23
        base_groups = sum(2 * obj["n"] + 1 + obj["n"] * (obj["n"] - 1) // 2 for obj in actuals.values())
        ternary = 0
        for item in diagnostics["selected_cuts"]:
            obj = actuals[item["label"]]
            odds = obj["word"][:item["cut"]].count("1")
            value = valuation(int(obj["end"]) - int(item["state"]), 3)
            ternary += bool(odds and value is not None and value < odds)
        pre_rank_groups = base_groups + len(diagnostics["selected_cuts"]) + ternary
        assert pre_rank_groups == 272
        assert diagnostics["cut_pair_and_selected_check_groups"] == pre_rank_groups + 5 == 277
        assert failure["new_official_evaluations_for_repair"] == 0
        receipt["failure_and_repair_accounting"] = {
            "reported_initial_script_sha256": failure["initial_script_sha256"],
            "initial_script_bytes_not_rerun_or_independently_recovered": True,
            "initial_completed_groups_reported_and_consistent_with_failure_stage": 272,
            "additional_failed_rank_minor_assertion_not_in_completed_count": 1,
            "corrected_completed_groups_in_saved_diagnostics": 277,
            "completed_groups_across_initial_and_corrective_passes": 549,
            "distinct_groups_in_final_diagnostics": 277,
            "extra_official_evaluations_during_repair": 0,
            "repair_consumed_same_six_records": True,
            "single_pass_plan_departure": True,
            "executed_group_count_exceeds_original_300_if_read_as_cumulative": True,
            "repair_fixed_assertion_not_CRT_mathematics": "Positive diagonal, zero off-diagonal; rank-two determinant is 2, not 1",
            "this_independent_audit_adds_selected_existing_group_checks": 23,
        }
        for path, expected in FROZEN.items():
            assert digest(path) == expected
        for name, expected in INPUTS.items():
            assert digest(OWN / name) == expected
        receipt["source_bytes_unchanged_after_audit"] = True
        receipt["all_six_records_match_exactly"] = True
        receipt["scope"] = "Six fixed controls; selected exact evidence audit, not a search, critical survivor, asymptotic family, or proof of universal formulas"
        receipt["status"] = "pass"
    except Exception as exc:
        receipt["status"] = "fail"
        receipt["failures"].append({"type": type(exc).__name__, "message": str(exc)})
    finally:
        signal.alarm(0)
        receipt["elapsed_seconds"] = time.monotonic() - started
        body = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
        assert len(body.encode()) < 1_000_000
        with target.open("x", encoding="utf-8") as stream:
            stream.write(body)
        print(json.dumps({"status": receipt["status"], "evaluator_calls": receipt["evaluator_calls"],
                          "selected_check_groups": receipt["selected_check_groups"],
                          "elapsed_seconds": receipt["elapsed_seconds"], "failures": receipt["failures"],
                          "receipt_sha256": digest(target)}, sort_keys=True))
    if receipt["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
