"""Independent replay of exactly the seven preregistered AGATE4/02 controls.

No producer implementation is imported. Native paths are regenerated from
their fixed integer starts. The rational start and its reference word are
reconstructed from that independent W1 replay, not copied from saved states.
The saved producer evidence is used only as a comparison target.
"""

from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
N, U = 485, 306
MODULUS, ODD_POWER = 2**N, 3**U
D = MODULUS - ODD_POWER
G = Fraction(D, MODULUS)
M, B = 2256663, 78533882356
A = 1 + Fraction(1, 3 * M)
W1 = 3846146139368441511935
FIXED_STARTS = (
    ("W1", W1),
    ("even-phase-2x", 2 * W1),
    ("odd-forward-phase", (3 * W1 + 1) // 2),
    ("reverse-three-phase", (8 * W1 - 1) // 3),
    ("unit-smaller-merger", (8 * W1 - 1) // 3 - 1),
    ("positive-lift-one", W1 + MODULUS),
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fraction_from_record(value) -> Fraction:
    if isinstance(value, dict):
        return Fraction(int(value["numerator"]), int(value["denominator"]))
    return Fraction(value)


def fraction_record(value: Fraction) -> dict:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def replay(start: Fraction) -> dict:
    """Choose every branch by actual reduced-numerator parity."""
    states = [Fraction(start)]
    symbols = []
    numerator = 0
    odd_count = 0
    correction = Fraction(1)
    expanding = True
    localization = True
    for clock in range(N):
        value = states[-1]
        if value.denominator % 2 != 1:
            localization = False
            raise ValueError("Even denominator outside the prescribed localization")
        bit = value.numerator % 2
        symbols.append(str(bit))
        if bit:
            numerator = 3 * numerator + 2**clock
            odd_count += 1
            correction *= 1 + Fraction(1, 3) / value
            next_value = (3 * value + 1) / 2
        else:
            next_value = value / 2
        states.append(next_value)
        if clock + 1 < N and 3**odd_count <= 2 ** (clock + 1):
            expanding = False
    x, y = states[0], states[-1]
    root = Fraction(numerator, D)
    return {
        "x": x,
        "y": y,
        "states": states,
        "word": "".join(symbols),
        "u": odd_count,
        "rho": numerator,
        "root": root,
        "ratio": root / x,
        "signed_offset": root / x - 1,
        "gap": abs(root / x - 1),
        "correction": correction,
        "localization": localization,
        "proper_prefixes_expand": expanding,
        "first_descent": next((j for j in range(1, N + 1) if states[j] < x), None),
    }


def decimal_metrics(path: dict) -> dict:
    # More than 140 fractional digits are needed to resolve the lifted gap
    # directly. This deliberately uses direct logarithms, independently of
    # the producer's small-ratio logarithm summation.
    with localcontext() as ctx:
        ctx.prec = 240
        dec = lambda q: Decimal(q.numerator) / Decimal(q.denominator)
        log_two = Decimal(2).ln()
        height = dec(path["x"]).ln() / log_two
        baseline = -dec(G).ln() / log_two
        bonus = -dec(path["gap"]).ln() / log_two
        precision = -(dec(abs(path["y"] - path["x"]) / path["x"])).ln() / log_two
        return {
            "height_bits": height,
            "row_baseline_bits": baseline,
            "alignment_bonus_bits": bonus,
            "endpoint_precision_bits": precision,
            "endpoint_quality": precision / height,
            "root_entrance_ratio_decimal": dec(path["ratio"]),
        }


def main() -> int:
    evidence_path = HERE / "alignment-controls.json"
    evidence_bytes = evidence_path.read_bytes()
    evidence = json.loads(evidence_bytes)
    stored = {entry["label"]: entry for entry in evidence["cases"]}
    checks = []
    results = []

    def check(name: str, condition: bool) -> None:
        checks.append({"name": name, "pass": bool(condition)})

    expected_labels = {name for name, _ in FIXED_STARTS} | {"W1-rational-closing-root"}
    check("exact_saved_control_set", len(stored) == 7 and set(stored) == expected_labels)
    paths = {}
    for label, start in FIXED_STARTS:
        path = replay(Fraction(start))
        paths[label] = path
        saved = stored[label]
        prefix = label + "/"
        check(prefix + "integer_states_and_signature", all(q.denominator == 1 for q in path["states"]) and path["u"] == U)
        check(prefix + "survival", min(path["states"]) > 2)
        check(prefix + "saved_start_endpoint_counts", saved["start"] == start and Fraction(saved["end"]) == path["y"] and saved["n"] == N and saved["u"] == U)
        check(prefix + "all_saved_states", path["states"] == [Fraction(q) for q in saved["states"]])
        check(prefix + "saved_word", path["word"] == saved["word"])
        check(prefix + "affine_numerator", path["rho"] == saved["rho"] == MODULUS * path["y"] - ODD_POWER * path["x"])
        check(prefix + "root", path["root"] == fraction_from_record(saved["root"]))
        check(prefix + "root_entrance_ratio", path["ratio"] == fraction_from_record(saved["root_entrance_ratio"]))
        check(prefix + "signed_root_offset", path["signed_offset"] == fraction_from_record(saved["signed_root_offset"]))
        check(prefix + "alignment_gap", path["gap"] == fraction_from_record(saved["alignment_gap"]) == abs(path["y"] - path["x"]) / (G * path["x"]))
        check(prefix + "actual_correction_product", path["correction"] == fraction_from_record(saved["correction_product"]) == MODULUS * path["y"] / (ODD_POWER * path["x"]))
        check(prefix + "first_descent", path["first_descent"] == saved["first_descent"])
        check(prefix + "saved_error", abs(path["y"] - path["x"]) == saved["error"])
        check(prefix + "early_odd_floor_on_fixed_path", all(value >= M for value, bit in zip(path["states"][:138], path["word"][:138]) if bit == "1"))
        check(prefix + "outside_unresolved_small_branch", path["x"] > B)
        metrics = decimal_metrics(path)
        with localcontext() as ctx:
            ctx.prec = 240
            for key, actual in metrics.items():
                claimed = Decimal(saved["description"][key])
                check(prefix + "description/" + key, abs(actual - claimed) <= abs(actual) * Decimal("1e-40"))
        state_bytes = json.dumps([int(q) for q in path["states"]], separators=(",", ":")).encode()
        results.append({
            "label": label,
            "domain": "native integer",
            "start": str(start),
            "end": str(int(path["y"])),
            "odd_sources": path["u"],
            "minimum": str(int(min(path["states"]))),
            "first_descent": path["first_descent"],
            "word_sha256": sha(path["word"].encode()),
            "replayed_states_sha256": sha(state_bytes),
            "root": fraction_record(path["root"]),
            "root_entrance_ratio": fraction_record(path["ratio"]),
            "alignment_gap": fraction_record(path["gap"]),
            "correction_product": fraction_record(path["correction"]),
            "descriptive_metrics": {key: format(value, ".45g") for key, value in metrics.items()},
        })

    base = paths["W1"]
    even = paths["even-phase-2x"]
    forward = paths["odd-forward-phase"]
    reverse = paths["reverse-three-phase"]
    edited = paths["unit-smaller-merger"]
    lift = paths["positive-lift-one"]
    x, y, error = base["x"], base["y"], base["x"] - base["y"]
    check("W1/published_endpoint", y == 3842216467152293957969)
    check("phase/endpoint_formulas", even["y"] == 2*y and forward["y"] == (3*y+1)/2 and reverse["y"] == (8*y-1)/3 and edited["y"] == reverse["y"])
    check("phase/even_gap_invariant", even["gap"] == base["gap"])
    check("phase/odd_exact_factor", forward["gap"] == base["gap"] * 3*x/(3*x+1) < base["gap"])
    check("phase/reverse_exact_factor", reverse["gap"] == base["gap"] * 8*x/(8*x-1) > base["gap"])
    check("merger/alignment_over_phase_and_W1", edited["gap"] < min(reverse["gap"], base["gap"]))
    check("merger/exact_W1_comparison_guard", 4*error < 3*x and (8*error-3)/(8*x-4) < error/x)
    check("merger/first_synchronized_clock_three", next(j for j in range(N+1) if reverse["states"][j] == edited["states"][j]) == 3 and reverse["states"][3:] == edited["states"][3:])
    check("merger/prefix_count_one", reverse["word"][:3] == "100" and edited["word"][:3] == "001")
    check("merger/actual_prefix_ratio_bound", reverse["x"] / edited["x"] < A)
    check("lift/same_word_root_and_endpoint", lift["word"] == base["word"] and lift["root"] == base["root"] and lift["y"] == y+ODD_POWER)
    check("lift/alignment_worsens", base["gap"] < lift["gap"] < 1)

    rational = replay(base["root"])
    saved = stored["W1-rational-closing-root"]
    check("rational/noninteger_start", rational["x"].denominator > 1 and rational["x"] == fraction_from_record(saved["start"]))
    check("rational/same_actual_localization_word", rational["localization"] and rational["word"] == base["word"] == saved["word"] and all(q.denominator % 2 == 1 for q in rational["states"]))
    check("rational/closure", rational["x"] == rational["y"] == fraction_from_record(saved["end"]))
    check("rational/all_saved_states", rational["states"] == [fraction_from_record(q) for q in saved["states"]])
    check("rational/signature_and_survival", rational["u"] == U and min(rational["states"]) > 2)
    check("rational/expanding_proper_prefixes", rational["proper_prefixes_expand"] and base["proper_prefixes_expand"])
    check("rational/minimum_at_root", min(rational["states"]) == rational["x"] == fraction_from_record(saved["minimum"]) and all(q > rational["x"] for q in rational["states"][1:-1]))
    check("rational/saved_maximum", max(rational["states"]) == fraction_from_record(saved["maximum"]))
    check("rational/zero_alignment_gap", rational["ratio"] == 1 and rational["gap"] == 0 == fraction_from_record(saved["alignment_gap"]))
    check("rational/exact_correction_for_closure", rational["correction"] == Fraction(MODULUS, ODD_POWER) == fraction_from_record(saved["correction_product"]))
    check("rational/early_low_odd_adverse_control", rational["word"][0] == "1" and 2 < rational["x"] < M)
    results.append({
        "label": "W1-rational-closing-root",
        "domain": "non-native rational with odd denominator",
        "start": fraction_record(rational["x"]),
        "end": fraction_record(rational["y"]),
        "word_sha256": sha(rational["word"].encode()),
        "replayed_states_sha256": sha(json.dumps([fraction_record(q) for q in rational["states"]], sort_keys=True, separators=(",", ":")).encode()),
        "alignment_gap": fraction_record(rational["gap"]),
        "correction_product": fraction_record(rational["correction"]),
        "logarithmic_bonus": "not evaluated: exact zero gap",
    })

    pairs = [(k0, k1) for k1 in range(3) for k0 in range(8) if 2*k0+6*k1 <= 15]
    diameter_bound = (1+G) / G * (A*A-1)
    check("scalar/initial_zero_budget", M*2**15 <= B < M*2**16)
    check("scalar/entrance_bit_bound", B < 2**37)
    check("scalar/row_gap", G > Fraction(1, 1024))
    check("scalar/diameter_constant", diameter_bound < 1025*(A*A-1) < Fraction(1, 3000))
    check("scalar/printed_coarse_constant_proof", A*A-1 < Fraction(7, 10*M) and M > 2152500)
    check("scalar/carry_pairs", len(pairs) == 15 and pairs == [tuple(p) for p in evidence["fixed_scalars"]["carry_pairs"]])
    check("scalar/third_odd_clock", 15+1+5+2 == 23 < 138)
    check("scalar/saved_g_A_and_diameter", G == fraction_from_record(evidence["fixed_scalars"]["g"]) and A == fraction_from_record(evidence["fixed_scalars"]["A"]) and diameter_bound == fraction_from_record(evidence["fixed_scalars"]["local_diameter_bound"]))
    check("scope/exact_transition_totals", len(FIXED_STARTS)*N == evidence["native_transitions"] == 2910 and N == evidence["rational_transitions"] == 485)

    passed = sum(item["pass"] for item in checks)
    receipt = {
        "reviewer": "/root/witness_verifier",
        "status": "PASS" if passed == len(checks) else "FAIL",
        "scope": "Exactly six preregistered native starts and their one matched rational closing control; no domain expansion or finite-envelope replay.",
        "independence": "No producer implementation read or imported; states, word, affine numerator and correction product independently regenerated.",
        "inputs": {
            "producer_evidence_sha256": sha(evidence_bytes),
            "preregistration_sha256": sha((HERE / "run.md").read_bytes()),
            "checker_sha256": sha(Path(__file__).read_bytes()),
        },
        "native_transitions": len(FIXED_STARTS)*N,
        "rational_transitions": N,
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
        "controls": results,
        "fixed_scalars": {
            "g": fraction_record(G),
            "A": fraction_record(A),
            "diameter_bound": fraction_record(diameter_bound),
            "carry_pairs": pairs,
        },
    }
    (HERE / "verification.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"], "checks_passed": passed, "checks_total": len(checks), "failures": [item["name"] for item in checks if not item["pass"]]}))
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
