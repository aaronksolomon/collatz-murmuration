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
        if not (report["attempted_seeds"] == 64 and not report["interrupted_trace"]):
            raise ValueError(
                'saved evidence mismatch: report["attempted_seeds"] == 64 and not report["interrupted_trace"]'
            )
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


def audit_cr(out):  # noqa: C901 - sequential evidence state machine
    summary = json.loads((out / "summary.json").read_text())
    current = None
    steps = 0
    total = 0
    ended = 0
    findings = []
    for line in (out / "events.jsonl").read_text().splitlines():
        e = json.loads(line)
        if e["event"] == "seed_start":
            if current is not None:
                raise ValueError("saved evidence mismatch: current is None")
            current = int(e["root"], 16)
            steps = 0
        elif e["event"] == "odd_transition":
            if not (int(e["source_state"], 16) == current):
                raise ValueError('saved evidence mismatch: int(e["source_state"], 16) == current')
            y, k = odd_to_odd(current)
            if not ((y, k) == (int(e["successor"], 16), e["observed_exponent"])):
                raise ValueError('saved evidence mismatch: (y, k) == (int(e["successor"], 16), e["observed_exponent"])')
            if not (e["source_step"] == steps):
                raise ValueError('saved evidence mismatch: e["source_step"] == steps')
            current = y
            steps += 1
            total += 1
        elif e["event"] == "seed_end":
            if not (int(e["terminal_state"], 16) == current and e["observed_odd_steps"] == steps):
                raise ValueError("terminal state/count mismatch")
            if not (int(e["endpoint_displacement_lhs"], 16) == int(e["endpoint_displacement_rhs"], 16)):
                raise ValueError("affine endpoint identity mismatch")
            findings.append(
                {
                    "root": int(e["root"], 16),
                    "steps": steps,
                    "status": e["status"],
                    "first_wrong": e["first_wrong_exponent"],
                    "first_landing": e["first_same_phase_assigned_landing"],
                }
            )
            current = None
            ended += 1
    if not (total == summary["total_odd_steps"] and ended == summary["seeds_finished"]):
        raise ValueError(
            'saved evidence mismatch: total == summary["total_odd_steps"] and ended == summary["seeds_finished"]'
        )
    result = {
        "verdict": "independent_exact_replay_PASS",
        "case": summary["case_id"],
        "seeds": ended,
        "odd_steps": total,
        "first_wrong_count": summary["first_wrong_count"],
        "assigned_landing_count": summary["landing_count"],
        "finite_controls": findings,
    }
    (out / "independent-audit.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return {k: v for k, v in result.items() if k != "finite_controls"}


if __name__ == "__main__":
    base = Path(sys.argv[1])
    results = {}
    for kind in ["fr-strict", "fr-continuation"]:
        results[kind] = audit_fr(base / kind)
    for kind in ["cr-q27", "cr-c1"]:
        results[kind] = audit_cr(base / kind)
    (base / "results.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    print(json.dumps(results, indent=2, sort_keys=True))
