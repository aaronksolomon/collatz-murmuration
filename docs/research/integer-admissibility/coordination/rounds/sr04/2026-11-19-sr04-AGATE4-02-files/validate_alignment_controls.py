"""Preregistered fixed native/rational alignment controls; no source search."""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import time

HERE = Path(__file__).resolve().parent
N, U = 485, 306
POW2, POW3 = 2**N, 3**U
D = POW2 - POW3
G = Fraction(D, POW2)
M, B = 2256663, 78533882356
X = 3846146139368441511935


def fraction_record(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def dec(value: Fraction | int) -> Decimal:
    value = Fraction(value)
    return Decimal(value.numerator) / Decimal(value.denominator)


def alignment_precision(root_ratio: Fraction) -> Decimal | None:
    if root_ratio == 1:
        return None
    if 0 < root_ratio < Fraction(1, 8):
        # Stable -log(1-r): ordinary Decimal subtraction could erase r.
        r = dec(root_ratio)
        term, total, k = r, r, 1
        while True:
            k += 1
            term *= r
            added = term / k
            updated = total + added
            if updated == total:
                return total / Decimal(2).ln()
            total = updated
    return -dec(abs(1 - root_ratio)).ln() / Decimal(2).ln()


def format_decimal(value: Decimal | None) -> str:
    return "infinite (exact rational closure)" if value is None else format(value, ".45g")


def native_case(label: str, start: int) -> dict:
    states, bits = [start], []
    rho, odds = 0, 0
    correction = Fraction(1)
    for j in range(N):
        value = states[-1]
        bit = value & 1
        bits.append(bit)
        if bit:
            correction *= Fraction(3 * value + 1, 3 * value)
            rho = 3 * rho + 2**j
            odds += 1
            states.append((3 * value + 1) // 2)
        else:
            states.append(value // 2)
    end = states[-1]
    error = abs(end - start)
    if odds != U or min(states) <= 2 or error == 0:
        raise ValueError(f"Target predicate failure: {label}")
    if POW2 * end != POW3 * start + rho:
        raise ValueError(f"Affine numerator failure: {label}")
    if correction != Fraction(POW2 * end, POW3 * start):
        raise ValueError(f"Correction product failure: {label}")
    ratio = Fraction(rho, D * start)
    delta = abs(1 - ratio)
    if delta != Fraction(POW2 * error, D * start):
        raise ValueError(f"Alignment identity failure: {label}")
    with localcontext() as ctx:
        ctx.prec = 120
        ln2 = Decimal(2).ln()
        height = Decimal(start).ln() / ln2
        pend = (Decimal(start) / Decimal(error)).ln() / ln2
        palign = alignment_precision(ratio)
        pbase = -dec(G).ln() / ln2
        description = {
            "height_bits": format_decimal(height),
            "row_baseline_bits": format_decimal(pbase),
            "alignment_bonus_bits": format_decimal(palign),
            "endpoint_precision_bits": format_decimal(pend),
            "endpoint_quality": format_decimal(pend / height),
            "root_entrance_ratio_decimal": format_decimal(dec(ratio)),
        }
    return {
        "label": label, "domain": "native positive integers",
        "start": start, "end": end, "error": error,
        "n": N, "u": odds, "all_states_above_two": True,
        "rho": rho, "root": fraction_record(Fraction(rho, D)),
        "root_entrance_ratio": fraction_record(ratio),
        "signed_root_offset": fraction_record(ratio - 1),
        "alignment_gap": fraction_record(delta),
        "correction_product": fraction_record(correction),
        "first_descent": next((j for j, v in enumerate(states) if v < start), None),
        "word": "".join(map(str, bits)), "states": states,
        "description": description,
    }


def rational_root_case(native: dict) -> dict:
    root = Fraction(native["rho"], D)
    states, correction = [root], Fraction(1)
    prefix_odds = 0
    all_proper_expanding = True
    localization_parity = True
    for j, symbol in enumerate(native["word"]):
        value = states[-1]
        bit = int(symbol)
        localization_parity &= value.denominator % 2 == 1 and value.numerator % 2 == bit
        if bit:
            correction *= (3 * value + 1) / (3 * value)
            states.append((3 * value + 1) / 2)
            prefix_odds += 1
        else:
            states.append(value / 2)
        if j + 1 < N:
            all_proper_expanding &= 3**prefix_odds > 2**(j + 1)
    if states[-1] != root or min(states) <= 2 or not localization_parity:
        raise ValueError("Matched rational cycle checks failed")
    if not all_proper_expanding or correction != Fraction(POW2, POW3):
        raise ValueError("Matched rational coefficient/correction checks failed")
    return {
        "label": "W1-rational-closing-root",
        "domain": "non-native rational, odd-denominator localization",
        "start": fraction_record(root), "end": fraction_record(states[-1]),
        "n": N, "u": prefix_odds, "all_states_above_two": True,
        "ordinary_integer_start": root.denominator == 1,
        "localization_parity_verified": localization_parity,
        "all_proper_prefix_coefficients_expand": all_proper_expanding,
        "root_entrance_ratio": fraction_record(Fraction(1)),
        "alignment_gap": fraction_record(Fraction(0)),
        "alignment_bonus": "infinite (exact rational closure; not a native target)",
        "correction_product": fraction_record(correction),
        "minimum": fraction_record(min(states)),
        "maximum": fraction_record(max(states)),
        "word": native["word"],
        "states": [fraction_record(v) for v in states],
    }


def main() -> None:
    begun = time.monotonic()
    output = {
        "status": "running", "python": platform.python_version(),
        "source": "AGATE4 wave2 preregistered fixed controls",
        "native_transitions": 0, "rational_transitions": 0,
        "cases": [], "checks": {},
    }
    with (HERE / "alignment-progress.jsonl").open("w", encoding="utf-8") as stream:
        def checkpoint(event: dict) -> None:
            record = json.dumps(event, sort_keys=True)
            stream.write(record + "\n")
            stream.flush()
            print(record, flush=True)
            (HERE / "alignment-controls.json").write_text(
                json.dumps(output, indent=2) + "\n", encoding="utf-8")

        try:
            cases = [
                ("W1", X), ("even-phase-2x", 2 * X),
                ("odd-forward-phase", (3 * X + 1) // 2),
                ("reverse-three-phase", (8 * X - 1) // 3),
                ("unit-smaller-merger", (8 * X - 1) // 3 - 1),
                ("positive-lift-one", X + POW2),
            ]
            for label, start in cases:
                if time.monotonic() - begun > 60:
                    raise TimeoutError("Preregistered 60-second ceiling reached")
                case = native_case(label, start)
                output["cases"].append(case)
                output["native_transitions"] += N
                checkpoint({
                    "event": "native-case", "label": label, "start": start,
                    "alignment_bonus_bits": case["description"]["alignment_bonus_bits"],
                    "transitions": output["native_transitions"],
                })
            output["cases"].append(rational_root_case(output["cases"][0]))
            output["rational_transitions"] = N
            checkpoint({"event": "rational-control", "closure": True,
                        "ordinary_integer": False, "transitions": N})

            def gap(index: int) -> Fraction:
                r = output["cases"][index]["alignment_gap"]
                return Fraction(int(r["numerator"]), int(r["denominator"]))

            A = Fraction(3 * M + 1, 3 * M)
            error = output["cases"][0]["error"]
            carry_pairs = [(k0, k1) for k1 in range(3)
                           for k0 in range((15 - 6 * k1) // 2 + 1)]
            checks = {
                "even_phase_preserves_alignment": gap(1) == gap(0),
                "odd_forward_improves_alignment": gap(2) < gap(0),
                "reverse_three_worsens_alignment": gap(3) > gap(0),
                "unit_merger_improves_over_phase": gap(4) < gap(3),
                "unit_merger_improves_over_W1": gap(4) < gap(0),
                "merger_comparison_exact_guard": 4 * error < 3 * X,
                "positive_lift_worsens_alignment": gap(5) > gap(0),
                "all_six_above_B": all(c["start"] > B for c in output["cases"][:6]),
                "initial_zero_budget_lower": M * 2**15 <= B,
                "initial_zero_budget_upper": B < M * 2**16,
                "small_source_bit_bound": B < 2**37,
                "row_gap_lower_bound": G > Fraction(1, 1024),
                "local_alignment_diameter_bound": 1025 * (A**2 - 1) < Fraction(1, 3000),
                "two_index_carry_count": len(carry_pairs) == 15,
                "common_third_odd_clock_bound": 15 + 1 + 5 + 2 == 23,
                "rational_control_not_integer": not output["cases"][6]["ordinary_integer_start"],
                "rational_control_early_odd_below_M":
                    Fraction(int(output["cases"][6]["start"]["numerator"]),
                             int(output["cases"][6]["start"]["denominator"])) < M,
                "exact_native_transition_count": output["native_transitions"] == 2910,
                "exact_rational_transition_count": output["rational_transitions"] == 485,
            }
            output["checks"] = checks
            output["fixed_scalars"] = {
                "M": M, "B": B, "g": fraction_record(G), "A": fraction_record(A),
                "carry_pairs": carry_pairs,
                "local_diameter_bound": fraction_record((1 + G) * (A**2 - 1) / G),
            }
            if not all(checks.values()):
                raise ValueError("A named fixed comparison failed")
            output["status"] = "PASS"
            output["elapsed_seconds"] = time.monotonic() - begun
            checkpoint({"event": "finish", "status": "PASS",
                        "named_checks": len(checks),
                        "native_transitions": output["native_transitions"],
                        "rational_transitions": output["rational_transitions"]})
        except Exception as exc:
            output["status"] = "FAILED"
            output["error"] = repr(exc)
            output["elapsed_seconds"] = time.monotonic() - begun
            checkpoint({"event": "failure", "error": repr(exc)})
            raise


if __name__ == "__main__":
    main()
