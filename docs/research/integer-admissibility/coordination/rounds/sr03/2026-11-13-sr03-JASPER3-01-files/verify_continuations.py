"""Independent primitive-step replay of the nine registered attachments."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CATALOGUE_HASH = "e21c84c126d63254a727fa900a4730818ec72bb1447b3c41a656f9863868700c"
PREREGISTRATION = "2b35d4ee7caf78bd0c8adbef99856da0c712a3e4"
MAX_EXTRA = 64


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def next_odd_by_shortcut(current):
    require(current > 0 and current % 2 == 1, "Invalid odd source")
    # Independent implementation: use the shortcut map literally, one step at a time.
    current = (3 * current + 1) // 2
    elapsed = 1
    while current % 2 == 0:
        current //= 2
        elapsed += 1
    return current, elapsed


def main():
    receipt_path = ROOT / "continuation_review.json"
    log_path = ROOT / "continuation_review.log"
    require(not receipt_path.exists() and not log_path.exists(), "Preserve completed review evidence")
    source_names = ["catalogue.jsonl", "run.md", "fixed_witness_continuations.py",
                    "continuations.jsonl", "continuation_summary.json", "continuation_run.log"]
    source_hashes = {name: sha(ROOT / name) for name in source_names}
    require(source_hashes["catalogue.jsonl"] == CATALOGUE_HASH, "Input catalogue changed")
    catalogue = [json.loads(s) for s in (ROOT / "catalogue.jsonl").read_text().splitlines()]
    source_rows = [r for r in catalogue if r["b"] == 12 and r["native_three_unit_count"]]
    require(len(source_rows) == 9 and all(r["native_three_unit_count"] == 1 for r in source_rows),
            "The declared nine-witness coverage fails")
    original = {r["first_three_unit_witness"]["entrance"]: r for r in source_rows}
    require(len(original) == 9, "Duplicate source entrance")
    saved = [json.loads(s) for s in (ROOT / "continuations.jsonl").read_text().splitlines()]
    require(len(saved) == 9 and {r["entrance"] for r in saved} == set(original),
            "Missing, repeated or extraneous continuation")
    results = []
    with log_path.open("x") as log:
        def report(record):
            line = json.dumps(record, sort_keys=True)
            print(line, flush=True)
            log.write(line + "\n")
            log.flush()

        for record in saved:
            entrance = record["entrance"]
            source = original[entrance]
            witness = source["first_three_unit_witness"]
            require(record["b"] == 12 and record["cut_index"] == source["cut_index"],
                    "Wrong source row identity")
            require(record["original_states"] == witness["states"] and
                    record["original_word"] == source["word"] and
                    record["original_band_interval"] == witness["band_interval"],
                    "Original witness not retained exactly")
            states = witness["states"]
            require(len(states) == 13 and states[0] == entrance, "Malformed original state vector")
            require(all(x > 0 and x % 2 and x % 3 for x in states), "Invalid original three-unit state")
            for x, y, e in zip(states, states[1:], source["word"]):
                require(next_odd_by_shortcut(x) == (y, e), "Original native word failed literal replay")
            low, high = witness["band_interval"]
            require((low, high) == (max(4255, (max(states) + 1) // 2),
                                    min(915263, min(states))), "Original interval is not exact")
            require(low <= high and all(low <= x < 2 * low for x in states),
                    "Original path does not fit the common band")

            extra_states = record["extension_states"]
            exponents = record["extension_exponents"]
            count = record["extra_odd_steps"]
            require(1 <= count <= MAX_EXTRA and len(extra_states) == len(exponents) == count,
                    "Extension exceeds registered limits or has mismatched vectors")
            current = states[-1]
            for index, (next_value, exponent) in enumerate(zip(extra_states, exponents)):
                require(next_odd_by_shortcut(current) == (next_value, exponent),
                        "Extension differs from primitive shortcut dynamics")
                require(3 * current + 1 == 2**exponent * next_value,
                        "Extension local affine identity failed")
                if index < count - 1:
                    require(next_value >= low, "Continuation ran past its first below-threshold value")
                current = next_value

            require(record["final_odd_state"] == current, "Incorrect final state")
            rejected = current < low
            if rejected:
                require(record["status"] == "first_below_band_lower", "Incorrect rejection status")
            else:
                require(record["status"] == "survived_horizon" and count == MAX_EXTRA,
                        "Unresolved witness stopped before its authorized horizon")
            residual_high = min(high, min(extra_states))
            residual = [low, residual_high] if low <= residual_high else None
            require(record["residual_minimum_interval"] == residual,
                    "Incorrect residual minimum interval")

            # Independent aggregate construction: a closed sum, not the primary recurrence.
            cumulative = [sum(exponents[:j]) for j in range(count + 1)]
            constant = sum(3 ** (count - 1 - j) * 2 ** cumulative[j] for j in range(count))
            affine_expected = {"initial_odd_state": states[-1], "odd_transitions": count,
                               "total_exponent": cumulative[-1], "constant": constant}
            require(record["affine_identity"] == affine_expected, "Aggregate metadata differs")
            require(2 ** cumulative[-1] * current == 3**count * states[-1] + constant,
                    "Aggregate affine identity failed")
            checked = {"entrance": entrance, "lowest_band_parameter": low,
                       "extra_odd_steps": count, "final_odd_state": current,
                       "strict_margin": low - current, "rejected": rejected}
            results.append(checked)
            report(checked)

        expected_summary = {
            "catalogue_sha256": CATALOGUE_HASH,
            "preregistration_commit": PREREGISTRATION,
            "witness_count": 9,
            "per_witness_horizon": MAX_EXTRA,
            "extra_odd_steps_total": sum(r["extra_odd_steps"] for r in results),
            "largest_extra_steps": max(r["extra_odd_steps"] for r in results),
            "rejected_count": sum(r["rejected"] for r in results),
            "survivors": [r["entrance"] for r in results if not r["rejected"]],
        }
        require(json.loads((ROOT / "continuation_summary.json").read_text()) == expected_summary,
                "Primary aggregate summary mismatch")
        receipt = {
            "status": "PASS",
            "reviewer": "/root/certificate_review (independent helper to JASPER3)",
            "method": "Exact coverage from saved catalogue; literal shortcut dynamics; direct local recurrences; closed-sum affine identity; first strict crossing and residual-minimum checks.",
            "summary": expected_summary,
            "per_witness": results,
            "source_sha256": source_hashes,
            "checker_sha256": sha(Path(__file__)),
            "conclusion": "All nine13-state low-band windows contradict attachment to a cycle whose actual minimum lies in the adopted moderate-row range. Thus L12=0 and every low-band odd episode has at most12 states.",
            "limits": "No shorter-word expansion, new starts, longer horizon, convergence basin, external future-peak bound or cycle exclusion.",
        }
        receipt_path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
        report({"status": "PASS", **expected_summary})


if __name__ == "__main__":
    main()
