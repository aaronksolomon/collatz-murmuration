"""Independent saved-data replay; imports no pilot implementation."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def v3(value: int) -> int:
    depth = 0
    while value % 3 == 0:
        value //= 3
        depth += 1
    return depth


def replay(word: dict, variant: dict) -> None:
    x = variant["start"]
    states = [x]
    scale, offset = Fraction(1), Fraction(0)
    sensitive = []
    for j, gap in enumerate(word["gaps"], 1):
        y, exponent = 3 * x + 1, 0
        while y % 2 == 0:
            y //= 2
            exponent += 1
        check(exponent == gap + 1, "exact gap mismatch")
        x = y
        states.append(x)
        scale, offset = 3 * scale / 2**exponent, (3 * offset + 1) / 2**exponent
        check(x == scale * states[0] + offset, "affine replay mismatch")
        center = (offset + 1) / scale
        if center.denominator == 1:
            sensitive.append(j)
            check(v3(x + 1) == j + v3(states[0] + int(center)), "sensitive valuation mismatch")
        else:
            check(v3(x + 1) < j, "forced valuation bound mismatch")
    nu = [v3(value + 1) for value in states]
    repairs, surcharges = [], []
    for j, gap in enumerate(word["gaps"]):
        if gap:
            m = v3(2**gap - 1)
            repairs.append(1 + nu[j] - min(nu[j + 1], m))
            surcharges.append(max(0, nu[j + 1] - m))
        else:
            repairs.append(0)
            surcharges.append(0)
            check(nu[j + 1] == nu[j] + 1, "zero-gap mismatch")
    check(nu == variant["nu"], "valuation vector mismatch")
    check(repairs == variant["kappa"], "repair vector mismatch")
    check(sum(repairs) == len(repairs) + nu[0] - nu[-1] + sum(surcharges), "open balance mismatch")
    check(sensitive == word["sensitive_indices"], "sensitive sites mismatch")
    check(states[-1] == variant["end"], "endpoint mismatch")
    check(max(states) == variant["max_state"], "state maximum mismatch")
    check(variant["observed_strict_B"] == max(states) + 1, "strict state ceiling mismatch")
    check(len(set(states[:-1])) == variant["unique_preterminal_states"], "distinct count mismatch")
    check(2 ** word["n"] * (states[-1] - states[0]) == word["rho"] - word["D"] * states[0], "closure mismatch")
    check(scale == Fraction(3 ** word["u"], 2 ** word["n"]), "word slope mismatch")
    check(offset == Fraction(word["rho"], 2 ** word["n"]), "word translation mismatch")
    if "states" in variant:
        check(states == variant["states"], "explicit certificate mismatch")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    check(not args.receipt.exists(), "preserve earlier validation receipt")
    records = args.data_dir / "word-groups.jsonl"
    counts: Counter = Counter()
    conflicts = []
    witnesses = []
    all_observed_states = set()
    with records.open() as stream:
        for line in stream:
            group = json.loads(line)
            counts["groups"] += 1
            for variant in group["variants"].values():
                word = group["word"] if variant["word"] == "original" else group["shuffled_word"]
                replay(word, variant)
                counts["paths"] += 1
                counts["odd_transitions_replayed"] += word["u"]
            if group["kind"] == "adversarial_crt":
                witnesses.append(group)
                continue
            counts["trajectory_groups"] += 1
            observed = group["variants"]["observed"]
            word = group["word"]
            counts["observed_late_sensitive"] += bool(word["sensitive_after_odd_positive_gap_indices"])
            counts["observed_nonzero_boundary"] += observed["endpoint_nu_start_minus_end"] != 0
            counts["observed_all_positive_gaps_odd"] += all(g % 2 for g in word["gaps"] if g)
            all_observed_states.add(observed["start"])
            pins = []
            for j in word["sensitive_indices"]:
                depth = max(group["variants"][label]["nu"][j] - j for label in ("observed", "least_lift", "next_lift"))
                pins.append((j, word["prefix_C"][j] // 3**j, depth))
            bad = [(p, q) for i, p in enumerate(pins) for q in pins[i + 1 :] if (p[1] - q[1]) % 3 ** min(p[2], q[2])]
            counts["synthetic_envelope_conflicts"] += bool(bad)
            check(group["synthetic_tail_envelope"]["envelope_compatible"] == (not bad), "reported envelope mismatch")
            if bad and len(conflicts) < 2:
                conflicts.append({"group_index": group["group_index"], "pins": bad[0], "gaps": word["gaps"]})
    counts["unique_observed_window_starts"] = len(all_observed_states)
    summary = json.loads((args.data_dir / "summary.json").read_text())
    check(summary["status"] == "completed", "pilot not complete")
    check(counts["groups"] == summary["counts"]["groups"], "group count mismatch")
    check(counts["trajectory_groups"] == summary["counts"]["attempts_eligible"], "eligible count mismatch")
    check(summary["counts"]["attempts"] == 4992, "attempt coverage mismatch")
    payload = {
        "status": "passed",
        "counts": dict(counts),
        "synthetic_conflict_examples": conflicts,
        "records_sha256": hashlib.sha256(records.read_bytes()).hexdigest(),
        "pilot_sha256": summary["config"]["script_sha256"],
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Independent exact replay of saved records; no new samples or cycle-exclusion claim.",
    }
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    with args.receipt.open("x") as stream:
        json.dump(payload, stream, indent=2, sort_keys=True)
        stream.write("\n")
    certificate = args.receipt.parent / "motif-certificate.json"
    check(not certificate.exists(), "preserve earlier motif certificate")
    with certificate.open("x") as stream:
        json.dump(witnesses, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
