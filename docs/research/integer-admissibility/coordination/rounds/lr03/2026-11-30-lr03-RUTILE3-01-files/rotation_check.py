"""Fixed RUTILE3/CHERT3 same-object seam comparison, with no candidate search."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
EVALUATOR = REPO / "docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"


def ratio(q: Fraction) -> dict[str, str]:
    return {"numerator": str(q.numerator), "denominator": str(q.denominator)}


def from_ratio(q: dict[str, str]) -> Fraction:
    return Fraction(int(q["numerator"]), int(q["denominator"]))


def main() -> None:
    started = time.monotonic()
    names = ["requests-02.jsonl", "witnesses-02.jsonl", "rotation-comparison.json"]
    if any((HERE / name).exists() for name in names):
        raise FileExistsError("Preserve prior fixed-comparison outputs.")
    records = [json.loads(line) for line in (HERE / "witnesses-01.jsonl").read_text().splitlines()]
    matches = [r for r in records if r["request"]["provenance"]["generator"] == "selected-early-b1"]
    if len(matches) != 1:
        raise ValueError("Expected one fixed source record.")
    original_record = matches[0]
    original = original_record["observed_or_lifted"] or original_record["least"]
    word = original["word"]
    states = list(map(int, original["states"]))
    minimum = min(states)
    cut = states.index(minimum)
    n, u = len(word), word.count("1")
    x, y = states[0], states[-1]
    if (x, y, n, u, minimum, cut) != (649, 650, 73, 46, 31, 25):
        raise ValueError("Fixed comparison source differs from preregistered data.")
    rotated = word[cut:] + word[:cut]
    prefix_u = word[:cut].count("1")
    suffix_u = u - prefix_u
    displacement = y - x
    suffix_modulus = 2 ** (n - cut)
    seam_lift = (-displacement * pow(3 ** suffix_u, -1, 2 ** cut)) % (2 ** cut)
    if not 0 < minimum < suffix_modulus:
        raise ValueError("Ordinary representative precondition failed.")
    expected_address = minimum + suffix_modulus * seam_lift
    provenance = {
        "generator": "fixed-minimum-rotation-of-649",
        "phase": "least-address replay of rotation at actual first minimum, index 25",
        "reason": "Compare RU3-L correction visit with CHERT3 C5 paid seam on the same original word.",
        "prior_coverage": "CHERT3/01 C5; RUTILE3/01 RU3-L. This is a separate native address, not the actual visited state.",
        "contrast": "original strongly aligned path versus separately admitted rotated word",
        "parent_word_id": original["word_id"],
        "parent_start": str(x),
        "cut": cut,
        "actual_visited_state": str(minimum),
    }
    request = {"word": rotated, "expected_row": [n, u], "provenance": provenance}
    spec = importlib.util.spec_from_file_location("rutile3_fixed_evaluator", EVALUATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError("Evaluator cannot be loaded.")
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)
    replayed_original = evaluator.evaluate_request(original_record["request"])
    if replayed_original != original_record:
        raise ArithmeticError("Preserved original does not reproduce.")
    rotated_record = evaluator.evaluate_request(request)
    obj = rotated_record["least"]
    if int(obj["start"]) != expected_address:
        raise ArithmeticError("Exact seam lift/address formula failed.")
    theta = from_ratio(original["theta"])
    root = from_ratio(original["root"])
    gap = 1 - theta
    root_at_cut = minimum + Fraction(3 ** prefix_u, 2 ** cut) * displacement / gap
    if from_ratio(obj["root"]) != root_at_cut:
        raise ArithmeticError("Transported rational root mismatch.")
    original_error = from_ratio(original["root_relative_error"])
    coarse_share_bound = (1 + original_error) * minimum / (minimum + suffix_modulus)
    rotated_share = from_ratio(obj["root_share"])
    if rotated_share > coarse_share_bound:
        raise ArithmeticError("Source-specific rotation share bound failed.")

    trial_value = minimum
    first_mismatch = None
    for index, bit in enumerate(rotated):
        if trial_value % 2 != int(bit):
            first_mismatch = {"index": index, "state": str(trial_value), "prescribed_bit": int(bit), "actual_bit": trial_value % 2}
            break
        trial_value = (3 * trial_value + 1) // 2 if trial_value % 2 else trial_value // 2
    if first_mismatch is None or first_mismatch["index"] != n - cut:
        raise ArithmeticError("Expected immediate unpaid seam did not occur.")

    pair_correction = Fraction(1)
    for value in states[cut:cut + 2]:
        if value % 2 != 1:
            raise ValueError("The fixed source pair is not odd.")
        pair_correction *= Fraction(3 * value + 1, 3 * value)
    threshold_product = 1 + Fraction(1, 2) * (1 / theta - 1)
    pair_supplies_half_threshold = pair_correction ** 2 >= threshold_product
    if not pair_supplies_half_threshold:
        raise ArithmeticError("Declared actual pair does not carry half the required correction.")

    out = {
        "source_record": "witnesses-01.jsonl:selected-early-b1",
        "source_work": "CHERT3/01 blob 20484a4ca7bfb99e908b0810db905e502c87601a; RUTILE3/01",
        "original_word_id": original["word_id"],
        "original_start": str(x),
        "original_end": str(y),
        "original_row": [n, u],
        "original_root_share": original["root_share"],
        "original_error": original["root_relative_error"],
        "actual_minimum": str(minimum),
        "cut": cut,
        "prefix_odd_count": prefix_u,
        "suffix_odd_count": suffix_u,
        "suffix_length": n - cut,
        "signed_displacement": str(displacement),
        "suffix_modulus": str(suffix_modulus),
        "seam_lift_t": str(seam_lift),
        "expected_rotated_address": str(expected_address),
        "transported_root": ratio(root_at_cut),
        "rotated_word_id": obj["word_id"],
        "rotated_root_share": obj["root_share"],
        "rotated_error": obj["root_relative_error"],
        "rotated_survives": obj["survives_above_two"],
        "coarse_rotated_share_bound": ratio(coarse_share_bound),
        "actual_source_first_mismatch": first_mismatch,
        "heavy_pair": list(map(str, states[cut:cut + 2])),
        "heavy_pair_correction": ratio(pair_correction),
        "required_threshold_product": ratio(threshold_product),
        "pair_supplies_half_threshold_exact": pair_supplies_half_threshold,
        "evaluator_sha256": hashlib.sha256(EVALUATOR.read_bytes()).hexdigest(),
        "elapsed_seconds": time.monotonic() - started,
        "status": "completed",
    }
    if out["elapsed_seconds"] > 10:
        raise RuntimeError("Fixed comparison exceeded its elapsed bound.")
    with (HERE / names[0]).open("x") as req, (HERE / names[1]).open("x") as wit:
        req.write(json.dumps(request, sort_keys=True) + "\n")
        req.flush()
        wit.write(json.dumps(rotated_record, sort_keys=True) + "\n")
        wit.flush()
    (HERE / names[2]).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(out, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

