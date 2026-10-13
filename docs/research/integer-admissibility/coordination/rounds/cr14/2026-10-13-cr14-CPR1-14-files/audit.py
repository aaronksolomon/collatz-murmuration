"""Independent saved-output audit and finite-panel diagnostics, no generation."""

import json
import sys
from fractions import Fraction
from pathlib import Path

CHECKERS = Path(__file__).resolve().parents[2] / "fr04" / "2026-10-12-fr04-BIRCH04-31-files"
sys.path.insert(0, str(CHECKERS))
from independent_replay import odd_to_odd  # noqa: E402
from journal_check import check_jsonl  # noqa: E402


def relative_clock(exponents):
    term = Fraction(1, 3)
    total = Fraction(0)
    for e in exponents:
        total += term
        term *= Fraction(1 << e, 3)
    return total


def recovery_rows(out, reports):
    traces = {}
    for line in (out / "events.jsonl").read_text().splitlines():
        event = json.loads(line)
        if event["type"] == "seed_start":
            traces[event["seed_id"]] = []
        elif event["type"] == "step":
            traces[event["seed_id"]].append(event["step"])
    rows = []
    for report in reports:
        packets = [
            p for p in report["completed_local_packets"] if p["shape_eligible_only"] and 0 <= p["source_height"] <= 9
        ]
        steps = traces[report["seed_id"]]
        bad = report["first_cycle_necessary_failure"]
        for first, following in zip(packets, packets[1:]):
            v, b = first["reset_image_phase"], following["s"]
            if v > b:
                raise ValueError("reset image lies after chronological next packet")
            word = [step["e"] for step in steps[v:b]]
            clock = relative_clock(word)
            begin = int(first["reset_image"])
            end = int(following["source"])
            rho, N = 0, 0
            for e in word:
                rho = 3 * rho + (1 << N)
                N += e
            if (1 << N) * end != 3 ** len(word) * begin + rho:
                raise ValueError("actual recovery endpoints fail affine replay")
            rows.append(
                {
                    "seed_id": report["seed_id"],
                    "source_phase": first["s"],
                    "reset_phase": v,
                    "next_source_phase": b,
                    "gap": b - v,
                    "actual_surplus": N - len(word),
                    "clock_numerator": str(clock.numerator),
                    "clock_denominator": str(clock.denominator),
                    "before_first_failure": bad is None or b < bad["phase"],
                    "incoming54_at_both": first["observed_incoming54"] is not None
                    and following["observed_incoming54"] is not None,
                }
            )
    (out / "recovery-observations.json").write_text(json.dumps(rows, indent=2) + "\n")
    return rows


def audit_fr(out):
    summary = json.loads((out / "summary.json").read_text())
    report = check_jsonl(out / "events.jsonl")
    if not (report["attempted_seeds"] == summary["attempted_seeds"]):
        raise ValueError('saved evidence mismatch: report["attempted_seeds"] == summary["attempted_seeds"]')
    if not (report["observed_odd_steps"] == summary["total_odd_steps"]):
        raise ValueError('saved evidence mismatch: report["observed_odd_steps"] == summary["total_odd_steps"]')
    if not (report["rejected_before_trace"] == summary["rejected_seeds"]):
        raise ValueError('saved evidence mismatch: report["rejected_before_trace"] == summary["rejected_seeds"]')
    if not (report["finalized_traces"] == summary["finalized_seeds"]):
        raise ValueError('saved evidence mismatch: report["finalized_traces"] == summary["finalized_seeds"]')
    if summary["status"] == "completed_declared_finite_panel":
        expected_count = len(json.loads((out / "input_manifest.json").read_text())["seeds"])
        if report["attempted_seeds"] != expected_count or report["interrupted_trace"]:
            raise ValueError("completed panel manifest count or interruption mismatch")
    good = [r for r in report["reports"] if r["verdict"] == "VALID_ACTUAL_ODD_PREFIX"]
    packets = [p for r in good for p in r["completed_local_packets"]]
    eligible = [p for p in packets if p["shape_eligible_only"] and 0 <= p["source_height"] <= 9]
    incoming = [p for p in eligible if p["observed_incoming54"] is not None]
    firstbad = [r["first_cycle_necessary_failure"] for r in good if r["first_cycle_necessary_failure"]]
    phases = [r["phase"] for r in firstbad]
    recoveries = recovery_rows(out, good)
    result = {
        "recovery_pairs": len(recoveries),
        "positive_recovery_gap_pairs": sum(r["gap"] > 0 for r in recoveries),
        "recovery_pairs_with_both_incoming54": sum(r["incoming54_at_both"] for r in recoveries),
        "verdict": "independent_exact_replay_PASS",
        "mode": summary["mode"],
        "attempts": report["attempted_seeds"],
        "rejected": summary["rejected_seeds"],
        "traces": len(good),
        "odd_steps": report["observed_odd_steps"],
        "first_failure_phase_min": min(phases) if phases else None,
        "first_failure_phase_max": max(phases) if phases else None,
        "complete_local_packets": len(packets),
        "locally_cone_lowheight_packets": len(eligible),
        "eligible_with_incoming54": len(incoming),
        "incomplete_packets": sum(len(r["incomplete_reset_starts"]) for r in good),
        "source_claim": "finite necessary-condition controls, no original ARR membership",
    }
    (out / "independent-audit.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    (out / "diagnostic.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def check_prefixes(out):
    manifest = json.loads((out / "input_manifest.json").read_text())
    for seed in manifest["seeds"]:
        root = int(seed["root"])
        state, cumulative = root, 0
        for phase, expected in enumerate(seed["prefix_word"], 1):
            state, observed = odd_to_odd(state)
            cumulative += observed
            height = phase + phase * 80448749305 // 137528045312 - cumulative
            if observed != expected or height < 0 or state < 2**71:
                raise ValueError("selected prefix failed direct replay")
            if not root * 2**height < state < root * 2 ** (height + 1):
                raise ValueError("selected prefix physical gate failed")
    return len(manifest["seeds"])


if __name__ == "__main__":
    out = Path(sys.argv[1])
    count = check_prefixes(out)
    result = audit_fr(out)
    report = json.loads((out / "independent-audit.json").read_text())
    valid_incoming = []
    for r in report["reports"]:
        bad = r.get("first_cycle_necessary_failure")
        for p in r.get("completed_local_packets", []):
            if (
                p["shape_eligible_only"]
                and 0 <= p["source_height"] <= 9
                and p["observed_incoming54"] is not None
                and (bad is None or p["reset_image_phase"] < bad["phase"])
            ):
                valid_incoming.append({"seed_id": r["seed_id"], **p})
    gaps = json.loads((out / "recovery-observations.json").read_text())
    result.update(
        prefix_replayed_roots=count,
        valid_incoming54_packets=len(valid_incoming),
        positive_gaps_before_failure=sum(g["gap"] > 0 and g["before_first_failure"] for g in gaps),
        positive_gaps_both_incoming54_before_failure=sum(
            g["gap"] > 0 and g["before_first_failure"] and g["incoming54_at_both"] for g in gaps
        ),
    )
    (out / "valid-incoming54.json").write_text(json.dumps(valid_incoming, indent=2) + "\n")
    (out / "diagnostic.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)
