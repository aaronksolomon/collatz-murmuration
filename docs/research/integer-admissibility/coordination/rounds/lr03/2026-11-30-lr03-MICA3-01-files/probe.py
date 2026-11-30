"""Bounded native-prefix falsification panel for MICA3's half-dominant lemma."""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

OWN = Path(__file__).resolve().parent
ROUND = OWN.parent
EVALUATOR = (
    ROUND.parent
    / "lr02"
    / "2026-11-26-lr02-CPR1-01-files"
    / "evaluate.py"
)
SEED_FIRST = 3
SEED_LAST = 8192
MAX_STEPS = 512
MAX_SECONDS = 120


def save_json(path: Path, value: object) -> None:
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def main() -> None:
    started = time.monotonic()
    counts = {
        "seeds_completed": 0,
        "shortcut_transitions": 0,
        "eligible_prefixes": 0,
        "half_dominant_prefixes": 0,
        "half_dominant_positive_raw": 0,
        "half_dominant_ascending": 0,
        "half_dominant_closing": 0,
        "failures": 0,
    }
    selected: dict[str, dict] = {}
    failures: list[dict] = []
    status = "completed"
    with (OWN / "checkpoints.jsonl").open("x", encoding="utf-8") as checkpoints:
        for seed in range(SEED_FIRST, SEED_LAST + 1):
            value = seed
            pow2 = 1
            pow3 = 1
            odd_count = 0
            minimum_odd: int | None = None
            minimum_odd_number = 0
            for length in range(1, MAX_STEPS + 1):
                if value & 1:
                    odd_count += 1
                    if minimum_odd is None or value < minimum_odd:
                        minimum_odd = value
                        minimum_odd_number = odd_count
                    value = (3 * value + 1) // 2
                    pow3 *= 3
                else:
                    value //= 2
                pow2 *= 2
                counts["shortcut_transitions"] += 1
                if value <= 2:
                    break
                if odd_count == 0 or pow3 >= pow2:
                    continue
                counts["eligible_prefixes"] += 1
                determinant = pow2 - pow3
                numerator = pow2 * value - pow3 * seed
                denominator = determinant * seed
                error = abs(denominator - numerator)
                candidate = {
                    "seed": str(seed),
                    "length": length,
                    "row": [length, odd_count],
                    "end": str(value),
                    "root_share": str(Fraction(numerator, denominator)),
                    "raw_error": str(Fraction(error, denominator)),
                    "minimum_odd": str(minimum_odd),
                    "remaining_odds_from_first_minimum": (
                        odd_count - minimum_odd_number + 1
                    ),
                    "beta": str(Fraction(numerator, pow2)),
                }
                old = selected.get("best_alignment_contrast")
                if old is None or Fraction(error, denominator) < Fraction(
                    old["raw_error"]
                ):
                    selected["best_alignment_contrast"] = candidate
                if minimum_odd is None:
                    raise ArithmeticError("Eligible positive-odd prefix has no odd source.")
                half_dominant = (
                    (3 * minimum_odd + 1) ** 2 * pow3 * seed
                    >= (3 * minimum_odd) ** 2 * pow2 * value
                )
                if not half_dominant:
                    continue
                counts["half_dominant_prefixes"] += 1
                positive_raw = error < denominator
                counts["half_dominant_positive_raw"] += int(positive_raw)
                counts["half_dominant_ascending"] += int(value > seed)
                counts["half_dominant_closing"] += int(value == seed)
                failed = []
                if odd_count - minimum_odd_number + 1 > 2:
                    failed.append("remaining_odd_count")
                if 25 * numerator > 38 * pow2:
                    failed.append("intercept_bound")
                if value == seed:
                    failed.append("closure")
                if value < seed and 63 * numerator > 38 * denominator:
                    failed.append("descending_share")
                if value > seed and 13 * numerator < 38 * denominator:
                    failed.append("ascending_share")
                if failed:
                    failures.append({**candidate, "failed": failed})
                    counts["failures"] += 1
                old = selected.get("best_half_dominant_alignment")
                if old is None or Fraction(error, denominator) < Fraction(
                    old["raw_error"]
                ):
                    selected["best_half_dominant_alignment"] = candidate
                old = selected.get("longest_half_dominant")
                if old is None or length > old["length"]:
                    selected["longest_half_dominant"] = candidate
                if seed > pow2:
                    old = selected.get("observed_lift_half_dominant")
                    if old is None or length > old["length"]:
                        selected["observed_lift_half_dominant"] = candidate
                if len(failures) >= 10:
                    status = "stopped_after_failures"
                    break
            counts["seeds_completed"] += 1
            if seed % 512 == 0 or seed == SEED_LAST or failures:
                checkpoint = {
                    "last_seed": seed,
                    "counts": counts.copy(),
                    "elapsed_seconds": time.monotonic() - started,
                    "selected": selected,
                    "failures": failures,
                }
                checkpoints.write(json.dumps(checkpoint, sort_keys=True) + "\n")
                checkpoints.flush()
                print(json.dumps({"seed": seed, **counts}), flush=True)
            if failures:
                status = "stopped_after_failures"
                break
            if time.monotonic() - started > MAX_SECONDS:
                status = "time_limit_partial"
                break
    save_json(
        OWN / "summary.json",
        {
            "status": status,
            "domain": {
                "seed_first": SEED_FIRST,
                "seed_last": SEED_LAST,
                "max_steps": MAX_STEPS,
                "termination": "before endpoint at or below two",
            },
            "counts": counts,
            "elapsed_seconds": time.monotonic() - started,
            "python": sys.version,
            "selected": selected,
            "failures": failures,
        },
    )
    spec = importlib.util.spec_from_file_location("lr02_exact_evaluator", EVALUATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError("Frozen evaluator could not be loaded.")
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)
    grouped: dict[tuple[str, int], list[str]] = {}
    for reason, candidate in selected.items():
        grouped.setdefault((candidate["seed"], candidate["length"]), []).append(reason)
    with (
        (OWN / "requests.jsonl").open("x", encoding="utf-8") as requests,
        (OWN / "witnesses-01.jsonl").open("x", encoding="utf-8") as witnesses,
    ):
        for (seed, length), reasons in grouped.items():
            request = {
                "seed": seed,
                "offset": 0,
                "length": length,
                "provenance": {
                    "generator": "bounded-native-prefix-panel",
                    "phase": "original seed cut",
                    "reason": reasons,
                    "prior_coverage": (
                        "Small convergent controls, not target-wide survivors; "
                        "MICA3 half-dominance and natural-scale diagnostic."
                    ),
                    "contrast": (
                        "Half-dominant necessity versus nonatomic raw-alignment "
                        "contrast; observed seed/lift retained."
                    ),
                    "source_commit": "c6668b193b504d5a14bdbd0b7912527ab82abdc4",
                    "selection_domain": [SEED_FIRST, SEED_LAST, MAX_STEPS],
                },
            }
            record = evaluator.evaluate_request(request)
            actual = record["observed_or_lifted"] or record["least"]
            if actual["start"] != seed or not actual["survives_above_two"]:
                raise ArithmeticError("Evaluator changed the observed object.")
            requests.write(json.dumps(request, sort_keys=True) + "\n")
            requests.flush()
            witnesses.write(json.dumps(record, sort_keys=True) + "\n")
            witnesses.flush()
    print(
        json.dumps(
            {
                "status": status,
                "counts": counts,
                "selected_witnesses": len(grouped),
                "elapsed_seconds": time.monotonic() - started,
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
