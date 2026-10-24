"""Independently verify the SR01 canonical certificate from 28-step prefixes.

Default verification uses only the first 29 saved states and 28 saved bits per
candidate. --full-evidence additionally audits every Phase C witness and descent
cylinder from the existing 65-step traces. No new trajectory is generated.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


BASE = Path(__file__).resolve().parent
N, U, HORIZON = 65, 41, 28
PEER_BLOB = "f24abdb42fca7d802a8db19aff9706c5b8713e52"


def check(ok: bool, detail: str) -> None:
    if not ok:
        raise ValueError(detail)


def numerator(word: str) -> int:
    """Compose affine branches using the translation recurrence."""
    value = 0
    for position, bit in enumerate(word):
        check(bit in "01", "invalid branch symbol")
        if bit == "1":
            value = 3 * value + (1 << position)
    return value


def projection(row: dict, horizon: int) -> dict:
    return {"minimum": row["minimum"], "states": row["states"][:horizon + 1],
            "bits": row["bits"][:horizon]}


def verify_transitions(row: dict, horizon: int) -> None:
    m, xs, bits = row["minimum"], row["states"], row["bits"]
    check(type(m) is int and m > 1 and xs[0] == m, "invalid start")
    check(len(xs) == horizon + 1 and len(bits) == horizon, f"{m}: wrong prefix length")
    check(all(type(x) is int and x > 0 for x in xs), f"{m}: invalid state")
    for j, bit in enumerate(bits):
        check(bit in "01" and int(bit) == xs[j] % 2, f"{m}: parity mismatch")
        check(2 * xs[j + 1] == (1 + 2 * int(bit)) * xs[j] + int(bit),
              f"{m}: recurrence mismatch at {j}")


def prefix_result(row: dict, horizon: int) -> dict:
    m, xs, bits = row["minimum"], row["states"], row["bits"]
    geometry = envelope = None
    for j in range(horizon + 1):
        occupied = [i for i, bit in enumerate(bits[:j]) if bit == "1"]
        a = len(occupied)
        v, r = U - a, N - j
        if not 0 <= v <= r:
            continue
        # Integer inequalities, independently of floor-based comparisons.
        positions_ok = all(U * pos <= N * t for t, pos in enumerate(occupied))
        deadline_ok = a == U or U * j <= N * a
        if not (positions_ok and deadline_ok):
            if geometry is None:
                geometry = {
                    "step": j, "odd_count": a, "state": xs[j],
                    "prefix_integer_separation": 12 * j - 19 * a,
                    "positions_ok": positions_ok,
                    "next_odd_deadline": N * a // U if a < U else None,
                }
            continue
        # Construct the two formal suffix words and compose them. These are
        # the extremal positions, not an enumeration or a new trajectory.
        latest_word = ["0"] * r
        for t in range(a, U):
            place = N * t // U - j
            check(0 <= place < r and latest_word[place] == "0", "invalid latest suffix")
            latest_word[place] = "1"
        lower = numerator("1" * v + "0" * (r - v))
        upper = numerator("".join(latest_word))
        requested = (1 << r) * m - (3**v) * xs[j]
        if (requested < lower or requested > upper) and envelope is None:
            envelope = {
                "step": j, "odd_count": a, "state": xs[j],
                "remaining": r, "missing_odds": v,
                "requested": requested, "lower": lower, "upper": upper,
                "side": "below" if requested < lower else "above",
            }
    times = [w["step"] for w in (geometry, envelope) if w is not None]
    return {"minimum": m, "first_geometry": geometry,
            "first_canonical_envelope": envelope,
            "first_combined": min(times) if times else None,
            "in_130_carrier": 87 <= m <= 867}


def histogram(values: list[int]) -> dict[str, int]:
    return {str(k): v for k, v in sorted(Counter(values).items())}


def audit_rules(rows: list[dict], rules: list[dict], carrier: list[int]) -> dict:
    by_minimum = {r["minimum"]: r for r in rows}
    first_descents = {r["minimum"]: next((j for j, x in enumerate(r["states"])
                                          if j and x < r["minimum"]), None)
                      for r in rows}
    seen_keys = set()
    covered_union = set()
    source_union = set()
    multi_union = set()
    multi_count = singleton_count = 0
    for rule in rules:
        word = rule["word"]
        k, a = len(word), word.count("1")
        rho = numerator(word)
        modulus = 1 << k
        gap = modulus - 3**a
        check(k == rule["length"] and a == rule["odd_count"], "rule word/count mismatch")
        check(rho == rule["rho"] and modulus == rule["modulus"], "rule numerator mismatch")
        check(gap > 0 and rho > 0, "rule is not a positive-numerator contraction")
        threshold = rho // gap + 1
        check(threshold == rule["strict_descent_minimum"], "wrong strict descent threshold")
        residue = rule["residue"]
        check(0 <= residue < modulus and (3**a * residue + rho) % modulus == 0,
              "invalid cylinder residue")
        key = (k, residue, a, rho)
        check(key not in seen_keys, "duplicate rule")
        seen_keys.add(key)
        covered = [m for m in carrier if m % modulus == residue and m >= threshold]
        check(covered == rule["covered_minima"], "wrong cylinder coverage")
        sources = [m for m in carrier if first_descents[m] == k
                   and by_minimum[m]["bits"][:k] == word]
        check(sources == rule["first_descent_sources"] and sources, "wrong first-descent sources")
        for m in covered:
            saved = by_minimum[m]
            check(saved["bits"][:k] == word and saved["states"][k] < m,
                  "covered candidate does not realize the asserted descending prefix")
            check(modulus * saved["states"][k] == 3**a * m + rho,
                  "covered candidate affine identity failed")
        covered_union.update(covered)
        source_union.update(sources)
        if len(covered) > 1:
            multi_count += 1
            multi_union.update(covered)
        elif len(covered) == 1:
            singleton_count += 1
        else:
            raise ValueError("empty rule")
    expected = {m for m, k in first_descents.items() if k is not None}
    check(covered_union == expected == source_union, "descent-rule cover is incomplete")
    return {"descent_rule_count": len(rules), "descent_rule_coverage": len(covered_union),
            "multi_start_rule_count": multi_count, "multi_start_coverage": len(multi_union),
            "singleton_rule_count": singleton_count,
            "rules_by_length": histogram([r["length"] for r in rules])}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-evidence", action="store_true")
    parser.add_argument("--report-out", type=Path, help="Create a new receipt without overwriting")
    args = parser.parse_args()
    raw = (BASE / "traces.jsonl").read_bytes()
    saved_rows = [json.loads(line) for line in raw.splitlines()]
    evidence = json.loads((BASE / "cylinders.json").read_text())
    carrier = [m for m in range(2, 1153) if m % 4 == 3 and m % 3]
    check(len(carrier) == 192 and [r["minimum"] for r in saved_rows] == carrier,
          "wrong complete starting carrier")
    check(2**19 < 3**12 and 3**U < 2**N and 12*N - 19*U == 1,
          "T1 fixed-row arithmetic premise failed")
    # Retain the already proved AOP carrier as an independent initial cover.
    check(2**390 > 3**246 and 1234 * 3**246 <= 1152 * 2**390,
          "AOP carrier arithmetic failed")
    determinant = 2**N - 3**U
    mechanical = ["0"] * N
    for t in range(U):
        mechanical[N*t//U] = "1"
    rho_mechanical = numerator("".join(mechanical))
    check(86*determinant < 3**U - 2**U <= 87*determinant, "lower root rounding")
    check(867*determinant <= rho_mechanical < 868*determinant, "upper root rounding")

    # The certificate path receives only these short projections. No other
    # trace fields, late states, late bits, or producer witnesses are used.
    short_rows = [projection(row, HORIZON) for row in saved_rows]
    short_results = []
    for row in short_rows:
        verify_transitions(row, HORIZON)
        result = prefix_result(row, HORIZON)
        check(result["first_combined"] is not None, f"{row['minimum']}: not rejected by 28")
        short_results.append(result)
    short_times = [row["first_combined"] for row in short_results]
    check([row["first_combined"] for row in evidence["prefix_results"]] == short_times,
          "published combined times disagree with 28-step verification")
    check(max(short_times) == 28, "unexpected maximum certificate depth")
    last = [r["minimum"] for r in short_results if r["first_combined"] == 28]
    check(last == [223], "unexpected final candidate")

    # Negative control: the short checker must reject a changed saved transition.
    changed = json.loads(json.dumps(short_rows[0]))
    changed["states"][1] += 2
    try:
        verify_transitions(changed, HORIZON)
    except ValueError:
        pass
    else:
        raise ValueError("tampered-prefix control was accepted")

    report = {
        "status": "ACCEPT", "reviewer": "/root/coverage_review (independent noncoauthor)",
        "scope": "192 original candidate minima, first 29 states/28 transitions per candidate",
        "trajectory_search_performed": False, "peer_source_blob": PEER_BLOB,
        "short_certificate": {
            "starts": len(short_rows), "transitions_per_start": HORIZON,
            "verified_transitions": HORIZON * len(short_rows),
            "largest_first_rejection": max(short_times), "last_candidates": last,
            "rejected_at_boundary_zero": short_times.count(0),
            "first_rejection_histogram": histogram(short_times),
            "late_states_and_late_bits_used": False,
            "tampered_transition_control_rejected": True,
        },
    }
    if args.full_evidence:
        full_rows = [projection(row, N) for row in saved_rows]
        for row in full_rows:
            verify_transitions(row, N)
        full_results = [prefix_result(row, N) for row in full_rows]
        check(full_results == evidence["prefix_results"], "full Phase C prefix records disagree")
        rule_summary = audit_rules(full_rows, evidence["descent_rules"], carrier)
        envelope_results = [r for r in full_results if r["first_canonical_envelope"] is not None]
        expected = {
            "status": "complete", "scope": "192 saved traces; no new trajectories",
            "trace_sha256": hashlib.sha256(raw).hexdigest(), "peer_source_blob": PEER_BLOB,
            "rho_mechanical": rho_mechanical,
            "narrow_carrier_size": sum(87 <= m <= 867 for m in carrier),
            **rule_summary,
            "geometry_hits": sum(r["first_geometry"] is not None for r in full_results),
            "canonical_envelope_hits": len(envelope_results),
            "combined_hits": len(full_results), "combined_latest": max(short_times),
            "combined_latest_starts": last, "combined_histogram": histogram(short_times),
            "canonical_envelope_histogram": histogram([
                r["first_canonical_envelope"]["step"] for r in envelope_results]),
            "combined_nonfiring": [],
        }
        check(expected == evidence["summary"], "Phase C summary disagrees")
        packing_starts = [r["minimum"] for r in saved_rows if r["first"]["product_upper"]]
        packing_above_867 = [m for m in packing_starts if m > 867]
        check(len(packing_starts) == 16 and len(packing_above_867) == 15,
              "claimed packing comparison disagrees")
        remaining = next(r for r in full_results if r["minimum"] == 703)
        check(remaining["first_combined"] == 15, "703 canonical rejection time differs")
        report["full_saved_evidence_audit"] = expected
        report["empirical_packing_comparison"] = {
            "packing_failure_starts": 16, "already_above_867": 15,
            "remaining_start": 703, "canonical_rejection_at": 15,
            "scope": "Empirical comparison on this carrier; no general lattice-cap dominance",
        }
    report["sha256"] = {name: hashlib.sha256((BASE / name).read_bytes()).hexdigest()
                        for name in ("verify_cylinders.py", "analyze_cylinders.py", "cylinders.json",
                                     "traces.jsonl", "run.md")}
    if args.report_out is not None:
        with args.report_out.open("x", encoding="utf-8") as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write("\n")
    print(json.dumps(report, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
