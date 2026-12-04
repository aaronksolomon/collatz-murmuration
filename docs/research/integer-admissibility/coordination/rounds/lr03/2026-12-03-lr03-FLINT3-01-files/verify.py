"""Fixed-list FLINT3 verification. No generator or census."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import platform
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
EVALUATOR = HERE.parents[1] / "lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"
EXPECTED_HASH = "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def fraction(value: dict[str, str]) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def main() -> None:
    started = time.perf_counter()
    digest = hashlib.sha256(EVALUATOR.read_bytes()).hexdigest()
    require(digest == EXPECTED_HASH, "Frozen evaluator hash mismatch")
    spec = importlib.util.spec_from_file_location("lr02_frozen", EVALUATOR)
    require(spec is not None and spec.loader is not None, "Cannot load evaluator")
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)

    requests = [json.loads(s) for s in (HERE / "requests.jsonl").read_text().splitlines() if s]
    require(len(requests) == 8, "Fixed request count changed")
    rows = []
    actual = []
    transition_count = 0
    with (HERE / "witnesses-01.jsonl").open("x") as out, (HERE / "run.log").open("x") as log:
        for index, request in enumerate(requests):
            require(time.perf_counter() - started < 30, "Time ceiling reached")
            record = evaluator.evaluate_request(request)
            out.write(json.dumps(record, sort_keys=True) + "\n")
            out.flush()
            observation = record["observed_or_lifted"] or record["least"]
            actual.append(observation)
            transition_count += record["least"]["n"]
            if record["observed_or_lifted"] is not None:
                transition_count += observation["n"]
            require(transition_count <= 150, "Transition ceiling exceeded")
            require(observation["start"] == request["seed"], "Actual entrance was replaced")
            require(observation["survives_above_two"], "Supplied path fails survival")
            require(observation["full_native_join"], "Native join failed")
            require(observation["source_distinct"], "Supplied sources repeat")
            states = list(map(int, observation["states"]))
            odds = [states[i] for i in observation["odd_source_positions"]]
            weights = [math.log1p(1 / (3 * value)) for value in odds]
            omega = math.fsum(weights)
            root = fraction(observation["root"])
            error = fraction(observation["root_relative_error"])
            rows.append({
                "index": index, "start": observation["start"], "end": observation["end"],
                "n": observation["n"], "u": observation["u"], "word": observation["word"],
                "least_positive_address": observation["least_positive_address"],
                "actual_lift": observation["lift"],
                "theta": str(fraction(observation["theta"])),
                "root": str(root), "root_share": str(fraction(observation["root_share"])),
                "root_relative_error": str(error), "absolute_root_gap": str(abs(int(observation["start"]) - root)),
                "raw_alignment_bits": -math.log2(float(error)),
                "correction_product": str(fraction(observation["correction_product"])),
                "omega": omega, "largest_indexed_correction_share": max(weights) / omega,
                "minimum_odd_source": min(odds), "odd_sources": odds,
                "survives_above_two": observation["survives_above_two"],
                "source_distinct": observation["source_distinct"],
                "all_observed_states_distinct": len(set(states)) == len(states),
                "full_native_join": observation["full_native_join"],
            })
            message = f"verified {index + 1}/8: {observation['start']} -> {observation['end']} ({observation['n']},{observation['u']})"
            print(message, flush=True)
            log.write(message + "\n")
            log.flush()

        require(rows[0]["odd_sources"] == rows[1]["odd_sources"], "Extra halving changed odd visits")
        require(rows[0]["correction_product"] == rows[1]["correction_product"], "Extra halving changed correction")
        require(rows[6]["word"] == rows[7]["word"] == "11001", "Toy words changed")
        require(rows[6]["actual_lift"] == "0" and rows[7]["actual_lift"] == "1", "Toy lifts mismatch")
        cut = [int(actual[i]["states"][2]) for i in (6, 7)]
        require(cut == [44, 116], "Toy cut states mismatch")
        require(all(z % 8 == 4 and (4 * z - 5) % 9 == 0 for z in cut), "Cut congruences failed")
        require(cut[1] - cut[0] == 72, "Cut lattice mismatch")
        kappa = Fraction(1, 4)
        root = Fraction(31, 5)
        entrance_interval = (root / (2 - kappa), root / kappa)
        prefix = lambda value: (9 * value + 5) / 4
        cut_interval = tuple(prefix(v) for v in entrance_interval)
        width_ratio = (entrance_interval[1] - entrance_interval[0]) / 32
        require(width_ratio == (cut_interval[1] - cut_interval[0]) / 72, "Width invariant failed")
        require(entrance_interval[0] < 19 < entrance_interval[1], "Toy singleton absent")
        require(19 - 32 < entrance_interval[0] and 19 + 32 > entrance_interval[1], "Toy intersection not singleton")
        require(cut_interval[0] < 44 < cut_interval[1], "Cut singleton absent")

        summary = {
            "status": "complete", "python": platform.python_version(),
            "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "evaluator_sha256": digest,
            "requests_sha256": hashlib.sha256((HERE / "requests.jsonl").read_bytes()).hexdigest(),
            "requests": len(rows), "supplied_native_steps": sum(r["n"] for r in rows),
            "total_evaluator_transitions": transition_count, "failures": 0,
            "rows": rows,
            "toy_cut": {"prefix": "11", "suffix": "001",
                "prefix_map": "(9*x+5)/4", "suffix_class_mod_8": 4,
                "prefix_class_mod_9": 8, "combined_cut_class_mod_72": 44,
                "full_entrance_class_mod_32": 19, "actual_cut_states": cut,
                "kappa": str(kappa),
                "entrance_interval": list(map(str, entrance_interval)),
                "cut_interval": list(map(str, cut_interval)),
                "both_width_to_spacing_ratios": str(width_ratio),
                "entrance_intersection": [19], "cut_intersection": [44]},
            "elapsed_seconds": time.perf_counter() - started,
            "scope": "Eight specified paths only. No census or extremum certification."
        }
        (HERE / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        size = sum(p.stat().st_size for p in HERE.iterdir() if p.is_file())
        require(size <= 1024 * 1024, "Output ceiling exceeded")
        print(f"completed: {transition_count} transitions; {size} bytes in owned directory", flush=True)


if __name__ == "__main__":
    main()

